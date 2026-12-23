---
name: sec-event-dates
description: Look up upcoming dates for US-listed companies from SEC 8-K filings. Use for Nasdaq or NYSE compliance and delisting deadlines, reverse stock split dates and ratios, or the date a merger can be called off.
---

# SEC event dates

Use the `endpoint-factory` MCP tools:

| Question | Tool |
| --- | --- |
| When must a company regain compliance, submit a plan, request a hearing or stop trading? | `sec_listing_deadlines` |
| When does a reverse split start trading, and at what ratio? | `sec_reverse_splits_upcoming` |
| When can either side walk away from a merger? | `sec_merger_outside_dates` |

- Filter with `ticker`, `status` (`upcoming` for dates still ahead), `since` and `until` (YYYY-MM-DD), and `limit`.
- Coverage starts with 8-Ks filed in June 2026 (listing deadlines), late August 2026 (reverse splits) and December 2025 (merger outside dates). No row means we have no stated date, not that nothing is happening.
- Dates are read automatically. Show the user `source_sentence` and `filing_url` with any date they may act on.
- These are facts from filings, not investment advice.
