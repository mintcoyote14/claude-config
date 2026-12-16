---
name: feedback-watch-offline-edits
description: "Main session must check the newest edits in X:\\...\\offline and send any change (shot added/removed, range moved) to the matching spot branch"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-16T09:23:32.753Z
---

Artem 2026-12-16: «маєш перевіряти актуальні монтажі в оффлайн і якщо щось змінилося, то надсилати у відповідну гілку».

**Why:** 12-16 GROCERIES branch found by itself that groc0110 (A006C010) dropped out of the 12-14 edit after client OK (its slot went to A006C007 / groc0100) — after I had briefed it to redo the shot in 4K from old info.

**How to apply:**
- At the start of a work block, and before briefing a branch, list `X:\BiedronkaMojaMaWiecej2027_233050\offline\` for new dated folders (`YYYYMMDD_*`) and newer XML/AAF/EDL in the latest one.
- For each of our shots (DAIRY dair0050/0060/0080/0090, FISH, GROCERIES groc0110 …) compare: in the edit or not, plate frame range (EDIT IN/OUT), length. Clip ↔ shot by camera clip name / TC.
- Any change → SendMessage to the spot branch (WIECEJ DAIRY, WIECEJ FISH, MOJA MA GROCERIES) with the file path and the old vs new range; one line to Artem.
- Read only; never write into offline. Related: [[feedback-edit-timecodes]], [[grading-20261214-po-akceptacji]].

**Baseline checked 2026-12-16 (latest = `offline\20261214_PO_AKCEPCIE_KLIENTA\AAF_VIDEO\*_Copy 01.xml`, nothing newer):** clip in/out = source frames of the camera clip, timeline start/end.
- DAIRY: dair0050 B003C011 173-194; dair0060 A003C028 107-151; dair0080 A003C005 390-416; dair0090 B003C012 174-207 (all in).
- FISH: fish0070 A009C007 121-170; fish0080 A008C008 181-267 (in).
- GROCERIES: A006C005 (groc0090) 293-341 and A005C038 (groc0160) 283-319 in; A006C010 (groc0110), A005C054 (groc0150), A005C032 NOT in the edit. groc0110 PARKED 12-16 (Artem: «грос110 забрали з монтажу, поки його пропускаємо»); 4K prep ready in groc0110\compo\groc0110_AP_v001.aep + source, snippets not generated — if it reappears in a new edit, tell GROCERIES and Artem.
