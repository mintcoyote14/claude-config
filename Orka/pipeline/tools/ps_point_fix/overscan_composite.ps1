# overscan_composite.ps1
# Builds the final overscan still WITHOUT resampling the original:
# canvas = original size x Overscan; the AI outpaint result is scaled to fill the canvas (only its margins are used);
# the original (with the PS-fixed crops) is placed on top 1:1 in the centre, with a feathered seam on all sides.
# -OffsetY N shifts the whole frame content up by N px (e.g. to lift products above the legal); rows pushed off the top are dropped.
# Run with Windows PowerShell 5.1.
param([Parameter(Mandatory=$true)][string]$Outpaint,[Parameter(Mandatory=$true)][string]$Original,[double]$Overscan=1.10,[int]$Feather=24,[int]$OffsetY=0,[Parameter(Mandatory=$true)][string]$Out)
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @"
using System; using System.Drawing; using System.Drawing.Imaging; using System.Runtime.InteropServices;
public static class OsComp {
  public static string Run(string outpaint, string original, double os, int f, int offY, string outPath) {
    using (var op = new Bitmap(outpaint)) using (var orig0 = new Bitmap(original)) {
      var orig = new Bitmap(orig0.Width, orig0.Height, PixelFormat.Format32bppArgb);
      using (var g0 = Graphics.FromImage(orig)) g0.DrawImage(orig0, 0, 0, orig0.Width, orig0.Height);
      int w = orig.Width, h = orig.Height;
      int W = (int)Math.Round(w * os), H = (int)Math.Round(h * os);
      int x = (W - w) / 2, y = (H - h) / 2 - offY;
      var dst = new Bitmap(W, H, PixelFormat.Format32bppArgb);
      using (var g = Graphics.FromImage(dst)) { g.InterpolationMode = System.Drawing.Drawing2D.InterpolationMode.HighQualityBicubic; g.DrawImage(op, 0, 0, W, H); }
      var dd = dst.LockBits(new Rectangle(0,0,W,H), ImageLockMode.ReadWrite, PixelFormat.Format32bppArgb);
      var od = orig.LockBits(new Rectangle(0,0,w,h), ImageLockMode.ReadOnly, PixelFormat.Format32bppArgb);
      byte[] a = new byte[W*H*4], b = new byte[w*h*4];
      Marshal.Copy(dd.Scan0, a, 0, a.Length); Marshal.Copy(od.Scan0, b, 0, b.Length);
      for (int yy = 0; yy < h; yy++) { if (yy + y < 0 || yy + y >= H) continue; for (int xx = 0; xx < w; xx++) {
        double t = Math.Min(Math.Min(xx, w - 1 - xx), Math.Min(yy, h - 1 - yy)) / (double)f;
        if (t > 1) t = 1;
        int i = ((yy + y) * W + (xx + x)) * 4, j = (yy * w + xx) * 4;
        for (int c = 0; c < 3; c++) a[i+c] = (byte)Math.Round(b[j+c]*t + a[i+c]*(1-t));
        a[i+3] = 255;
      } }
      Marshal.Copy(a, 0, dd.Scan0, a.Length);
      dst.UnlockBits(dd); orig.UnlockBits(od);
      dst.Save(outPath, ImageFormat.Png); dst.Dispose(); orig.Dispose();
      return "saved " + outPath + " " + W + "x" + H + ", original 1:1 at " + x + "," + y;
    }
  }
}
"@
[OsComp]::Run($Outpaint,$Original,$Overscan,$Feather,$OffsetY,$Out)
