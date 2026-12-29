# Free n8n Compliance, Procurement & Hardware Automation Templates

Import any JSON file directly into n8n (**Workflows -> Import from File**) to connect deterministic 2026-2027 EU/UK regulatory validators and `onlyNew` Apify Actors without LLM hallucination or duplicate-run charges.

| Workflow Template | Regulation / Source | Endpoint / Actor |
|---|---|---|
| `eudr-geojson-traces-nt-check.json` | EUDR Reg. (EU) 2023/1115 (Dec 30, 2026) — 4-ha polygon rule & TRACES NT auto-repair | [tools.peryslabs.com/eudr](https://tools.peryslabs.com/eudr) (`POST /v1/eu/eudr/validate`) |
| `uk-cbam-50k-threshold-alert.json` | UK CBAM (Jan 1, 2027) — 30-day forward £50k rule & Carbon Price Relief | [tools.peryslabs.com/uk-cbam](https://tools.peryslabs.com/uk-cbam) (`POST /v1/uk/cbam`) |
| `eu-battery-passport-batch-check.json` | EU Battery Reg. 2023/1542 Art. 77 (Feb 18, 2027) — Day-1 vs 2028+ fields | [tools.peryslabs.com/battery-passport](https://tools.peryslabs.com/battery-passport) |
| `dora-roi-ict-register-check.json` | EU DORA Reg. 2022/2554 & ESA ITS 2024/2956 — LEI mod-97, S01-S19 & B_05.02 chains | [tools.peryslabs.com/dora-roi](https://tools.peryslabs.com/dora-roi) (`POST /v1/eu/dora/roi/validate`) |
| `eu-ai-act-art50-weekly-audit.json` | EU AI Act Art. 50 & Art. 53 — chatbot disclosure, C2PA & `/.well-known/tdmrep.json` | [tools.peryslabs.com/ai-act](https://tools.peryslabs.com/ai-act) (`POST /v1/eu/ai-act/audit`) |
| `eu-ted-tenders-to-slack.json` | Official EU TED API v3 procurement notices (`onlyNew` mode) | [PerysLabs Apify Store](https://apify.com/perys_dev/eu-ted-vertical-procurement-monitor) |
| `eu-safety-gate-recalls-to-email.json` | European Commission Safety Gate product recall alerts (`onlyNew` mode) | [PerysLabs Apify Store](https://apify.com/perys_dev/eu-safety-gate-product-alert-monitor) |
| `geo-ai-readiness-regression-alert.json` | GEO 2027 AI Training vs Search bots, `/llms.txt` & JSON-LD audit | [tools.peryslabs.com/readiness](https://tools.peryslabs.com/readiness) |

All 51 deterministic tools are also available over remote Streamable HTTP MCP at `https://tools.peryslabs.com/mcp`.
