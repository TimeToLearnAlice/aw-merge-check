$ErrorActionPreference = 'Continue'
$out = "$PWD\out"; New-Item -ItemType Directory -Force $out, C:\p | Out-Null
function Say($t) { Write-Host "@@ $t"; Add-Content "$out\summary.txt" $t }
Add-Type @'
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices;
public class W {
  delegate bool P(IntPtr h, IntPtr l);
  [DllImport("user32")] static extern bool EnumWindows(P p, IntPtr l);
  [DllImport("user32")] static extern bool EnumChildWindows(IntPtr h, P p, IntPtr l);
  [DllImport("user32", CharSet=CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  static string T(IntPtr h) { var s = new StringBuilder(600); GetWindowText(h, s, 600); return s.ToString().Replace("\r"," ").Replace("\n"," "); }
  public static List<string> All() {
    var r = new List<string>();
    EnumWindows((h, l) => { if (IsWindowVisible(h)) { uint pid; GetWindowThreadProcessId(h, out pid); string n = "?"; try { n = System.Diagnostics.Process.GetProcessById((int)pid).ProcessName; } catch {}
      var c = new List<string>(); EnumChildWindows(h, (k, m) => { var t = T(k); if (t != "") c.Add(t); return true; }, IntPtr.Zero);
      r.Add(n + " | " + T(h) + " | " + string.Join(" / ", c)); } return true; }, IntPtr.Zero);
    return r; }
}
'@
function Boxes { @([W]::All() | Where-Object { $_ -match '^(aw-|activitywatch-|_unins)' }) }
function Shot($name) {
  Add-Type -AssemblyName System.Windows.Forms,System.Drawing
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $m = New-Object System.Drawing.Bitmap $b.Width,$b.Height
  [System.Drawing.Graphics]::FromImage($m).CopyFromScreen(0,0,0,0,$m.Size); $m.Save("$out\$name.png")
}
function Kill-AW { Get-Process aw-* -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2 }
function Procs { (Get-Process aw-* -ErrorAction SilentlyContinue | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join ' ' }
function Unzip($v) {
  if (-not (Test-Path "C:\p\$v")) {
    gh release download $v -R ActivityWatch/activitywatch -p "activitywatch-$v-windows-x86_64.zip" -D C:\p
    7z x "C:\p\activitywatch-$v-windows-x86_64.zip" "-oC:\p\$v" -y | Out-Null }
  "C:\p\$v\activitywatch"
}
function Setup($v) {
  $f = "C:\p\activitywatch-$v-windows-x86_64-setup.exe"
  if (-not (Test-Path $f)) { gh release download $v -R ActivityWatch/activitywatch -p "activitywatch-$v-windows-x86_64-setup.exe" -D C:\p }
  $f
}
function TryIt($label, $dir, [int]$sec = 14) {
  $p = Start-Process "$dir\aw-qt.exe" -PassThru; Start-Sleep $sec
  Say "$label : aw-qt $(if ($p.HasExited) { "ended with $($p.ExitCode)" } else { 'running' }); programs: $(Procs)"
  foreach ($b in Boxes) { Say "     window: $b" }
  Shot ($label -replace '[^A-Za-z0-9.-]','_'); Kill-AW
}
$c = $env:CASE -split '-'
switch ($c[0]) {
  'faults' {
    $v = $c[1]; $d = Unzip $v
    TryIt 'as released' $d
    Move-Item "$d\base_library.zip" "$d\b.off"; TryIt 'no base_library.zip' $d; Move-Item "$d\b.off" "$d\base_library.zip"
    $l = [IO.File]::Open("$d\base_library.zip", 'Open', 'Read', 'None'); TryIt 'base_library.zip held by another program' $d; $l.Close()
    foreach ($o in 'v0.11.0','v0.12.0','v0.12.2','v0.13.2') { if ($o -ne $v) {
      $od = Unzip $o; $m = "C:\p\mix-$o"; Copy-Item -Recurse $od $m; Copy-Item "$d\aw-qt.exe" "$m\aw-qt.exe" -Force
      TryIt "aw-qt.exe of $v in the files of $o" $m
      $m2 = "C:\p\mix2-$o"; Copy-Item -Recurse $d $m2; Copy-Item "$od\base_library.zip" "$m2\base_library.zip" -Force
      TryIt "$v with base_library.zip of $o" $m2 } }
    $env:PYTHONUTF8 = 'yes'; TryIt 'PYTHONUTF8=yes' $d; Remove-Item Env:PYTHONUTF8
    $env:PYTHONHOME = 'C:\nope'; $env:PYTHONPATH = 'C:\nope'; TryIt 'PYTHONHOME wrong' $d; Remove-Item Env:PYTHONHOME, Env:PYTHONPATH
  }
  'twice' {
    $d = Unzip $c[1]; $bad = 0; $n = 0
    $j = 1..([Environment]::ProcessorCount * 2) | ForEach-Object { Start-Process pwsh -ArgumentList '-NoProfile','-Command','while(1){}' -PassThru -WindowStyle Hidden }
    foreach ($r in 1..12) {
      $ps = 1..2 | ForEach-Object { Start-Process "$d\aw-qt.exe" -PassThru }; $n += 2; Start-Sleep 20
      $b = Boxes; Say "round $r : $(Procs)"; foreach ($x in $b) { Say "     window: $x"; if ($x -match 'embedded') { $bad++ } }
      if ($r -eq 1) { Shot 'twice' }; Kill-AW }
    Say "RESULT: $bad of $n starts showed the box"; $j | Stop-Process -Force
  }
  'hold' {
    # another program (a virus scanner, a backup) reads the files for some seconds at login
    $app, $which, $secs = $c[1], $c[2], [int]$c[3]
    if ($app -eq 'tauri') { gh release download v0.14.6 -R ActivityWatch/activitywatch -p 'activitywatch-tauri-v0.14.6-windows-x86_64.zip' -D C:\p; 7z x C:\p\activitywatch-tauri-v0.14.6-windows-x86_64.zip -oC:\p\t -y | Out-Null; $d = (Get-ChildItem C:\p\t -Directory)[0].FullName; $exe = "$d\aw-tauri.exe" } else { $d = Unzip 'v0.14.6'; $exe = "$d\aw-qt.exe" }
    $f = @(Get-ChildItem $d -Recurse -Filter base_library.zip | Where-Object { ($_.DirectoryName -ne $d) -or ($which -eq 'all') } | ForEach-Object FullName); Say "held for $secs s: $(($f | ForEach-Object { $_.Substring($d.Length) }) -join ', ')"
    $l = $f | ForEach-Object { [IO.File]::Open($_, 'Open', 'Read', 'None') }
    $t0 = Get-Date; Start-Process $exe; Start-Sleep $secs; $l | ForEach-Object { $_.Close() }
    foreach ($at in 2, 30, 75) { $w = $secs + $at - ((Get-Date) - $t0).TotalSeconds; if ($w -gt 0) { Start-Sleep $w }
      $b = try { $r = Invoke-RestMethod http://127.0.0.1:5600/api/0/buckets/ -TimeoutSec 5; ($r.PSObject.Properties | ForEach-Object { "$($_.Name -replace '_.*','') $([int]((Get-Date).ToUniversalTime() - ([datetime]$_.Value.last_updated).ToUniversalTime()).TotalSeconds)s ago" }) -join ', ' } catch { 'no server' }
      Say "RESULT $at s after the files are free: $(Procs) | $b"; foreach ($x in Boxes) { Say "     window: $x" }; Shot "after$at" }
  }
  'fix' {
    # the Tauri app of v0.14.6 with aw-tauri.exe built from the branch; watchers' files held for 40 s
    $wait = [int]$c[1]; $hold = [int]$c[2]; $d = 'C:\p\t\activitywatch'
    $f = @(Get-ChildItem $d -Recurse -Filter base_library.zip | ForEach-Object FullName); Say "held for $hold s: $($f.Count) files; next try after $wait s"
    $l = $f | ForEach-Object { [IO.File]::Open($_, 'Open', 'Read', 'None') }
    $t0 = Get-Date; Start-Process "$d\aw-tauri.exe"; Start-Sleep 28; Shot "gaveup"; Start-Sleep ($hold - 28); $l | ForEach-Object { $_.Close() }
    foreach ($at in ($hold + 5), ($hold + $wait + 10), ($hold + $wait + 85)) { $w = $at - ((Get-Date) - $t0).TotalSeconds; if ($w -gt 0) { Start-Sleep $w }
      $b = try { $r = Invoke-RestMethod http://127.0.0.1:5600/api/0/buckets/ -TimeoutSec 5; ($r.PSObject.Properties | ForEach-Object { "$($_.Name -replace '_.*','') last $($_.Value.metadata.end)" }) -join ', ' } catch { "no answer: $_" }
      Say "RESULT $at s after the start, now $((Get-Date).ToUniversalTime().ToString('HH:mm:ss')): $(Procs) | $b"; Shot "at$at" }
    Get-ChildItem "$env:LOCALAPPDATA\activitywatch" -Recurse -Filter *.log | ForEach-Object { Say "log $($_.Name)"; Get-Content $_.FullName | Select-String 'again|unexpectedly|Started module' | ForEach-Object { Say "   $($_.Line)" } }
  }
  'up' {
    $old, $new, $how = $c[1..3]
    Start-Process (Setup $old) -ArgumentList '/VERYSILENT /CURRENTUSER /NORESTART' -Wait
    $app = "$env:LOCALAPPDATA\Programs\ActivityWatch"; Say "installed $old : $(Test-Path "$app\aw-qt.exe")"
    Start-Process "$app\aw-qt.exe"; Start-Sleep 25; Say "running before: $(Procs)"
    $f = Setup $new; $x = if ($how -eq 'keep') { '/NOCLOSEAPPLICATIONS' } else { '' }
    $p = Start-Process $f -ArgumentList "/SILENT /CURRENTUSER /NORESTART $x /LOG=$out\new.log" -PassThru; $null = $p.Handle
    $seen = @(); foreach ($i in 1..60) { Start-Sleep 2; if ($p.HasExited) { break }
      foreach ($b in Boxes) { if ($b -notmatch 'Setup - ' -and $seen -notcontains $b) { $seen += $b; Say "after $(2*$i) s window: $b"; Shot "setup$($seen.Count)" } } }
    Say "setup $(if ($p.HasExited) { "ended with $($p.ExitCode)" } else { 'still there after 120 s' }); programs: $(Procs)"
    Get-Content "$out\new.log" | Select-String 'RestartManager|Message box|User chose|Shutting down|in use|DeleteFile|failed|Need to restart|Rolling' | Select-Object -First 40 | ForEach-Object { Say "   log: $($_.Line.Substring(24).Trim())" }
    Get-Process *setup* -ErrorAction SilentlyContinue | Stop-Process -Force; Kill-AW
    $z = Unzip $new; $o = Unzip $old; $t = @{ new = 0; old = 0; other = 0; missing = 0 }; $ex = @()
    Get-ChildItem $z -Recurse -File | ForEach-Object { $rel = $_.FullName.Substring($z.Length); $a = "$app$rel"
      $s = if (-not (Test-Path -LiteralPath $a)) { 'missing' } else { $h = (Get-FileHash -LiteralPath $a).Hash
        if ($h -eq (Get-FileHash -LiteralPath $_.FullName).Hash) { 'new' } elseif ((Test-Path -LiteralPath "$o$rel") -and $h -eq (Get-FileHash -LiteralPath "$o$rel").Hash) { 'old' } else { 'other' } }
      $t[$s]++; if ($s -ne 'new' -and $rel -match 'exe$|base_library|python39') { $ex += "$s $rel" } }
    Say "RESULT files: new $($t.new), old $($t.old), missing $($t.missing), other $($t.other)"; $ex | ForEach-Object { Say "     $_" }
    TryIt 'next login' $app 25
  }
}
exit 0
