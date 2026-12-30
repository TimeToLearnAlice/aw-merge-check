$ErrorActionPreference = 'Continue'
New-Item -ItemType Directory -Force C:\p | Out-Null
$sub = 'Software\Microsoft\Windows\CurrentVersion\Explorer'
$common = "$env:ProgramData\Microsoft\Windows\Start Menu\Programs\Startup"
Set-Content C:\p\run.cmd 'echo x>>C:\p\run.txt'
$sh = New-Object -ComObject WScript.Shell
function Link($dir, $name) { New-Item -ItemType Directory -Force $dir | Out-Null; $s = $sh.CreateShortcut("$dir\$name.lnk"); $s.TargetPath = "$env:SystemRoot\System32\cmd.exe"; $s.Arguments = "/c echo x>>C:\p\$name.txt"; $s.WindowStyle = 7; $s.Save() }
function Menu($what) { python menu.py $what }
function SignIn { for ($t = 1; $t -le 4; $t++) { if (Try-SignIn) { return } }; Write-Host '   sign-in: VOID, control never started' }
function Try-SignIn {
  Remove-Item C:\p\*.txt -ea 0
  Stop-Process -Name explorer -Force -ea 0; Start-Sleep 1
  Get-ChildItem "HKCU:\$sub\SessionInfo" -Recurse -ea 0 | Where-Object PSChildName -in 'StartupHasBeenRun','RunStuffHasBeenRun' | Remove-Item -Force -Recurse
  Start-Sleep 2; if (-not (Get-Process explorer -ea 0)) { Start-Process explorer.exe }
  for ($i = 0; $i -lt 12 -and -not (Test-Path C:\p\control.txt); $i++) { Start-Sleep 1 }
  Start-Sleep 8
  function N($f) { if (Test-Path "C:\p\$f.txt") { @(Get-Content "C:\p\$f.txt").Count } else { 0 } }
  if ((N control) -eq 0) { return $false }
  Write-Host "   sign-in: shortcut for all users started $(N ActivityWatch), own entry started $(N run) (control $(N control))"
  return $true
}
Link "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup" control
Write-Host "== nothing installed"; Menu state
Write-Host "== shortcut for all users"; Link $common ActivityWatch
if ($env:CASE -eq "upgrade") {
  Write-Host "== an earlier version added an own entry"
  Set-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run' ActivityWatch 'cmd.exe /c C:\p\run.cmd'
  SignIn; Write-Host "== aw-qt opens its menu"; Menu state; SignIn; exit 0
}
if ($env:CASE -eq "all") { Menu state; Menu on; SignIn; Menu off; SignIn; exit 0 }
Write-Host "== an administrator turned it off"
$k = "HKLM:\$sub\StartupApproved\StartupFolder"; if (-not (Test-Path $k)) { New-Item -Force $k | Out-Null }
New-ItemProperty -Force -Path $k -Name ActivityWatch.lnk -PropertyType Binary -Value ([byte[]](3,0,0,0,1,2,3,4,5,6,7,8)) | Out-Null
Menu state; Menu on; SignIn; Menu off; SignIn
exit 0
