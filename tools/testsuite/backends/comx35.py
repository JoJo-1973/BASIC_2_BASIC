"""COMX-35 backend of the test suite: the cases run in Emma 02 started from the command line, nothing runs inside this suite.

Strategy and the probes that support it: tests/PROCEDURE.md ("COMX-35 on Emma 02"), tests/comx35/probes/. STATE: written on
17/12/2026 after five probes, NOT RUN end to end (the run script was never executed). Results are INFERRED until the user sets `verified`.

How a case runs (all of it TESTED in the probes, but not yet together):
- machine "box": the XML of the box with the parallel printer card, written from a template of the project (`comx35_xml/box.xml`: only the
  elements and values Emma 02 reads, no text of Emma), changed per case: printer dirname and file, <keyfile>. Emma 02 itself is not part
  of the repository and the export does not read it; the templates of the other machines are in the same folder.
- keys (file `Cnnn.key.txt`, CR LF, an empty first line as the COMX needs): the program lines, `CARD P2` (printer on, text only: the
  results go to the printer file, not to the screen), an empty line (the card waits for a key after its banner), the commands
  of the case (`run`, default `RUN`), and `PRINT "B2B-END"` as the end sentinel. Capitals only (Emma types them unshifted).
- output: the file of the virtual printer (CR line ends, the echo of every key typed after `CARD P2` is in it: lines that start with
  `:`). The result of a case is what follows the echo of its first command up to the echo of the sentinel; blank lines and `READY` are
  dropped. An error is a line of the output (`ERR CODE 21`).
- run script `RUN_ALL.ps1` (written by --export, Windows PowerShell): works on a private copy of the Emma folder whose emma_02.ini has
  Enable_Printer=1, Print_Mode=0, Use_Exit_Key=1; for each case: no old printout*.txt (a second start would write printout.1.txt),
  start Emma with -p -c=comx -x=<xml>, wait until the printer file ends with B2B-END, READY and the prompt (limit 30 s, parameter -TimeoutS), stop only the
  process it started, copy the file to results\\Cnnn.txt. `--compare results\\*.txt` reads those files (the stem of the name is the case).
- cannot do: anything that appears on the screen only (colours, cursor, 80 columns, error messages that are not printed): the case says
  "screen_only": true and is NOT TESTABLE; a screenshot: `RUN_ALL.ps1 -Screenshots` sends F5 with keybd_event to the MC6845 window (probe 6: the only way that worked; the dump is the
  VIS 1870 screen, 240x216 px) and copies shot.png to results\\Cnnn.png; never run with the script, the images are looked at by hand.
- cases: tests/comx35/tests.json: {id, machines ["box"], title, lines [program lines], run [commands, default ["RUN"]], screen [expected
  lines] (missing = observation), screen_only}. The file name Cnnn is the order number kept in tests/comx35/names.json (stable, never reused).
"""
import json
import os
import re

SENTINEL = 'PRINT "B2B-END"'
CARD_ON = "CARD P2"


