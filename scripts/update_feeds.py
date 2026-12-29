"""Autonomous daily updater for live Bluetooth SIG 6.x hardware leaks, EU TED tenders & EU Safety Gate recalls."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from datetime import UTC, datetime, timedelta
from html import escape
from pathlib import Path
from typing import Any

import httpx

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def fetch_bluetooth_sig() -> list[dict[str, Any]]:
    now = datetime.now(UTC)
    earliest = (now - timedelta(days=90)).strftime("%Y-%m-%d")
    latest = now.strftime("%Y-%m-%d")
    vendors = ["Apple", "Nordic Semiconductor", "Espressif", "Sony"]
    seen: set[int] = set()
    rows: list[dict[str, Any]] = []
    with httpx.Client(timeout=20.0) as client:
        for q in vendors:
            try:
                r = client.post(
                    "https://qualificationapi.bluetooth.com/api/Platform/Listings/Search",
                    json={
                        "SearchString": q,
                        "SearchQualificationsAndDesigns": True,
                        "SearchDeclarationOnly": True,
                        "SearchPRDProductList": True,
                        "SearchMyCompany": False,
                        "ListingDateEarliest": earliest,
                        "ListingDateLatest": latest,
                        "SearchEndProductList": False,
                        "IncludeTestData": None,
                    },
                    headers={"Origin": "https://qualification.bluetooth.com"},
                )
                if r.status_code != 200:
                    continue
                for item in r.json()[:8]:
                    lid = int(item.get("ListingId") or 0)
                    if lid <= 0 or lid in seen:
                        continue
                    seen.add(lid)
                    prods = item.get("Products") or []
                    pdate = ""
                    model = ""
                    if prods and isinstance(prods[0], dict):
                        pdate = str(prods[0].get("PublishDate") or "")[:10]
                        model = str(prods[0].get("Model") or "")
                    rows.append(
                        {
                            "listing_id": lid,
                            "publish_date": pdate,
                            "company": str(item.get("CompanyName") or ""),
                            "product": str(item.get("Name") or model or f"Listing {lid}"),
                            "model": model,
                            "url": f"https://qualification.bluetooth.com/ListingDetails/{lid}",
                        }
                    )
            except Exception:
                continue
    rows.sort(key=lambda x: (x["publish_date"], x["listing_id"]), reverse=True)
    return rows[:15]


def fetch_eu_ted() -> list[dict[str, Any]]:
    since = (datetime.now(UTC) - timedelta(days=14)).strftime("%Y%m%d")
    payload = {
        "query": f"(classification-cpv=31400000 OR classification-cpv=31440000 OR classification-cpv=48000000) AND publication-date>={since}",
        "fields": ["publication-number", "publication-date", "notice-title", "buyer-name", "buyer-country"],
        "limit": 12,
    }
    try:
        r = httpx.post("https://api.ted.europa.eu/v3/notices/search", json=payload, timeout=25.0)
        if r.status_code != 200:
            return []
        notices = r.json().get("notices") or []
    except Exception:
        return []
    out: list[dict[str, Any]] = []
    for n in notices[:10]:
        pub = str(n.get("publication-number") or "")
        if not pub:
            continue
        title_raw = n.get("notice-title")
        if isinstance(title_raw, dict):
            val = title_raw.get("eng") or title_raw.get("deu") or next(iter(title_raw.values()), "")
            title = val[0] if isinstance(val, list) and val else str(val)
        else:
            title = str(title_raw or "")
        buyer_raw = n.get("buyer-name")
        if isinstance(buyer_raw, dict):
            val = next(iter(buyer_raw.values()), "")
            buyer = val[0] if isinstance(val, list) and val else str(val)
        elif isinstance(buyer_raw, list) and buyer_raw:
            buyer = str(buyer_raw[0])
        else:
            buyer = str(buyer_raw or "")
        country_raw = n.get("buyer-country")
        country = country_raw[0] if isinstance(country_raw, list) and country_raw else str(country_raw or "")
        out.append(
            {
                "publication_number": pub,
                "date": str(n.get("publication-date") or "")[:10],
                "country": country,
                "buyer": buyer[:70],
                "title": title[:110],
                "url": f"https://ted.europa.eu/en/notice/-/detail/{pub}",
            }
        )
    return out


def fetch_safety_gate() -> list[dict[str, Any]]:
    try:
        hdrs = {"User-Agent": "PerysLabsLiveRadar/0.1 (public CC0 weekly report reader)"}
        r = httpx.get(
            "https://ec.europa.eu/safety-gate-alerts/api/download/weeklyReport/list/xml/en",
            timeout=20.0,
            headers=hdrs,
        )
        if r.status_code != 200:
            return []
        list_root = ET.fromstring(r.text)
        report_url = ""
        for item in list_root.findall(".//URL") + list_root.findall(".//url") + list_root.findall(".//link"):
            if item.text and item.text.strip().startswith("http"):
                report_url = item.text.strip()
                break
        if not report_url:
            return []
        r_xml = httpx.get(report_url, timeout=25.0, headers=hdrs)
        if r_xml.status_code != 200:
            return []
        root = ET.fromstring(r_xml.text)
    except Exception:
        return []
    alerts: list[dict[str, Any]] = []
    for node in root.findall(".//notifications")[:10]:
        case_no = (node.findtext("caseNumber") or "").strip()
        if not case_no:
            continue
        alerts.append(
            {
                "case_number": case_no,
                "date": (node.findtext("publicationDate") or "").strip(),
                "country": (node.findtext("notifyingCountry") or "").strip(),
                "category": (node.findtext("category") or "").strip()[:45],
                "product": (node.findtext("product") or "").strip()[:55],
                "brand": (node.findtext("brand") or "Unknown").strip()[:35],
                "risk": (node.findtext("riskType") or "").strip()[:35],
                "url": (node.findtext("reference") or "https://ec.europa.eu/safety-gate-alerts/").strip(),
            }
        )
    return alerts


def md_escape(text: str) -> str:
    return " ".join(str(text or "").replace("|", "/").split())


def build_rss(bt: list[dict[str, Any]], ted: list[dict[str, Any]], sg: list[dict[str, Any]], now_iso: str) -> str:
    items_xml: list[str] = []
    for row in bt[:8]:
        items_xml.append(
            f"  <item><title>[Bluetooth SIG] {escape(row['company'])}: {escape(row['product'])}</title>"
            f"<link>{escape(row['url'])}</link><guid>{escape(row['url'])}</guid>"
            f"<description>Published {escape(row['publish_date'])} | Full dataset on Apify Store &amp; EuroDoc Edge MCP.</description></item>"
        )
    for row in ted[:8]:
        items_xml.append(
            f"  <item><title>[EU TED {escape(row['country'])}] {escape(row['title'])}</title>"
            f"<link>{escape(row['url'])}</link><guid>{escape(row['url'])}</guid>"
            f"<description>Notice {escape(row['publication_number'])} | Buyer: {escape(row['buyer'])}</description></item>"
        )
    for row in sg[:8]:
        items_xml.append(
            f"  <item><title>[EU Safety Gate] {escape(row['brand'])} {escape(row['product'])} ({escape(row['risk'])})</title>"
            f"<link>{escape(row['url'])}</link><guid>{escape(row['case_number'])}</guid>"
            f"<description>Case {escape(row['case_number'])} | Category: {escape(row['category'])}</description></item>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0"><channel>\n'
        "  <title>Live Compliance &amp; Hardware Radar — PerysLabs</title>\n"
        "  <link>https://eurodoc-camt053-api.perysdev.workers.dev/actors</link>\n"
        "  <description>Daily automated feed of Bluetooth SIG qualifications, EU TED tenders, and EU Safety Gate recalls.</description>\n"
        f"  <lastBuildDate>{escape(now_iso)}</lastBuildDate>\n"
        + "\n".join(items_xml)
        + "\n</channel></rss>\n"
    )


def main() -> None:
    now_iso = datetime.now(UTC).replace(microsecond=0).isoformat()
    bt = fetch_bluetooth_sig()
    ted = fetch_eu_ted()
    sg = fetch_safety_gate()

    (DATA_DIR / "latest.json").write_text(
        json.dumps({"updated_at": now_iso, "bluetooth_sig": bt, "eu_ted": ted, "eu_safety_gate": sg}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (ROOT / "feed.xml").write_text(build_rss(bt, ted, sg, now_iso), encoding="utf-8")

    bt_rows = "\n".join(
        f"| `{r['publish_date']}` | {md_escape(r['company'])} | [{md_escape(r['product'])}]({r['url']}) | `{md_escape(r['model'])}` |"
        for r in bt
    ) or "| — | Temporarily unavailable | — | — |"

    ted_rows = "\n".join(
        f"| `{r['date']}` | `{md_escape(r['country'])}` | [{md_escape(r['publication_number'])}]({r['url']}) | {md_escape(r['buyer'])} | {md_escape(r['title'])} |"
        for r in ted
    ) or "| — | — | — | Temporarily unavailable | — |"

    sg_rows = "\n".join(
        f"| `{md_escape(r['date'])}` | [{md_escape(r['case_number'])}]({r['url']}) | {md_escape(r['country'])} | {md_escape(r['brand'])} — {md_escape(r['product'])} | {md_escape(r['risk'])} |"
        for r in sg
    ) or "| — | — | — | Temporarily unavailable | — |"

    readme = f"""# Live Compliance & Hardware Radar (Auto-Updated Daily)

