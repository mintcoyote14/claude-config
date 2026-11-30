// ps_replace_smart_objects.jsx
// Puts fixed AI crops on top INSIDE the matching smart objects of an open PSD
// (smart objects named 01, 02, ... made by create_select_smart_object_placeholder).
// Each fix is resized to the smart object canvas and added as layer "fix" above "original".
// The main document is NOT saved; only the smart-object contents are updated.
//
// Input:  jobs.txt next to this script:
//   line 1: DOC=<exact name of the open PSD>
//   next lines: <layer name>|<full path to fixed PNG>
//   or a sub-crop inside a smart object (exact place, pixels of the smart-object canvas):
//               <layer name>|<full path>|<x>|<y>|<size>[|<layer title>]
//   The sub-crop fix is resized to size x size and placed with its top-left at x,y,
//   above everything inside the smart object (default title "fix sub").
// Output: log.txt next to this script.
// Run:    "C:\Program Files\Adobe\Adobe Photoshop 2026\Photoshop.exe" "<path>\ps_replace_smart_objects.jsx"
#target photoshop

var RSO_DIR = new File($.fileName).parent;
var RSO_LOG = new File(RSO_DIR + "/log.txt");

function rsoReadJobs() {
    var f = new File(RSO_DIR + "/jobs.txt");
    f.encoding = "UTF-8";
    if (!f.open("r")) { return null; }
    var docName = null, jobs = [];
    while (!f.eof) {
        var line = f.readln().replace(/^\s+|\s+$/g, "");
        if (!line) continue;
        if (line.indexOf("DOC=") === 0) { docName = line.substr(4); continue; }
        var p = line.split("|");
        if (p.length === 2) jobs.push([p[0], p[1]]);
        else if (p.length >= 5) jobs.push([p[0], p[1], parseInt(p[2], 10), parseInt(p[3], 10), parseInt(p[4], 10), p[5] || "fix sub"]);
    }
    f.close();
    return { doc: docName, jobs: jobs };
}

var RSO_RESULT = (function () {
    var cfg = rsoReadJobs();
    if (!cfg || !cfg.doc) { return "ERROR: jobs.txt missing or has no DOC= line"; }
    var log = [];
    var main = null;
    for (var i = 0; i < app.documents.length; i++) {
        if (app.documents[i].name == cfg.doc) { main = app.documents[i]; break; }
    }
    if (!main) { return "ERROR: document not open: " + cfg.doc; }

    var oldUnits = app.preferences.rulerUnits;
    var oldDialogs = app.displayDialogs;
    app.preferences.rulerUnits = Units.PIXELS;
    app.displayDialogs = DialogModes.NO;
    try {
        for (var j = 0; j < cfg.jobs.length; j++) {
            var layerName = cfg.jobs[j][0], file = new File(cfg.jobs[j][1]);
            app.activeDocument = main;
            var lyr = null;
            try { lyr = main.layers.getByName(layerName); } catch (e) { lyr = null; }
            if (!lyr) { log.push(layerName + ": layer not found"); continue; }
            if (lyr.kind != LayerKind.SMARTOBJECT) { log.push(layerName + ": not a smart object"); continue; }
            if (!file.exists) { log.push(layerName + ": file missing " + file.fsName); continue; }
            main.activeLayer = lyr;
            executeAction(stringIDToTypeID("placedLayerEditContents"), new ActionDescriptor(), DialogModes.NO);
            var so = app.activeDocument;
            var sw = so.width.as("px"), sh = so.height.as("px");

            var sub = cfg.jobs[j].length > 2;
            var tw = sub ? cfg.jobs[j][4] : sw, th = sub ? cfg.jobs[j][4] : sh;
            var tx = sub ? cfg.jobs[j][2] : 0, ty = sub ? cfg.jobs[j][3] : 0;

            var src = app.open(file);
            src.resizeImage(UnitValue(tw, "px"), UnitValue(th, "px"), src.resolution, ResampleMethod.BICUBICSHARPER);
            src.selection.selectAll();
            src.selection.copy();
            src.close(SaveOptions.DONOTSAVECHANGES);

            app.activeDocument = so;
            so.activeLayer = so.layers[0];
            so.paste();
            var p = so.activeLayer;
            var b = p.bounds;
            p.translate(tx - b[0].as("px"), ty - b[1].as("px"));
            p.name = sub ? cfg.jobs[j][5] : "fix";
            b = p.bounds;
            so.save();
            so.close(SaveOptions.DONOTSAVECHANGES);
            log.push(layerName + ": ok (" + tw + "x" + th + " at " + b[0].as("px") + "," + b[1].as("px") + " in " + sw + "x" + sh + ")");
        }
    } catch (e) {
        log.push("ERROR: " + e.message + " line " + e.line);
    }
    app.preferences.rulerUnits = oldUnits;
    app.displayDialogs = oldDialogs;
    try { app.activeDocument = main; } catch (e) {}
    return log.join("\n");
})();

RSO_LOG.encoding = "UTF-8";
RSO_LOG.open("w");
RSO_LOG.write(RSO_RESULT + "\nDONE");
RSO_LOG.close();
