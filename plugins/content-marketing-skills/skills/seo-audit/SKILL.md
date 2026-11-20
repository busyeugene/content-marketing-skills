---
name: seo-audit
description: "Use when the user wants an SEO audit of a website — technical issues, on-page problems, Core Web Vitals, and (optionally) real GSC query data. Runs SE Ranking's website audit API, PageSpeed Insights, and optional Google Search Console, then writes a prioritized report."
version: 2.0.0
license: MIT
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash, WebFetch, AskUserQuestion]
---

# SEO Audit

Produce a prioritized SEO audit report for a website or a single URL. Combines SE Ranking's audit API for crawl-level issues, PageSpeed Insights for Core Web Vitals, and optional Google Search Console data for real query performance.

## Setup

Required:
- `SE_RANKING_API_KEY` — SE Ranking API key with Website Audit access. Docs: https://seranking.com/api-documentation.html

Optional:
- `PAGESPEED_API_KEY` — raises quota; the endpoint works keyless with lower limits.
- `GSC_SERVICE_ACCOUNT_JSON` — path to a Google service account key file with Search Console read access.
- `GSC_SITE_URL` — the verified property URL (e.g. `sc-domain:example.com`).
- `FIRECRAWL_API_KEY` — used to pull the target pages' rendered HTML for on-page checks the APIs don't cover (heading structure, schema presence, internal link map).

## Inputs

1. **Target** — full site (domain) or a single URL.
2. **Audit depth** — `quick` (home + top 5 URLs), `standard` (top 50), `full` (whole site, may take minutes).
3. **Include GSC data?** — Y/N. Default Y if credentials are set.
4. **Include PageSpeed data?** — Y/N. Default Y.

Use `AskUserQuestion` for target type (site/URL) and audit depth.

## Process

### 1. Load context

- Read `${CLAUDE_SKILL_DIR}/../_shared/seo-best-practices.md` — this is the checklist the report is scored against.

### 2. SE Ranking crawl

Create an audit task and poll until complete. SE Ranking offers two audit variants — pick `standard` for HTML-rendered sites and `advanced` for JS/SPA sites that need headless rendering.

```
POST https://api.seranking.com/v1/site-audit/audits/standard
Authorization: Token ${SE_RANKING_API_KEY}
Content-Type: application/json

{
  "url": "<target>",
  "pages_limit": <50 or full>,
  "include_subdomains": false
}
```

For JS-heavy sites:
```
POST https://api.seranking.com/v1/site-audit/audits/advanced
```

Poll the audits list by domain until the audit status reaches a completed state:
```
GET https://api.seranking.com/v1/site-audit/audits?search={domain}
```

Then fetch issues and per-URL breakdown (the issues endpoint is queried by audit and optionally by URL):
```
GET https://api.seranking.com/v1/site-audit/audits/issues?audit_id={id}
GET https://api.seranking.com/v1/site-audit/audits/issues?audit_id={id}&url_id={url_id}
```

If the expected status string doesn't match, don't hard-fail — treat any terminal non-running state as "done" and fall back to whatever data is available.

Group issues into four severity buckets:
- **Critical** — blocks indexing or ranking (noindex on money pages, 5xx, broken canonicals, duplicate titles on key pages, missing H1).
- **High** — significant ranking impact (slow pages, missing meta descriptions, thin content, broken internal links).
- **Medium** — best-practice violations (missing alt text, long titles, non-canonical duplicates).
- **Low** — nice-to-have (opengraph tags, minor schema gaps).

### 3. PageSpeed Insights

For each URL in the audit sample (cap at 10 for quick, 25 for standard, 50 for full):

```
GET https://www.googleapis.com/pagespeedonline/v5/runPagespeed
  ?url=<url>&strategy=mobile&category=performance&category=seo&category=accessibility
  [&key=${PAGESPEED_API_KEY}]
```

