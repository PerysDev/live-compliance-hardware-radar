# Live Compliance & Hardware Radar (Auto-Updated Daily)

> **Last autonomous refresh:** `2027-01-02T14:44:45+00:00` · **JSON Feed:** [`data/latest.json`](data/latest.json) · **RSS:** [`feed.xml`](feed.xml) · **Streamable HTTP MCP (48 tools):** `https://tools.peryslabs.com/mcp`

A 100% automated daily intelligence digest tracking **pre-launch Bluetooth SIG hardware qualifications (Bluetooth 6.x)**, **European Union TED public procurement tenders**, and **EU Safety Gate dangerous product recalls** — powered by **PerysLabs** ([Apify Store](https://apify.com/perys_dev) & [EuroDoc Edge](https://tools.peryslabs.com/actors)).

---

## Run Full Datasets, Custom Filters & `onlyNew` Schedules (Pay-Per-Event)

| Tool / Actor | Best For | Instant Access |
| --- | --- | --- |
| **EU TED Tender Monitor** | Custom CPV codes (`48000000` IT, `31400000` batteries, `09331200` solar), ISO-3 countries, CSV/Excel & `$0` unchanged `onlyNew` | [**Run on Apify Store**](https://apify.com/perys_dev/eu-ted-vertical-procurement-monitor) · [Live Search](https://tools.peryslabs.com/diff) |
| **EU Safety Gate Recall Monitor** | Weekly brand/category recall alerts with `onlyNew` deduplication & n8n/Slack webhooks | [**Run on Apify Store**](https://apify.com/perys_dev/eu-safety-gate-product-alert-monitor) · [RSS Feed](https://tools.peryslabs.com/feeds/safety-gate.xml) |
| **GEO & AI Agent-Readiness Auditor** | Bulk 0–100 AI-search audit (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `/llms.txt`, JSON-LD) | [**Run on Apify Store**](https://apify.com/perys_dev/site-geo-seo-metadata-extractor) · [Try Live](https://tools.peryslabs.com/readiness) |
| **Bluetooth SIG Qualification Radar** | Live search of `qualification.bluetooth.com` for Bluetooth 6.x chips, wearables & OEM leaks | [**Try Live Edge App**](https://tools.peryslabs.com/bluetooth-sig) · MCP `search_bluetooth_sig_qualifications` |
| **UK CBAM 2027 & EU Battery Passport** | Dual £50k threshold (rolling 12m + forward 30d), Carbon Price Relief & Reg. 2023/1542 Art. 77 Day-1 validator (Feb 18, 2027) | [**UK CBAM Checker**](https://tools.peryslabs.com/uk-cbam) · [**Battery Passport**](https://tools.peryslabs.com/battery-passport) |
| **EU Data Act, UK DMCC & Telegram Bot** | Cloud egress fee ban (Jan 12, 2027), UK subscription traps & instant Telegram alerts/exports (@PerysRadarBot) | [**Open Hub**](https://tools.peryslabs.com/actors) · [**@PerysRadarBot**](https://t.me/PerysRadarBot?start=web) |

---

## 1. Latest Bluetooth SIG Qualified Hardware Filings (Apple, Nordic, Espressif, Sony)

| Published | Company | Qualified Product / Design | Model |
| --- | --- | --- | --- |
| `2026-12-25` | Sony Group Corporation | [SONY Remote Control Unit](https://qualification.bluetooth.com/ListingDetails/337711) | `RMF-TY910E` |
| `2026-12-07` | Apple Inc. | [OS Host_6.3_2026](https://qualification.bluetooth.com/ListingDetails/338526) | `OS Host_6.3_2026` |
| `2026-11-17` | Nordic Semiconductor ASA | [SoftDevice Controller subset for nRF54LS05A/B](https://qualification.bluetooth.com/ListingDetails/351984) | `nRF54LS05 SDC subset` |
| `2026-10-19` | Espressif Systems (Shanghai) Co., Ltd. | [ESP Bluetooth Dual-Mode Controller (Bluetooth 6.3)](https://qualification.bluetooth.com/ListingDetails/351266) | `ESP32-E22` |
| `2026-10-10` | Apple Inc. | [MT7932_BT6.0_AOA_AOD](https://qualification.bluetooth.com/ListingDetails/323785) | `A3454` |

*Query any semiconductor vendor or OEM live: [eurodoc-camt053-api.perysdev.workers.dev/bluetooth-sig](https://tools.peryslabs.com/bluetooth-sig)*

---

## 2. Latest EU TED Procurement Tenders (Batteries, UPS & Software)

| Published | Country | Notice | Buyer | Title |
| --- | --- | --- | --- | --- |
| `2026-12-21` | `DEU` | [884975-2026](https://ted.europa.eu/en/notice/-/detail/884975-2026) | DB Energie GmbH (Bukr 31) | Germany – Servers – AMD Server für DB Energie |
| `2026-12-21` | `ESP` | [884987-2026](https://ted.europa.eu/en/notice/-/detail/884987-2026) | Dirección del Servicio de Gestión Económica de la Agencia Estatal de l | Spain – Software package and information systems – Suscripción de Herramienta Online de Cálculo Fiscal de Oper |
| `2026-12-21` | `NLD` | [885066-2026](https://ted.europa.eu/en/notice/-/detail/885066-2026) | Stichting Carmelcollege | Netherlands – Software package and information systems – BHV-alarmeringssysteem |
| `2026-12-21` | `DEU` | [885094-2026](https://ted.europa.eu/en/notice/-/detail/885094-2026) | Polizeiinspektion Zentrale Dienste Sachsen-Anhalt | Germany – Security cameras – RV Bodycam und DEIG |
| `2026-12-21` | `POL` | [885149-2026](https://ted.europa.eu/en/notice/-/detail/885149-2026) | Miasto Stołeczne Warszawa | Poland – Information systems and servers – Zakup serwerów, podzespołów oraz licencji oprogramowania |
| `2026-12-21` | `POL` | [885172-2026](https://ted.europa.eu/en/notice/-/detail/885172-2026) | Naukowa i Akademicka Sieć Komputerowa - Państwowy Instytut Badawczy | Poland – Portable computers – Dostawy komputerów przenośnych, oprogramowania biurowego oraz urządzeń wielofunk |
| `2026-12-21` | `POL` | [885213-2026](https://ted.europa.eu/en/notice/-/detail/885213-2026) | Polskie Sieci Elektroenergetyczne Spółka Akcyjna | Poland – Electricity distribution and control apparatus – Dostawy zabezpieczeń pola dla Stacji Elektroenergety |
| `2026-12-21` | `FRA` | [885218-2026](https://ted.europa.eu/en/notice/-/detail/885218-2026) | UNICANCER ACHATS | France – Document management software package – Marché Fourniture, mise en service et maintenance d'outils de |
| `2026-12-21` | `ESP` | [885224-2026](https://ted.europa.eu/en/notice/-/detail/885224-2026) | LANTIK - LANTIK | Spain – Software package and information systems – Solución para la gestión de accesos privilegiados (PAM) |
| `2026-12-21` | `ESP` | [885229-2026](https://ted.europa.eu/en/notice/-/detail/885229-2026) | Consejo de Administración de Spet, Turismo de Tenerife, S.A. | Spain – Telecommunications services – Servicios consistentes en la prestación integral de servicios de telecom |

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
      "url": "https://tools.peryslabs.com/mcp"
    }
  }
}
```

- Discovery manifest: https://tools.peryslabs.com/.well-known/mcp.json
- OpenAPI 3.1 spec: https://tools.peryslabs.com/openapi.yaml

*OFAC-blocked jurisdictions receive HTTP 403 on Worker endpoints except `/v1/health`. RapidAPI is excluded.*
