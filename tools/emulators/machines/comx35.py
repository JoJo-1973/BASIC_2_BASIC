"""COMX-35 machine for the emulator framework, built from a JSON description (machines/*.json).

Frame model: one interrupt every `frame.cpu_cycles` CPU machine cycles (the CDP1870 DMA is not
modelled, its effect is folded into that number). EF1 is not modelled, EF2 is never asserted,
EF3 is the key flag of the CDP1871, EF4 is the display enable of the MC6845 when the 80-column
card is selected.
"""
import json, functools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, ROOT)
from core.bus import Bus                     # noqa: E402
from cpu.cdp1802 import CDP1802              # noqa: E402
from devices.cdp1871 import CDP1871          # noqa: E402
from devices.mc6845 import MC6845            # noqa: E402


def _n(x):
    return int(x, 0) if isinstance(x, str) else x


class COMX35:
    def __init__(self, description='comx35_fdc_80col.json', keys_at_wait=True):
        d = json.load(open(os.path.join(HERE, description), encoding='utf-8'))
        self.desc = d
        rom_dir = os.path.join(ROOT, d['rom_dir'])

        def load(name):
            p = os.path.join(rom_dir, name)
            if not os.path.exists(p):
                raise FileNotFoundError('%s: install Emma 02 in tools/emulators/external/Emma_02' % p)
            return open(p, 'rb').read()

        self.bus = Bus()
        for r in d['rom']:
            self.bus.set_rom(_n(r['start']), load(r['file']))
        for a, b in d['ram']:
            self.bus.set_ram(_n(a), _n(b))
        self._has_box = 'box' in d
        if 'box' in d:                               # the expansion box is optional: the bare machine has none
            box = load(d['box']['file'])
            for o in d['box']['overlay']:
                f, t, ln = _n(o['from']), _n(o['to']), _n(o['len'])
                self.bus.set_rom(t, box[f:f + ln])
            self.bus.set_rom(0xE000, box[0:0x800])   # mirror, as in the Emma configuration
        for k, s in list(d.get('slots', {}).items()):   # a slot with `banks`: bank b = virtual slot 100 + b, ROM bank (v >> 5) & 7 (Emma sb.config: sb.c000-N is selected by OUT 1 = $10 + $20 * N), RAM bank 8 + that when bit 0 is set ($F1 = RAM 15); INFERRED, Emma superboard.xml has bankshift -3, mask 0xf
            for b, e in enumerate(s.get('banks', [])):
                d['slots'][str(100 + b)] = e
        self.slot_rom = {}
        for k, s in d.get('slots', {}).items():
            if 'rom' in s:
                self.slot_rom[int(k)] = load(s['rom'])
        w = d.get('window')
        self.slot_bits = {_n(k): v for k, v in w['slot_bits'].items()} if w else {}
        self.win0, self.win1 = (_n(w['start']), _n(w['end'])) if w else (None, None)
        self.slot = None
        self.ram_cards = {}
        self.cpu = CDP1802(self.bus)
        self.kbd = CDP1871(d['keyboard']['in'])
        self.crtc = MC6845()
        self.video_out = []
        cpu = self.cpu
        cpu.port_in[d['keyboard']['in']] = self.kbd.read
        for n_, v_ in d.get('port_in_const', {}).items():      # input ports the machine leaves floating, forced to a value (INFERRED)
            cpu.port_in[int(n_)] = functools.partial(self._const, v_)
        if d.get('usb_stub'):
            self.usb_q = []
            cpu.port_out[2] = self._usb_out2
            cpu.port_in[5] = self._usb_in5
        cpu.ef[d['keyboard']['ef_data'] - 1] = self.kbd.ef_data
        cpu.ef[d['keyboard']['ef_rpt'] - 1] = self.kbd.ef_rpt
        if w:
            cpu.port_out[w['latch_port']] = self.select_slot
        # EF4 = display enable (DE) of the MC6845 on the 80-column board. Modelled from the CRTC registers
        # (R0 chars per line, R1 displayed chars, R4/R5/R9/R6 frame geometry) with the assumption that the CRTC frame
        # lasts exactly one CPU frame (INFERRED): the Emma traces collapse the B4/BN4 wait loops, so the waveform
        # cannot be read from them and no timing of the board is TESTED.
        if d.get('ef1_display'):
            cpu.ef[0] = self._ef1_display   # Superboard ROM syncs on EF1 (`BN1 / B1` at $EE63): INFERRED square wave, one period per frame
        cpu.ef[3] = self._usb_ef4 if d.get('usb_stub') else self._ef4          # bound methods only (no closures): copy.deepcopy(machine) must stay independent
        # 40-column screen: the CDP1869 page memory ($F800-$FFFF) and character RAM ($F400-$F7FF) are write-only shadows
        # (reads keep returning what the bus returns, as before): the text of the screen can be read back by the API.
        self.breaks = {}                       # address -> name: debugger breakpoints (see add_break)
        self.hits = []                         # (frame, cycles, kind, address, name, D, RF)
        self.stop_on_hit = False
        self.stopped = False
        self._prn_ports = {}
        self.rx = None
        self.tape = None
        self._fdc_chip = False
        from devices.wd1770 import WD1770
        s0 = d.get('slots', {}).get('0', {})
        imgs = [os.path.join(rom_dir, s0[k]) for k in ('disk0', 'disk1') if k in s0]
        self.fdc = WD1770(self.cpu, imgs)
        self.printer = []                      # (frame, byte) of every OUT to the printer card (parallel card, INFERRED)
        self.printed = []                      # (frame, 40|80, code) of every character sent to the console output
        self.pmem = bytearray(0x800)
        self.cmem = bytearray(0x400)
        self.cmem = bytearray(0x800); self.cmem_on = False; self.cmem_pma = 0
        self.cram = bytearray(0xC00)      # character RAM $F400-$FFFF, written while OUT 3 has bit 4 set (COLOR: INFERRED from the ROM routine $0CA7-$0CF3)
        self.charmode = False
        self.out3 = 0x80

        self._reg_screen_shadow()
        self._init_openbus()
        for p in d['video_ports']:
            cpu.port_out[p] = functools.partial(self._video_port, p)
        self.frame_len = float(d['frame']['cpu_cycles'])
        self.phase = float(d['frame'].get('phase_cycles', 0))
        self.next_frame = self.frame_len + self.phase
        self.frames = 0
        sc = d['scrt']
        self.scrt_free = d['frame'].get('scrt_free', False)
        self.scrt_call_reg, self.scrt_call_addr = sc['call_reg'], _n(sc['call_addr'])
        self.scrt_ret_reg, self.scrt_ret_addr = sc['return_reg'], _n(sc['return_addr'])
        self._in_scrt = False
        self.key_input = set(_n(a) for a in d['key_input'])
        self.key_queue = []
        self.keys_at_wait = keys_at_wait
        self.key_log = []
        self.on_frame = None
        self._clear_window()

    def _init_openbus(self):
        # the video RAM ($F400-$FFFF) is write-only: a read returns 255 (Emma, C742: PEEK(65535) = 255; INFERRED for the rest of the range)
        for a in (range(0xF400 if self._has_box else 0xE000, 0x10000) if 'openbus' not in self.desc else ()):      # E000-F3FF only without the box (not measured with it)
            # Emma, bare PAL V1.03: PEEK(@E000), @EFFF, @F000, @F3FF, @F400, @F7FF, @FFFF = 255 (C1320, C1321)
            self.bus.mem[a] = 0xFF

    def _pw(self, a, v):
        if self.charmode:
            self.cram[a - 0xF400] = v
            return
        self.pmem[a - 0xF800] = v

    def _cw(self, a, v):
        if self.desc.get('cmem_readback') and getattr(self, 'cmem_on', False):       # access mode: the row of the glyph of the latched cell
            self.cmem[self._cmem_idx(a)] = v
            return
        self.cram[a - 0xF400] = v if self.charmode else self.cram[a - 0xF400]
        self.cmem[a - 0xF400] = v

    def _cmem_rd(self, a):
        # row `a & 15` of the glyph of the character latched in the page-memory address register (OUT 6)
        if not getattr(self, 'cmem_on', False):
            return 0
        return self.pmem[self.cmem_pma] & _n(self.desc['cmem_readback'].get('pcbmask', '0x7f'))     # TRIAL: the reader $EF55 needs the character code (page-memory data), not a glyph row

    def _cmem_idx(self, a):
        cfg = self.desc['cmem_readback']
        code = self.pmem[self.cmem_pma] & _n(cfg.get('pcbmask', '0x7f'))
        return (code << 4) | (a & 15)

    def _video_port(self, p, v):
        if self.desc.get('cmem_readback'):
            ea = (self.cpu.R[self.cpu.X] - 1) & 0xFFFF       # the address lines during OUT carry the command / page address
            if p == 5:
                self.cmem_on = bool(ea & 1)
            elif p == 6 and getattr(self, 'cmem_on', False):
                self.cmem_pma = ea & _n(self.desc['cmem_readback'].get('pagemask', '0x3ff'))
        if p == 3:
            self.charmode = bool(v & 0x10)
            if not v & 0x10:
                self.out3 = v             # display value: COLB1 COLB0 = bits 7-6, background = bits 2-0 (INFERRED from the COLOR/SCREEN handlers)
        self.video_out.append((self.frames, p, v))

    def _crtc_wa(self, ad, val):
        self.crtc.write_addr(val)

    def _crtc_wd(self, ad, val):
        self.crtc.write_data(val)

    def _crtc_rd(self, ad):
        return self.crtc.read_data()

    @staticmethod
    def _zero(ad):
        return 0

    def _reg_screen_shadow(self):
        for a in range(0xF800, 0x10000):
            self.bus.io_write[a] = self._pw
        for a in range(0xF400, 0xF800):
            self.bus.io_write[a] = self._cw
        if self.desc.get('cmem_readback'):      # CDP1869 character-memory access mode (data sheet p. 376, via comx35): reads of F400-F7FF give a glyph row
            for a in range(0xF400, 0xF800):
                self.bus.io_read[a] = self._cmem_rd

    def serial_load(self, data, bit=36.6, trigger=0x0E15, inv=0):
        """HSDC serial input on EF4 (INFERRED): from the first time the PC reaches `trigger` (Emma: start_binmodem_load of the XML) the bytes of `data`
        are sent as frames of 1 start bit (0), 8 data bits LSB first and 1 stop bit (1), `bit` cycles per bit; idle level 1; `inv` inverts the line."""
        self.rx = {'data': bytes(data), 'bit': bit, 'trigger': trigger, 'inv': inv, 'start': None}

    def _rx_level(self):
        rx = self.rx
        if rx['start'] is None:
            lv = 1
        else:
            k = int((self.cpu.cycles - rx['start']) // rx['bit'])
            f, b = divmod(k, 10)
            if k < 0 or f >= len(rx['data']):
                lv = 1
            elif b == 0:
                lv = 0
            elif b == 9:
                lv = 1
            else:
                lv = (rx['data'][f] >> (b - 1)) & 1
        return lv ^ rx['inv']

    def _ef1_display(self):
        return 1 if (self.cpu.cycles % self.frame_len) > self.frame_len * 0.25 else 0

    def tape_load(self, edges, inv=0):
        """Cassette input on EF4 (INFERRED: PLOAD/DLOAD wait on EF4 at $10DC): `edges` = [(cycle relative to the first edge, level)]; the replay starts at
        the first EF4 read after the call. Typical use: the Q stream recorded during PSAVE/DSAVE (`q_hook`)."""
        self.tape = {'t': [e[0] for e in edges], 'v': [e[1] for e in edges], 'inv': inv, 'start': None}

    def _tape_level(self):
        import bisect
        tp = self.tape
        if tp['start'] is None:
            tp['start'] = self.cpu.cycles
        t = self.cpu.cycles - tp['start']
        i = bisect.bisect_right(tp['t'], t) - 1
        return (tp['v'][i] if i >= 0 else tp['v'][0] ^ 1) ^ tp['inv']

    def _ef4(self):
        if self.tape is not None:
            return self._tape_level()
        if self.rx is not None:
            return self._rx_level()
        r = self.crtc.regs
        r0, r1, r4, r5, r6, r9 = r[0] + 1, r[1], r[4] + 1, r[5], r[6], r[9] + 1
        if not r0 or not r9:
            return 0
        lines = r4 * r9 + r5
        line_cyc = self.frame_len / lines
        t = self.cpu.cycles % self.frame_len
        ln = int(t // line_cyc)
        if ln >= r6 * r9:
            return 0
        return 1 if (t - ln * line_cyc) / line_cyc < r1 / r0 else 0

    # ---- expansion box window C000-DFFF ----
    def _clear_window(self):
        for a in (range(self.win0, self.win1 + 1) if self.win0 is not None else ()):
            self.bus.mem[a] = 0
            self.bus.w[a] = 0
        for a in list(self.bus.io_read):
            del self.bus.io_read[a]
        for a in list(self.bus.io_write):
            del self.bus.io_write[a]
        self._reg_screen_shadow()

    # ---- parallel printer card (slot with a "printer" entry: ports of the card, active only while its slot is selected) ----
    PRN_READY = 0x06      # status nibble the card ROM waits for before every OUT (`INP n; ANI 0F; XRI 06; BNZ`: f&m.printer.1.2.bin $C18E, $C379)

    # ---- USB chip stub of the Superboard (INFERRED, first approximation; the answer is an echo of the written block) ----
    def _usb_out2(self, v):
        # `OUT 2,19` with Q=1 starts an exchange (sb.c000-0 $C4FD / $C66x); the answer = 2 header bytes (`19 00`, guess) + the 64-byte block at $BE80 echoed
        if self.cpu.Q and v == 0x19:
            blk = list(self.bus.mem[0xBE80:0xBEC0])
            for o_, v_ in getattr(self, 'usb_patch', {}).items():   # experiment hook: overwrite answer bytes
                blk[o_] = v_
            self.usb_q = list(getattr(self, 'usb_hdr', (0x19, 0x00))) + blk

    def _usb_in5(self):
        return self.usb_q.pop(0) if self.usb_q else 0xFF

    def _usb_ef4(self):
        return 1 if self.usb_q else self._ef4()

    def _set_slot_ports(self, slot):
        self._set_slot_ports_card(slot)
        if self.desc.get('usb_stub'):
            if not hasattr(self, 'usb_q'):
                self.usb_q = []
            self.cpu.port_out[2] = self._usb_out2
            self.cpu.port_in[5] = self._usb_in5
            self.cpu.ef[3] = self._usb_ef4
        for n_, v_ in self.desc.get('port_in_const', {}).items():   # floating input ports not answered by a selected card
            if int(n_) not in self.cpu.port_in:
                self.cpu.port_in[int(n_)] = functools.partial(self._const, v_)

    def _set_slot_ports_card(self, slot):
        cpu = self.cpu
        for n, h in getattr(self, '_prn_ports', {}).items():
            cpu.port_out.pop(n, None); cpu.port_in.pop(n, None)
        self._prn_ports = {}
        cpu.ef[0] = self._ef1_display if self.desc.get("ef1_display") else None
        cpu.ef[3] = self._ef4                  # EF4: display enable of the 80-column board, data request while the FDC slot is selected
        if slot is None:
            return
        sd = self.desc['slots'][str(slot)]
        if sd.get('fdc') and self._fdc_chip:        # slot 0 selected by `OUT 1,02` (the DOS routines): the controller answers
            cpu.port_out[2] = self.fdc.out
            cpu.port_in[2] = self.fdc.inp
            cpu.ef[0] = self._ef1                 # the FDC ROM syncs on EF1 (`$C06A`: BN1/B1) like the printer ROM
            cpu.ef[3] = self.fdc.ef4              # DRQ, active low
            self._prn_ports = {2: 1}
            return
        st = sd.get('fdc_stub')
        if st:                                 # FDC card (not modelled): the status port reads busy (Emma D01 trace: INP 2 = 03 every time)
            cpu.port_out[st['out']] = self._nop
            cpu.port_in[st['in']] = functools.partial(self._const, st['status'])
            cpu.ef[3] = functools.partial(self._const, 1)
            self._prn_ports = {st['out']: 1, st['in']: 1}
        pr = sd.get('printer')
        if pr:
            cpu.port_out[pr['out']] = self._prn_out
            cpu.port_in[pr['in']] = self._prn_in
            self._prn_ports = {pr['out']: 1, pr['in']: 1}
            cpu.ef[0] = self._ef1

    def _ef1(self):
        # Only while the printer card is selected: its ROM (`$C3C1`, with bit 7 of `$41B0` set = printer and TV) waits for
        # EF1 to go 0 -> 1 -> 0 to print outside the display. A pulse of half a frame (INFERRED; the real EF1 timing is not modelled).
        return 1 if (self.cpu.cycles % self.frame_len) < self.frame_len / 2 else 0

    @staticmethod
    def _nop(v):
        return None

    @staticmethod
    def _const(v):
        return v

    def _prn_out(self, v):
        self.printer.append((self.frames, v))

    def _prn_in(self):
        return self.PRN_READY            # INFERRED: always ready, nothing else of the status is modelled

    def select_slot(self, v):
        bits = v & 0x1E
        slot = self.slot_bits.get(bits)
        self._fdc_chip = bits != 0
        if bits == 0 and v & 1 and '0' in self.desc['slots']:
            slot = 0                               # `OUT 1,01` (error routine): the FDC ROM (slot 0) appears in the window; Emma D01 trace
                                                   # (C0E9 holds `5E 2E 30 9F` = fdc.bin offset $E9; TESTED by Test) (INFERRED rule)
        if slot is not None and 'banks' in self.desc['slots'].get(str(slot), {}):
            slot = 100 + ((v >> 5) & 7) + (8 if v & 1 else 0)
        if slot == self.slot:
            return
        self._save_slot_ram()
        self._clear_window()
        self.slot = slot
        self._set_slot_ports(slot)
        if slot is None:
            return
        s = self.desc['slots'][str(slot)]
        self._restore_slot_ram = slot
        if slot in self.slot_rom:
            img = self.slot_rom[slot]
            self.bus.set_rom(self.win0, img[:self.win1 - self.win0 + 1])
        if 'vram' in s:
            a, b = _n(s['vram'][0]), _n(s['vram'][1])
            self.bus.set_ram(a, b)
        if 'mc6845' in s:
            m = s['mc6845']
            base, mask = _n(m['reg']), _n(m['mask'])
            for a in range(self.win0, self.win1 + 1):
                if (a & mask) == base:
                    self.bus.io_write[a] = self._crtc_wa
                    self.bus.io_read[a] = self._zero
                elif (a & mask) == base + 1:
                    self.bus.io_write[a] = self._crtc_wd
                    self.bus.io_read[a] = self._crtc_rd
        if 'ram_banks' in s:
            self.bus.set_ram(self.win0, self.win1)
        # the RAM of a card keeps its contents while the card is not selected
        saved = getattr(self, 'slot_ram', {}).get(slot)
        if saved:
            for a, v in saved.items():
                self.bus.mem[a] = v

    def _save_slot_ram(self):
        if self.slot is None:
            return
        if not hasattr(self, 'slot_ram'):
            self.slot_ram = {}
        self.slot_ram[self.slot] = {a: self.bus.mem[a] for a in range(self.win0, self.win1 + 1) if self.bus.w[a]}

    # ---- debugger from a script ----
    def add_break(self, addr, name=''):
        """Breakpoint at an instruction address: every arrival is recorded in `hits`; with `stop_on_hit` it also sets `stopped`."""
        self.breaks[addr] = name or '%04X' % addr

    def add_watch(self, addr, name=''):
        """Trap on a write to `addr` (any value)."""
        self.bus.watch_w[addr] = functools.partial(self._on_watch, name or '%04X' % addr)

    def _on_watch(self, name, a, v):
        self._hit('write', a, '%s=%02X' % (name, v))

    def _hit(self, kind, addr, name):
        c = self.cpu
        self.hits.append((self.frames, c.cycles, kind, addr, name, c.D, c.R[0xF]))
        if self.stop_on_hit:
            self.stopped = True

    def run_to_hit(self, max_frames=600):
        """Run until the next hit (returns it) or `max_frames` frames; the CPU may also stop in IDL."""
        n = len(self.hits)
        self.stopped = False
        old, self.stop_on_hit = self.stop_on_hit, True
        f_end = self.frames + max_frames
        self.run_until(lambda mm: mm.stopped or mm.frames >= f_end, 400_000_000)
        self.stop_on_hit = old
        self.stopped = False
        return self.hits[n] if len(self.hits) > n else None

    # ---- running ----
    def feed(self, codes):
        self.key_queue.extend(codes)

    def feed_timed(self, codes, every, start_frame):
        """Hardware-like typing: a key every `every` frames from `start_frame`, whether or not the previous one was read"""
        self.timed = [(start_frame + i * every, c) for i, c in enumerate(codes)]

    def step(self):
        cpu = self.cpu
        if getattr(self, 'timed', None) and self.frames >= self.timed[0][0]:
            f, c = self.timed.pop(0)
            if self.kbd.pending:
                self.key_lost = getattr(self, 'key_lost', []) + [(self.frames, c)]
            self.kbd.press(c)
        if self.keys_at_wait and self.key_queue and not self.kbd.pending and cpu.pc in self.key_input:
            c = self.key_queue.pop(0)
            self.kbd.press(c)
            self.key_log.append((self.frames, cpu.cycles, c))
        pc0, p0 = cpu.pc, cpu.P
        if self.rx is not None and self.rx['start'] is None and pc0 == self.rx['trigger']:
            self.rx['start'] = cpu.cycles
        irq = cpu.irq_pending and cpu.IE        # this step takes the interrupt: no instruction runs at pc0 (it runs after the return)
        if self.breaks and pc0 in self.breaks and not irq:
            self._hit('break', pc0, self.breaks[pc0])
        if irq:
            pass
        elif pc0 == 0x0258:                      # ROM console output routine: the character is in RF.1
            self.printed.append((self.frames, 40, cpu.R[0xF] >> 8))
        elif pc0 == 0xC24A and self.slot == 3:  # 80-column board output routine (INFERRED: same register)
            self.printed.append((self.frames, 80, cpu.R[0xF] >> 8))
        c = cpu.step()
        if c is None:                          # halted in IDL: time goes on until the next frame interrupt
            cpu.cycles = max(cpu.cycles, self.next_frame)
        if self.scrt_free and c:
            # SCRT call/return routines cost no frame time (as in the Emma 02 debugger traces)
            if self._in_scrt:
                self.next_frame += c
                if cpu.P == 3 or cpu.P == 1:
                    self._in_scrt = False
            elif p0 == 3 and cpu.P in (self.scrt_call_reg, self.scrt_ret_reg) and \
                    cpu.R[cpu.P] in (self.scrt_call_addr, self.scrt_ret_addr):
                self._in_scrt = True
        if cpu.cycles >= self.next_frame:
            self.next_frame += self.frame_len
            self.frames += 1
            cpu.irq()
            if self.on_frame:
                self.on_frame(self)
        return c

    def run_until(self, pred, max_steps=50_000_000):
        for _ in range(max_steps):
            if pred(self):
                return True
            self.step()
        return False
