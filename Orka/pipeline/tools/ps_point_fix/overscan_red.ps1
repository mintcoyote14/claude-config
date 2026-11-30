# overscan_red.ps1
# Makes an overscan canvas for video: the final frame is scaled down by 1/Overscan and centred
# on a canvas of the same size; the free margins on all four sides are filled with pure red
# for AI outpainting. After the video is generated, scale it up by Overscan (e.g. 110%) in AE
# to get the original framing back, with spare room to compensate camera drift.
# Run with Windows PowerShell 5.1 (System.Drawing).
param([Parameter(Mandatory=$true)][string]$In,[Parameter(Mandatory=$true)][string]$Out,[double]$Overscan=1.10)
Add-Type -AssemblyName System.Drawing
$img=[System.Drawing.Image]::FromFile($In)
$W=$img.Width; $H=$img.Height; $s=1.0/$Overscan
$nw=[int][math]::Round($W*$s); $nh=[int][math]::Round($H*$s); $nx=[int](($W-$nw)/2); $ny=[int](($H-$nh)/2)
$bmp=New-Object System.Drawing.Bitmap $W,$H
$g=[System.Drawing.Graphics]::FromImage($bmp)
$g.Clear([System.Drawing.Color]::FromArgb(255,255,0,0))
$g.InterpolationMode='HighQualityBicubic'; $g.PixelOffsetMode='HighQuality'
$g.DrawImage($img,$nx,$ny,$nw,$nh)
$bmp.Save($Out,[System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose(); $img.Dispose()
"overscan $Overscan -> image at $nx,$ny size ${nw}x$nh on ${W}x$H -> $Out"
