---
name: dairy-per-shot-projects
description: Since 2026-12-16 DAIRY is worked in per-shot AE projects PRODUCTION\WIECEJ_DAIRY\<shot>\compo\<shot>_AP_v001.aep; shared v003 kept untouched
metadata:
  node_type: memory
  type: project
  originSessionId: 5b8a500a-b4dc-4798-8483-acaa8a9fd62a
  modified: 2026-12-16T11:39:21.558Z
---

On 2026-12-16 Artem asked to split the spot's AE comps into one project per shot. The shared spot project must stay as it is.
DAIRY was split from the shared `WIECEJ_DAIRY_STYCZEN_AP_v003.aep`. Method: copy it, `project.reduce` to the shot's comp + OUT_ + TECH, then save. Frame check vs shared: pixel diff 0.

Name `<shot>_AP_v001.aep` (with _AP) confirmed by Artem 12-16. Per-shot projects: `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\WIECEJ_DAIRY\dair0050|0060|0080|0090\compo\<shot>_AP_v001.aep`. The TECH_10_A003C028 comps went into dair0060.

**Why:** Artem wants one project per shot in vfx\<shot>\compo, plus the shared project kept.
**How to apply:** do all new DAIRY AE work in the shot's own project; don't edit the shared v003 for it. Only one session uses AE at a time; the main session "2027" decides the order. Related: [[feedback-shared-spot-project]].

2026-12-17: MOJA MA HOME CARE was split the same way into `PRODUCTION\MOJA_MA_HOME_CARE\home0210|0220|0230\compo\<shot>_AP_v001.aep`. The shared `MOJA_MA_HOME_CARE_STYCZEN_AP_v001.aep` is not edited any more. Method change: I deleted the other shots' comps and footage instead of `project.reduce`, so takes that are not on layers stay. Per-shot projects are now the default per spot when Artem asks to «розбити на шоти».
