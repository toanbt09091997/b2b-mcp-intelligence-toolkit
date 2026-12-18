# B2B & AI Agent MCP Intelligence Toolkit

Zero-browser, official-API intelligence tools ready for **Claude Desktop, Cursor, n8n, Make, and Python** via the [Apify MCP Server](https://mcp.apify.com).

## 5 Live MCP-Ready Data Tools
| Tool | What It Extracts | Apify Store |
|---|---|---|
| **B2B Domain Signal Enricher** | Verified emails, phones, social profiles, tech stack, pricing/hiring signals & LLM markdown | [Run on Apify](https://apify.com/toanbd_dev/b2b-domain-signal-enricher) |
| **SEC EDGAR Filings & Insider Monitor** | Real-time 10-K, 10-Q, 8-K, Form 4 insider trades & XBRL Revenue/Net Income/Assets | [Run on Apify](https://apify.com/toanbd_dev/sec-edgar-filings-insider-monitor) |
| **Hacker News Jobs & Show HN Radar** | *Who Is Hiring* remote tech jobs (with emails) & newly launched *Show HN* startups | [Run on Apify](https://apify.com/toanbd_dev/hackernews-b2b-signals-jobs-monitor) |
| **GitHub Rising Repos & Releases Radar** | Breakout open-source startups ranked by `starsPerDay` velocity + release changelogs | [Run on Apify](https://apify.com/toanbd_dev/github-rising-oss-releases-radar) |
| **ClinicalTrials.gov Studies & Contacts** | Active recruiting clinical trials, pharma sponsors & central coordinator emails/phones | [Run on Apify](https://apify.com/toanbd_dev/clinicaltrials-gov-studies-monitor) |

## Quick Setup for Claude Desktop / Cursor (MCP)
Copy `mcp_config.json` into your MCP configuration and add your free Apify token:
```json
{
  "mcpServers": {
    "apify-b2b-intelligence": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "toanbd_dev/b2b-domain-signal-enricher,toanbd_dev/sec-edgar-filings-insider-monitor,toanbd_dev/hackernews-b2b-signals-jobs-monitor,toanbd_dev/github-rising-oss-releases-radar,toanbd_dev/clinicaltrials-gov-studies-monitor"
      ],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Quick Python CLI Usage
```bash
export APIFY_TOKEN=your_token
python intel_cli.py enrich --input '{"domains":["stripe.com","linear.app"]}'
python intel_cli.py sec --input '{"tickers":["AAPL","NVDA"],"forms":["8-K","4"],"maxFilingsPerCompany":5}'
python intel_cli.py hn --input '{"mode":"who_is_hiring","query":"remote","maxItems":20}'
python intel_cli.py github --input '{"mode":"rising_repos","topicOrKeyword":"mcp","createdWithinDays":14}'
python intel_cli.py trials --input '{"condition":"oncology","status":"RECRUITING","maxStudies":10}'
```

## Ready-to-Use Automation & Browser Kits
- **[10 Zero-API-Key n8n Workflows Mega-Pack ($29)](https://toanbui4.gumroad.com/l/unyood)** — 10 standalone n8n workflows for SEC EDGAR, US FDA, EU TED Tenders, Federal Register, ClinicalTrials, HN, OSV.dev CVEs & Hugging Face (no paid API keys required).
- **[B2B AI Agent & n8n Intelligence Kit ($19)](https://toanbui4.gumroad.com/l/cpxos)** — 5 importable `.json` n8n workflows + Claude/Cursor MCP config + Python CLI + lifetime updates.
- **[B2B Site X-Ray Chrome Extension ($15)](https://toanbui4.gumroad.com/l/fddzk)** — 1-click Chrome/Brave/Edge Manifest V3 extension for emails, 25+ tech stack detection, buying signals & bulk CSV/JSON export (full source code included).

## License
MIT
