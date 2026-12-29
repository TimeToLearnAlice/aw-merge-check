$ErrorActionPreference = 'Continue'
$out = "$PWD\out"; New-Item -ItemType Directory -Force $out | Out-Null
$sum = "$out\summary.txt"
function Say($t) { Write-Host $t; Add-Content $sum $t }
$ver = 'v0.14.6'
$pre = if ($env:APP -eq 'classic') { "activitywatch-$ver-windows-x86_64" } else { "activitywatch-tauri-$ver-windows-x86_64" }
New-Item -ItemType Directory -Force C:\p | Out-Null
if ($env:STATE -eq 'released') {
  gh release download $ver -R ActivityWatch/activitywatch -p "$pre-setup.exe" -D C:\p
  $setup = "C:\p\$pre-setup.exe"
} else {
  gh release download $ver -R ActivityWatch/activitywatch -p "$pre.zip" -D C:\p
  7z x "C:\p\$pre.zip" -oC:\p\x | Out-Null
  $d = Get-ChildItem C:\p\x -Directory | Select-Object -First 1
  Say "zip top: $($d.Name)"
  New-Item -ItemType Directory -Force aw\dist | Out-Null
  Move-Item $d.FullName aw\dist\activitywatch
  $iscc = 'C:\Program Files (x86)\Inno Setup 6\iscc.exe'
  if (-not (Test-Path $iscc)) { choco install innosetup -y --no-progress | Out-Null }
  Push-Location aw
  # the icons live in submodules
  git submodule update --init --depth 1 aw-qt 2>&1 | Out-Null
  New-Item -ItemType Directory -Force aw-tauri\src-tauri\icons | Out-Null
  if ($env:STATE -eq 'master') { foreach ($f in 'aw-tauri.iss','activitywatch-setup.iss') { Invoke-WebRequest "https://raw.githubusercontent.com/ActivityWatch/activitywatch/master/scripts/package/$f" -OutFile "scripts\package\$f" } }
  git -C aw-qt submodule update --init --depth 1 2>&1 | Out-Null
  Copy-Item aw-qt\media\logo\logo.ico aw-tauri\src-tauri\icons\icon.ico
  $env:AW_VERSION = '0.14.6'
  $iss = if ($env:APP -eq 'classic') { 'activitywatch-setup.iss' } else { 'aw-tauri.iss' }
  # quick to build, same content
  (Get-Content "scripts\package\$iss") -replace '^Compression=.*','Compression=zip/1' -replace '^SolidCompression=.*','SolidCompression=no' | Set-Content "scripts\package\$iss"
  & $iscc "scripts\package\$iss" > "$out\iscc.txt" 2>&1
  Say "iscc exit $LASTEXITCODE"
  Pop-Location
  $setup = "$PWD\aw\dist\activitywatch-setup.exe"
}
Say "setup: $setup $((Get-Item $setup).Length)"

