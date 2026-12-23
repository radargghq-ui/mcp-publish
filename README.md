# Endpoint Factory

Data for AI agents that is slow to assemble alone, over a remote MCP server or plain HTTP.

**MCP server (streamable HTTP, no account needed):** `https://endpoint-factory.up.railway.app/mcp`

```json
{ "mcpServers": { "endpoint-factory": { "url": "https://endpoint-factory.up.railway.app/mcp" } } }
```

| Tool | What comes back |
| --- | --- |
| `sec_listing_deadlines` | Dates to regain Nasdaq/NYSE compliance, submit a plan, request a hearing or stop trading |
| `sec_reverse_splits_upcoming` | First split-adjusted trading day and ratio for US reverse splits |
| `sec_merger_outside_dates` | When either side may walk away from a US merger that hasn't closed |
| `python_upgrade_check` | Functions and arguments your code uses that changed between two PyPI versions |
| `esports_forecast_history`, `esports_match_forecasts`, `esports_model_track_record` | CS2 match forecasts and their track record (model estimates, not betting advice; no new data since Dec 13, 2026) |

SEC rows are read hourly from 8-K filings, each with the source sentence and filing link. They are read automatically and can be wrong, so check the sentence before acting. Not investment advice.

Free during preview; per-call pricing is planned. HTTP docs: [llms.txt](https://endpoint-factory.up.railway.app/llms.txt), [OpenAPI](https://endpoint-factory.up.railway.app/openapi.json). In the official MCP Registry as `io.github.radargghq-ui/endpoint-factory`.

What we store and why: [privacy](https://endpoint-factory.up.railway.app/v1/privacy). Questions or a wrong row: open an issue here.
