# aw-qt with aw-server-rust on Windows: does the tray use the settings the server reads?
#  port:   port = 5601 where the server reads it
#  key:    an API key where the server reads it
#  folder: port = 5601 in the empty aw-server-rust folder that "Open config folder" shows
$ErrorActionPreference = 'Continue'
mkdir out, z -Force | Out-Null
$tauri = $env:CASE -match 'tauri'
$name = if ($tauri) { 'activitywatch-tauri-v0.14.6-windows-x86_64' } else { 'activitywatch-v0.14.6-windows-x86_64' }
gh release download v0.14.6 -R ActivityWatch/activitywatch -p "$name.zip" -D z
7z x "z/$name.zip" -oC:\t -y | Out-Null
$app = 'C:\t\activitywatch'
$L = $env:LOCALAPPDATA
$server = "$L\activitywatch\aw-server-rust\config.toml"
$tray = "$L\activitywatch\activitywatch\aw-server-rust\config.toml"
function put($f, $t) { New-Item (Split-Path $f) -ItemType Directory -Force | Out-Null; [IO.File]::WriteAllText($f, $t) }
put "$L\activitywatch\activitywatch\aw-qt\aw-qt.toml" "[aw-qt]`nautostart_modules = [`"aw-server-rust`", `"aw-watcher-afk`", `"aw-watcher-window`"]`n"
if ($env:CASE -eq 'port') { put $server "port = 5601`n" }
if ($env:CASE -match 'key') { put $server "[auth]`napi_key = `"probe-key-123`"`n" }
if ($env:CASE -match 'both') { put $tray "[auth]`napi_key = `"probe-key-123`"`n" }
if ($env:CASE -eq 'folder') { put $tray "port = 5601`n" }

New-Item HKLM:\SOFTWARE\Policies\Microsoft\Edge -Force | Out-Null
Set-ItemProperty HKLM:\SOFTWARE\Policies\Microsoft\Edge -Name HideFirstRunExperience -Value 1 -Type DWord
Add-Type -AssemblyName System.Windows.Forms, System.Drawing, UIAutomationClient, UIAutomationTypes
Add-Type @'
using System; using System.Text; using System.Runtime.InteropServices; using System.Collections.Generic;
public static class W {
  delegate bool P(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumWindows(P p, IntPtr l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, uint m, IntPtr w, IntPtr l);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint x, uint y, uint d, UIntPtr e);
  public static List<string> All() { var r = new List<string>(); EnumWindows((h,l)=>{ var s=new StringBuilder(256); GetClassName(h,s,256); uint p; GetWindowThreadProcessId(h,out p); r.Add(h.ToInt64()+"|"+s+"|"+p); return true; }, IntPtr.Zero); return r; }
}
'@
function shot($f) {
  $b = [System.Windows.Forms.SystemInformation]::VirtualScreen
  $i = New-Object Drawing.Bitmap $b.Width, $b.Height
  $g = [Drawing.Graphics]::FromImage($i); $g.CopyFromScreen($b.Location, [Drawing.Point]::Empty, $b.Size)
  $i.Save("$PWD\out\$f.png")
}
if ($env:STATE -eq 'after') {
  # aw-qt, the client and a watcher from the fix branches; the server stays the released one
  python -m venv C:\v
  C:\v\Scripts\python.exe -m pip install -q "git+https://github.com/TimeToLearnAlice/aw-qt@fix/windows-rust-config-dir" "git+https://github.com/TimeToLearnAlice/aw-client@fix/windows-rust-config-dir" "git+https://github.com/ActivityWatch/aw-watcher-afk" PyQt6==6.5.3 PyQt6-Qt6==6.5.3 2>&1 | Select-Object -Last 5
  $m = Get-ChildItem $app -Recurse -Directory -Filter media | Select-Object -First 1
  Copy-Item $m.FullName C:\v\Lib\site-packages\media -Recurse; "icons from $($m.FullName): $((Get-ChildItem C:\v\Lib\site-packages\media\logo).Name -join ', ')"
}
if ($tauri) {
  if ($env:STATE -eq 'after') { Get-ChildItem $app -Recurse -Filter 'aw-watcher-*.exe' | Rename-Item -NewName { $_.Name + '.off' } }
  Start-Process "$app\aw-tauri.exe"
  if ($env:STATE -eq 'after') { Start-Sleep 5; Start-Process C:\v\Scripts\aw-watcher-afk.exe }
} elseif ($env:STATE -eq 'after') {
  $env:PATH = "C:\v\Scripts;$app\aw-server-rust;$env:PATH"
  Start-Process C:\v\Scripts\aw-qt.exe -RedirectStandardError out\aw-qt.err
} else { Start-Process "$app\aw-qt.exe" }
Start-Sleep 25
"== running"; Get-Process aw-* | Sort-Object Name | ForEach-Object { $_.Name }
"== listening"
Get-NetTCPConnection -State Listen | Where-Object { $_.LocalPort -in 5600, 5601 } | ForEach-Object { "{0}:{1} {2}" -f $_.LocalAddress, $_.LocalPort, (Get-Process -Id $_.OwningProcess).Name }
"== what the server has, asked with the key"
foreach ($p in 5600, 5601) { try { $j = Invoke-RestMethod "http://127.0.0.1:$p/api/0/buckets/" -Headers @{ Authorization = 'Bearer probe-key-123' } -TimeoutSec 5; "${p}: " + ($j.PSObject.Properties.Name -join ', '); foreach ($b in $j.PSObject.Properties.Name) { $e = Invoke-RestMethod "http://127.0.0.1:$p/api/0/buckets/$b/events?limit=1" -Headers @{ Authorization = 'Bearer probe-key-123' }; "  $b newest: " + ($e | ConvertTo-Json -Compress -Depth 5) } } catch { "${p}: $_" } }
"== watcher logs"
Get-ChildItem "$L\activitywatch" -Recurse -Filter '*watcher*.log' | ForEach-Object { "-- " + $_.FullName.Replace($L, '%LOCALAPPDATA%'); Get-Content $_.FullName | Select-Object -Last 8 }
"== settings files"
Get-ChildItem "$L\activitywatch" -Recurse | Where-Object { $_.FullName -match 'toml|aw-server-rust$' } | ForEach-Object { $_.FullName.Replace($L, '%LOCALAPPDATA%') }
shot started
$wins = [W]::All(); $t = $wins | Where-Object { $_ -match 'TrayIconMessageWindow' }
"== tray windows: $t"
if (-not $t) { $ids = (Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'aw-qt|aw_qt' }).ProcessId; "aw-qt's windows: " + (($wins | Where-Object { $_.Split('|')[2] -in $ids }) -join ', ') }
function urls { Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match '127\.0\.0\.1:56|localhost:56' -and $_.Name -match 'edge|chrome|firefox|iexplore' } | ForEach-Object { [regex]::Match($_.CommandLine, 'http://\S+').Value } | Sort-Object -Unique }
if ($t -and -not $tauri) {
  $h = [IntPtr][int64](@($t)[0].Split('|')[0])
  # what a double click on the tray icon sends: "Open Dashboard"
  [W]::PostMessage($h, 0x8065, [IntPtr]::Zero, [IntPtr]0x0203) | Out-Null
  Start-Sleep 20
  "== address the tray opened: $(urls)"
  shot dashboard
  Get-Process msedge, chrome, firefox -ErrorAction SilentlyContinue | Stop-Process -Force
  Start-Sleep 2
  # right click, then the entry "Open config folder"
  [W]::SetCursorPos(500, 200) | Out-Null
  [W]::PostMessage($h, 0x8065, [IntPtr]((200 -shl 16) + 500), [IntPtr]0x007B) | Out-Null
  Start-Sleep 3; shot menu
  $c = New-Object Windows.Automation.PropertyCondition([Windows.Automation.AutomationElement]::NameProperty, 'Open config folder')
  $e = [Windows.Automation.AutomationElement]::RootElement.FindFirst('Descendants', $c)
  if ($e) {
    $r = $e.Current.BoundingRectangle; [W]::SetCursorPos($r.X + 20, $r.Y + $r.Height / 2) | Out-Null; Start-Sleep 1
    [W]::mouse_event(2, 0, 0, 0, [UIntPtr]::Zero); [W]::mouse_event(4, 0, 0, 0, [UIntPtr]::Zero); Start-Sleep 6; shot folder
    $s = New-Object -ComObject Shell.Application
    "== folder opened: " + (($s.Windows() | ForEach-Object { $_.LocationURL }) -join ', ')
  } else { "== no menu entry found" }
}
"== aw-qt log"
Get-ChildItem "$L\activitywatch\activitywatch\Logs\aw-qt" -File -ErrorAction SilentlyContinue | ForEach-Object { Get-Content $_.FullName } | Select-Object -First 60
if (Test-Path out\aw-qt.err) { "== stderr"; Get-Content out\aw-qt.err | Select-Object -First 60 }
exit 0