Capture:
- LCP, INP (or FID), CLS, TTFB
- Performance score (0–100)
- SEO score (0–100)
- Top 3 opportunities per page

Desktop strategy: run only for pages where the user flagged desktop as critical.

### 4. Google Search Console (optional)

If credentials are set, pull last 28 days of data:

- Query-level: top 100 queries by clicks, their impressions, CTR, avg position.
- Page-level: top 50 landing pages by clicks with the same dimensions.
- **Declining queries:** same data for the previous 28 days; flag queries with >20% click or position drop.
- **Striking distance:** queries with avg position 8–20 (quick wins — near page 1 or top of page 2).

### 5. On-page deep dive (optional, Firecrawl)

For the top 10 pages by traffic (from GSC) or by importance (home, pricing, top landing pages — if no GSC):

Scrape each via Firecrawl and check:
- H1 count and content
- Heading hierarchy (no skips)
- Meta title and description length
- Schema types present
- Internal link count (inbound from the sample) and anchor text variety
- Outbound link count
- Image count vs. image alt count
- Word count

Cross-reference findings with the `seo-best-practices.md` rules.

### 6. Score and prioritize

Compute an overall score (0–100) as weighted average:
- SE Ranking health score (40%)
- PageSpeed average performance score (30%)
- On-page compliance rate (20%)
- GSC striking distance opportunities (10%)

Build the prioritized fix list. Sort by `(severity × traffic impact / effort)`:
- Use GSC traffic data to weight severity when available.
- Without GSC, weight home and top-nav pages higher than long-tail content.

### 7. Write the report

Write two files:
- `audits/<date>-<domain>.md` — the readable report
- `audits/<date>-<domain>.raw.json` — all raw API responses, for future diffs

Report template:

```markdown
# SEO Audit — {domain}

_Run: {YYYY-MM-DD}_
_Depth: {quick/standard/full}_
_Pages analyzed: {n}_

## Overall score: {n}/100

- SE Ranking health: {n}/100
- PageSpeed performance (avg mobile): {n}/100
- On-page compliance: {n}%
- Striking-distance opportunities: {n}

## TL;DR — top 10 actions

| # | Action | Severity | Estimated impact | Estimated effort |
|---|---|---|---|---|
| 1 | {action} | Critical | High | Low |

## Critical issues

### {issue name} — {n} pages affected
- **Why it matters:** {1 line}
- **Affected pages:** {first 5 + "…and N more"}
- **Fix:** {concrete instruction}

{repeat}

## High-severity issues
{same structure}

## Medium / low
{summarized table}

## Core Web Vitals

| Page | LCP | INP | CLS | Perf score | Top opportunity |
|---|---|---|---|---|---|
| / | 2.1s | 180ms | 0.05 | 78 | {…} |

## Google Search Console (last 28 days)

- **Top queries by clicks:** {top 10}
- **Declining queries (>20% drop):** {list}
- **Striking distance (pos 8–20):** {list with current pos and potential}

## On-page deep dive

{per-page findings for top 10}

## Appendix

- Raw data: `audits/<date>-<domain>.raw.json`
- Next audit recommended: {date + 30}
```

### 8. Print summary

One block: overall score, number of criticals, number of striking-distance opportunities, report path.

## Multi-agent mode

When the plugin's agents are available (see `${CLAUDE_SKILL_DIR}/../_shared/multi-agent-protocol.md`), run the audit as parallel streams. The `/content-marketing-skills:content-audit` pipeline does this.

| Stream | Agent | Covers |
|---|---|---|
| `crawl` | `seo-auditor` | Step 2 (SE Ranking or fallback crawl), canonicals, redirects, robots, sitemaps |
| `cwv` | `seo-auditor` | Step 3 (PageSpeed) |
| `gsc` | `seo-auditor` | Step 4 (Search Console), if credentials exist |
| `onpage-<n>` | `seo-auditor` × 1–3 | Step 5, the URL sample split into batches of ~10 |
| `ai-crawlers` | `seo-auditor` | Indexation and AI-crawler checks from the lessons below |

