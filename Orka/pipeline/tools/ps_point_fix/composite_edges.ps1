# Composite: AI outpaint gives only the margins; the original (scaled, text-fixed) image stays untouched in the centre.
# Feathered seam on the sides that face a margin (top/left/right), no feather on the bottom (it touches the frame edge).
param([string]$Outpaint,[string]$Red,[int]$X,[int]$Y,[int]$W,[int]$H,[int]$Feather,[string]$Out)
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @"
using System; using System.Drawing; using System.Drawing.Imaging; using System.Runtime.InteropServices;
public static class Comp {
  public static void Run(string outpaint, string red, int x, int y, int w, int h, int f, string outPath) {
    using (var op = new Bitmap(outpaint)) using (var rd = new Bitmap(red)) {
      int W = rd.Width, H = rd.Height;
      var dst = new Bitmap(W, H, PixelFormat.Format32bppArgb);
      using (var g = Graphics.FromImage(dst)) { g.InterpolationMode = System.Drawing.Drawing2D.InterpolationMode.HighQualityBicubic; g.DrawImage(op, 0, 0, W, H); }
      var r = new Rectangle(0,0,W,H);
      var dd = dst.LockBits(r, ImageLockMode.ReadWrite, PixelFormat.Format32bppArgb);
      var rs = rd.LockBits(r, ImageLockMode.ReadOnly, PixelFormat.Format32bppArgb);
      int n = W*H*4; byte[] a = new byte[n], b = new byte[n];
      Marshal.Copy(dd.Scan0, a, 0, n); Marshal.Copy(rs.Scan0, b, 0, n);
      for (int yy = y; yy < y + h && yy < H; yy++) for (int xx = x; xx < x + w && xx < W; xx++) {
        double t = 1.0;
        if (y > 0) t = Math.Min(t, (yy - y) / (double)f);
        if (x > 0) t = Math.Min(t, (xx - x) / (double)f);
        if (x + w < W) t = Math.Min(t, (x + w - 1 - xx) / (double)f);
        if (y + h < H) t = Math.Min(t, (y + h - 1 - yy) / (double)f);
        if (t > 1) t = 1; if (t < 0) t = 0;
        int i = (yy*W + xx)*4;
        for (int c = 0; c < 3; c++) a[i+c] = (byte)Math.Round(b[i+c]*t + a[i+c]*(1-t));
        a[i+3] = 255;
      }
      Marshal.Copy(a, 0, dd.Scan0, n);
      dst.UnlockBits(dd); rd.UnlockBits(rs);
      dst.Save(outPath, ImageFormat.Png); dst.Dispose();
    }
  }
}
"@
[Comp]::Run($Outpaint,$Red,$X,$Y,$W,$H,$Feather,$Out)
"saved $Out"
