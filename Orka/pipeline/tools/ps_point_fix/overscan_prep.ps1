# overscan_prep.ps1
# Step 1 of the overscan: from the still's transform in After Effects, compute the overscan canvas
# (comp area x Overscan at the still's own resolution), where the original sits 1:1 (same place as in AE),
# write the red-frame preview for the AI outpaint and the head of overscan_job.txt.
#
# Usage (PowerShell 5.1, needs System.Drawing):
#   powershell -File overscan_prep.ps1 -Original X:\...\still_PSfix.png -Scale 33.9 -PosX 918.6 -PosY 507.9 `
#       -OutDir C:\...\os4k -OutPsd X:\...\still_overscan110.psd [-AnchorX 2752 -AnchorY 1536] [-Overscan 1.1] [-PreviewW 5504]
#   Scale/Pos/Anchor = the still layer in AE (anchor defaults to the image centre).
# Then: send red_preview.jpg to the AI (NB image-edit 4K), save the results as op1.png, op2.png, ...
#   in OutDir, add OUTPAINT1..n (and optionally PLANSZA) to overscan_job.txt and run ps_build_overscan_psd.jsx.
param(
    [Parameter(Mandatory = $true)][string]$Original,
    [Parameter(Mandatory = $true)][double]$Scale,
    [Parameter(Mandatory = $true)][double]$PosX,
    [Parameter(Mandatory = $true)][double]$PosY,
    [Parameter(Mandatory = $true)][string]$OutDir,
    [Parameter(Mandatory = $true)][string]$OutPsd,
    [double]$AnchorX = -1, [double]$AnchorY = -1,
    [int]$CompW = 1920, [int]$CompH = 1080,
    [double]$Overscan = 1.1,
    [int]$PreviewW = 5504
)
Add-Type -AssemblyName System.Drawing
New-Item -ItemType Directory -Force $OutDir | Out-Null
$img = [System.Drawing.Image]::FromFile($Original)
$iw = $img.Width; $ih = $img.Height
if ($AnchorX -lt 0) { $AnchorX = $iw / 2 }
if ($AnchorY -lt 0) { $AnchorY = $ih / 2 }
$s = $Scale / 100.0
# canvas = comp area x Overscan, in still pixels
$canW = [math]::Round($CompW * $Overscan / $s); $canH = [math]::Round($CompH * $Overscan / $s)
# still top-left in comp px, then on the canvas (comp origin sits at the overscan margin)
$tlx = $PosX - $AnchorX * $s; $tly = $PosY - $AnchorY * $s
$mx = $CompW * ($Overscan - 1) / 2; $my = $CompH * ($Overscan - 1) / 2
$ox = [math]::Round(($tlx + $mx) / $s); $oy = [math]::Round(($tly + $my) / $s)
# red preview with the canvas aspect
$pw = $PreviewW; $ph = [math]::Round($PreviewW * $canH / $canW)
$k = $pw / $canW
$bmp = New-Object System.Drawing.Bitmap $pw, $ph
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.Clear([System.Drawing.Color]::FromArgb(255, 255, 0, 0))
$g.InterpolationMode = 'HighQualityBicubic'; $g.PixelOffsetMode = 'HighQuality'
$g.DrawImage($img, [single]($ox * $k), [single]($oy * $k), [single]($iw * $k), [single]($ih * $k))
$prev = Join-Path $OutDir 'red_preview.jpg'
$bmp.Save($prev, [System.Drawing.Imaging.ImageFormat]::Jpeg)
$g.Dispose(); $bmp.Dispose(); $img.Dispose()
$job = @(
    "CANVAS_W=$canW", "CANVAS_H=$canH", "ORIG_X=$ox", "ORIG_Y=$oy",
    "PREVIEW_W=$pw", "PREVIEW_H=$ph", "OVERSCAN=$Overscan",
    "ORIGINAL=$($Original -replace '\\','/')", "OUT_PSD=$($OutPsd -replace '\\','/')"
)
$jobFile = Join-Path $OutDir 'overscan_job_head.txt'
[IO.File]::WriteAllLines($jobFile, $job, (New-Object Text.UTF8Encoding $false))
"still ${iw}x$ih, AE scale $Scale %, top-left in comp $([math]::Round($tlx,2)),$([math]::Round($tly,2))"
"canvas ${canW}x$canH, original 1:1 at $ox,$oy; AE frame at $([math]::Round($canW/$Overscan/2*($Overscan-1),1)),$([math]::Round($canH/$Overscan/2*($Overscan-1),1))"
"preview ${pw}x$ph -> $prev"
"job head -> $jobFile (add OUTPAINT1..n, optional PLANSZA, copy to tools\ps_point_fix\overscan_job.txt)"
"In AE: overscan PNG at scale $Scale %, position $($CompW/2),$($CompH/2)."