class Backend:
    name = "comx35"
    supports_keys = False
    machines = ("box",)
    data_file = "comx35"
    paste = True
    paste_only = True
    paste_from_examples = False
    compare_needs_machine = False
    NAMES_FILE = ("tests", "comx35", "names.json")

    def __init__(self, project_root):
        self.root = project_root

    def run_case(self, lines, keys=None, max_steps=None, machine=None):
        raise SystemExit("comx35 has no emulator in the suite: --export writes the run folder for Emma 02, --compare reads the printer files")

    def split_screen(self, result):
        return [], ""

    # ---- names (stable: a case keeps its number)
    def _load_names(self):
        if getattr(self, "_names", None) is None:
            path = os.path.join(self.root, *self.NAMES_FILE)
            data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"cases": {}}
            self._names = dict(data["cases"])
            self._next = max([int(v[1:]) for v in self._names.values()] + [int(data.get("next", 1)) - 1, 0]) + 1  # "next" keeps the highest number ever assigned reserved
            self._added = False
        return self._names

    def _name(self, cid):
        names = self._load_names()
        if cid not in names:
            names[cid] = "C%03d" % self._next
            self._next += 1
            self._added = True
        return names[cid]

    def paste_names_save(self):
        names = self._load_names()
        if not self._added:
            return
        path = os.path.join(self.root, *self.NAMES_FILE)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        data = {"note": "case id -> file name; never reused", "next": self._next, "cases": dict(sorted(names.items(), key=lambda kv: kv[1]))}
        open(path + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(data, indent=1, ensure_ascii=False))
        os.replace(path + ".new", path)
        self._added = False

    # ---- selection
    def paste_cases(self, cases, machine=None):
        out, skipped = [], []
        for c in cases:
            if machine and machine not in (c.get("machines") or self.machines):
                continue
            if c.get("verified"):
                skipped.append((c["id"], "already verified"))
                continue
            out.append(dict(c, file=self._name(c["id"])))
        return out, skipped

    # ---- export
    @staticmethod
    def _template(name):
        """The XML template of a machine (comx35_xml/<name>.xml, written by the project: only the elements and values Emma 02 reads; no text of Emma)."""
        return open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "comx35_xml", name + ".xml"), encoding="utf-8", newline="").read()

    def _xml_hsdc(self, c):
        """Case field `base` = "hsdc": the XML of the High Speed Direct Connect machine of Emma 02 (BASIC V1.04, no box, no cards; PSAVE/PLOAD go to a
        VT100 on the serial line); `vt_show` shows the window of the terminal. Key file and screen dump are added before the hexmodem element."""
        s = self._template(c["base"])   # hsdc, hsdc_ntsc, bare_pal, bare_ntsc (bare: the COMX-35 with the V1.00 ROM and no card: no VT 100, no hex modem)
        d = "Comx/b2b/run/%s" % c["file"]
        s = re.sub(r"<config>.*?</config>", "<config>B2B %s</config>" % c["file"], s, count=1)
        if not c["base"].startswith("hsdc"):   # bare machines and the Emma presets of the Superboard and of the F&M / serial / thermal boxes: no hex modem
            if c.get("box_rom"):   # another box ROM (f&m.expansion.3.1.bin / 3.2.bin) in the F&M preset
                assert s.count("f&amp;m.expansion.3.2.bin") == 1
                s = s.replace("f&amp;m.expansion.3.2.bin", c["box_rom"].replace("&", "&amp;"))
            if c.get("key_input_extra"):   # more addresses where Emma feeds a key (the wait loops of the monitors, C7B3 ...)
                s, n_sub = re.subn(r"(<key_input>[^<]*?)(\s*</key_input>)", lambda m: m.group(1) + ", " + c["key_input_extra"] + m.group(2), s)
                assert n_sub == 1
            if c.get("slot1_rom"):   # another ROM in slot 1 (Superboard preset: the printer ROM slot), e.g. usb_super.bin
                assert s.count("f&amp;m.printer.1.2.bin") == 1
                s = s.replace("f&amp;m.printer.1.2.bin", c["slot1_rom"].replace("&", "&amp;"))
            m = re.search(r"    <printer type=\"[a-z]+\">.*?</printer>\r?\n", s, re.S)
            if m and not c.get("no_printer"):   # the printer writes its file in the folder of the case
                pr = re.sub(r"(<out>2</out>)", "\\1\n        <dirname>%s</dirname>\n        <filename>printout.txt</filename>" % d, m.group(0), count=1)
                s = s.replace(m.group(0), pr)
            key = "    <keyfile>\n        <dirname>%s</dirname>\n        <filename>%s.key.txt</filename>\n    </keyfile>\n\n" % (d, c["file"])
            key += "    <videodump>\n        <dirname>%s</dirname>\n        <filename>shot.png</filename>\n    </videodump>\n\n" % d
            i = s.index("    <locations>")
            return s[:i] + key + s[i:]
        if c.get("vt_show"):
            assert s.count("<show>no</show>") == 1
            s = s.replace("<show>no</show>", "<show>yes</show>")
        key = "    <keyfile>\n        <dirname>%s</dirname>\n        <filename>%s.key.txt</filename>\n    </keyfile>\n\n" % (d, c["file"])
        key += "    <videodump>\n        <dirname>%s</dirname>\n        <filename>shot.png</filename>\n    </videodump>\n\n" % d
        m = re.search(r"    <hexmodem>.*?</hexmodem>", s, re.S)
        assert m and s.count("<hexmodem>") == 1
        # PSAVE/DSAVE on the serial line go to the file of the hex modem; without a file name Emma opens a file selector (user, 18/12/2026: C357, C358)
        if c.get("serial_from"):   # PLOAD/DLOAD read the file that another case (its id) wrote on the serial line
            d = "Comx/b2b/run/%s" % self._name(c["serial_from"])
        hm = "    <hexmodem>\n        <dirname>%s</dirname>\n        <filename>serial.bin</filename>\n    </hexmodem>" % d
        return s[:m.start()] + key + hm + s[m.end():]

    def _xml(self, c):
        if c.get("base") in ("hsdc", "hsdc_ntsc", "bare_pal", "bare_ntsc", "superboard", "superboard80", "fm_eprom", "serial_eprom", "thermal_joy"):
            return self._xml_hsdc(c)
        s = self._template("box")
        d = "Comx/b2b/run/%s" % c["file"]
        if c.get("rom"):   # another BASIC ROM in the box (a file of data\Comx, e.g. comix.1.04_hsdc.1.00_pal.bin)
            assert s.count("comx35.1.3.bin") == 1
            s = s.replace("comx35.1.3.bin", c["rom"])
            s = s.replace('mask="comx35*.bin"', 'mask="%s*.bin"' % c["rom"].split(".")[0])   # the pull-down of the GUI ROM takes its file from the mask: with the old mask the V1.00 ROM was loaded (C349-C355 showed BASIC V1.00)
        if c.get("slot1_rom"):
            assert s.count("f&amp;m.printer.1.2.bin") == 1
            s = s.replace("f&amp;m.printer.1.2.bin", c["slot1_rom"].replace("&", "&amp;"))
        if c.get("slot3_rom"):   # another ROM of the 80-column board (a file of data\Comx, e.g. 80column.1.0.bin)
            assert s.count("80column.1.1.bin") == 1
            s = s.replace("80column.1.1.bin", c["slot3_rom"])
        s = s.replace("<config>FDC, Standard Printer, 32K RAM &amp; 80 Column Card</config>", "<config>B2B %s</config>" % c["file"])
        m = re.search(r"    <printer type=\"parallel\">.*?</printer>\r?\n", s, re.S)
        assert m, "printer element not found in the box template"
        if c.get("no_printer"):   # no printer element: the card finds no printer; result on the screen only
            pr = ""
            s = s.replace("<key_input>0x1bc, 0x39a, 0x5344, 0xc10c</key_input>", "<key_input>0x1bc, 0x39a, 0x5344, 0xc10c, 0xc26e</key_input>")   # the card waits for a key at 0xC26E (debugger, user, 18/12/2026)
        else:
            pr = m.group(0).replace("<out>2</out>", "<out>2</out>\n        <dirname>%s</dirname>\n        <filename>printout.txt</filename>" % d)
        if c.get("key_input_extra"):   # more addresses where Emma feeds a key (EXPERIMENT, 20/12/2026: with the 80-column board the CPU idles at C0BB-C0BE and C24E, user, debugger)
            s, n_sub = re.subn(r"(<key_input>[^<]*?)(\s*</key_input>)", lambda m: m.group(1) + ", " + c["key_input_extra"] + m.group(2), s)
            assert n_sub == 1
        if c.get("cassette") or c.get("cassette_dir"):   # a file for the tape deck: PSAVE/DSAVE should not open the file dialog of the operating system (EXPERIMENT, user 18/12/2026: the dialog stops the run)
            mc = re.search(r"(<ef>4</ef>[ \t]*\r?\n)([ \t]*<keyclear />)", s)
            assert mc and s.count("<cassette decks=") == 1
            if c.get("cassette_dir"):   # read the tape file written by another case (its file id, e.g. C241): the folder of that case
                add = "        <dirname>Comx/b2b/run/%s</dirname>\n        <filename>tape.wav</filename>\n" % c["cassette_dir"]
            else:
                add = ("        <dirname>%s</dirname>\n" % d if c["cassette"] in (True, "dir") else "") + ("        <filename>tape.wav</filename>\n" if c["cassette"] in (True, "file") else "")
            s = s[:mc.end(1)] + add + s[mc.start(2):]
        key = "\n    <keyfile>\n        <dirname>%s</dirname>\n        <filename>%s.key.txt</filename>\n    </keyfile>\n" % (d, c["file"])
        key += "\n    <videodump>\n        <dirname>%s</dirname>\n        <filename>shot.png</filename>\n    </videodump>\n" % d
        return s.replace(m.group(0), pr + key)

    @staticmethod
    def _keys(c):
        if c.get("raw_keys") is not None:   # the case gives the key lines itself (capitals only, no sentinel, no card)
            assert all(x == x.upper() for x in c["raw_keys"]), "%s: not in capitals" % c["id"]
            # a key line ending in "~" is sent without the carriage return (one key, e.g. the menu keys of the Superboard monitors)
            return "".join(x[:-1] if x.endswith("~") else x + "\r\n" for x in [""] + c["raw_keys"]).encode("latin-1")
        lines = [x for x in c["lines"]]
        run = c.get("run") or ["RUN"]
        for x in lines + run:
            assert x == x.upper(), "%s: not in capitals: %r (Emma types capitals unshifted)" % (c["id"], x)
        if c.get("reset"):   # the run resets the emulation (banner waits for a key, printer is off): 4 blank lines, then the card, then the sentinel
            keys = [""] + lines + run + [""] * 4 + [CARD_ON, "", SENTINEL]
        else:
            keys = [""] + lines + [CARD_ON, ""] + run + [SENTINEL]
        return ("\r\n".join(keys) + "\r\n").encode("ascii")

    def paste_batches(self, cases, machine=None, n=12):
        """Cases without `block` go in the export folder itself; a case with `block` goes in the sub-folder of its block, with its
        own RUN_ALL.ps1 (a block is run and read on its own)."""
        files = []
        groups = {}
        for c in cases:
            groups.setdefault(c.get("block"), []).append(c)
        for block, cs in groups.items():
            pre = (block + "/") if block else ""
            for c in cs:
                files.append((pre + c["file"] + ".key.txt", [c["id"]], self._keys(c)))
                if c.get("hold_note"):   # what the person presses by hand with -Hold: printed in the PowerShell window before the case is closed
                    files.append((pre + c["file"] + ".hold.txt", [c["id"]], (c["hold_note"] + "\n").encode("ascii")))
                files.append((pre + "b2b_%s.xml" % c["file"], [c["id"]], self._xml(c).encode("utf-8")))
            files.append((pre + "RUN_ALL.ps1", [c["id"] for c in cs], self._script([c["file"] for c in cs], {c["file"]: c["wait_s"] for c in cs if c.get("wait_s")}, {c["file"]: c["shot_title"] for c in cs if c.get("shot_title")}, {c["file"]: c["comx_load"] for c in cs if c.get("comx_load")}, {c["file"]: c["print_mode"] for c in cs if c.get("print_mode") is not None}, {c["file"]: "|".join(c["late_keys"]) for c in cs if c.get("late_keys")}).encode("ascii")))
        return files

    @staticmethod
    def _script(names, waits=None, titles=None, loads=None, pmodes=None, lates=None):
        ps = r'''# RUN_ALL.ps1 - generated by `suite.py comx35 --export`. NOT RUN YET (written 17/12/2026). Read it before you run it.
# Usage (PowerShell, from the folder of this file):  .\RUN_ALL.ps1 -Emma "C:\...\Emma_02"
# Works on a private copy of the Emma folder, kept OUTSIDE the repository (default %LOCALAPPDATA%\B2B_comx35_emma, one copy shared by every block; the original is not touched), starts Emma once per case and stops only that process.
param([Parameter(Mandatory=$true)][string]$Emma, [string]$Work = "$env:LOCALAPPDATA\B2B_comx35_emma", [int]$TimeoutS = 30, [int]$WaitS = 0, [switch]$Screenshots, [switch]$Hold, [string[]]$Only)   # -TimeoutS: seconds to wait for the printer file of a case; -WaitS (> 0): replaces the wait of every case that has one (screen cases, see $wait)
$titles = @{__TITLES__}   # window title(s), separated by |, that receive F5 (default MC6845)
$loads = @{__LOADS__}   # cases that load a .comx file at start: "flag|path under data\\Comx" (-s loads, -r loads and runs)
$pmodes = @{__PMODES__}   # cases with a printer Mode other than File: Print_Mode of emma_02.ini (0 File, 1 Window, 2 Plotter)
$lates = @{__LATES__}   # keys typed after the plotter ROM was loaded by hand-like clicks (the ROM keys of the ini are not read at start): "RUN|0" = RUN, Enter, 0, Enter
$wait = @{__WAIT__}   # cases with no printer file: wait this many seconds, the screenshot is the only result
if ($Screenshots -or $wait.Count -gt 0) {   # F5 reaches Emma only this way (probe 6): keybd_event with the MC6845 window in front; the dump is the VIS 1870 screen
  $src2 = @"
using System; using System.Text; using System.Runtime.InteropServices;
public class B2BShota {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc p, IntPtr l);
  [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out RECT r);
  public struct RECT { public int L, T, R, B; }
  [DllImport("user32.dll")] static extern bool MoveWindow(IntPtr h, int x, int y, int w, int ht, bool repaint);
  [DllImport("user32.dll")] static extern int GetSystemMetrics(int i);
  [DllImport("user32.dll")] static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] static extern void mouse_event(uint f, int dx, int dy, int data, UIntPtr extra);
  // keyboard paging of the plotter window (it has the focus): vk 0x22 Page Down, 0x21 Page Up, 0x23 End
  public static void Key(byte vk, int n) { for (int i = 0; i < n; i++) { keybd_event(vk, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(30); keybd_event(vk, 0, 2, UIntPtr.Zero); System.Threading.Thread.Sleep(250); } }
  // Ctrl+V (paste) and Enter into the window that has the focus: Emma accepts pasted text as typed keys
  public static void Paste() { keybd_event(0x11, 0, 0, UIntPtr.Zero); keybd_event(0x56, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(60); keybd_event(0x56, 0, 2, UIntPtr.Zero); keybd_event(0x11, 0, 2, UIntPtr.Zero); }
  // type capital letters, digits and spaces with key events (Ctrl+V gave a graphic character in the COMX instead of pasting)
  public static void Type(string t) { foreach (char ch in t) { byte vk = (byte)ch; if (ch == ' ') vk = 0x20; keybd_event(vk, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(50); keybd_event(vk, 0, 2, UIntPtr.Zero); System.Threading.Thread.Sleep(120); } }
  // click (left button) at a point: used on the track of the scroll bar, which pages the view
  public static void Click(int x, int y, int n) { SetCursorPos(x, y); for (int i = 0; i < n; i++) { mouse_event(0x0002, 0, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(30); mouse_event(0x0004, 0, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(250); } }
  // scroll the window under the point down (n notches down, negative up): the virtual sheet of the plotter is taller than the window
  public static void Wheel(int x, int y, int n) { SetCursorPos(x, y); for (int i = 0; i < Math.Abs(n); i++) { mouse_event(0x0800, 0, 0, n > 0 ? -120 : 120, UIntPtr.Zero); System.Threading.Thread.Sleep(40); } }
  // the windows of the emulation side by side in the top left corner of the desktop, none over another: VIS 1870 at 0,0 (about 500 wide), MC6845 at 520,0 (about 670 wide), a terminal at 1200,0
  public static int Place(uint pid) {
    int n = 0;
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h)) { var s = new StringBuilder(256); GetWindowText(h, s, 256); string t = s.ToString(); RECT r; GetWindowRect(h, out r); int w = r.R - r.L, ht = r.B - r.T; if (w < 150 || ht < 100) return true;
        if (t.Contains("VIS 1870")) { MoveWindow(h, 0, 0, w, ht, true); n++; }
        else if (t.Contains("MC6845")) { MoveWindow(h, 520, 0, w, ht, true); n++; }
        else if (t.Contains("VT") || t.Contains("erminal")) { MoveWindow(h, 1200, 0, w, ht, true); n++; }
        else if (t.Contains("Plotter Output")) { MoveWindow(h, 300, 0, 1000, Math.Max(ht, GetSystemMetrics(1) - 50), true); n++; }   // as tall as the desktop: more of the sheet in one photo
        else if (t.Contains("Printer Output")) { MoveWindow(h, 1100, 0, w, ht, true); n++; } }
      return true; }, IntPtr.Zero);
    return n;
  }
  // every top-level window of the process (visible or not): title, class, rectangle (the title bar may differ from the name the user sees)
  public static string List(uint pid) {
    var sb = new StringBuilder();
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid) { var s = new StringBuilder(256); GetWindowText(h, s, 256); var c = new StringBuilder(256); GetClassName(h, c, 256); RECT r; GetWindowRect(h, out r);
        sb.AppendLine(h.ToString() + " vis=" + IsWindowVisible(h) + " class=" + c + " title=[" + s + "] rect=" + r.L + "," + r.T + "," + r.R + "," + r.B); }
      return true; }, IntPtr.Zero);
    return sb.ToString();
  }
  // rectangle "L,T,R,B" of the visible window whose title contains `title`, after bringing it to the front (empty if none)
  public static string Front(uint pid, string title) {
    IntPtr w = IntPtr.Zero;
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h)) { var s = new StringBuilder(256); GetWindowText(h, s, 256); if (s.ToString().Contains(title)) w = h; }
      return true; }, IntPtr.Zero);
    if (w == IntPtr.Zero) return "";
    keybd_event(0x12, 0, 0, UIntPtr.Zero); keybd_event(0x12, 0, 2, UIntPtr.Zero); SetForegroundWindow(w);
    System.Threading.Thread.Sleep(700);
    RECT r; GetWindowRect(w, out r);
    return r.L + "," + r.T + "," + r.R + "," + r.B;
  }
  public static bool F5(uint pid, string title) {
    IntPtr w = IntPtr.Zero;
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h)) { var s = new StringBuilder(256); GetWindowText(h, s, 256); if (s.ToString().Contains(title)) w = h; }
      return true; }, IntPtr.Zero);
    if (w == IntPtr.Zero) return false;
    keybd_event(0x12, 0, 0, UIntPtr.Zero); keybd_event(0x12, 0, 2, UIntPtr.Zero); SetForegroundWindow(w);
    System.Threading.Thread.Sleep(700);
    keybd_event(0x74, 0x3F, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(150); keybd_event(0x74, 0x3F, 2, UIntPtr.Zero);
    return true;
  }
}
"@
  if (-not ([System.Management.Automation.PSTypeName]'B2BShota').Type) { Add-Type $src2 }
}
$names = @(__NAMES__)
function Read-All([string]$dir) {   # printout.txt, printout.1.txt, ...: Emma opens a new file after a reset of the emulation
  $files = Get-ChildItem $dir -Filter "printout*.txt" -ErrorAction SilentlyContinue | Sort-Object { if ($_.Name -match '\.(\d+)\.txt$') { [int]$Matches[1] } else { 0 } }
  $t = ""; foreach ($f in $files) { $r = Read-Shared $f.FullName; if ($r) { $t += $r } }
  return $t
}
function Read-Shared([string]$f) {   # Emma keeps the printer file open: read it with sharing (ReadAllText fails with "in use")
  if (-not (Test-Path $f)) { return $null }
  try { $fs = New-Object IO.FileStream($f, 'Open', 'Read', 'ReadWrite'); $sr = New-Object IO.StreamReader($fs, [Text.Encoding]::ASCII); $t = $sr.ReadToEnd(); $sr.Close(); return $t } catch { return $null }
}
$app = Join-Path $Work "emma"
if (-not (Test-Path $app)) { Copy-Item $Emma $app -Recurse }
# the Comx folder of Emma has no vt100.bin (the font of the VT100 window of the HSDC machine): the private copy takes it from the Elf folder (the 16 copies in Emma are identical)
$vt = Join-Path $app "data\Comx\vt100.bin"; if (-not (Test-Path $vt)) { Copy-Item (Join-Path $app "data\Elf\vt100.bin") $vt }
$ini = Join-Path $app "emma_02.ini"
if (Test-Path $ini) {
  $t = Get-Content $ini -Raw
  foreach ($kv in @(@("Enable_Printer","1"),@("Print_Mode","0"),@("Use_Exit_Key","1"))) { $t = $t -replace ("(?m)^" + $kv[0] + "=.*$"), ($kv[0] + "=" + $kv[1]) }
  Set-Content $ini $t -NoNewline
} else { Write-Warning "no emma_02.ini yet: run Emma once with the GUI, set the printer to File, close, then run this again" }
New-Item -ItemType Directory -Force (Join-Path $PSScriptRoot "results") | Out-Null
foreach ($n in $names) {
  if ($Only -and ($Only -notcontains $n)) { continue }
  $dir = Join-Path $app "data\Comx\b2b\run\$n"
  New-Item -ItemType Directory -Force $dir | Out-Null
  Get-ChildItem $dir -Filter "printout*.txt" -ErrorAction SilentlyContinue | Remove-Item
  Get-ChildItem $dir -Filter "shot*.png" -ErrorAction SilentlyContinue | Remove-Item
  Copy-Item (Join-Path $PSScriptRoot "$n.key.txt") $dir -Force
  Remove-Item (Join-Path $dir "serial.bin") -ErrorAction SilentlyContinue   # PSAVE/DSAVE write it: an old file makes Emma ask "serial.bin already exists. Replace it?" and the answer would decide the result
  Remove-Item (Join-Path $dir "shot.png"), (Join-Path $dir "tape.wav") -ErrorAction SilentlyContinue   # the same overwrite prompt for the screen dump and the tape file; an old shot.png would also be copied as the result of a case whose F5 failed
  robocopy (Join-Path $Emma "data\Comx") (Join-Path $app "data\Comx") /MIR /XD b2b /XF vt100.bin /R:1 /W:1 /NFL /NDL /NJH /NJS /NP | Out-Null   # the USB directory (files and folders written by USB PSAVE, MKDIR, DISKTOIMG...) and the NVRAM file go back to the original state before every case; the run folders (b2b) and vt100.bin stay
  Copy-Item (Join-Path $Emma "data\Comx\Disks\*.img") (Join-Path $app "data\Comx\Disks") -Force   # every case starts from the original disk images (the writes of the earlier cases stay in the private copy otherwise)
  Copy-Item (Join-Path $PSScriptRoot "b2b_$n.xml") (Join-Path $app "data\Xml\Comx") -Force
  $pm = "0"; if ($pmodes.ContainsKey($n)) { $pm = [string]$pmodes[$n] }; $ti = Get-Content $ini -Raw; $ti = $ti -replace "(?m)^Print_Mode=.*$", ("Print_Mode=" + $pm); Set-Content $ini $ti -NoNewline   # the printer Mode of this case
  # plotter: the system ROM pl80.bin is read from PL80_Rom_Files + file name (plain concatenation); a relative directory is not found, so the text stays invisible: set it to the absolute data\Comx\ of this Emma copy in every ini that has the key
  if ($pm -eq "2") { $sec = "[Comx/b2b_" + $n + ".xml]"; $c = (Get-Content $ini -Raw) -replace "(?m)^PL80_[^\r\n]*\r?\n", ""; $kv = ("PL80_Rom_Files=" + (((Join-Path $app "data\Comx") -replace "\\", "/") + "/") + "`r`nPL80_Rom_File=pl80.bin`r`nPL80_Extension_Rom_File=pl80.it.em.ou.bin`r`n"); if ($c.Contains($sec)) { $c = $c.Replace($sec + "`r`n", $sec + "`r`n" + $kv) } else { $c = $c + "`r`n" + $sec + "`r`n" + $kv }; Set-Content $ini $c -NoNewline }   # the plotter ROM keys live in the section of the configuration (here the xml of the case)
  if ($pm -eq "2") { $dump = @(); foreach ($f in (Get-ChildItem $app -Recurse -Filter *.ini -ErrorAction SilentlyContinue)) { $dump += ("== " + $f.FullName); $dump += (Select-String -Path $f.FullName -Pattern "PL80|Rom_File|Print_Mode|^\[" | ForEach-Object { $_.Line }) }; Set-Content (Join-Path $PSScriptRoot ("results\" + $n + ".ini.txt")) $dump }   # what the ini files of the private Emma copy hold about the plotter ROM
  $al = @("-p","-c=comx","-x=b2b_$n.xml"); if ($loads.ContainsKey($n)) { $lf = $loads[$n] -split "\|"; $al += $lf[0]; $al += ('"' + (Join-Path $app ("data\Comx\" + $lf[1])) + '"') }
  $p = Start-Process (Join-Path $app "Emma 02.exe") -ArgumentList $al -WorkingDirectory $app -PassThru
  for ($i = 0; $i -lt 20; $i++) { Start-Sleep -Milliseconds 500; if ([B2BShota]::Place([uint32]$p.Id) -ge 1) { break } }   # windows at the top left as soon as they exist
  if ($lates.ContainsKey($n)) {   # plotter: the system ROM is read when the window is created and the ini keys are not used, so after the first run (it opens the window) the ROM button loads pl80.bin and the program is run again by pasting RUN (and the answers to its prompts)
    Start-Sleep -Seconds 35; Add-Type -AssemblyName System.Windows.Forms
    [void][B2BShota]::Place([uint32]$p.Id); $rp = [B2BShota]::Front([uint32]$p.Id, "Plotter Output")
    if ($rp) { $q = $rp -split ","; [B2BShota]::Click([int]([int]$q[0] + 33), [int]([int]$q[1] + 45), 1); Start-Sleep -Seconds 2; Set-Clipboard -Value (Join-Path $app "data\Comx\pl80.bin"); [B2BShota]::Paste(); Start-Sleep -Milliseconds 500; [B2BShota]::Key(0x0D, 1); Start-Sleep -Seconds 2 }
    [void][B2BShota]::Front([uint32]$p.Id, "VIS 1870"); Start-Sleep -Milliseconds 800
    foreach ($k in ($lates[$n] -split "\|")) { [B2BShota]::Type($k); [B2BShota]::Key(0x0D, 1); Start-Sleep -Seconds 3 }
  }
  $out = Join-Path $dir "printout.txt"; $t0 = Get-Date; $done = $false
  while (-not $wait.ContainsKey($n) -and ((Get-Date) - $t0).TotalSeconds -lt $TimeoutS) {
    Start-Sleep -Milliseconds 500
    $s = Read-All $dir
    if ($s -and ($s -match 'B2B-END\s*\r+READY\r+:\s*$')) { $done = $true; break }
  }
  if ($wait.ContainsKey($n)) { Start-Sleep -Seconds $(if ($WaitS -gt 0) { $WaitS } else { $wait[$n] }); $done = $true }
  if ($Screenshots -or $wait.ContainsKey($n)) {   # also after a timeout: the screen is then the only evidence
    Start-Sleep -Seconds 1
    [void][B2BShota]::Place([uint32]$p.Id); Start-Sleep -Milliseconds 700
    $sent = $false; foreach ($tt in ($(if ($titles.ContainsKey($n)) { $titles[$n] } else { "MC6845" }) -split "\|")) { if ([B2BShota]::F5([uint32]$p.Id, $tt)) { $sent = $true; Start-Sleep -Seconds 2 } }
    # the dump of F5 is always the VIS 1870 screen: the window MC6845 (80 columns) is photographed from the desktop instead (results\<id>.mc6845.png), and every window of Emma is listed (results\<id>.windows.txt)
    [IO.File]::WriteAllText((Join-Path $PSScriptRoot "results\$n.windows.txt"), [B2BShota]::List([uint32]$p.Id))
    $rc = [B2BShota]::Front([uint32]$p.Id, "MC6845")
    if ($rc) {
      Add-Type -AssemblyName System.Drawing
      $q = $rc -split ","; $w = [int]$q[2] - [int]$q[0]; $h = [int]$q[3] - [int]$q[1]
      if ($w -gt 0 -and $h -gt 0) { $bmp = New-Object System.Drawing.Bitmap $w, $h; $g = [System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen([int]$q[0], [int]$q[1], 0, 0, $bmp.Size); $bmp.Save((Join-Path $PSScriptRoot "results\$n.mc6845.png")); $g.Dispose(); $bmp.Dispose() }
    }
    # the window of a printer or plotter ("COMX Thermal Printer Output", the plotter window) brought to the front and photographed from the desktop: results\<id>.printer.png
    foreach ($pt in @("Printer Output","Plotter Output")) {
      $rp = [B2BShota]::Front([uint32]$p.Id, $pt)
      if ($rp) { Add-Type -AssemblyName System.Drawing; $q = $rp -split ","; $w = [int]$q[2] - [int]$q[0]; $h = [int]$q[3] - [int]$q[1]
        if ($w -gt 0 -and $h -gt 0) { $bmp = New-Object System.Drawing.Bitmap $w, $h; $g = [System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen([int]$q[0], [int]$q[1], 0, 0, $bmp.Size); $bmp.Save((Join-Path $PSScriptRoot "results\$n.printer.png")); $g.Dispose(); $bmp.Dispose()
          # the plotter sheet is taller than the window: scroll to the end and photograph again (results\<id>.printer2.png), then once more half way up (printer3)
          if ($pt -eq "Plotter Output") {
            foreach ($step in @(@("printer2",6), @("printer3",-1))) {
              # the wheel did not move the view: click on the track of the vertical scroll bar (right edge of the window), below the thumb to page down, above it to page up
              $sx = [int]($q[2] - 12); if ($step[1] -gt 0) { [B2BShota]::Click($sx, [int]($q[3] - 70), $step[1]) } else { [B2BShota]::Click($sx, [int]($q[1] + 90), 1) }; if ($step[1] -gt 0) { [B2BShota]::Key(0x22, 4); [B2BShota]::Key(0x23, 1) } else { [B2BShota]::Key(0x21, 1) }; Start-Sleep -Milliseconds 600
              $bmp = New-Object System.Drawing.Bitmap $w, $h; $g = [System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen([int]$q[0], [int]$q[1], 0, 0, $bmp.Size); $bmp.Save((Join-Path $PSScriptRoot ("results\$n." + $step[0] + ".png"))); $g.Dispose(); $bmp.Dispose() } } }
        break }
    }
    # the whole desktop (all monitors), results\<id>.screen.png
    Add-Type -AssemblyName System.Drawing; Add-Type -AssemblyName System.Windows.Forms
    $vs = [System.Windows.Forms.SystemInformation]::VirtualScreen
    $bmp = New-Object System.Drawing.Bitmap $vs.Width, $vs.Height; $g = [System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen($vs.Left, $vs.Top, 0, 0, $bmp.Size); $bmp.Save((Join-Path $PSScriptRoot "results\$n.screen.png")); $g.Dispose(); $bmp.Dispose()
    $shot = Join-Path $dir "shot.png"
    if ($sent -and (Test-Path $shot)) { Copy-Item $shot (Join-Path $PSScriptRoot "results\$n.png") -Force } else { Write-Host "$n no screenshot" }
  }
  Start-Sleep -Seconds 1
  if ((Get-Content (Join-Path $PSScriptRoot "b2b_$n.xml") -Raw) -match 'tape\.wav') { [void]$p.CloseMainWindow(); [void]$p.WaitForExit(8000) }   # a case with a tape file: close Emma normally so that it finishes the tape file (killing it leaves the file cut short and without the RIFF header)
  if ($Hold) { $hn = Join-Path $PSScriptRoot ($n + ".hold.txt"); if (Test-Path $hn) { Write-Host ""; Write-Host ("== {0}: PRESS BY HAND, then say what you saw:" -f $n) -ForegroundColor Yellow; Get-Content $hn | ForEach-Object { Write-Host ("   " + $_) -ForegroundColor Yellow } }; Write-Host ("== {0}: Emma stays open for manual tests. Press Enter here when you are done (it is then closed and the next case starts)." -f $n); [void](Read-Host); try { [void][B2BShota]::Front([uint32]$p.Id, "MC6845"); Add-Type -AssemblyName System.Drawing; Add-Type -AssemblyName System.Windows.Forms; $vh = [System.Windows.Forms.SystemInformation]::VirtualScreen; $bh = New-Object System.Drawing.Bitmap $vh.Width, $vh.Height; $gh = [System.Drawing.Graphics]::FromImage($bh); $gh.CopyFromScreen($vh.Left, $vh.Top, 0, 0, $bh.Size); $bh.Save((Join-Path $PSScriptRoot ("results\" + $n + ".hold.png"))) } catch { Write-Host "no photo after Enter: $_" }; [void]$p.CloseMainWindow(); [void]$p.WaitForExit(8000); Set-Content (Join-Path $PSScriptRoot ("results\" + $n + ".ini2.txt")) (Select-String -Path $ini -Pattern "PL80|Rom_File" | ForEach-Object { $_.Line }) }   # after the manual test Emma is closed normally so that it writes its ini: the PL80 lines it saved go to results\<id>.ini2.txt   # -Hold: control passes to the person after the photos
  Stop-Process -Id $p.Id -ErrorAction SilentlyContinue
  New-Item -ItemType Directory -Force (Join-Path $PSScriptRoot "results") | Out-Null
  Get-ChildItem $dir -Filter "printout*.txt" -ErrorAction SilentlyContinue | ForEach-Object { Copy-Item $_.FullName (Join-Path $PSScriptRoot ("results\$n." + $_.Name)) -Force }
  [IO.File]::WriteAllText((Join-Path $PSScriptRoot "results\$n.txt"), (Read-All $dir), [Text.Encoding]::ASCII)
  if ($done) { Write-Host "$n ok" } else { Write-Host "$n TIMEOUT (results\$n.txt holds what arrived)" }
}
'''
        return ps.replace("__NAMES__", ",".join('"%s"' % n for n in names)).replace("__LATES__", "; ".join('"%s"="%s"' % (k, v) for k, v in sorted((lates or {}).items()))).replace("__PMODES__", "; ".join('"%s"="%s"' % (k, v) for k, v in sorted((pmodes or {}).items()))).replace("__TITLES__", "; ".join('"%s"="%s"' % (k, v) for k, v in sorted((titles or {}).items()))).replace("__LOADS__", "; ".join('"%s"="%s"' % (k, v.replace("\\", "\\\\")) for k, v in sorted((loads or {}).items()))).replace("__WAIT__", "; ".join('"%s"=%d' % (k, v) for k, v in sorted((waits or {}).items()))).replace("\r\n", "\n")

    def paste_index(self, cases, machine=None):
        cell = lambda t: str(t or "").replace("|", "\\|").replace("\n", "<br>")
        out = ["", "| Block | Name | Case | What | Expected (INFERRED) |", "|---|---|---|---|---|"]
        for c in cases:
            out.append("| %s | %s | %s | %s | %s |" % (c.get("block") or "-", c["file"], cell(c["id"]), cell(c.get("title")),
                       cell("\n".join(c["screen"])) if "screen" in c else "(observation)"))
        blocks = sorted({c["block"] for c in cases if c.get("block")})
        out += ["", "Run (Windows PowerShell; read RUN_ALL.ps1 first). One block at a time, from the folder of the block; give every block the same `-Work` "
                "folder so that the private copy of Emma is made once:", "", "```"]
        for b in blocks:
            out.append(r'cd %s; .\RUN_ALL.ps1 -Emma "C:\path\to\Emma_02" -Work "C:\path\to\work"' % b)
        out += ["```", "",
                "Then, per block: `python tools/testsuite/suite.py comx35 --compare <block>\\results\\*.txt --report FILE`.", "",
                "Prerequisites checked in the probes: `-p -c=comx -x=<xml>` starts without GUI; the printer needs Enable_Printer=1 and Print_Mode=0 in "
                "emma_02.ini (the script sets them in its private copy); a second start writes printout.1.txt (the script removes old files); "
                "ESC closes Emma only with Use_Exit_Key=1."]
        return out

    # ---- results
    @staticmethod
    def _output(text, first_run, others=()):
        """Lines after the echo of the first command of the run up to the echo of the sentinel; blanks, READY and the echo of the
        other commands of the run (`others`) dropped."""
        lines = [x.rstrip() for x in re.split(r"[\r\n]+", text)]
        start = 0
        for k, l in enumerate(lines):
            if l.strip() == ":" + first_run:
                start = k + 1
                break
        out = []
        drop = {":" + x.strip() for x in others}
        for l in lines[start:]:
            if l.strip() == ":" + SENTINEL:
                break
            if not l.strip() or l.strip() == "READY" or l.strip() in drop:
                continue
            out.append(l)
        return out

    def paste_compare(self, cases, machine, transcripts):
        by_file = {c["file"]: c for c in cases}
        found = {}
        for fname, text in transcripts:
            stem = re.match(r"^(C\d{3})", os.path.basename(fname.replace("\\", "/")), re.I)
            if not stem:
                continue
            name = stem.group(1).upper()
            c = by_file.get(name)
            first = ((c.get("run") or ["RUN"])[0]) if c else "RUN"
            exp = [x.rstrip() for x in c["screen"] if x.strip()] if c and "screen" in c else None
            found[c["id"] if c else name] = (self._output(text, first, ((c.get("run") or ["RUN"])[1:]) if c else ()), exp, c["id"] if c else name)
        return found

    @staticmethod
    def not_testable(c):
        return "the result is on the screen only" if c.get("screen_only") else None

    def paste_match(self, got, exp):
        norm = lambda l: " ".join(l.split())
        return [norm(x) for x in got] == [norm(x) for x in exp]
