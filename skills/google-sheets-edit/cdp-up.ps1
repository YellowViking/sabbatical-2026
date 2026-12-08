<#
.SYNOPSIS
  Windows counterpart of cdp-up.sh: start (or reuse) a SEPARATE, persistent, debuggable Chrome
  for agent work.

.DESCRIPTION
  It runs beside the everyday Chrome with its own user-data-dir, so agent tabs never open in
  the user's windows (user, 7 Dec 2026: "use a separate instance chrome so that it doesn't
  interfere with my current work"). Its sign-ins (Google, Booking, Hostelworld, airlines)
  persist in that profile: sign in once, not every run. Chrome 136+ ignores
  --remote-debugging-port on the default profile, which is another reason for the separate dir.

  Idempotent: if the instance is already up it is reused, never restarted.
  The chosen port is saved to <profile>\agent-port.txt, where pw.mjs reads it (Chrome writes
  DevToolsActivePort only when it picks the port itself).

.EXAMPLE
  powershell -File cdp-up.ps1                       # start or reuse
  powershell -File cdp-up.ps1 -Url https://www.google.com/maps
  powershell -File cdp-up.ps1 -Minimized            # keep the window out of the way
#>
param(
  [string[]]$Url = @(),
  [switch]$Minimized,
  [int]$Port = 9222,
  # Outside the repo: the profile holds live cookies.
  [string]$UserDataDir = (Join-Path $env:LOCALAPPDATA 'sabbatical-chrome-cdp')
)
$ErrorActionPreference = 'Stop'

function Test-Cdp([int]$p) {
  try { Invoke-RestMethod -Uri "http://127.0.0.1:$p/json/version" -TimeoutSec 2 | Out-Null; $true } catch { $false }
}
function Test-PortBusy([int]$p) {
  $c = New-Object System.Net.Sockets.TcpClient
  try { $c.Connect('127.0.0.1', $p); $true } catch { $false } finally { $c.Dispose() }
}

$portFile = Join-Path $UserDataDir 'agent-port.txt'
if (Test-Path $portFile) {
  $p = [int]((Get-Content $portFile -TotalCount 1).Trim())
  if (Test-Cdp $p) {
    Write-Output "reusing the agent Chrome on :$p (profile $UserDataDir)"
    foreach ($u in $Url) { Invoke-RestMethod -Method Put -Uri ("http://127.0.0.1:$p/json/new?" + [uri]::EscapeDataString($u)) | Out-Null }
    exit 0
  }
  Remove-Item $portFile -Force -ErrorAction SilentlyContinue
}

$chrome = @(
  "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
  "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
  "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $chrome) { throw 'Chrome not found' }

# The everyday Chrome may hold 9222 (chrome://inspect remote debugging); take the next free port.
while (Test-PortBusy $Port) { $Port++ }

New-Item -ItemType Directory -Force $UserDataDir | Out-Null
$chromeArgs = @(
  "--user-data-dir=`"$UserDataDir`"",
  "--remote-debugging-port=$Port",
  '--no-first-run',
  '--no-default-browser-check',
  # Keep scripts at full speed when the window is minimised or covered.
  '--disable-background-timer-throttling',
  '--disable-renderer-backgrounding',
  '--disable-backgrounding-occluded-windows'
)
$chromeArgs += $(if ($Url.Count) { $Url } else { 'about:blank' })
$style = if ($Minimized) { 'Minimized' } else { 'Normal' }
Start-Process -FilePath $chrome -ArgumentList $chromeArgs -WindowStyle $style | Out-Null

for ($i = 0; $i -lt 40 -and -not (Test-Cdp $Port); $i++) { Start-Sleep -Milliseconds 500 }
if (-not (Test-Cdp $Port)) { throw "Chrome did not expose :$Port" }
Set-Content -Path $portFile -Value $Port -Encoding ascii
Write-Output "agent Chrome up on :$Port (profile $UserDataDir)"
