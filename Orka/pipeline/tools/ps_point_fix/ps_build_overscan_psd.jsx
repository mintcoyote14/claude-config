// ps_build_overscan_psd.jsx
// Builds the overscan PSD for Artem. ONLY TWO LAYERS (Artem, 2026-11-13):
//   1. the AI outpaint over the whole canvas (bottom),
//   2. the fixed 4K original on top, 1:1.
// No extra layers, no filler, no plansza, no variants. Artem masks the seams by hand.
//
// The AI returns its own aspect (e.g. 5504x3072 from a 5504x3097 red preview): it CROPS the preview
// centred, it does not squash it. So the outpaint is scaled UNIFORMLY (canvas / preview) and the
// canvas becomes exactly the outpaint size; the original moves by the same crop, so the seams match.
// The crop is symmetric, so in AE the overscan stays at the same scale and at the comp centre.
//
// Reads overscan_job.txt next to this script (key=value lines):
//   CANVAS_W, CANVAS_H, ORIG_X, ORIG_Y, PREVIEW_W, PREVIEW_H, OUTPAINT (or OUTPAINT1), ORIGINAL, OUT_PSD
//   (overscan_prep.ps1 writes everything except OUTPAINT.)
// Writes overscan_log.txt next to this script. Never overwrites an existing PSD.
#target photoshop

var here = new File($.fileName).parent;
var log = new File(here + "/overscan_log.txt");
log.encoding = "UTF-8"; log.open("w");
function L(s) { log.writeln(s); }

function readJob() {
    var f = new File(here + "/overscan_job.txt"); f.encoding = "UTF-8"; f.open("r");
    var job = {};
    while (!f.eof) {
        var line = f.readln().replace(/^﻿/, "");
        var i = line.indexOf("=");
        if (i > 0) job[line.substring(0, i)] = line.substring(i + 1);
    }
    f.close();
    return job;
}

var oldUnits = app.preferences.rulerUnits;
app.preferences.rulerUnits = Units.PIXELS;
app.displayDialogs = DialogModes.NO;
try {
    var job = readJob();
    var CW = parseInt(job.CANVAS_W, 10), CH = parseInt(job.CANVAS_H, 10);
    var ox = parseInt(job.ORIG_X, 10), oy = parseInt(job.ORIG_Y, 10);
    var pw = parseInt(job.PREVIEW_W, 10), ph = parseInt(job.PREVIEW_H, 10);
    var opPath = job.OUTPAINT || job.OUTPAINT1;
    if (!pw || !ph || !opPath) throw new Error("PREVIEW_W/PREVIEW_H/OUTPAINT missing in overscan_job.txt");
    var out = new File(job.OUT_PSD);
    if (out.exists) throw new Error("target exists, not overwritten: " + out.fsName);

    // outpaint: uniform scale, canvas = its size
    var d = app.open(new File(opPath));
    var aw = d.width.as("px"), ah = d.height.as("px");
    var s = CW / pw;
    var cropX = (pw - aw) / 2 * s, cropY = (ph - ah) / 2 * s;      // what the AI cut away, in canvas px
    // MATCH_X/Y/W (from overscan_fit.ps1 -> overscan_align.js) = where the original really sits inside
    // the outpaint (outpaint px). If present, the outpaint is scaled so that the original fits 1:1 exactly.
    var origW = 0;
    if (job.MATCH_W) {
        var mx = parseFloat(job.MATCH_X), my = parseFloat(job.MATCH_Y), mw = parseFloat(job.MATCH_W);
        var ow0 = app.open(new File(job.ORIGINAL)); origW = ow0.width.as("px"); ow0.close(SaveOptions.DONOTSAVECHANGES);
        s = origW / mw;
        cropX = 0; cropY = 0; ox = mx * s; oy = my * s;               // original placed exactly where it matches
        L("fitted by measurement: outpaint scale " + s.toFixed(5) + ", original at " + ox.toFixed(1) + "," + oy.toFixed(1));
    }
    var W = Math.round(aw * s), H = Math.round(ah * s);
    app.activeDocument = d;            // the MATCH block opened another file; copy must come from the outpaint
    d.resizeImage(UnitValue(W, "px"), UnitValue(H, "px"), null, ResampleMethod.BICUBIC);
    d.selection.selectAll(); d.selection.copy(); d.close(SaveOptions.DONOTSAVECHANGES);

    var doc = app.documents.add(W, H, 72, "overscan", NewDocumentMode.RGB, DocumentFill.TRANSPARENT);
    var empty = doc.activeLayer;
    doc.paste();
    var a = doc.activeLayer; a.name = "outpaint (AI)";
    var b = a.bounds; a.translate(-b[0].as("px"), -b[1].as("px"));
    L("outpaint AI " + aw + "x" + ah + " -> canvas " + W + "x" + H + " (planned " + CW + "x" + CH + ", AI crop " + cropX.toFixed(1) + "," + cropY.toFixed(1) + ")");

    // original on top, 1:1, shifted by the same crop
    var o = app.open(new File(job.ORIGINAL));
    o.selection.selectAll(); o.selection.copy(); o.close(SaveOptions.DONOTSAVECHANGES);
    app.activeDocument = doc; doc.activeLayer = a; doc.paste();
    var g = doc.activeLayer; g.name = "original";
    var tx = Math.round(ox - cropX), ty = Math.round(oy - cropY);
    b = g.bounds; g.translate(tx - b[0].as("px"), ty - b[1].as("px"));
    b = g.bounds; L("original at " + b[0].as("px") + "," + b[1].as("px"));

    // remove only an empty start layer, by name (PS may paste INTO the empty start layer, so never remove by reference)
    for (var i = doc.layers.length - 1; i >= 0; i--) {
        var nm = doc.layers[i].name;
        if (nm != "outpaint (AI)" && nm != "original") { try { doc.layers[i].remove(); } catch (e) {} }
    }
    // safety check: both layers must exist (2026-11-13: a corn overscan PSD was found without "original")
    var names = []; for (var i = 0; i < doc.layers.length; i++) names.push(doc.layers[i].name);
    L("layers: " + names.join(" | "));
    if (names.join("|") != "original|outpaint (AI)") throw new Error("unexpected layers, not saved: " + names.join(" | "));
    var so = new PhotoshopSaveOptions(); so.layers = true; so.embedColorProfile = true; so.maximizeCompatibility = true;
    doc.saveAs(out, so, false, Extension.LOWERCASE);
    L("saved " + out.fsName + " " + W + "x" + H + "; in AE: same scale as planned, position = comp centre");
} catch (e) { L("ERROR " + e + " line " + e.line); }
app.preferences.rulerUnits = oldUnits;
log.close();