> **Last autonomous refresh:** `{now_iso}` · **JSON Feed:** [`data/latest.json`](data/latest.json) · **RSS:** [`feed.xml`](feed.xml) · **Streamable HTTP MCP (48 tools):** `https://eurodoc-camt053-api.perysdev.workers.dev/mcp`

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
{bt_rows}

*Query any semiconductor vendor or OEM live: [eurodoc-camt053-api.perysdev.workers.dev/bluetooth-sig](https://eurodoc-camt053-api.perysdev.workers.dev/bluetooth-sig)*

---

## 2. Latest EU TED Procurement Tenders (Batteries, UPS & Software)

| Published | Country | Notice | Buyer | Title |
| --- | --- | --- | --- | --- |
{ted_rows}

*Need all EU CPV sectors, 500+ notices/run, and zero duplicate billing? [**Run EU TED Tender Monitor on Apify Store**](https://apify.com/perys_dev/eu-ted-vertical-procurement-monitor)*

---

## 3. Latest EU Safety Gate Dangerous Product Recalls

| Published | Case | Country | Brand & Product | Risk |
| --- | --- | --- | --- | --- |
{sg_rows}

*Filter by your brands/SKUs automatically every week: [**Run EU Safety Gate Monitor on Apify Store**](https://apify.com/perys_dev/eu-safety-gate-product-alert-monitor)*

---

## Ready-to-Import n8n Workflows

Download free zero-duplicate (`onlyNew: true`) n8n JSON blueprints in [`templates/n8n/`](templates/n8n/README.md): EU TED → Slack, EU Safety Gate → Email/Webhook, and GEO AI-Bot Regression Alerts.

---

## Connect from Claude, Cursor, ChatGPT or n8n (MCP)

```json
{{
  "mcpServers": {{
    "eurodoc-edge": {{
      "url": "https://eurodoc-camt053-api.perysdev.workers.dev/mcp"
    }}
  }}
}}
```

- Discovery manifest: https://eurodoc-camt053-api.perysdev.workers.dev/.well-known/mcp.json
- OpenAPI 3.1 spec: https://eurodoc-camt053-api.perysdev.workers.dev/openapi.yaml

*OFAC-blocked jurisdictions receive HTTP 403 on Worker endpoints except `/v1/health`. RapidAPI is excluded.*
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"UPDATED bt={len(bt)} ted={len(ted)} sg={len(sg)}")


if __name__ == "__main__":
    main()
