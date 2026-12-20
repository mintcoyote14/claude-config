---
name: biedronka-render-rules
description: "Biedronka renders: queue only, the user presses Render unless his words say otherwise (CLAUDE.md «випусти»/«надпиши»); Work Area Only; boards carry-over exception; bumpers 144 frames; always give the frames path"
metadata:
  type: feedback
---

- **Хто запускає:** чергу ставлю я, Render тисне користувач (01.10.2026: `render.start` блокує AE без прев'ю й смуги прогресу). Слова користувача й винятки в `D:\Claude\CLAUDE.md` (2026-12-15: «випусти» = новий файл, запускаю сам; «надпиши» = перезапис; `_out` завжди надписуємо). У старих записах «запускай рендер» / «випускай фрейми» = запуск.
- **Виняток (30.09.2026):** однокадрові PNG бордів при переносі, коли всі пункти пишуть у сьогоднішній `output` (`references/carry-over.md`).
- **Спот:** `Work Area Only`, не `Custom` (інакше «Duplicate with file name» рендерить увесь спот); у `render.set_output` без `timeSpan*`. Папка спота в `finals\T<NN>\` — та, яку створив продюсер з wav (24.11.2026); якщо її нема, можу створити сам, але лише за системою назв із `references/render-prep.md` (користувач, 20.12.2026: «ми теж можемо створювати, але щоб була система назв»). Поправка у відрендереному споті: лише змінена частина ± 5 кадрів, дублікат за замовчуванням робить користувач (`references/render-prep.md`).
- **Бампер = 144 кадри** (0–5,76 с, 02.10.2026), навіть якщо аудіо 6,00 с.
- **Після кожного рендеру** (спот, бампер, борд) — повний шлях до папки з кадрами окремим код-блоком (24.11.2026: «давай завжди лінк на фрейми щоб я міг скопіювати»), для бордів `output\…` і `Plansze_Do_Spotu\…`.

**Why:** користувач хоче бачити рендер і не мати зайвих перезаписів; шлях він копіює колегам.
**How to apply:** кожен рендер Biedronka 2026. Пов'язане: [[biedronka-spot-assembly-skill]], [[biedronka-wizki-rules]].
