# AI Interactions Log

## Optional Extension: Challenge 4 — Visual Summary Table

> Improve CLI output with formatted ASCII table.

**What task did you give the agent?**

Create formatted table output for music recommendations. Replace plain text with ASCII table (columns: Rank, Title, Artist, Score, Reasons). Must be readable in terminal, truncate long strings, show all 3 profiles.

**Prompts used:**

"Create a formatted table output function for music recommendations. Columns: Rank (narrow), Title (25 chars), Artist (20 chars), Score (2 decimals), Reasons (35 chars truncated). Use ASCII borders (─ and │) for headers and separators. Function signature: `format_table(recommendations, profile_name)`. Make it professional but readable in standard terminal."

**What did the agent generate or change?**

- Created `src/main_with_table.py` (new file)
- Implemented `format_table()` function with ASCII alignment
- Wrapped all profile recommendations in table format
- Updated README with command to run table version
- No changes to core recommender.py (non-breaking)

**What did you verify or fix manually?**

- [x] Ran `python3 -m src.main_with_table` and verified output
- [x] Checked alignment: titles, artists don't overflow
- [x] Verified scores match original recommender
- [x] Confirmed reasons are truncated but readable
- [x] All 3 profiles display correctly in table format
- [x] ASCII borders render cleanly in terminal

Output looks professional and improves readability vs plain text output.
