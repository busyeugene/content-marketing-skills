# Scraping helpers — Firecrawl → Jina → Playwright fallback chain

All skills that scrape the web reference this file so the logic lives in one place. When a skill needs to fetch and extract content from a URL, follow this chain in order. Stop at the first successful step.

## Step 1 — Firecrawl (primary)

**When to use:** default for any URL fetch. Handles JS rendering and returns clean markdown.

**Setup:** set `FIRECRAWL_API_KEY` in `.env`. Sign up at https://firecrawl.dev.

**Endpoints:**

- Single page: `POST https://api.firecrawl.dev/v1/scrape`
  ```json
  { "url": "<target>", "formats": ["markdown", "links"], "onlyMainContent": true }
  ```
- Crawl (multi-page, e.g. sitemap walk): `POST https://api.firecrawl.dev/v1/crawl`
  ```json
  { "url": "<root>", "limit": 100, "scrapeOptions": { "formats": ["markdown"] } }
  ```
- SERP: `POST https://api.firecrawl.dev/v1/search`
  ```json
  { "query": "<keyword>", "limit": 10, "scrapeOptions": { "formats": ["markdown"] } }
  ```

Auth header: `Authorization: Bearer ${FIRECRAWL_API_KEY}`.

**If Firecrawl fails** (401, 402 quota, 5xx, or timeout > 30s): fall through to Step 2.

## Step 2 — Jina Reader (secondary)

**When to use:** Firecrawl unavailable or out of quota. Jina is keyless by default, with a higher free tier if you add a key.

**Usage:** prepend `https://r.jina.ai/` to the target URL.

```
GET https://r.jina.ai/https://example.com/article
```

Optional header: `Authorization: Bearer ${JINA_API_KEY}` (raises rate limits).
Optional header: `X-Return-Format: markdown` (default already returns readable markdown).

**Limits:** no JS execution on the free tier. If the target page is SPA-rendered and returns empty content, fall through to Step 3.

## Step 3 — Playwright (local fallback)

**When to use:** both cloud options failed, or the site aggressively blocks cloud IPs.

**Setup:**

```bash
pip install playwright beautifulsoup4 markdownify
playwright install chromium
```

**Minimal scrape script** (skills may embed or reference this):

```python
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from markdownify import markdownify

def scrape(url: str) -> str:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, wait_until="networkidle", timeout=30000)
        html = page.content()
        browser.close()
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()
    return markdownify(str(soup.body or soup), heading_style="ATX")
```

## Fallback decision tree

```
fetch(url):
  if FIRECRAWL_API_KEY:
    try firecrawl → return
  try jina (r.jina.ai) → return
  if playwright installed:
    try playwright → return
  raise "No scraper available. Set FIRECRAWL_API_KEY or install playwright."
```

Skills should report which step succeeded in their output so the user can diagnose quota issues.

## Rate limits & etiquette

- Cap concurrent scrapes at 3 per host.
- Respect `robots.txt` for your own-blog scraping; for competitor scraping, stick to pages that appear in their public sitemap.
- Never scrape login-gated content.
