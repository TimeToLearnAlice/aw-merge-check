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
    $l = Get-ChildItem $places[$k] -Filter '*.lnk' -ErrorAction SilentlyContinue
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
  foreach ($k in $places.Keys) { Remove-Item "$($places[$k])\*.lnk" -ErrorAction SilentlyContinue }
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

$n = $env:CASE
$ap = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\StartupApproved\StartupFolder'
$oldn = '(#MyAppName).lnk'; $newn = 'ActivityWatch.lnk'
$P = '/VERYSILENT /CURRENTUSER /NORESTART'
function Get-Old($v) {
  $f = "C:\p\activitywatch-$v-windows-x86_64-setup.exe"
  if (-not (Test-Path $f)) { gh release download $v -R ActivityWatch/activitywatch -p "activitywatch-$v-windows-x86_64-setup.exe" -D C:\p }
  $f
}
function Flags { foreach ($x in $oldn,$newn) { $v = (Get-ItemProperty $ap -ErrorAction SilentlyContinue).$x; Say "   flag $x = $(if ($v) { if ($v[0] % 2) { 'OFF' } else { 'on' } } else { '(none)' })" } }
function SetFlag($x, $off) {
  if (-not (Test-Path $ap)) { New-Item $ap -Force | Out-Null }
  $b = [byte[]](0,0,0,0,0,0,0,0,0,0,0,0); $b[0] = if ($off) { 3 } else { 2 }
  New-ItemProperty $ap -Name $x -PropertyType Binary -Value $b -Force | Out-Null
}
function WouldStart {
  $c = 0
  foreach ($x in $oldn,$newn) { $v = (Get-ItemProperty $ap -ErrorAction SilentlyContinue).$x
    if ((Test-Path -LiteralPath "$($places.user)\$x") -and -not ($v -and $v[0] % 2)) { $c++ } }
  Say "   RESULT $n : starts at login: $c time(s)"
}
function Login($name) {
  # what Explorer does at login: open everything in the Startup folder
  Get-Process aw-* -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2
  Get-ChildItem -LiteralPath $places.user -Filter '*.lnk' | ForEach-Object { Say "   opening $($_.Name)"; Start-Process explorer.exe "`"$($_.FullName)`""; Start-Sleep 4 }
  Start-Sleep 40
  $all = @(Get-CimInstance Win32_Process -Filter "Name='aw-qt.exe'"); $ids = $all.ProcessId
  Say "   RESULT $name : aw-qt running: $(@($all | Where-Object { $ids -notcontains $_.ParentProcessId }).Count) (watchers: $(@(Get-Process aw-watcher-window -ErrorAction SilentlyContinue).Count) window, servers: $(@(Get-Process aw-server -ErrorAction SilentlyContinue).Count))"
  Add-Type -AssemblyName System.Windows.Forms,System.Drawing
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $m = New-Object System.Drawing.Bitmap $b.Width,$b.Height
  [System.Drawing.Graphics]::FromImage($m).CopyFromScreen(0,0,0,0,$m.Size); $m.Save("$out\$name.png")
  Get-ChildItem "$env:LOCALAPPDATA\activitywatch\activitywatch\Logs\aw-qt" -ErrorAction SilentlyContinue | ForEach-Object { Say "   log file $($_.Name)"; Get-Content $_.FullName -Tail 4 | ForEach-Object { Say "      $_" } }
  Get-Process aw-* -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2
}
switch ($n) {
  'reporter' {
    Run 'v0.12.0' (Get-Old 'v0.12.0') $P 'me'
    Run 'v0.12.2' (Get-Old 'v0.12.2') $P 'me'; WouldStart; Login 'reporter-0.12.2'
  }
  'today' {
    Run 'v0.12.0' (Get-Old 'v0.12.0') $P 'me'; Run 'v0.13.2' (Get-Old 'v0.13.2') $P 'me'; WouldStart; Login 'today-0.13.2'
    Run 'v0.14.6' $setup $P 'me'; WouldStart; Login 'today-0.14.6'
    git clone -q https://github.com/ActivityWatch/aw-qt C:\p\awqt; git -C C:\p\awqt checkout -q d8c3b7c71240a70fdef5b00162eb47317f99b99e
    pip install -q aw-core 2>&1 | Select-Object -Last 1
    Set-Content C:\p\off.py "import sys,types,importlib.util as u`np=types.ModuleType('aw_qt'); p.__path__=[r'C:\p\awqt\aw_qt']; sys.modules['aw_qt']=p`nimport aw_qt.autostart as a`nprint('enabled', a.is_enabled()); a.disable(); print('after turning Start at login off: enabled', a.is_enabled())"
    python C:\p\off.py 2>&1 | ForEach-Object { Say "   $_" }; Shortcuts; WouldStart
  }
  'login' {
    Run 'v0.12.0' (Get-Old 'v0.12.0') $P 'me'; Run 'v0.13.2' (Get-Old 'v0.13.2') $P 'me'; WouldStart
    Run 'new' $setup $P 'me'; Flags; WouldStart; Login 'login-new'
    Run 'again' $setup $P 'me'; Flags; WouldStart
    Clean 'me'; Say '-- after uninstall'; Shortcuts
  }
  default {
    if ($n -ne 'fresh') { Run 'v0.12.0' (Get-Old 'v0.12.0') $P 'me' }
    if ($n -notin 'fresh' -and $n -notlike 'direct*') { Run 'v0.13.2' (Get-Old 'v0.13.2') $P 'me' }
    if ($n -in 'newoff','unticked') { SetFlag $newn $true; SetFlag $oldn $false }
    if ($n -in 'oldoff','direct-off') { SetFlag $oldn $true }
    if ($n -eq 'never') { SetFlag $oldn $true }
    if ($n -eq 'bothoff') { SetFlag $newn $true; SetFlag $oldn $true }
    Flags; WouldStart
    $x = if ($n -in 'unticked','direct-unticked') { "$P /MERGETASKS=`"!StartMenuEntry`"" } else { $P }
    Run 'new' $setup $x 'me'; Get-Content "$out\new.log" | Select-String 'old version|Defaulting to|exception' | ForEach-Object { Say "   log: $($_.Line.Substring(24).Trim())" }
    Flags; WouldStart; Shortcuts
    foreach ($d in Uninst) { Run "$n-uninstall" "$d\unins000.exe" '/VERYSILENT /NORESTART' 'me' }; Say "   RESULT $n : left after uninstall: $(@(Get-ChildItem $places.user -Filter '*.lnk').Count)"
  }
}