Send all streams in one message. Each writes `audit-<stream>.md` + `.json`. The main thread then merges, groups template-level issues, re-verifies every critical finding with its own fetch, and runs steps 6–7.

## Lessons from production

- **A 200 proves nothing.** Catch-all apps, bot walls ("just a moment", a few hundred bytes), and docs platforms that return HTML for any path all answer 200. Probe with redirects off, check content type and body size, and never take a title, H1, or word count from a challenge page. A crawler 403 is usually a bot block, not a site error — retry with a browser User-Agent.
- **Compare three hosts:** the canonical host, the sitemap host, and the host that actually serves the page. One wrong base-URL setting can point every canonical at a redirecting host, and each page looks fine on its own.
- **Prove "not indexed" with three signals** before writing it: `site:domain`, `site:domain/<largest-section>`, and the organic keyword count from a rank tool.
- **JavaScript sites and AI crawlers.** Fetch each sitemap route with GPTBot, ClaudeBot, and PerplexityBot user agents and hash the responses. If routes return the same HTML as the homepage, AI crawlers (which do not run JavaScript) see one page. Send several requests per bot; rate limits often start after the second.
- **Parse HTML with a real parser, never a regex.** Some builders write `content` before `property`, so regexes report present meta tags as missing. `alt=""` is a common CMS default — test for non-empty alt. More than one canonical tag means Google may ignore all of them. Strip HTML comments before extracting links.
- **Confirm extraction defects with a second reader** (for example Jina Reader) before reporting them. Text extractors invent defects, such as missing spaces across `<br>`.
- **Probe for infinite thin pages:** request pagination at an absurd page number and taxonomy routes (`/tag/`, `/category/`, `/author/`) with made-up slugs. A 200 that is self-canonical and indexable means unlimited thin URLs.
- **A redirect whose source is disallowed in robots.txt is invisible to Google.** Read actual response headers, not config files.
- **Group by template.** One template bug on 400 URLs is one finding with 400 affected pages.
- **Re-run every finding live before it goes on the fix list.** Sites change mid-engagement and findings flip.
- **Search Console traps.** Since mid-September 2025 many sites show far fewer impressions (Google stopped supporting the `num=100` results parameter, which removed scraper-driven impressions deep in the results), so CTR and average position look better for free — use clicks for comparisons that cross that date. Query rows do not sum to page totals. Large pulls silently drop rows; pull per page in batches. Queries at positions 1–5 with almost no clicks are usually AI Overview citations, and queries of eight or more words are often AI fan-out searches; filter both before choosing CTR fixes.
- **Schema checks.** Compare every JSON-LD block against the visible page — copied blocks from other pages and placeholder phone numbers are common. Never mark up third-party ratings about yourself. FAQ rich results are no longer shown for most sites; FAQ markup is optional, not a fix. Validators miss type errors behind `@id` references and accept relative URLs; merge site-wide and page-level blocks before validating.

## Fallbacks

- **SE Ranking unavailable:** fall back to a Firecrawl-driven crawl of up to 25 pages + on-page rules only. Note that crawl-level issues (sitemap, robots, server errors) can't be scored. Report that clearly.
- **PageSpeed rate limited:** retry once with backoff; if still failing, skip and note.
- **No GSC:** skip query/page data, note in the report. Use importance-based prioritization instead of traffic-weighted.
- **Audit task never finishes:** save partial results and flag which steps didn't complete.

## Verification

1. Both files exist under `audits/`.
2. Report contains all main sections or explicit notes on any that were skipped.
3. TL;DR table has ≥1 action.
4. Raw JSON file contains responses from every API that was called.
5. Running the skill again in 30 days against the same domain should allow diffing the two raw JSON files to produce a progress delta.
