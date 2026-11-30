---
name: claude-data-on-d
description: На домашньому ПК (tequi) ~\.claude перенесено на D:\ClaudeHome\.claude через junction; робочий ПК (a.popyk) теж перенесено 03.11.2026
metadata:
  node_type: memory
  type: reference
  modified: 2026-11-03T12:12:37.071Z
  originSessionId: 11627471-bad3-4d72-a85b-c24f8b6a67ad
---

22.10.2026 на домашньому ПК (`C:\Users\tequi`) папку даних Claude Code перенесено скриптом `D:\Claude\move-claude-to-d.ps1`: файли лежать у `D:\ClaudeHome\.claude`, а `C:\Users\tequi\.claude` тепер junction на неї. MD5 звірено, junction-и пам'яті (`projects\D---SCRIPTS-\memory`, `projects\D--Claude\memory` → `D:\Claude\memory\...`) відтворено, резервну копію `.claude.bak-20261022-154514` видалено.

На C: лишились тільки `C:\Users\tequi\.claude.json` і сама програма в `.local\share\claude` (~284 МБ, не переносити, туди пише автооновлення).

Робочий ПК (`a.popyk`) перенесено 03.11.2026 тим самим скриптом: `C:\Users\a.popyk\.claude` теж junction на `D:\ClaudeHome\.claude` (2157 файлів, MD5 ок). Бекап `.claude.bak-20261103-125837` на C: користувач видалить сам. `AppData\Roaming\Claude` (~1,6 ГБ, кеші й бінарники Electron) свідомо НЕ переносили.

**How to apply:** шляхи `~\.claude\...` працюють як раніше. Ніколи не запускати `Remove-Item -Recurse` (чи інше рекурсивне видалення) на `C:\Users\tequi\.claude`: це видалить дані на D:. Повторний запуск скрипта безпечний, він бачить junction і виходить.
