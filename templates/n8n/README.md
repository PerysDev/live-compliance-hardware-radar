# Free n8n Workflow Templates (PerysLabs)

Import any JSON file below into n8n (**Workflows -> Import from File**):

1. [eu-ted-tenders-to-slack.json](eu-ted-tenders-to-slack.json) - Daily EU TED procurement notices filtered by CPV and ISO-3 country using onlyNew: true (zero duplicate record charges).
2. [eu-safety-gate-recalls-to-email.json](eu-safety-gate-recalls-to-email.json) - Weekly EU Safety Gate dangerous product recalls filtered by brand/category.
3. [geo-ai-readiness-regression-alert.json](geo-ai-readiness-regression-alert.json) - Weekly check for accidental OAI-SearchBot / PerplexityBot blocks or /llms.txt regressions.
4. [uk-cbam-50k-threshold-alert.json](uk-cbam-50k-threshold-alert.json) - Weekly UK CBAM 2027 screening with rolling 12-month + forward 30-day £50k registration test and Carbon Price Relief.
5. [eu-battery-passport-batch-check.json](eu-battery-passport-batch-check.json) - EU Battery Passport Day-1 validator (Regulation 2023/1542 Art. 77, Feb 18, 2027) separating Day-1 blockers from deferred 2028+ rules.

Need instant alerts without self-hosting n8n? Try [@PerysRadarBot](https://t.me/PerysRadarBot?start=web) on Telegram or connect our 48-tool MCP server at https://eurodoc-camt053-api.perysdev.workers.dev/mcp.
