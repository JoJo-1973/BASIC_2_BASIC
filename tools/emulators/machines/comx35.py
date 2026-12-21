"""COMX-35 machine for the emulator framework, built from a JSON description (machines/*.json).

Frame model: one interrupt every `frame.cpu_cycles` CPU machine cycles (the CDP1870 DMA is not
modelled, its effect is folded into that number). EF1 is not modelled, EF2 is never asserted,
EF3 is the key flag of the CDP1871, EF4 is the display enable of the MC6845 when the 80-column
card is selected.
"""
import json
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
        box = load(d['box']['file'])
        for o in d['box']['overlay']:
            f, t, ln = _n(o['from']), _n(o['to']), _n(o['len'])
            self.bus.set_rom(t, box[f:f + ln])
        self.bus.set_rom(0xE000, box[0:0x800])      # mirror, as in the Emma configuration
        self.slot_rom = {}
        for k, s in d['slots'].items():
            if 'rom' in s:
                self.slot_rom[int(k)] = load(s['rom'])
        self.slot_bits = {_n(k): v for k, v in d['window']['slot_bits'].items()}
        self.win0, self.win1 = _n(d['window']['start']), _n(d['window']['end'])
        self.slot = None
        self.ram_cards = {}
        self.cpu = CDP1802(self.bus)
        self.kbd = CDP1871(d['keyboard']['in'])
        self.crtc = MC6845()
        self.video_out = []
        cpu = self.cpu
        cpu.port_in[d['keyboard']['in']] = self.kbd.read
        cpu.ef[d['keyboard']['ef_data'] - 1] = self.kbd.ef_data
        cpu.ef[d['keyboard']['ef_rpt'] - 1] = self.kbd.ef_rpt
        cpu.port_out[d['window']['latch_port']] = self.select_slot
        # EF4 = display enable (DE) of the MC6845 on the 80-column board. Modelled from the CRTC registers
        # (R0 chars per line, R1 displayed chars, R4/R5/R9/R6 frame geometry) with the assumption that the CRTC frame
        # lasts exactly one CPU frame (INFERRED): the Emma traces collapse the B4/BN4 wait loops, so the waveform
        # cannot be read from them and no timing of the board is TESTED.
        def _ef4():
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
        cpu.ef[3] = _ef4
        for p in d['video_ports']:
            cpu.port_out[p] = (lambda v, p=p: self.video_out.append((self.frames, p, v)))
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

    # ---- expansion box window C000-DFFF ----
    def _clear_window(self):
        for a in range(self.win0, self.win1 + 1):
            self.bus.mem[a] = 0
            self.bus.w[a] = 0
        for a in list(self.bus.io_read):
            del self.bus.io_read[a]
        for a in list(self.bus.io_write):
            del self.bus.io_write[a]

    def select_slot(self, v):
        bits = v & 0x1E
        slot = self.slot_bits.get(bits)
        if slot == self.slot:
            return
        self._save_slot_ram()
        self._clear_window()
        self.slot = slot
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
                    self.bus.io_write[a] = lambda ad, val: self.crtc.write_addr(val)
                    self.bus.io_read[a] = lambda ad: 0
                elif (a & mask) == base + 1:
                    self.bus.io_write[a] = lambda ad, val: self.crtc.write_data(val)
                    self.bus.io_read[a] = lambda ad: self.crtc.read_data()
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
        c = cpu.step()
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
