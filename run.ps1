# The released app with the newly packaged modules; what does the window watcher record?
$ErrorActionPreference = 'Continue'; mkdir out -Force | Out-Null
gh release download v0.14.6 -R ActivityWatch/activitywatch -p '*windows-x86_64.zip' -D z
7z x z/activitywatch-v0.14.6-windows-x86_64.zip -oC:\t -y | Out-Null; $a = 'C:\t\activitywatch'
if ($env:CASE -ne 'released') {
  7z x pk/pk.7z -oC:\pk -y | Out-Null
  if ($env:CASE -ne 'over-0.14.6') {   # a clean folder: nothing of the old Python modules stays
    mkdir C:\n | Out-Null; foreach ($m in 'aw-server-rust','aw-notify','aw-watcher-input') { Move-Item "$a\$m" C:\n }
    Remove-Item -Recurse -Force $a; mkdir $a | Out-Null; Move-Item C:\n\* $a
  }
  Copy-Item -Recurse -Force C:\pk\aw-qt\* $a
  foreach ($m in 'aw-server','aw-watcher-afk','aw-watcher-window') { mkdir "$a\$m" -Force | Out-Null; Copy-Item -Recurse -Force "C:\pk\$m\*" "$a\$m" }
}
if ($env:CASE -eq 'old-in-system32') {
  python -m pip install -q pywin32==306; python "$env:pythonLocation\Scripts\pywin32_postinstall.py" -install 2>&1 | Select-Object -First 3 | ForEach-Object { "@@ postinstall: $_" }
}
"@@ System32: " + ((Get-ChildItem C:\Windows\System32\pywintypes*.dll -EA 0 | ForEach-Object { "$($_.Name) $($_.VersionInfo.FileVersion)" }) -join ', ')
Add-Type -Namespace W -Name U -MemberDefinition '[DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow(); [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p); [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h); [DllImport("user32.dll")] public static extern void keybd_event(byte k, byte s, uint f, UIntPtr e);'
function Front($id) {   # bring the program's window to the front, say what is there
  for ($i=0; $i -lt 20 -and -not (Get-Process -Id $id -EA 0).MainWindowHandle; $i++) { Start-Sleep -Milliseconds 500 }
  [W.U]::keybd_event(0x12,0,0,[UIntPtr]::Zero); [W.U]::SetForegroundWindow((Get-Process -Id $id).MainWindowHandle) | Out-Null; [W.U]::keybd_event(0x12,0,2,[UIntPtr]::Zero)
  Start-Sleep 5; [uint32]$q = 0; [W.U]::GetWindowThreadProcessId([W.U]::GetForegroundWindow(), [ref]$q) | Out-Null
  $f = Get-Process -Id $q -EA 0; "@@ in front: $($f.Name) | $($f.MainWindowTitle)"
}
Start-Process "$a\aw-qt.exe" -WorkingDirectory C:\
for ($i=0; $i -lt 40; $i++) { Start-Sleep 1; try { $b = Invoke-RestMethod http://127.0.0.1:5600/api/0/buckets/ -TimeoutSec 3; if (@($b.PSObject.Properties).Count -ge 2) { break } } catch {} }
"note" | Set-Content C:\own-program.txt
$n = Start-Process notepad C:\own-program.txt -PassThru; Front $n.Id
$pw = 'Aw!' + [guid]::NewGuid().ToString('N').Substring(0,12); net user other $pw /add | Out-Null
$c = New-Object pscredential 'other', (ConvertTo-SecureString $pw -AsPlainText -Force)
$m = Start-Process C:\Windows\System32\charmap.exe -Credential $c -WorkingDirectory C:\ -PassThru; Front $m.Id   # refused to OpenProcess: the WMI way
"@@ running: " + ((Get-Process aw-* | Sort-Object Name | ForEach-Object Name) -join ', ')
foreach ($p in Get-Process aw-*) { $p.Modules | Where-Object ModuleName -match '^(pywintypes|pythoncom|vcruntime140|win32api|win32gui)' | ForEach-Object { "@@ loaded by $($p.Name): $($_.FileName) $($_.FileVersionInfo.FileVersion)" } }
foreach ($k in (Invoke-RestMethod http://127.0.0.1:5600/api/0/buckets/).PSObject.Properties.Name) { foreach ($e in (Invoke-RestMethod "http://127.0.0.1:5600/api/0/buckets/$k/events?limit=8")) { "@@ recorded $k`: $([math]::Round($e.duration,1)) s $($e.data | ConvertTo-Json -Compress)" } }
Get-ChildItem "$env:LOCALAPPDATA\activitywatch\activitywatch\Logs" -Recurse -Filter *.log | ForEach-Object { $f=$_; Get-Content $f | Select-String 'ERROR|Traceback|ImportError|WARNING' | Select-Object -First 6 | ForEach-Object { "@@ log $($f.Directory.Name): $_" } }
exit 0
