# The released app with the newly packaged modules; what does the window watcher record?
$ErrorActionPreference = 'Continue'; mkdir out -Force | Out-Null
gh release download v0.14.6 -R ActivityWatch/activitywatch -p '*windows-x86_64.zip' -D z
7z x z/activitywatch-v0.14.6-windows-x86_64.zip -oC:\t -y | Out-Null; $a = 'C:\t\activitywatch'
if ($env:CASE -ne 'released') {
  gh run download 53113383595 -R TimeToLearnAlice/aw-merge-check -n package -D pk; 7z x pk/pk.7z -oC:\pk -y | Out-Null; 7z x input/pk.7z -oC:\pk -y | Out-Null
  if ($env:CASE -ne 'over-0.14.6') {   # a clean folder: nothing of the old Python modules stays
    mkdir C:\n | Out-Null; foreach ($m in 'aw-server-rust','aw-notify') { Move-Item "$a\$m" C:\n }
    Remove-Item -Recurse -Force $a; mkdir $a | Out-Null; Move-Item C:\n\* $a
  }
  Copy-Item -Recurse -Force C:\pk\aw-qt\* $a
  foreach ($m in 'aw-server','aw-watcher-afk','aw-watcher-window','aw-watcher-input') { mkdir "$a\$m" -Force | Out-Null; Copy-Item -Recurse -Force "C:\pk\$m\*" "$a\$m" }
}
if ($env:CASE -eq 'old-in-system32') {
  python -m pip install -q pywin32==306; python "$env:pythonLocation\Scripts\pywin32_postinstall.py" -install 2>&1 | Select-Object -First 3 | ForEach-Object { "@@ postinstall: $_" }
}
"@@ System32: " + ((Get-ChildItem C:\Windows\System32\pywintypes*.dll -EA 0 | ForEach-Object { "$($_.Name) $($_.VersionInfo.FileVersion)" }) -join ', ')
Add-Type -Namespace W -Name U -MemberDefinition '[DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow(); [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p); [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c); [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, System.Text.StringBuilder s, int n); [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h); [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindow(string c, string t);'
function Title { $t = New-Object Text.StringBuilder 300; [W.U]::GetWindowText([W.U]::GetForegroundWindow(), $t, 300) | Out-Null; "$t" }
function Front($want) {   # minimise whatever is in front until the wanted window is
  for ($i=0; $i -lt 30 -and (Title) -notmatch $want; $i++) { if ($i -ge 4) { [W.U]::ShowWindow([W.U]::GetForegroundWindow(), 6) | Out-Null }; Start-Sleep -Milliseconds 500 }
  Start-Sleep 6; [uint32]$q = 0; [W.U]::GetWindowThreadProcessId([W.U]::GetForegroundWindow(), [ref]$q) | Out-Null
  "@@ in front: $((Get-Process -Id $q -EA 0).Name) | $(Title)"
}
# GitHub's account may open every process (SeDebugPrivilege = 20); drop that here, aw-qt inherits it
Add-Type -Namespace W -Name A -MemberDefinition '[DllImport("kernel32.dll")] public static extern IntPtr GetCurrentProcess(); [DllImport("advapi32.dll")] public static extern bool OpenProcessToken(IntPtr p, uint a, out IntPtr t); [DllImport("advapi32.dll")] public static extern bool AdjustTokenPrivileges(IntPtr t, bool d, int[] n, int l, IntPtr o, IntPtr r);'
$t = [IntPtr]::Zero; [W.A]::OpenProcessToken([W.A]::GetCurrentProcess(), 0x28, [ref]$t) | Out-Null; [W.A]::AdjustTokenPrivileges($t, $false, [int[]](1,20,0,4), 0, [IntPtr]::Zero, [IntPtr]::Zero) | Out-Null
$cfg = "$env:LOCALAPPDATA\activitywatch\activitywatch\aw-qt"; mkdir $cfg -Force | Out-Null
"[aw-qt]`nautostart_modules = [`"aw-server`", `"aw-watcher-afk`", `"aw-watcher-window`", `"aw-watcher-input`"]" | Set-Content "$cfg\aw-qt.toml" -Encoding ascii
Start-Process "$a\aw-qt.exe" -WorkingDirectory C:\
for ($i=0; $i -lt 40; $i++) { Start-Sleep 1; try { $b = Invoke-RestMethod http://127.0.0.1:5600/api/0/buckets/ -TimeoutSec 3; if (@($b.PSObject.Properties).Count -ge 3) { break } } catch {} }
"note" | Set-Content C:\own-program.txt
Start-Process notepad C:\own-program.txt; Front 'own-program'
Add-Type -Namespace W -Name I -MemberDefinition '[DllImport("user32.dll")] public static extern void keybd_event(byte k, byte s, uint f, IntPtr e); [DllImport("user32.dll")] public static extern void mouse_event(uint f, int x, int y, int d, IntPtr e);'
$z = [IntPtr]::Zero; Start-Sleep 3
1..40 | ForEach-Object { [W.I]::keybd_event(65, 30, 0, $z); [W.I]::keybd_event(65, 30, 2, $z); Start-Sleep -Milliseconds 30 }
1..10 | ForEach-Object { [W.I]::mouse_event(1, 7, 3, 0, $z); Start-Sleep -Milliseconds 30 }
1..6 | ForEach-Object { [W.I]::mouse_event(2, 0, 0, 0, $z); [W.I]::mouse_event(4, 0, 0, 0, $z); Start-Sleep -Milliseconds 30 }
1..5 | ForEach-Object { [W.I]::mouse_event(0x800, 0, 0, 120, $z); Start-Sleep -Milliseconds 30 }
"@@ sent: 40 keys, 10 moves of 7/3, 6 clicks, 5 wheel steps"; Start-Sleep 12
$k = (Invoke-RestMethod http://127.0.0.1:5600/api/0/buckets/).PSObject.Properties.Name | Where-Object { $_ -like 'aw-watcher-input*' }
$ev = if ($k) { Invoke-RestMethod "http://127.0.0.1:5600/api/0/buckets/$k/events?limit=100" }
"@@ TOTAL in '$k': " + (($ev.data | ForEach-Object { $_.PSObject.Properties } | Where-Object Name -ne 'seq' | Group-Object Name | ForEach-Object { "$($_.Name) $(($_.Group.Value | Measure-Object -Sum).Sum)" }) -join ', ')
"@@ running: " + ((Get-Process aw-* | Sort-Object Name | ForEach-Object Name) -join ', ')
foreach ($p in Get-Process aw-*) { $p.Modules | Where-Object ModuleName -match '^(pywintypes|pythoncom|vcruntime140|win32api|win32gui)' | ForEach-Object { "@@ loaded by $($p.Name): $($_.FileName) $($_.FileVersionInfo.FileVersion)" } }
foreach ($k in (Invoke-RestMethod http://127.0.0.1:5600/api/0/buckets/).PSObject.Properties.Name) { foreach ($e in (Invoke-RestMethod "http://127.0.0.1:5600/api/0/buckets/$k/events?limit=8")) { "@@ recorded $k`: $([math]::Round($e.duration,1)) s $($e.data | ConvertTo-Json -Compress)" } }
Get-ChildItem "$env:LOCALAPPDATA\activitywatch\activitywatch\Logs" -Recurse -Filter *.log | ForEach-Object { $f=$_; Get-Content $f | Select-String 'ERROR|Traceback|ImportError|WARNING' | Select-Object -First 6 | ForEach-Object { "@@ log $($f.Directory.Name): $_" } }
exit 0
