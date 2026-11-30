# overscan_fit.ps1
# Step 3 of the overscan: measure where the original really sits inside the AI outpaint
# (overscan_align.js) and write MATCH_X/MATCH_Y/MATCH_W into overscan_job.txt, so that
# ps_build_overscan_psd.jsx fits the original onto the outpaint exactly (Artem, 2026-11-13).
# Usage: powershell -File overscan_fit.ps1 [-Job <path to overscan_job.txt>]
#   The job must already have CANVAS_W, ORIG_X, ORIG_Y, PREVIEW_W, PREVIEW_H, ORIGINAL and OUTPAINT (or OUTPAINT1).
param([string]$Job = (Join-Path $PSScriptRoot 'overscan_job.txt'))
$lines = [IO.File]::ReadAllLines($Job) | Where-Object { $_ -notmatch '^MATCH_' }
$kv = @{}; foreach ($l in $lines) { $i = $l.IndexOf('='); if ($i -gt 0) { $kv[$l.Substring(0, $i).TrimStart([char]0xFEFF)] = $l.Substring($i + 1) } }
$op = if ($kv.OUTPAINT) { $kv.OUTPAINT } else { $kv.OUTPAINT1 }
Add-Type -AssemblyName System.Drawing
$im = [System.Drawing.Image]::FromFile($op); $aw = $im.Width; $ah = $im.Height; $im.Dispose()
$pw = [double]$kv.PREVIEW_W; $ph = [double]$kv.PREVIEW_H; $k = $pw / [double]$kv.CANVAS_W
$im = [System.Drawing.Image]::FromFile($kv.ORIGINAL); $ow = $im.Width; $im.Dispose()
# first guess: computed placement, minus the AI's centred crop
$ex = [double]$kv.ORIG_X * $k - ($pw - $aw) / 2; $ey = [double]$kv.ORIG_Y * $k - ($ph - $ah) / 2; $ew = $ow * $k
$r = node (Join-Path $PSScriptRoot 'overscan_align.js') $kv.ORIGINAL $op $ex $ey $ew | ConvertFrom-Json
"guess {0:N1},{1:N1} w {2:N1} -> measured {3},{4} w {5} (err {6})" -f $ex, $ey, $ew, $r.x, $r.y, $r.w, $r.err
$lines += @("MATCH_X=$($r.x)", "MATCH_Y=$($r.y)", "MATCH_W=$($r.w)")
[IO.File]::WriteAllLines($Job, $lines, (New-Object Text.UTF8Encoding $false))
"written to $Job"
