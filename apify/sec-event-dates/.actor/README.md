## What does SEC Event Dates do?

It answers "which dates are coming up?" for US-listed companies. We read SEC 8-K filings every hour and pull out the dates that are buried in the text. Every row comes with **the sentence it was read from and a link to the filing**, so you or your agent can check it in seconds.

Three event types:

- **Listing compliance and delisting deadlines:** when a company must regain Nasdaq or NYSE compliance, submit a plan, request a hearing, or stop trading.
- **Reverse stock splits:** the first split-adjusted trading day and the ratio, plus the new CUSIP and exchange when the filing states them.
- **Merger outside dates:** the day either side may walk away if the deal hasn't closed, including extensions.

## Input

| Field | What it does |
| --- | --- |
| Event type | Which of the three lists to read |
| Tickers | Up to 20 tickers, or empty for all companies |
| Status | Upcoming, passed or all |
| Date from / Date before | A date window |
| Maximum rows | Stops the run, and caps what you pay |

Example: the next 20 listing deadlines.

```json
{ "eventType": "listing_deadlines", "status": "upcoming", "maxRows": 20 }
```

## Output

One row per event (shortened example):

```json
{
  "event_type": "listing_deadlines",
  "event_date": "2026-12-24",
  "ticker": "FLUX",
  "company": "Flux Power Holdings, Inc.",
  "deadline_type": "submit_plan",
  "status": "upcoming",
  "source_sentence": "Pursuant to the Notice, the Company has 45 calendar days from the date of the Notice, or until December 24, 2026, to submit a plan to regain compliance, and the Company intends to submit such a plan during this period.",
  "filing_url": "https://www.sec.gov/Archives/edgar/data/1083743/000149315226051839/form8-k.htm",
  "data_as_of": "2026-12-23T21:23:54Z"
}
```

## How much does it cost?

You pay per row saved. No matching events means no row charges. Set "Maximum rows" to cap a run.

## Limits

- Rows come from 8-K filings made since December 2025 (merger outside dates), June 2026 (listing deadlines) and late August 2026 (reverse splits). New filings are added hourly.
- A date that a filing doesn't state is not calculated or guessed.
- Dates are read automatically and can be wrong. Check the source sentence before you act on one.
- This is factual data, not investment advice. We are not affiliated with the SEC, Nasdaq or NYSE.

Found a wrong row? Open an issue on the Issues tab with the ticker and we'll fix it.
