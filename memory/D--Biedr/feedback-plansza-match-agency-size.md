---
name: feedback-plansza-match-agency-size
description: In the spot edit the plansza video always gets the agency's scale and position from its PSD, never a flat 50 %
metadata:
  type: feedback
---

When a plansza video goes under an agency price card in a spot, always match the agency's framing: Artem 2026-12-23 «завжди підганяй під розмір агенції».

**Why:** the agency scales the plansza in its PSD and places the card around the packs; at a flat 50 % the packs came out smaller than approved (Cafe D'Or 80.3 %, parówki 56.4 %, żywiecka 51 %, salami 50 %).

**How to apply:** PSD comp → group `plansza` → layer «Warstwa NN»: video scale = layer width / 3840 × 100, position = the layer's centre. Then compare one frame with the agency JPG. Do it without asking. Related: [[plansza-video-to-edit-approved]], [[feedback-price-card-ai-legal]].
