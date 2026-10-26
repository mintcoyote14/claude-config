---
name: reference_master_ref_board
description: Magnific master reference board BIEDRONKA REFERENCES AP (288 refs in 14 groups) + local index; use it first when pulling refs via MCP
metadata:
  node_type: memory
  type: reference
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-10-26T14:39:53.721Z
---

Space `a3131796-7033-425b-8caf-351af6f6281e` ("BIEDRONKA REFERENCES AP"). Built 2026-10-26: 288 downsized JPGs, node name = file name, 14 panels (SKLEP WEWN, SKLEP ZEWN, LADA WEDLINY, OPAKOWANIA WEDLINY, TORBY, ZAKUPY TORBA, MIESO, RYBY, OWOCE, WARZYWA, KUCHNIA DOMOJEJIDE, WIECEJ KADRY, ELEWACJA I LOGO, GRADE). Index with creation ids: `D:\Claude\Orka\biedronka-master-board-index.tsv`.

**Why:** Artem wanted one board to pull references from via MCP instead of local files. **How to apply:** grep the index, `spaces_add_creations` onto the working board, then patch layout. New files in `D:\_AI_\REFERENCJE` get uploaded (downsized, via request_upload → PUT → finalize) and appended to the index when he asks. Upload relay: only uuid+sig needed per target; bash `curl -X PUT --data-binary`; python is not installed on this PC. See [[reference_general_refs_folders]].
