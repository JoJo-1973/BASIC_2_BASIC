# RUN_PENDING.ps1 - runs on Emma the cases of the COMX-35 suite that have no result yet; cases with a results\Cnnn.png are skipped at run time (list made 26/12/2026, C1300-C1313 added from the folders: no results\Cnnn.png).
# Usage (PowerShell, from this folder):  .\RUN_PENDING.ps1 -Emma "C:\...\Emma_02" [-Blocks B14-closing,B26-screen] [-WaitS 0]
# Each block is run with its own RUN_ALL.ps1 (same options as before). About 360 cases: allow several hours; run a block at a time with -Blocks.
param([Parameter(Mandatory=$true)][string]$Emma, [string[]]$Blocks, [int]$WaitS = 0)
$here = $PSScriptRoot
$pending = [ordered]@{
  "B05-hardware" = @("C099","C101")
  "B09-mysteries" = @("C210","C211","C239")
  "B13-tape2" = @("C249")
  "B14-closing" = @("C294","C295","C296","C297","C298","C299","C300","C301","C302","C303","C304","C305","C306","C307","C308","C309","C310","C311","C312","C313","C314","C315","C316","C317","C318","C319","C320","C321","C322","C323","C324","C325","C326","C327","C328","C329","C330")
  "B19-v104-1" = @("C628","C629","C630","C631","C632","C633","C634","C635","C636","C637","C638","C639","C640","C876","C877","C878","C879","C880","C881","C882","C883","C884","C885","C886","C887","C888","C889","C890","C891","C892","C893","C894","C895","C896","C897","C898","C899","C900","C901","C902")
  "B19-v104-2" = @("C641","C642","C643","C644","C645","C646","C647","C648","C649","C650","C651","C652","C653","C654","C655","C656","C657","C658","C659","C660","C661","C662","C663","C664","C665","C666","C667","C668","C669","C670","C902","C903","C904","C905","C906","C907","C908","C909","C910","C911","C912","C913","C914","C915","C916","C917","C918","C919","C920","C921","C922","C923","C924","C925","C926","C927","C928","C929")
  "B19-v104-3" = @("C671","C672","C673","C674","C675","C676","C677","C678","C679","C680","C681","C682","C683","C684","C685","C686","C687","C688","C689","C690","C691","C692","C693","C694","C695","C696","C697","C698","C699","C700","C929","C930","C931","C932","C933","C934","C935","C936","C937","C938","C939","C940","C941","C942","C943","C944","C945","C946","C947","C948","C949","C950","C951","C952","C953","C954","C955","C956")
  "B19-v104-4" = @("C701","C702","C703","C704","C705","C706","C707","C708","C709","C710","C711","C712","C713","C714","C715","C716","C717","C718","C719","C720","C721","C722","C723","C724","C725","C726","C956","C957","C958","C959","C960","C961","C962","C963","C964","C965","C966","C967","C968","C969","C970","C971","C972","C973","C974","C975","C976","C977","C978","C979","C980","C981","C982","C983")
  "B19-v104-5" = @("C1000","C1001","C1002","C1003","C1004","C1005","C1006","C1007","C1008","C1009","C1061","C1062","C1063","C983","C984","C985","C986","C987","C988","C989","C990","C991","C992","C993","C994","C995","C996","C997","C998","C999")
  "B19-v104-6" = @("C1064","C1065","C1066","C1067","C1068","C1069","C1070","C1071","C1072","C1073","C1074","C1075","C1076","C1077","C1078","C1079","C1080","C1081","C1082","C1083","C1084","C1085","C1086","C1087","C1088","C1089","C1090")
  "B19-v104-serial" = @("C1036","C1037","C1038","C1039","C1040","C1041","C1042","C1043","C1091","C1092","C1093","C1094","C1095","C1096","C1097","C1098","C572","C573","C574","C575","C576","C577","C578","C579")
  "B26-screen" = @("C1219","C1220","C1221","C1222","C1223","C1224","C1225","C1226","C1227","C1228","C1229","C1230","C1300","C1301","C1302","C1303","C1304","C1305","C1306","C1307","C1308","C1309","C1310","C1311","C1312","C1313")
}
foreach ($b in $pending.Keys) {
  if ($Blocks -and ($Blocks -notcontains $b)) { continue }
  $todo = @($pending[$b] | Where-Object { -not (Test-Path (Join-Path $here "$b\results\$_.png")) })
  Write-Host "== $b ($($todo.Count) of $($pending[$b].Count) cases still without a result)"
  if ($todo.Count -eq 0) { continue }
  Push-Location (Join-Path $here $b)
  if ($WaitS -gt 0) { .\RUN_ALL.ps1 -Emma $Emma -Only $todo -WaitS $WaitS } else { .\RUN_ALL.ps1 -Emma $Emma -Only $todo }
  Pop-Location
}
