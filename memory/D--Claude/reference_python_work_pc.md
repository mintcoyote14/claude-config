---
name: reference-python-work-pc
description: "Python 3.12 на робочому ПК стоїть per-user; у сесії Claude `python` може вести на заглушку Store, тому кликати повний шлях"
metadata:
  node_type: memory
  type: reference
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-11-23T13:20:09.522Z
---

Python 3.12.10 встановлений для користувача (без адміна) через winget: `C:\Users\a.popyk\AppData\Local\Programs\Python\Python312\python.exe`. Pillow і numpy стоять (`pip install --user`, 23.11.2026).

User PATH уже містить цю папку, але середовище сесії Claude Code може бути старим, і `python` тоді веде на заглушку Microsoft Store (exit 49). Тому в скриптах (контакт-листи, обробка стілок) викликати повний шлях до python.exe.
