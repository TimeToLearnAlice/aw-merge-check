# What Windows calls ActivityWatch's programs: released files as they are (before),
# or stamped with the script from the fix branch (after).
$ErrorActionPreference = 'Continue'
mkdir out, z | Out-Null
$name = if ($env:APP -eq 'tauri') { 'activitywatch-tauri-v0.14.6-windows-x86_64' } else { 'activitywatch-v0.14.6-windows-x86_64' }
gh release download v0.14.6 -R ActivityWatch/activitywatch -p "$name.zip" -D z
7z x "z/$name.zip" -oC:\t -y | Out-Null
if ($env:STATE -eq 'after') {
  python -m pip install -q pyinstaller
  python aw/scripts/package/windows-version-info.py C:\t\activitywatch 0.14.6
  "stamp exit $LASTEXITCODE"
}
"== what Windows reads from each file"
Get-ChildItem C:\t -Recurse -Filter aw-*.exe | ForEach-Object { $v = $_.VersionInfo; "{0,-24} | {1,-32} | {2} | {3}" -f $_.Name, $v.FileDescription, $v.ProductName, $v.FileVersion }
$main = if ($env:APP -eq 'tauri') { 'C:\t\activitywatch\aw-tauri.exe' } else { 'C:\t\activitywatch\aw-qt.exe' }
# The login item, as the installer (classic) or the app itself (Tauri) makes it
if ($env:APP -eq 'tauri') {
  Set-ItemProperty HKCU:\Software\Microsoft\Windows\CurrentVersion\Run -Name aw-tauri -Value "`"$main`""
} else {
  $l = (New-Object -ComObject WScript.Shell).CreateShortcut("$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup\ActivityWatch.lnk")
  $l.TargetPath = $main; $l.Save()
}
Start-Process $main
Start-Sleep 15
"== running programs"
Get-Process aw-* | Sort-Object Name | ForEach-Object { "{0,-22} | {1}" -f $_.Name, $_.Description }
try { "server: " + (Invoke-RestMethod http://127.0.0.1:5600/api/0/info -TimeoutSec 5 | ConvertTo-Json -Compress) } catch { "server: $_" }
try { "buckets: " + ((Invoke-RestMethod http://127.0.0.1:5600/api/0/buckets/ -TimeoutSec 5).PSObject.Properties.Name -join ', ') } catch { "buckets: $_" }
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
function shot($f) {
  $b = [System.Windows.Forms.SystemInformation]::VirtualScreen
  $i = New-Object Drawing.Bitmap $b.Width, $b.Height
  $g = [Drawing.Graphics]::FromImage($i)
  $g.CopyFromScreen($b.Location, [Drawing.Point]::Empty, $b.Size)
  $i.Save("$PWD\out\$f.png")
}
Start-Process taskmgr -ArgumentList '/0', '/startup'
Start-Sleep 7
shot startup
Start-Process ms-settings:startupapps
Start-Sleep 7
shot settings
exit 0
