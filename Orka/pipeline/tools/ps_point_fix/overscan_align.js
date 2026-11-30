// overscan_align.js
// Finds where the original photo sits INSIDE an AI outpaint (scale + offset), by image matching,
// so the outpaint can be placed under the original with continuous edges.
// Usage: node overscan_align.js <original.png> <outpaint.png> <expX> <expY> <expW>
//   exp* = expected rect of the original inside the outpaint, in outpaint pixels (a first guess).
// Prints JSON {x, y, w, h, scale, err}: the original's rect inside the outpaint (outpaint pixels).
// Needs ffmpeg (C:\Program Files\FFmpeg\bin\ffmpeg.exe).
const { execFileSync } = require('child_process');
const FF = 'C:\\Program Files\\FFmpeg\\bin\\ffmpeg.exe';
function probe(p) {
  const out = execFileSync(FF, ['-hide_banner', '-i', p], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }).toString();
  return out;
}
function size(p) {
  let txt = '';
  try { execFileSync(FF, ['-hide_banner', '-i', p], { stdio: ['ignore', 'pipe', 'pipe'] }); } catch (e) { txt = e.stderr.toString(); }
  const m = txt.match(/, (\d+)x(\d+)/);
  return [+m[1], +m[2]];
}
function gray(p, w, h) {
  return execFileSync(FF, ['-v', 'error', '-i', p, '-vf', `scale=${w}:${h}:flags=area,format=gray`, '-f', 'rawvideo', '-'], { maxBuffer: 1 << 30 });
}
const [orig, op, ex, ey, ew] = process.argv.slice(2);
const [ow, oh] = size(orig), [pw, ph] = size(op);
const expX = +ex, expY = +ey, expW = +ew;

function search(div, sRange, sStep, dRange, cx, cy, cs) {
  const PW = Math.round(pw / div), PH = Math.round(ph / div);
  const P = gray(op, PW, PH);
  const OW = Math.round(ow / div), OH = Math.round(oh / div);
  const O = gray(orig, OW, OH);
  // sample points in the original (skip the outer 3 % to avoid its own edge)
  const pts = [];
  const N = 140, M = 80;
  for (let j = 0; j < M; j++) for (let i = 0; i < N; i++) {
    const u = 0.03 + 0.94 * i / (N - 1), v = 0.03 + 0.94 * j / (M - 1);
    const ox = Math.floor(u * (OW - 1)), oy = Math.floor(v * (OH - 1));
    pts.push([u, v, O[oy * OW + ox]]);
  }
  let best = null;
  for (let s = cs - sRange; s <= cs + sRange + 1e-9; s += sStep) {
    const w = s * PW, h = w * oh / ow;
    for (let dy = -dRange; dy <= dRange; dy++) for (let dx = -dRange; dx <= dRange; dx++) {
      const x0 = cx / div + dx - (w - cs * PW) / 2, y0 = cy / div + dy - (h - cs * PW * oh / ow) / 2;
      let e = 0, n = 0;
      for (const [u, v, g] of pts) {
        const X = x0 + u * w, Y = y0 + v * h;
        const xi = X | 0, yi = Y | 0;
        if (xi < 0 || yi < 0 || xi >= PW - 1 || yi >= PH - 1) continue;
        const fx = X - xi, fy = Y - yi, k = yi * PW + xi;
        const val = (P[k] * (1 - fx) + P[k + 1] * fx) * (1 - fy) + (P[k + PW] * (1 - fx) + P[k + PW + 1] * fx) * fy;
        const d = val - g; e += d * d; n++;
      }
      e /= Math.max(n, 1);
      if (!best || e < best.e) best = { e, x: x0 * div, y: y0 * div, w: w * div, s };
    }
  }
  return best;
}
// stage 1: coarse, 1/8 res; s = width of the original inside the outpaint as a fraction of the outpaint width
const s0 = expW / pw;
const b1 = search(8, 0.03 * s0, 0.002 * s0, 12, expX + expW / 2 - expW / 2, expY, s0);
// stage 2: fine, 1/2 res around stage 1
const b2 = search(2, 0.003 * s0, 0.0005 * s0, 6, b1.x + (b1.w - b1.s * pw) / 2, b1.y + (b1.w * oh / ow - b1.s * pw * oh / ow) / 2, b1.s);
const w = b2.w, h = w * oh / ow;
console.log(JSON.stringify({ x: +b2.x.toFixed(2), y: +b2.y.toFixed(2), w: +w.toFixed(2), h: +h.toFixed(2), scaleOrigToOutpaint: +(w / ow).toFixed(5), err: +b2.e.toFixed(1), coarseErr: +b1.e.toFixed(1) }));
