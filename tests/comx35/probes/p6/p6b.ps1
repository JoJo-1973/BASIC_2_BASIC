# p6b.ps1 - probe 6, round 2: several ways to send F5 to Emma 02, tried in order until a png appears. NOT RUN YET (written 17/12/2026).
# Usage (PowerShell): .\p6b.ps1 -Emma "C:\Users\stefa\Dropbox\Retrocomputing\B2B\Emma_02"
# Starts Emma, tries: A keybd_event F5 on the VIS 1870 window, B PostMessage F5 to the VIS 1870 window, C PostMessage to the MC6845
# window, D keybd_event on the MC6845 window. After each it waits 2 s and counts the png files; it stops at the first that works.
# Stops ONLY the process it started. Do not touch keyboard or mouse for about 30 seconds. Output: p6b_output.txt next to this file.
param([Parameter(Mandatory=$true)][string]$Emma, [int]$WaitS = 8)
$log = Join-Path $PSScriptRoot "p6b_output.txt"
Start-Transcript -Path $log -Force | Out-Null
$src2 = @"
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices;
public class B2BWin2 {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc p, IntPtr l);
  [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
  [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, uint msg, IntPtr w, IntPtr l);
  public static long Find(uint pid, string sub) {
    long r = 0;
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h)) { var s = new StringBuilder(256); GetWindowText(h, s, 256); if (s.ToString().Contains(sub)) r = h.ToInt64(); }
      return true; }, IntPtr.Zero);
    return r;
  }
  public static void Front(IntPtr h) {            // the Alt key press lets SetForegroundWindow through the foreground lock
    keybd_event(0x12, 0, 0, UIntPtr.Zero); keybd_event(0x12, 0, 2, UIntPtr.Zero); SetForegroundWindow(h);
  }
  public static void F5Key() { keybd_event(0x74, 0x3F, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(150); keybd_event(0x74, 0x3F, 2, UIntPtr.Zero); }
  public static void F5Post(IntPtr h) {
    PostMessage(h, 0x100, (IntPtr)0x74, (IntPtr)0x003F0001); System.Threading.Thread.Sleep(150); PostMessage(h, 0x101, (IntPtr)0x74, unchecked((IntPtr)(long)0xC03F0001));
  }
}
"@
if (-not ([System.Management.Automation.PSTypeName]'B2BWin2').Type) { Add-Type $src2 }
$runDir = Join-Path $Emma "data\Comx\b2b\p6"
New-Item -ItemType Directory -Force $runDir | Out-Null
$src = $PSScriptRoot
foreach ($f in @(@("b2b_p6.xml", (Join-Path $Emma "data\Xml\Comx")), @("p6.key.txt", $runDir))) {
  $from = Join-Path $src $f[0]; $to = Join-Path $f[1] $f[0]
  if ((Resolve-Path $from).Path -ne (Resolve-Path $to -ErrorAction SilentlyContinue).Path) { Copy-Item $from $f[1] -Force } else { "same file, not copied: " + $f[0] }
}
function Pngs { @(Get-ChildItem $runDir -Filter *.png -ErrorAction SilentlyContinue) }
"png before: " + (Pngs).Count
$p = Start-Process (Join-Path $Emma "Emma 02.exe") -ArgumentList "-p","-c=comx","-x=b2b_p6.xml" -WorkingDirectory $Emma -PassThru
"started pid " + $p.Id
Start-Sleep $WaitS
$vis = [IntPtr][B2BWin2]::Find([uint32]$p.Id, "VIS 1870"); $mc = [IntPtr][B2BWin2]::Find([uint32]$p.Id, "MC6845")
"hwnd VIS 1870 = $vis   hwnd MC6845 = $mc"
$n0 = (Pngs).Count; $ok = $false
$tries = @(
  @("A keybd_event on VIS 1870", { [B2BWin2]::Front($vis); Start-Sleep -Milliseconds 700; "foreground is VIS 1870: " + ([B2BWin2]::GetForegroundWindow() -eq $vis); [B2BWin2]::F5Key() }),
  @("B PostMessage to VIS 1870", { [B2BWin2]::F5Post($vis) }),
  @("C PostMessage to MC6845",   { [B2BWin2]::F5Post($mc) }),
  @("D keybd_event on MC6845",   { [B2BWin2]::Front($mc); Start-Sleep -Milliseconds 700; "foreground is MC6845: " + ([B2BWin2]::GetForegroundWindow() -eq $mc); [B2BWin2]::F5Key() })
)
foreach ($t in $tries) {
  "try " + $t[0]
  & $t[1]
  Start-Sleep 2
  $now = Pngs
  if ($now.Count -gt $n0) { "WORKED: " + $t[0]; $now | ForEach-Object { "  " + $_.Name + "  " + $_.LastWriteTime + "  " + $_.Length + " bytes" }; $ok = $true; break }
  "  no new png"
}
if (-not $ok) { "NONE of the four ways saved a png" }
Stop-Process -Id $p.Id -ErrorAction SilentlyContinue
"stopped pid " + $p.Id
Stop-Transcript | Out-Null
