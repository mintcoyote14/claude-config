---
name: feedback-seedance-no-conflicting-refs
description: Seedance refs must not show one object in two versions (product in ONE clean ref only) — conflicts cause morphing
metadata:
  node_type: memory
  type: feedback
  originSessionId: 76fd5ab5-5820-4e94-8f4e-0872e0acff4c
  modified: 2026-12-19T16:15:00.227Z
---

In a Seedance edit, never give refs that show the same object in different versions. A product (pack, jar, label) appears in exactly one ref: the clean wizka/packshot. Approved stills with a wrong, garbled or different label do not go in as refs, or only with the product removed; the person and the placement then come from actor refs + text.

**Why:** Artem 2026-12-19 on A032C004 «уникати конфліктів у стіллках, бо сіденс дотримується їх і викликає морфінг». v2 had two stills (jar label "Café", garbled "dOr") plus Weronika's jar photo → the jar label morphed; a chained jar-only pass morphed too.
**How to apply:** before writing a Seedance snippet, list what each ref shows; if two refs show the same product/person differently, drop or crop one. Rule handed to 2027 for `cards\shot_gen.md`. Related: [[feedback-seedance-gen-route]], [[feedback-packs-labels-change-only-listed]].
