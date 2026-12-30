# Installs everything the 2-5d-skill needs on Windows 11. Usage: .\video\install.ps1
$ErrorActionPreference = 'Stop'

function Install-IfMissing($Name, $Id, [scriptblock]$Test) {
    if (& $Test) { Write-Host "ok       $Name"; return }
    Write-Host "install  $Name ($Id)"
    winget install --id $Id -e --accept-source-agreements --accept-package-agreements
    if ($LASTEXITCODE -ne 0) { throw "winget could not install $Name" }
}

Install-IfMissing 'Python 3.13' 'Python.Python.3.13' { (Get-Command py -ErrorAction SilentlyContinue) -and ((py -0p 2>$null) -match '3\.13') }
Install-IfMissing 'FFmpeg' 'Gyan.FFmpeg' { Get-Command ffmpeg -ErrorAction SilentlyContinue }
Install-IfMissing 'Blender 5' 'BlenderFoundation.Blender' { Test-Path 'C:\Program Files\Blender Foundation\Blender 5*\blender.exe' }

# Pick up the PATH written by the installers
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')

$skills = Join-Path $HOME '.claude\skills'
New-Item -ItemType Directory -Force $skills | Out-Null
Copy-Item (Join-Path $PSScriptRoot 'skill\2-5d-skill') $skills -Recurse -Force

$short = Join-Path $skills '2-5d-skill\scripts\short.py'
py -3.13 $short setup --install   # engine by paullabs (18 MB) + its Python environment
if ($LASTEXITCODE -ne 0) { throw 'Engine setup failed' }
& "$HOME\.2-5d-skill\venv\Scripts\python.exe" $short check
Write-Host "`nRestart Claude Code, then open it in a short path such as C:\shorts"
