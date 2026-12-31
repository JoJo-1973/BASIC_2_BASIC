# Runs Dartmouth programs on DTSS-Win one after the other and saves the log of each (File / Print / "LOG_<name>.TXT" / button File).
# One DTSS-Win start per program: OLD <name>, RUN, wait, File > Print, log name, File button, File > Quit.
# Not part of suite.py. Needs no coordinates: the menu is found through the Windows menu handle, the print box through its controls.
# Usage (from this folder, nothing else running: no Emma, no other DTSS-Win):
#   .\RUN_DTSS.ps1 -Probe                 first time: lists the window, the menu and the print box (probe.txt) and takes a photo; changes nothing else
#   .\RUN_DTSS.ps1                        queue: QUEUE.csv of the work folder (name,inputs); without it: T131..T236, then B01..B14
#   The cases run in the folder of DTSS.EXE (user rule 2026-12-30): -Dtss is a work folder made by tools/testsuite/dtss_queue.py
#   (default: tools\emulators\external\DTSS-Win-work\rulet1). Logs go to logs\batch\<name of the work folder>.
#   A session (QUEUE.csv column seq = names separated by |, the label in column name): OLD and RUN of each program one after the other in the same DTSS.EXE, then Print; the log is LOG_<label>.TXT.
#   An INPUT program: the answers of QUEUE.csv (separated by |, <ENTER> = empty line) are typed after the run, -InputWait seconds apart.
#   .\RUN_DTSS.ps1 -Only T131,T140,B01    only these programs
#   .\RUN_DTSS.ps1 -RunWait 8             seconds given to the program to run (default 5)
#   .\RUN_DTSS.ps1 -Action LIST          send LIST instead of RUN to the last program of each entry (default RUN); the log shows the listing
#   .\RUN_DTSS.ps1 -Redo                  run again the programs that already have a log in logs\batch
# A program that does not reach the print box within 10 s after its run time is recorded as TIMEOUT (loop or INPUT): the window is closed
# and the program is left for the hand run. Report: logs\batch\REPORT.csv (name, status, seconds); logs: logs\batch\LOG_<name>.TXT.
param(
  [string]$Dtss = "C:\Users\stefa\Documents\BASIC_2_BASIC\tools\emulators\external\DTSS-Win-work\rulet1",
  [string]$Exe = "DTSS.EXE",
  [string[]]$Only = @(),
  [int]$RunWait = 5,
  [int]$InputWait = 4,
  [int]$DialogWait = 10,
  [string]$Action = "RUN",
  [switch]$Probe,
  [switch]$Redo
)
$ErrorActionPreference = "Stop"
$leaf = Split-Path $Dtss -Leaf
$out = if ($leaf -eq "DTSS-Win") { Join-Path $PSScriptRoot "logs\batch" } else { Join-Path $PSScriptRoot ("logs\batch\" + $leaf) }
New-Item -ItemType Directory -Force -Path $out | Out-Null
Add-Type -AssemblyName System.Drawing, System.Windows.Forms
$src = @"
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices;
public class DtssWin3 {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc p, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumChildWindows(IntPtr h, EnumProc p, IntPtr l);
  [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
  [DllImport("user32.dll")] static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] static extern void mouse_event(uint f, int dx, int dy, int data, UIntPtr extra);
  [DllImport("user32.dll")] static extern IntPtr GetMenu(IntPtr h);
  [DllImport("user32.dll")] static extern IntPtr GetSubMenu(IntPtr m, int pos);
  [DllImport("user32.dll")] static extern int GetMenuItemCount(IntPtr m);
  [DllImport("user32.dll")] static extern uint GetMenuItemID(IntPtr m, int pos);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetMenuString(IntPtr m, uint pos, StringBuilder s, int n, uint flags);
  [DllImport("user32.dll")] static extern bool PostMessage(IntPtr h, uint msg, IntPtr w, IntPtr l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern IntPtr SendMessage(IntPtr h, uint msg, IntPtr w, string l);
  [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out RECT r);
  public struct RECT { public int L, T, R, B; }
  public static string Text(IntPtr h) { var s = new StringBuilder(512); GetWindowText(h, s, 512); return s.ToString(); }
  public static string Cls(IntPtr h) { var s = new StringBuilder(256); GetClassName(h, s, 256); return s.ToString(); }
  public static List<IntPtr> Tops(uint pid) { var l = new List<IntPtr>(); EnumWindows((h, x) => { uint p; GetWindowThreadProcessId(h, out p); if (p == pid && IsWindowVisible(h)) l.Add(h); return true; }, IntPtr.Zero); return l; }
  public static List<IntPtr> Kids(IntPtr w) { var l = new List<IntPtr>(); EnumChildWindows(w, (h, x) => { l.Add(h); return true; }, IntPtr.Zero); return l; }
  public static string Describe(IntPtr h) { RECT r; GetWindowRect(h, out r); return h.ToInt64() + " class=" + Cls(h) + " text=[" + Text(h) + "] rect=" + r.L + "," + r.T + "," + r.R + "," + r.B + " visible=" + IsWindowVisible(h); }
  // focus without the Alt key (a lone Alt would open the menu): bring to the front, then click the middle of the window
  public static void Front(IntPtr w) { SetForegroundWindow(w); System.Threading.Thread.Sleep(300); RECT r; GetWindowRect(w, out r); SetCursorPos((r.L + r.R) / 2, (r.T + r.B) / 2); mouse_event(0x0002, 0, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(40); mouse_event(0x0004, 0, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(300); }
  // capital letters, digits and space as key events; Enter separately
  [DllImport("user32.dll")] static extern short VkKeyScan(char ch);
  public static void Type(string t) { foreach (char ch in t) { short r = VkKeyScan(ch); byte vk = (byte)(r & 0xFF); bool sh = ((r >> 8) & 1) != 0;
    if (sh) keybd_event(0x10, 0, 0, UIntPtr.Zero); keybd_event(vk, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(50); keybd_event(vk, 0, 2, UIntPtr.Zero);
    if (sh) keybd_event(0x10, 0, 2, UIntPtr.Zero); System.Threading.Thread.Sleep(80); } }
  public static void Enter() { keybd_event(0x0D, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(50); keybd_event(0x0D, 0, 2, UIntPtr.Zero); System.Threading.Thread.Sleep(300); }
  // the menu of a window as text: "File: Print | Quit"
  public static string MenuText(IntPtr w) {
    IntPtr m = GetMenu(w); if (m == IntPtr.Zero) return "(no menu handle)";
    var sb = new StringBuilder(); int n = GetMenuItemCount(m);
    for (int i = 0; i < n; i++) { var s = new StringBuilder(128); GetMenuString(m, (uint)i, s, 128, 0x400); sb.Append("[" + i + "] " + s + ":");
      IntPtr sm = GetSubMenu(m, i); if (sm != IntPtr.Zero) { int k = GetMenuItemCount(sm); for (int j = 0; j < k; j++) { var t = new StringBuilder(128); GetMenuString(sm, (uint)j, t, 128, 0x400); sb.Append(" (" + GetMenuItemID(sm, j) + ") " + t + " |"); } } sb.AppendLine(); }
    return sb.ToString();
  }
  // command of the item whose text (without &) contains `what`, in any submenu; -1 if none
  public static int Command(IntPtr w, string what) {
    IntPtr m = GetMenu(w); if (m == IntPtr.Zero) return -1;
    int n = GetMenuItemCount(m);
    for (int i = 0; i < n; i++) { IntPtr sm = GetSubMenu(m, i); if (sm == IntPtr.Zero) continue; int k = GetMenuItemCount(sm);
      for (int j = 0; j < k; j++) { var t = new StringBuilder(128); GetMenuString(sm, (uint)j, t, 128, 0x400); if (t.ToString().Replace("&", "").ToUpper().Contains(what.ToUpper())) return (int)GetMenuItemID(sm, j); } }
    return -1;
  }
  public static bool Do(IntPtr w, string what) { int id = Command(w, what); if (id < 0) return false; return PostMessage(w, 0x0111, (IntPtr)id, IntPtr.Zero); }
  // print box: its edit control gets the text, its button "File" is clicked (BM_CLICK, no Enter)
  public static string SaveLog(IntPtr dlg, string name) {
    IntPtr edit = IntPtr.Zero, btn = IntPtr.Zero;
    foreach (var c in Kids(dlg)) { string k = Cls(c).ToUpper(), t = Text(c).Replace("&", "").Trim().ToUpper();
      if (k.Contains("EDIT") && edit == IntPtr.Zero && IsWindowVisible(c)) edit = c;
      if (k.Contains("BUTTON") && t == "FILE") btn = c; }
    if (edit == IntPtr.Zero) return "no edit control";
    if (btn == IntPtr.Zero) return "no File button";
    SendMessage(edit, 0x000C, IntPtr.Zero, name);
    System.Threading.Thread.Sleep(400);
    PostMessage(btn, 0x00F5, IntPtr.Zero, IntPtr.Zero);
    return "ok";
  }
  // button of a dialog by its text (without &, any case): clicked with BM_CLICK; true if found
  public static bool ClickButton(IntPtr dlg, string text) {
    foreach (var c in Kids(dlg)) { if (Cls(c).ToUpper().Contains("BUTTON") && Text(c).Replace("&", "").Trim().ToUpper() == text.ToUpper()) { PostMessage(c, 0x00F5, IntPtr.Zero, IntPtr.Zero); return true; } }
    return false;
  }
  public static void Close(IntPtr w) { PostMessage(w, 0x0010, IntPtr.Zero, IntPtr.Zero); }
}
"@
if (-not ([System.Management.Automation.PSTypeName]'DtssWin3').Type) { Add-Type $src }

function Photo($path) { $v = [System.Windows.Forms.SystemInformation]::VirtualScreen; $b = New-Object System.Drawing.Bitmap $v.Width, $v.Height; $g = [System.Drawing.Graphics]::FromImage($b); $g.CopyFromScreen($v.Left, $v.Top, 0, 0, $b.Size); $b.Save($path); $g.Dispose(); $b.Dispose() }
function Main-Window($p) { for ($i = 0; $i -lt 40; $i++) { Start-Sleep -Milliseconds 500; $p.Refresh(); if ($p.HasExited) { return [IntPtr]::Zero }; if ($p.MainWindowHandle -ne [IntPtr]::Zero) { return $p.MainWindowHandle } }; return [IntPtr]::Zero }
function Quit-Confirm($p, $w) {   # File > Quit asks "are you sure": click Yes, then wait for the exit
  [void][DtssWin3]::Do($w, "Quit")
  for ($i = 0; $i -lt 16; $i++) { Start-Sleep -Milliseconds 500; if ($p.HasExited) { return }; foreach ($t in [DtssWin3]::Tops([uint32]$p.Id)) { if ($t -ne $w) { if ([DtssWin3]::ClickButton($t, "Yes")) { [void]$p.WaitForExit(5000); return } } } }
}
function Report-Line($line) {   # the report may be open in another program (an editor, a reader): retry, then keep the line in a second file
  for ($i = 0; $i -lt 10; $i++) { try { Add-Content -Path $rep -Value $line -ErrorAction Stop; return } catch { Start-Sleep -Milliseconds 500 } }
  try { Add-Content -Path ($rep + ".retry.txt") -Value $line -ErrorAction Stop } catch {}
}
function Stop-All($p) { try { if (-not $p.HasExited) { $p.Kill(); [void]$p.WaitForExit(3000) } } catch {} }

foreach ($bad in @("Emma*", "DTSS*")) { if (Get-Process -Name $bad -ErrorAction SilentlyContinue) { Write-Host "Stop: a process named $bad is running (one emulator at a time). Close it and start again." -ForegroundColor Red; return } }
$exe = Join-Path $Dtss $Exe
if (-not (Test-Path $exe)) { Write-Host "Not found: $exe" -ForegroundColor Red; return }

if ($Probe) {
  $pr = Join-Path $out "probe.txt"; $o = New-Object System.Collections.ArrayList
  $p = Start-Process -FilePath $exe -WorkingDirectory $Dtss -PassThru
  $w = Main-Window $p
  if ($w -eq [IntPtr]::Zero) { Write-Host "No window." -ForegroundColor Red; Stop-All $p; return }
  [void]$o.Add("main window: " + [DtssWin3]::Describe($w)); [void]$o.Add("menu:"); [void]$o.Add([DtssWin3]::MenuText($w))
  foreach ($k in [DtssWin3]::Kids($w)) { [void]$o.Add("  child: " + [DtssWin3]::Describe($k)) }
  [DtssWin3]::Front($w); Start-Sleep -Milliseconds 500; Photo (Join-Path $out "probe_main.png")
  $okp = [DtssWin3]::Do($w, "Print"); [void]$o.Add("Print command posted: $okp"); Start-Sleep -Seconds 2
  foreach ($t in [DtssWin3]::Tops([uint32]$p.Id)) { [void]$o.Add("window after Print: " + [DtssWin3]::Describe($t)); foreach ($k in [DtssWin3]::Kids($t)) { [void]$o.Add("    child: " + [DtssWin3]::Describe($k)) } }
  Photo (Join-Path $out "probe_print.png")
  foreach ($t in [DtssWin3]::Tops([uint32]$p.Id)) { if ($t -ne $w) { [DtssWin3]::Close($t) } }
  Start-Sleep -Seconds 1; Quit-Confirm $p $w; Stop-All $p
  Set-Content -Path $pr -Value $o
  Write-Host "Probe written: $pr, probe_main.png, probe_print.png. Send them to Claude."
  return
}

# queue: T131..T236 (no raw log yet), then B01..B14
$names = @(); $inputs = @{}; $seqs = @{}
$qf = Join-Path $Dtss "QUEUE.csv"
if (Test-Path $qf) { foreach ($row in (Import-Csv $qf)) { if ($Only.Count -eq 0) { $names += $row.name }; $inputs[$row.name] = $row.inputs; if ($row.seq) { $seqs[$row.name] = @($row.seq -split "\|") } } }
if ($Only.Count -gt 0) { $names = $Only } elseif ($names.Count -eq 0) { 131..236 | ForEach-Object { $names += ("T{0:000}" -f $_) }; 1..14 | ForEach-Object { $names += ("B{0:00}" -f $_) } }
$rep = Join-Path $out "REPORT.csv"; if (-not (Test-Path $rep)) { Set-Content $rep "name,status,seconds" }
$t0 = Get-Date; $to = @()
foreach ($n in $names) {
  $log = Join-Path $out ("LOG_" + $n + ".TXT")
  if ((Test-Path $log) -and -not $Redo) { Write-Host ("{0}: log exists, skipped" -f $n); continue }
  $parts = @(if ($seqs.ContainsKey($n)) { $seqs[$n] } else { $n }); if (@($parts | Where-Object { -not (Test-Path (Join-Path $Dtss $_)) }).Count -gt 0) { Write-Host ("{0}: program file not found" -f $n) -ForegroundColor Red; Report-Line "$n,NOFILE,0"; continue }
  $src = Join-Path $Dtss ("LOG_" + $n + ".TXT"); if (Test-Path $src) { Move-Item $src (Join-Path $out ("LOG_" + $n + ".earlier.TXT")) -Force }
  $s0 = Get-Date; $st = "ERROR"
  try {
    $p = Start-Process -FilePath $exe -WorkingDirectory $Dtss -PassThru
    $w = Main-Window $p
    if ($w -eq [IntPtr]::Zero) { $st = "CRASH_AT_START"; throw "no window" }
    [DtssWin3]::Front($w); Start-Sleep -Seconds 1
    for ($k = 0; $k -lt $parts.Count - 1; $k++) { [DtssWin3]::Type("OLD " + $parts[$k]); [DtssWin3]::Enter(); Start-Sleep -Seconds 2; [DtssWin3]::Type($Action); [DtssWin3]::Enter(); Start-Sleep -Seconds $RunWait }
    [DtssWin3]::Type("OLD " + $parts[$parts.Count - 1]); [DtssWin3]::Enter(); Start-Sleep -Seconds 2
    [DtssWin3]::Type($Action); [DtssWin3]::Enter()
    if ($inputs.ContainsKey($n) -and $inputs[$n] -ne "") {
      Start-Sleep -Seconds $InputWait
      foreach ($ans in ($inputs[$n] -split "\|")) { if ($ans -ne "<ENTER>") { [DtssWin3]::Type($ans) }; [DtssWin3]::Enter(); Start-Sleep -Milliseconds 1500 }
    }
    Start-Sleep -Seconds $RunWait
    $dlg = [IntPtr]::Zero
    if ($p.HasExited) { $st = "CRASH"; throw "exited" }
    [void][DtssWin3]::Do($w, "Print")
    for ($i = 0; $i -lt ($DialogWait * 2); $i++) { Start-Sleep -Milliseconds 500; if ($p.HasExited) { break }; foreach ($t in [DtssWin3]::Tops([uint32]$p.Id)) { if ($t -ne $w) { $dlg = $t } }; if ($dlg -ne [IntPtr]::Zero) { break } }
    if ($p.HasExited) { $st = "CRASH"; throw "exited" }
    if ($dlg -eq [IntPtr]::Zero) { $st = "TIMEOUT"; $to += $n; throw "no print box" }
    Start-Sleep -Milliseconds 500
    $r = [DtssWin3]::SaveLog($dlg, "LOG_" + $n + ".TXT")
    if ($r -ne "ok") { $st = "NOBOX_CONTROLS"; throw $r }
    $ok = $false; for ($i = 0; $i -lt 40; $i++) { Start-Sleep -Milliseconds 500; if (Test-Path $src) { $ok = $true; break } }
    Start-Sleep -Seconds 1
    if ($ok) { Move-Item $src $log -Force; $st = "OK" } else { $st = "NOLOG" }
    foreach ($t in [DtssWin3]::Tops([uint32]$p.Id)) { if ($t -ne $w) { [DtssWin3]::Close($t) } }
    Start-Sleep -Milliseconds 700
    try { Quit-Confirm $p $w } catch { Write-Host ("{0}: quit: {1}" -f $n, $_) -ForegroundColor Yellow }
  } catch { Write-Host ("{0}: {1}" -f $n, $_) -ForegroundColor Yellow; if ($st -eq "ERROR") { $st = "ERROR " + ($_.Exception.Message -replace "[,\r\n]", " ") } }
  Stop-All $p
  $sec = [int]((Get-Date) - $s0).TotalSeconds
  Report-Line ("{0},{1},{2}" -f $n, $st, $sec)
  Write-Host ("{0}: {1} ({2} s)" -f $n, $st, $sec)
}
Write-Host ("== finished, {0:N0} min. Timeouts (to run by hand): {1}" -f ((Get-Date) - $t0).TotalMinutes, ($to -join " "))
Write-Host "Report: $rep   Logs: $out"
