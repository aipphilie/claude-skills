# Creates an isolated Pillow environment. FFmpeg and Rhubarb are external binaries.
$ErrorActionPreference = 'Stop'
$skillRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$venvPython = Join-Path $skillRoot '.venv\Scripts\python.exe'

if (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 -m venv (Join-Path $skillRoot '.venv')
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    & python -m venv (Join-Path $skillRoot '.venv')
} else {
    throw 'Python not found. Install Python 3.10+ from https://www.python.org/downloads/'
}
if ($LASTEXITCODE -ne 0) { throw 'Could not create Python venv' }

& $venvPython -m pip install -r (Join-Path $skillRoot 'requirements.txt')
if ($LASTEXITCODE -ne 0) { throw 'Pillow installation failed' }

if (Get-Command ffmpeg -ErrorAction SilentlyContinue) {
    Write-Host 'FFmpeg: available'
} else {
    Write-Warning 'FFmpeg not found in PATH. Download an official build from https://ffmpeg.org/download.html'
}
if (Get-Command rhubarb -ErrorAction SilentlyContinue) {
    Write-Host 'Rhubarb: available (phonetic Russian lip sync supported)'
} else {
    Write-Host 'Rhubarb not installed: amplitude-based lip sync will work. Optional: https://github.com/DanielSWolf/rhubarb-lip-sync/releases'
}
Write-Host "Python environment ready: $venvPython"
