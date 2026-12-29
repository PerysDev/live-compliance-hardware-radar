# Live Compliance & Hardware Radar (Auto-Updated Daily)

> **Last autonomous refresh:** `2026-12-29T13:17:05+00:00` · **JSON Feed:** [`data/latest.json`](data/latest.json) · **RSS:** [`feed.xml`](feed.xml) · **Streamable HTTP MCP (48 tools):** `https://eurodoc-camt053-api.perysdev.workers.dev/mcp`

A 100% automated daily intelligence digest tracking **pre-launch Bluetooth SIG hardware qualifications (Bluetooth 6.x)**, **European Union TED public procurement tenders**, and **EU Safety Gate dangerous product recalls** — powered by **PerysLabs** ([Apify Store](https://apify.com/perys_dev) & [EuroDoc Edge](https://eurodoc-camt053-api.perysdev.workers.dev/actors)).

---

## Run Full Datasets, Custom Filters & `onlyNew` Schedules (Pay-Per-Event)

| Tool / Actor | Best For | Instant Access |
| --- | --- | --- |
| **EU TED Tender Monitor** | Custom CPV codes (`48000000` IT, `31400000` batteries, `09331200` solar), ISO-3 countries, CSV/Excel & `$0` unchanged `onlyNew` | [**Run on Apify Store**](https://apify.com/perys_dev/eu-ted-vertical-procurement-monitor) · [Live Search](https://eurodoc-camt053-api.perysdev.workers.dev/diff) |
| **EU Safety Gate Recall Monitor** | Weekly brand/category recall alerts with `onlyNew` deduplication & n8n/Slack webhooks | [**Run on Apify Store**](https://apify.com/perys_dev/eu-safety-gate-product-alert-monitor) · [RSS Feed](https://eurodoc-camt053-api.perysdev.workers.dev/feeds/safety-gate.xml) |
| **GEO & AI Agent-Readiness Auditor** | Bulk 0–100 AI-search audit (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `/llms.txt`, JSON-LD) | [**Run on Apify Store**](https://apify.com/perys_dev/site-geo-seo-metadata-extractor) · [Try Live](https://eurodoc-camt053-api.perysdev.workers.dev/readiness) |
| **Bluetooth SIG Qualification Radar** | Live search of `qualification.bluetooth.com` for Bluetooth 6.x chips, wearables & OEM leaks | [**Try Live Edge App**](https://eurodoc-camt053-api.perysdev.workers.dev/bluetooth-sig) · MCP `search_bluetooth_sig_qualifications` |
| **UK CBAM 2027 & EU Battery Passport** | Dual £50k threshold (rolling 12m + forward 30d), Carbon Price Relief & Reg. 2023/1542 Art. 77 Day-1 validator (Feb 18, 2027) | [**UK CBAM Checker**](https://eurodoc-camt053-api.perysdev.workers.dev/uk-cbam) · [**Battery Passport**](https://eurodoc-camt053-api.perysdev.workers.dev/battery-passport) |
| **EU Data Act, UK DMCC & Telegram Bot** | Cloud egress fee ban (Jan 12, 2027), UK subscription traps & instant Telegram alerts/exports (@PerysRadarBot) | [**Open Hub**](https://eurodoc-camt053-api.perysdev.workers.dev/actors) · [**@PerysRadarBot**](https://t.me/PerysRadarBot?start=web) |

---

## 1. Latest Bluetooth SIG Qualified Hardware Filings (Apple, Nordic, Espressif, Sony)

| Published | Company | Qualified Product / Design | Model |
| --- | --- | --- | --- |
| `2026-12-15` | Sony Group Corporation | [WHSD-2](https://qualification.bluetooth.com/ListingDetails/356618) | `WHSD-2` |
| `2026-12-14` | Sony Group Corporation | [AsahiA17](https://qualification.bluetooth.com/ListingDetails/342885) | `XQ-EC54` |
| `2026-12-09` | Sony Group Corporation | [Voice Remote Control](https://qualification.bluetooth.com/ListingDetails/356881) | `RMF-TX491J` |
| `2026-12-07` | Apple Inc. | [OS Host_6.3_2026](https://qualification.bluetooth.com/ListingDetails/338526) | `OS Host_6.3_2026` |
| `2026-11-17` | Nordic Semiconductor ASA | [SoftDevice Controller subset for nRF54LS05A/B](https://qualification.bluetooth.com/ListingDetails/351984) | `nRF54LS05 SDC subset` |
| `2026-10-19` | Espressif Systems (Shanghai) Co., Ltd. | [ESP Bluetooth Dual-Mode Controller (Bluetooth 6.3)](https://qualification.bluetooth.com/ListingDetails/351266) | `ESP32-E22` |
| `2026-10-10` | Apple Inc. | [MT7932_BT6.0_AOA_AOD](https://qualification.bluetooth.com/ListingDetails/323785) | `A3454` |
| `2026-09-30` | Nordic Semiconductor ASA | [54Lxx controller with full feature set](https://qualification.bluetooth.com/ListingDetails/349992) | `nRF54Lxx with CS and CTE` |

*Query any semiconductor vendor or OEM live: [eurodoc-camt053-api.perysdev.workers.dev/bluetooth-sig](https://eurodoc-camt053-api.perysdev.workers.dev/bluetooth-sig)*

---

## 2. Latest EU TED Procurement Tenders (Batteries, UPS & Software)

| Published | Country | Notice | Buyer | Title |
| --- | --- | --- | --- | --- |
| `2026-12-15` | `POL` | [868285-2026](https://ted.europa.eu/en/notice/-/detail/868285-2026) | Gmina Gawłuszowice | Poland – Software package and information systems – Cyfrowy urząd w twoim domu – elektroniczna administracja b |
| `2026-12-15` | `HRV` | [868355-2026](https://ted.europa.eu/en/notice/-/detail/868355-2026) | Središnji državni ured za središnju javnu nabavu | Croatia – Printers and plotters – USLUGA ISPISA |
| `2026-12-15` | `CZE` | [868371-2026](https://ted.europa.eu/en/notice/-/detail/868371-2026) | Česká republika - Ministerstvo financí | Czechia – IT services: consulting, software development, Internet and support – Implementace Informačního syst |
| `2026-12-15` | `FIN` | [868381-2026](https://ted.europa.eu/en/notice/-/detail/868381-2026) | Fintraffic Tie Oy | Finland – Computer equipment and supplies – Tienvarsiteknologian kapasiteettilaitteistot ohjelmistoineen |
| `2026-12-15` | `DEU` | [868421-2026](https://ted.europa.eu/en/notice/-/detail/868421-2026) | Stadt Neustadt bei Coburg | Germany – Servers – ZV - Neustadt bei Coburg - Erneuerung Storage-System und Hypervisor-Server |
| `2026-12-15` | `POL` | [868444-2026](https://ted.europa.eu/en/notice/-/detail/868444-2026) | Centralny Ośrodek Informatyki | Poland – Servers – Dostawa serwera GPU wraz montażem i instalacją, gwarancją oraz wsparciem technicznym |
| `2026-12-15` | `PRT` | [868460-2026](https://ted.europa.eu/en/notice/-/detail/868460-2026) | Instituto de Proteção e Assistência na Doença, IP | Portugal – Networking, Internet and intranet software package – Licenciamento Software |
| `2026-12-15` | `CHE` | [868473-2026](https://ted.europa.eu/en/notice/-/detail/868473-2026) | Wasserversorgung Küssnacht Genossenschaft (Kempter Meile AG, Engineeri | Switzerland – Water meters – Ultraschall-Wasserzähler für die Wasserversorgung Küssnacht |
| `2026-12-15` | `POL` | [868515-2026](https://ted.europa.eu/en/notice/-/detail/868515-2026) | GMINA MANOWO | Poland – Solar photovoltaic modules – Energia dla Środowiska – demonstracyjny projekt inwestycyjny klastra ene |
| `2026-12-15` | `HRV` | [868561-2026](https://ted.europa.eu/en/notice/-/detail/868561-2026) | OPĆINA MURTER-KORNATI | Croatia – Furnishing – Kompletno opremanje posjetiteljskog centra Amphorarium - Oprema i vizualni identitet (i |

*Need all EU CPV sectors, 500+ notices/run, and zero duplicate billing? [**Run EU TED Tender Monitor on Apify Store**](https://apify.com/perys_dev/eu-ted-vertical-procurement-monitor)*

---

## 3. Latest EU Safety Gate Dangerous Product Recalls

| Published | Case | Country | Brand & Product | Risk |
| --- | --- | --- | --- | --- |
| `21-12-2026` | [SR/03886/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119196) | France | Unknown — Mothballs | Chemical |
| `21-12-2026` | [SR/03892/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119528) | Austria | Unknown — Protective earmuffs | Damage to hearing |
| `16-12-2026` | [SR/03814/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119552) | Malta | Beautiful Windmill — Decorative eclair | Choking, Injuries |
| `18-12-2026` | [SR/03856/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119659) | Austria | Unknown — Safety harness | Injuries |
| `21-12-2026` | [SR/03922/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119760) | France | BMW Motorrad — Motorcycle | Fire |
| `28-12-2026` | [SR/03898/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119795) | Germany | AYBUY — Fancy-dress costume | Strangulation |
| `21-12-2026` | [SR/03893/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119827) | Austria | JITIFAZH — Protective earmuffs | Damage to hearing |
| `17-12-2026` | [SR/03818/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119877) | Italy | Paco Rabanne — Perfume | Chemical |
| `18-12-2026` | [SR/03878/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119881) | Germany | DTP-Soft — Windshield washer fluid | Chemical |
| `18-12-2026` | [SR/03880/26](https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119884) | Norway | Unknown — Pencil case | Chemical |

*Filter by your brands/SKUs automatically every week: [**Run EU Safety Gate Monitor on Apify Store**](https://apify.com/perys_dev/eu-safety-gate-product-alert-monitor)*

---

## Ready-to-Import n8n Workflows

Download free zero-duplicate (`onlyNew: true`) n8n JSON blueprints in [`templates/n8n/`](templates/n8n/README.md): EU TED → Slack, EU Safety Gate → Email/Webhook, and GEO AI-Bot Regression Alerts.

---

## Connect from Claude, Cursor, ChatGPT or n8n (MCP)

```json
{
  "mcpServers": {
    "eurodoc-edge": {
      "url": "https://eurodoc-camt053-api.perysdev.workers.dev/mcp"
    }
  }
}
```

- Discovery manifest: https://eurodoc-camt053-api.perysdev.workers.dev/.well-known/mcp.json
- OpenAPI 3.1 spec: https://eurodoc-camt053-api.perysdev.workers.dev/openapi.yaml

*OFAC-blocked jurisdictions receive HTTP 403 on Worker endpoints except `/v1/health`. RapidAPI is excluded.*
