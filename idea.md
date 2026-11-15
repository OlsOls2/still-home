# UGREEN AI NAS hackathon – idea notes (26 Oct 2026)
Lead: "Claim-ready" home inventory + incident evidence pack (Open Innovation / Automate Your Workflow).
Mode A Inventory: ug-photo search-classify/object-albums/search-picture -> vision-vlm describe item (brand/model) -> ug-filesystem find receipts (pdf/jpg) -> ug-document extract (merchant/date/price) or ug-photo vision-ocr for receipt photos -> match -> ug-filemgr tag "insured-item" (confirm) -> ug-photo create-album "Home Inventory" (confirm) -> ug-knowledge save-text inventory doc (confirm).
Mode B Incident: ug-surveillance event-timeline (window) -> event-evidence -> identity-resolve (unknown stays unknown) -> join with inventory -> ug-document writing (claim letter draft) -> save-text + file-workflow batch-move copies into /Claims/<date> (confirm).
Edge cases: no cameras -> skip Mode B evidence, say so; receipt not found -> mark "no proof found", never guess price.
Backup ideas: warranty & renewal tracker; tenant move-out deposit evidence pack.
Caveats: rules bar outsiders creating submission materials; FAQ advises entrant writes idea/PDF in own words; disclose all AI tools. Round 2 demo video recorded on assigned NAS day (Nov 22-28), English narration (AI voiceover allowed).
