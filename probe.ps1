# Which "off" does Windows honour for a shortcut in the Startup folder for all users?
# Explorer runs the Startup folders once per session and remembers that in a volatile
# key. Without that key, a restarted Explorer does it again, as after a sign-in.
$ErrorActionPreference = 'Continue'
New-Item -ItemType Directory -Force C:\p | Out-Null
$user   = "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup"
$common = "$env:ProgramData\Microsoft\Windows\Start Menu\Programs\Startup"
$sub = 'Software\Microsoft\Windows\CurrentVersion\Explorer'
$off = [byte[]](3,0,0,0,0x10,0x20,0x30,0x40,0x50,0x60,0xdc,1)
$on  = [byte[]](2,0,0,0,0,0,0,0,0,0,0,0)
$sh = New-Object -ComObject WScript.Shell
function Link($dir, $name) {
  $s = $sh.CreateShortcut("$dir\$name.lnk"); $s.TargetPath = "$env:SystemRoot\System32\cmd.exe"
  $s.Arguments = "/c echo x>>C:\p\$name.txt"; $s.WindowStyle = 7; $s.Save()
}
function Approve($hive, $name, $val) {
  $k = "${hive}:\$sub\StartupApproved\StartupFolder"
  if (-not (Test-Path $k)) { New-Item -Force $k | Out-Null }
  New-ItemProperty -Force -Path $k -Name "$name.lnk" -PropertyType Binary -Value $val | Out-Null
}
Write-Host "== who: $(whoami), session $((Get-Process -Id $PID).SessionId), $((Get-CimInstance Win32_OperatingSystem).Caption)"
Write-Host "== HKLM Common Startup: $((Get-ItemProperty "HKLM:\$sub\Shell Folders").'Common Startup')"
Write-Host "== HKCU knows Common Startup: $((Get-ItemProperty "HKCU:\$sub\Shell Folders").'Common Startup')"
Get-Process explorer -ea 0 | ForEach-Object { Write-Host "== explorer $($_.Id) session $($_.SessionId)" }
foreach ($p in @(@('common',$common), @('user',$user))) {
  New-Item -ItemType Directory -Force $p[1] | Out-Null
  foreach ($c in 'plain','hkcu-off','hklm-off','hkcu-on-hklm-off') { Link $p[1] "$($p[0])-$c" }
  Approve HKCU "$($p[0])-hkcu-off" $off
  Approve HKLM "$($p[0])-hklm-off" $off
  Approve HKLM "$($p[0])-hkcu-on-hklm-off" $off
  Approve HKCU "$($p[0])-hkcu-on-hklm-off" $on
}
function Round($n) {
  Remove-Item C:\p\*.txt -ea 0
  Get-ChildItem "HKCU:\$sub\SessionInfo" -ea 0 -Recurse | ForEach-Object { Write-Host "   key $($_.Name)" }
  Stop-Process -Name explorer -Force -ea 0; Start-Sleep 1
  Get-ChildItem "HKCU:\$sub\SessionInfo" -Recurse -ea 0 | Where-Object PSChildName -eq 'StartupHasBeenRun' | Remove-Item -Force -Recurse
  Start-Sleep 2
  if (-not (Get-Process explorer -ea 0)) { Start-Process explorer.exe }
  for ($i = 0; $i -lt 30 -and -not (Test-Path C:\p\*-plain.txt); $i++) { Start-Sleep 2 }
  Start-Sleep 15
  Write-Host "== round $n"
  foreach ($w in 'common','user') { foreach ($c in 'plain','hkcu-off','hklm-off','hkcu-on-hklm-off') {
    $f = "C:\p\$w-$c.txt"; Write-Host ("   {0,-24} started {1}" -f "$w-$c", $(if (Test-Path $f) { @(Get-Content $f).Count } else { 0 })) } }
}
Round 1
Round 2
