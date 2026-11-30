# extract_crops.ps1
# Cuts the square smart-object crops (01, 02, ...) out of a PSD into PNG files.
# Reads layer bounds with ps_list_smart_objects.js, renders the PSD composite with ffmpeg
# and crops it by those bounds. The PSD is copied locally first and never modified.
# Usage: .\extract_crops.ps1 -Psd "X:\...\file.psd" -OutDir "C:\...\crops" [-Prefix MELTIE]
param(
    [Parameter(Mandatory=$true)][string]$Psd,
    [Parameter(Mandatory=$true)][string]$OutDir,
    [string]$Prefix = 'CROP'
)
$tool = Split-Path -Parent $MyInvocation.MyCommand.Path
$ff = 'C:\Program Files\FFmpeg\bin\ffmpeg.exe'
New-Item -ItemType Directory -Force $OutDir | Out-Null
$local = Join-Path $env:TEMP ('psd_' + [IO.Path]::GetFileName($Psd))
Copy-Item -LiteralPath $Psd $local -Force
$info = node (Join-Path $tool 'ps_list_smart_objects.js') $local | ConvertFrom-Json
$comp = Join-Path $env:TEMP 'psd_composite.png'
& $ff -v error -y -i $local -frames:v 1 $comp
foreach ($s in $info.smartObjects) {
    $out = Join-Path $OutDir ("{0}_{1}.png" -f $Prefix, $s.name)
    if (Test-Path $out) { "EXISTS $out"; continue }
    & $ff -v error -y -i $comp -vf ("crop={0}:{1}:{2}:{3}" -f $s.w, $s.h, $s.x, $s.y) $out
    "{0}: {1}x{2} @ {3},{4} -> {5}" -f $s.name, $s.w, $s.h, $s.x, $s.y, $out
}
Remove-Item $local, $comp -ErrorAction SilentlyContinue
