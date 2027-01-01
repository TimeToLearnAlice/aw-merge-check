# The released app, or aw-qt built from the branch with the released servers and watchers, unpacked into $env:DIR.
$ErrorActionPreference = 'Continue'
mkdir out, z | Out-Null
gh release download v0.14.6 -R ActivityWatch/activitywatch -p 'activitywatch-v0.14.6-windows-x86_64.zip' -D z
7z x z/activitywatch-v0.14.6-windows-x86_64.zip -oC:\t -y | Out-Null
if ($env:CASE -like 'fixed*') {
  Push-Location qt
  python -m pip install -q poetry; python -m poetry config virtualenvs.create false; python -m poetry install -q
  python -m PyInstaller --clean --noconfirm aw-qt.spec 2>&1 | Select-Object -Last 2
  Pop-Location
  Get-ChildItem C:\t\activitywatch -Directory -Filter aw-* | Where-Object Name -ne 'aw-qt' | ForEach-Object { Copy-Item -Recurse $_.FullName "qt\dist\aw-qt\$($_.Name)" -Force }
  Remove-Item -Recurse -Force C:\t\activitywatch; Move-Item qt\dist\aw-qt C:\t\activitywatch
}
[IO.Directory]::CreateDirectory($env:DIR) | Out-Null
[IO.Directory]::Move('C:\t\activitywatch', "$env:DIR\activitywatch")
$exe = "$env:DIR\activitywatch\aw-qt.exe"
"@@ $env:CASE  $exe  exists: $([IO.File]::Exists($exe))"
$i = New-Object Diagnostics.ProcessStartInfo $exe; $i.UseShellExecute = $false; $i.WorkingDirectory = 'C:\'
[Diagnostics.Process]::Start($i) | Out-Null
Start-Sleep 25
"@@ running: " + ((Get-Process aw-* | Sort-Object Name | ForEach-Object Name) -join ', ')
try { "@@ dashboard: " + (Invoke-WebRequest http://127.0.0.1:5600/ -TimeoutSec 5).StatusCode } catch { "@@ dashboard: $($_.Exception.Message)" }
try { "@@ buckets: " + ((Invoke-RestMethod http://127.0.0.1:5600/api/0/buckets/ -TimeoutSec 5).PSObject.Properties.Name -join ', ') } catch { "@@ buckets: none" }
Get-ChildItem "$env:LOCALAPPDATA\activitywatch\activitywatch\Logs\aw-qt" -Filter *.log | Get-Content | Select-String 'Found|not found|nonexistent|Starting|rror' | Select-Object -First 15 | ForEach-Object { "@@ log: $_" }
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$b = [System.Windows.Forms.SystemInformation]::VirtualScreen; $m = New-Object Drawing.Bitmap $b.Width, $b.Height
[Drawing.Graphics]::FromImage($m).CopyFromScreen($b.Location, [Drawing.Point]::Empty, $b.Size); $m.Save("$PWD\out\screen.png")
exit 0
