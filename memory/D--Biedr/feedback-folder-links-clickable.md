---
name: feedback-folder-links-clickable
description: "Paths to folders/files in replies are always clickable markdown links (full path), so Artem can right-click → show in Explorer"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e65defaf-c7f1-477f-be7d-414d7e7dcb92
  modified: 2026-12-21T17:23:07.451Z
---

When pointing Artem at a folder or file, give it as a clickable markdown link with the full path, e.g. `[pomidor_sliwkowy](X:\...\pomidor_sliwkowy)`, not as a plain code span or text.

**Why:** Artem (12-21): «посилання на папку завжди давай синьою доріжкою, щоб я міг відкрити правою кнопкою і показати в експлорері». Plain paths cannot be opened in Explorer from the chat.

**How to apply:** every folder/file mention in a reply to him (outputs, genai, art_direction, blocks) is a link; PowerShell commands to run stay in fenced blocks. Written into `D:\Biedr\_tools\cards\price_card_shot.md` (section Hard rules, language line). See [[feedback-chat-style]].
