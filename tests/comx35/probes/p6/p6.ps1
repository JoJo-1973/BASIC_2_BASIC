# p6.ps1 - probe 6: send F5 to Emma 02 from outside and see whether the screen is saved. NOT RUN YET (written 17/12/2026).
# Usage (PowerShell, from this folder):  .\p6.ps1 -Emma "C:\Users\stefa\Dropbox\Retrocomputing\B2B\Emma_02"
# It copies b2b_p6.xml and p6.key.txt into the Emma folder (data\Xml\Comx and data\Comx\b2b\p6), starts Emma, lists the windows of the
# process, sends F5 to the window whose title contains "VIS 1870", lists the png files, and stops ONLY the process it started.
# Do not touch keyboard or mouse while it runs (about 20 seconds).
param([Parameter(Mandatory=$true)][string]$Emma, [int]$WaitS = 6)
$log = Join-Path $PSScriptRoot "p6_output.txt"
Start-Transcript -Path $log -Force | Out-Null
Add-Type @"
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices;
public class W {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc p, IntPtr l);
  [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  public static List<string> Of(uint pid) {
    var r = new List<string>();
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid) { var s = new StringBuilder(256); GetWindowText(h, s, 256); r.Add(h.ToInt64() + " visible=" + IsWindowVisible(h) + " title=[" + s + "]"); }
      return true; }, IntPtr.Zero);
    return r;
  }
}
"@
$xmlDir = Join-Path $Emma "data\Xml\Comx"; $runDir = Join-Path $Emma "data\Comx\b2b\p6"
New-Item -ItemType Directory -Force $runDir | Out-Null
Copy-Item (Join-Path $PSScriptRoot "b2b_p6.xml") $xmlDir -Force
Copy-Item (Join-Path $PSScriptRoot "p6.key.txt") $runDir -Force
"png before:"; Get-ChildItem $runDir -Filter *.png | ForEach-Object { "  " + $_.Name + "  " + $_.LastWriteTime }
$p = Start-Process (Join-Path $Emma "Emma 02.exe") -ArgumentList "-p","-c=comx","-x=b2b_p6.xml" -WorkingDirectory $Emma -PassThru
"started pid " + $p.Id
Start-Sleep $WaitS
"windows of the process:"; [W]::Of([uint32]$p.Id) | ForEach-Object { "  " + $_ }
$sh = New-Object -ComObject WScript.Shell
"AppActivate by title 'VIS 1870': " + $sh.AppActivate("VIS 1870")
Start-Sleep -Milliseconds 700
$sh.SendKeys("{F5}")
"F5 sent"
Start-Sleep 3
"png after:"; Get-ChildItem $runDir -Filter *.png | ForEach-Object { "  " + $_.Name + "  " + $_.LastWriteTime + "  " + $_.Length + " bytes" }
Stop-Process -Id $p.Id -ErrorAction SilentlyContinue
"stopped pid " + $p.Id
Stop-Transcript | Out-Null
