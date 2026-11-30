// List square smart-object layers of a PSD (name, size, position) as JSON.
// ag-psd does not give smart-object pixels, so crops are cut from the PSD composite
// by these bounds (see extract_crops.ps1).
// Usage: node ps_list_smart_objects.js <psd>
const fs = require('fs');
const { readPsd } = require('ag-psd');

const psd = readPsd(fs.readFileSync(process.argv[2]), {
  skipLayerImageData: true, skipCompositeImageData: true, skipThumbnail: true,
});
const out = [];
(function walk(layers) {
  for (const l of layers || []) {
    const w = (l.right || 0) - (l.left || 0), h = (l.bottom || 0) - (l.top || 0);
    if (l.placedLayer && w > 0 && Math.abs(w - h) <= 2) {
      out.push({ name: l.name, x: l.left, y: l.top, w, h });
    }
    if (l.children) walk(l.children);
  }
})(psd.children);
console.log(JSON.stringify({ width: psd.width, height: psd.height, smartObjects: out }, null, 1));
