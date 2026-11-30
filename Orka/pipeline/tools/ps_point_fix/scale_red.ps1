Add-Type -AssemblyName System.Drawing
$src='X:\BiedronkaAITest_231450\vfx\shots\AP\source'
$out='C:\Users\a.popyk\AppData\Local\Temp\claude\9c888c795717402e\c40685fb-7133-489f-8bb1-4e8cccbb9161\scratchpad\outpaint'
New-Item -ItemType Directory -Force $out | Out-Null
# name, scale, pivotX (left edge of product group), pivotY (bottom of frame)
$jobs=@(@('meltie',0.92,130,1440),@('olej',0.89,750,1440))
foreach($j in $jobs){
  $img=[System.Drawing.Image]::FromFile("$src\V3_RANGE_$($j[0])_shelf_wizki_seedream_v1_PSfix.png")
  $W=$img.Width; $H=$img.Height; $s=$j[1]; $px=$j[2]; $py=$j[3]
  $bmp=New-Object System.Drawing.Bitmap $W,$H
  $g=[System.Drawing.Graphics]::FromImage($bmp)
  $g.Clear([System.Drawing.Color]::FromArgb(255,255,0,0))
  $g.InterpolationMode='HighQualityBicubic'; $g.PixelOffsetMode='HighQuality'
  $nx=[int]($px-$px*$s); $ny=[int]($py-$py*$s); $nw=[int]($W*$s); $nh=[int]($H*$s)
  $g.DrawImage($img,$nx,$ny,$nw,$nh)
  $f="$out\V3_RANGE_$($j[0])_PSfix_scaled$([int]($s*100))_red.png"
  $bmp.Save($f,[System.Drawing.Imaging.ImageFormat]::Png)
  "$($j[0]): scale $s, image at $nx,$ny size ${nw}x$nh, red: left $nx px, top $ny px, right $($W-$nx-$nw) px -> $f"
  $g.Dispose(); $bmp.Dispose(); $img.Dispose()
}