$places = @{
  user   = "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup"
  common = "$env:ProgramData\Microsoft\Windows\Start Menu\Programs\Startup"
  sys64  = "C:\Windows\System32\config\systemprofile\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup"
  sys32  = "C:\Windows\SysWOW64\config\systemprofile\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup"
}
function Shortcuts {
  $sh = New-Object -ComObject WScript.Shell
  foreach ($k in $places.Keys) {
    $l = Get-ChildItem $places[$k] -Filter 'ActivityWatch*.lnk' -ErrorAction SilentlyContinue
    foreach ($f in $l) { Say "   startup[$k]: $($f.Name) -> $($sh.CreateShortcut($f.FullName).TargetPath)" }
    if (-not $l) { Say "   startup[$k]: none (folder exists: $(Test-Path $places[$k]))" }
  }
}
function Uninst {
  $dirs = 'C:\Program Files\ActivityWatch','C:\Program Files (x86)\ActivityWatch','C:\Program Files\ActivityWatch-Tauri','C:\Program Files (x86)\ActivityWatch-Tauri',"$env:LOCALAPPDATA\Programs\ActivityWatch","$env:LOCALAPPDATA\Programs\ActivityWatch-Tauri"
  $dirs | Where-Object { Test-Path "$_\unins000.exe" }
}
# Runs a command line as SYSTEM (session 0) or as me; 100 s, then look and kill.
function Boxed($log) {
  $last = Get-Content $log -Tail 3 -ErrorAction SilentlyContinue
  ($last -join ' ') -match 'Message box' -and ((Get-Date) - (Get-Item $log).LastWriteTime).TotalSeconds -gt 8
}
function Run($name, $exe, $argline, $as) {
  $log = "$out\$name.log"
  $a = "$argline /LOG=`"$log`""
  $t0 = Get-Date
  if ($as -eq 'system') {
    $act = New-ScheduledTaskAction -Execute $exe -Argument $a
    Register-ScheduledTask -TaskName "aw$name" -Action $act -User 'SYSTEM' -RunLevel Highest -Force | Out-Null
    Start-ScheduledTask -TaskName "aw$name"
    do { Start-Sleep 1; $st = (Get-ScheduledTask "aw$name").State } while ($st -eq 'Running' -and -not (Boxed $log) -and ((Get-Date) - $t0).TotalSeconds -lt 100)
    $code = (Get-ScheduledTaskInfo "aw$name").LastTaskResult
  } else {
    $p = Start-Process $exe -ArgumentList $a -PassThru
    $null = $p.Handle
    do { $done = $p.WaitForExit(1000) } while (-not $done -and -not (Boxed $log) -and ((Get-Date) - $t0).TotalSeconds -lt 100); $st = if ($done) { 'Ready' } else { 'Running' }; $code = $p.ExitCode
  }
  if ($name -like '*uninstall') { Start-Sleep 6 }
  $sec = [int]((Get-Date) - $t0).TotalSeconds
  Say "== $name as ${as}: $(if ($st -eq 'Running') { 'STILL WAITING' } else { 'finished' }) after $sec s, result $code"
  Get-Content $log -ErrorAction SilentlyContinue | Select-String 'Internal error|SHGetFolderPath|Message box|Installation process|exception|Setup exit|Rolling back|Got EAbort' | ForEach-Object { Say "   log: $($_.Line.Substring(24).Trim())" }
  if ($st -eq 'Running') {
    if ($as -eq 'system') { Stop-ScheduledTask "aw$name" }
    Get-Process | Where-Object { $_.Path -like '*setup*' -or $_.Name -like '*setup*' -or $_.Name -like '_unins*' } | Stop-Process -Force
    Start-Sleep 2
  }
  Say "   installed: $((Uninst) -join '; ')"
  Shortcuts
}
function Clean($as) {
  foreach ($d in Uninst) { Run "$n-uninstall" "$d\unins000.exe" '/VERYSILENT /NORESTART' $as }
  Start-Sleep 2
  foreach ($k in $places.Keys) { Remove-Item "$($places[$k])\ActivityWatch*.lnk" -ErrorAction SilentlyContinue }
  foreach ($d in 'C:\Program Files\ActivityWatch','C:\Program Files (x86)\ActivityWatch','C:\Program Files\ActivityWatch-Tauri','C:\Program Files (x86)\ActivityWatch-Tauri') { Remove-Item -Recurse -Force $d -ErrorAction SilentlyContinue }
}
function Workaround {
  Run 'way-out' $setup "$S /MERGETASKS=`"!StartMenuEntry`"" 'system'
  Set-Content C:\p\w.ps1 @'
$s = (New-Object -ComObject WScript.Shell).CreateShortcut("$env:ProgramData\Microsoft\Windows\Start Menu\Programs\StartUp\ActivityWatch.lnk")
$s.TargetPath = "${env:ProgramFiles(x86)}\ActivityWatch\aw-qt.exe"
$s.Save()
'@
  Run 'way-out-shortcut' 'powershell.exe' '-NoProfile -ExecutionPolicy Bypass -File C:\p\w.ps1' 'system'
}
Say "-- before"; Shortcuts
$S = '/VERYSILENT /ALLUSERS /NORESTART'
$n = $env:CASE
switch ($n) {
  'noallusers' { Run $n $setup '/VERYSILENT /NORESTART' 'system'; Get-Content "$out\$n.log" | Select-String 'Dest filename.*(aw-qt.exe|lnk)' | ForEach-Object { Say "   log: $($_.Line.Substring(24).Trim())" } }
  'errorbox'  {
    # a SYSTEM account without a Startup folder, as on the reporter's machine
    foreach ($h in 'HKU:\.DEFAULT','HKU:\S-1-5-18') { foreach ($k in 'User Shell Folders','Shell Folders') {
      if (-not (Get-PSDrive HKU -ErrorAction SilentlyContinue)) { New-PSDrive HKU Registry HKEY_USERS | Out-Null }
      Remove-ItemProperty "$h\Software\Microsoft\Windows\CurrentVersion\Explorer\$k" Startup -ErrorAction SilentlyContinue }
      New-ItemProperty "$h\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders" Startup -PropertyType ExpandString -Value 'Q:\gone\Startup' -Force | Out-Null }
    if ($env:APP -eq 'classic' -and $env:STATE -eq 'released') { Workaround } else { Run $n $setup $S 'system'; Clean 'system' } }
  'upgrade'   {
    gh release download $ver -R ActivityWatch/activitywatch -p "$pre-setup.exe" -D C:\p
    Run 'upgrade-old' "C:\p\$pre-setup.exe" $S 'system'; Run $n $setup $S 'system'; Clean 'system' }
  'reporter'  { Run $n $setup $S 'system'; Clean 'system' }
  'bobsway'   { Run $n $setup "$S /MERGETASKS=`"!StartMenuEntry`"" 'system'; Clean 'system' }
  'suppress'  { Run $n $setup "$S /SUPPRESSMSGBOXES" 'system'; Run "$n-again" $setup "$S /SUPPRESSMSGBOXES" 'system'; Clean 'system' }
  'admin'     { Run $n $setup $S 'me'; Clean 'me' }
  'oneperson' { Run $n $setup '/VERYSILENT /CURRENTUSER /NORESTART' 'me'; Clean 'me' }
}
Say '-- after uninstall'; Say "   installed: $((Uninst) -join '; ')"
