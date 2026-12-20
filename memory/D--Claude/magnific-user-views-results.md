---
name: magnific-user-views-results
description: "Magnific/Spaces: я генерую в нодах Space (генератор + List), результат дивиться користувач сам; не читати генерації, не звітувати кредити"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1dc226e6-00de-4e4b-8f40-506d41cb5487
  modified: 2026-11-25T09:32:56.310Z
---

На Magnific генерую **усередині Space**: `image-generator` з оригіналом на порт reference, вихід у `List`; запускаю `spaces_run` і зупиняюсь. **Результат дивиться користувач сам**, я не викликаю `creations_read`/`creations_show`/`video_view_frames` і не чекаю на нього, поки він не попросить.

**Why:** 25.11.2026 (BOMBKA, «Mikołajki tuż tuż!»): я генерував через `images_generate` поза бордом і додавав `spaces_add_creations`, нові генерації не підтягувалися на борд (лягали в Personal). Артем: «працюй у спейсі, підключай конектори до оригіналу й генеруй у списку» і «ти генеруєш, я сам дивлюся результат».

**How to apply:** повʼязані правила вже є в `D:\Claude\memory\D--Claude\` ([[feedback-launch-generations-dont-wait]], [[feedback-no-credit-reports]], [[feedback-english-board-node-names]], [[feedback-variant-counts]]): запускати все одразу, без звітів про кредити, англійські назви нод, стілки по 3. Зведено в `D:\Claude\skills\magnific-spaces\SKILL.md`, розділ «House rules for Artem's boards».
