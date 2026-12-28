# Ready-to-Import n8n Templates (Zero-Duplicate Pay-Per-Event)

Import any JSON file below into **n8n** (`Workflows -> Import from File`), set `APIFY_TOKEN` in your environment, and activate:

| Workflow JSON | Apify Actor Used | Cost on Unchanged Runs |
| --- | --- | --- |
| [`eu-ted-tenders-to-slack.json`](eu-ted-tenders-to-slack.json) | [EU TED Tender Monitor](https://apify.com/perys_dev/eu-ted-vertical-procurement-monitor) | `$0.001` (`onlyNew: true`) |
| [`eu-safety-gate-recalls-to-email.json`](eu-safety-gate-recalls-to-email.json) | [EU Safety Gate Recall Monitor](https://apify.com/perys_dev/eu-safety-gate-product-alert-monitor) | `$0.001` (`onlyNew: true`) |
| [`geo-ai-readiness-regression-alert.json`](geo-ai-readiness-regression-alert.json) | [GEO & AI Agent-Readiness Auditor](https://apify.com/perys_dev/site-geo-seo-metadata-extractor) | `$0.001` (`onlyChanges: true`) |

All 3 Actors run in lightweight 256 MB pure-HTTP containers with Pay-Per-Event pricing (`$5 / 1,000` emitted records) and Store tier discounts enabled.
