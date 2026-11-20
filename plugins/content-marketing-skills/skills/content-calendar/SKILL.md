---
name: content-calendar
description: "Use when the user wants to build a quarterly or monthly content calendar. Scrapes the user's own blog, profiles competitor topics, runs keyword gap analysis, and produces a prioritized list of articles to write with briefs pre-seeded."
version: 2.0.0
license: MIT
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash, WebFetch, AskUserQuestion]
---

# Content Calendar

Build a data-backed content calendar. Scrapes the user's own blog to understand current coverage, profiles competitor topics, pulls keyword gap data from Ahrefs, optionally layers in GSC/GA4 performance signals, then produces a prioritized list of articles to write over the next quarter.

## Setup

Recommended:
- **Ahrefs MCP** — the official remote MCP server at `https://api.ahrefs.com/mcp/mcp`. Connect via Claude Code's MCP settings (OAuth, paid Ahrefs plan required). Used here for keyword volume, difficulty, and content-gap data via Keywords Explorer and Site Explorer.
- `FIRECRAWL_API_KEY` — crawl own blog and competitor sitemaps.

Optional:
- `GSC_SERVICE_ACCOUNT_JSON` + `GSC_SITE_URL` — declining pages to refresh, striking-distance queries to push.
- `GA4_SERVICE_ACCOUNT_JSON` + `GA4_PROPERTY_ID` — top-performing existing content to cluster around and repurpose.
- `SE_RANKING_API_KEY` — alternative rankings data source.

## Inputs

1. **Own blog URL** — root or blog index.
2. **Competitor list** — 3–10 domains (can reuse the list from a prior `competitor-analysis` run if present at `competitors/<date>-raw.json`).
3. **Calendar horizon** — one month, quarter, or half year. Default quarter.
4. **Cadence** — posts per week or month the user plans to publish.
5. **Focus areas** — optional thematic pillars (e.g. "sales enablement, RevOps, onboarding"). Inherit from `editorial-guidelines.md` if the user has listed content pillars there.
6. **Include refreshes?** — default Y. Reuse GSC declining-pages data if configured.

Use `AskUserQuestion` for horizon and refreshes Y/N.

## Process

### 1. Inventory the user's own blog

Scrape the user's blog via the Firecrawl → Jina → Playwright chain:
- Pull the sitemap if available; otherwise crawl the blog index.
- For each post, extract: URL, title, H1, publish date, updated date, primary topic/entity cluster, rough word count.

Cluster existing posts into topics using entity overlap. Produce a map of `{cluster: [posts]}`.

### 2. Inventory the competitors

Reuse `competitors/<latest>-raw.json` if present. Otherwise crawl each competitor blog via the same chain and build the same cluster map.

Flag topics where:
- Competitors have ≥3 posts and the user has 0 → **white-space topic**.
- Competitors have ≥3 posts and the user has 1 → **under-covered topic**.
- User has ≥3 posts, competitors have 0–1 → **user-dominated topic** (defend).

### 3. Keyword gap (Ahrefs MCP)

Call the **Site Explorer → content gap** tool: own domain vs competitors. Capture keywords all competitors rank for but the user doesn't. Enrich each with volume, KD, and parent topic via **Keywords Explorer → overview**.

Group keywords into topic clusters. Each cluster becomes a candidate article with:
- Suggested primary keyword (highest-volume with KD in range)
- 5–10 secondary keywords
- Estimated traffic ceiling (sum of volumes × conservative CTR)

### 4. Performance signals (optional)

**GSC**:
- **Striking distance** (pos 8–20): convert each into either a new post or an optimization of an existing one.
- **Declining queries**: find the landing page, suggest a refresh.
- **Impressions but no clicks** (high impressions, CTR <1%): meta/title rewrite candidates.

**GA4**:
- Top 20 pages by engaged sessions in the last 90 days → suggest a cluster expansion around each.
- Pages with high entrance but high exit rate → UX + internal-link fixes.

### 5. Score and prioritize

For each candidate article, compute a score:

```
score = (volume × relevance_to_pillars × brand_fit)
      / (kd × effort_estimate)
      × traffic_performance_multiplier
```

Where:
- `volume` — Ahrefs monthly search volume
- `relevance_to_pillars` — 0.5 if off-pillar, 1.0 on-pillar, 1.3 on-pillar + in white-space topic
- `brand_fit` — 1.0 default, 0.7 if the topic doesn't match the brand's ICP
- `kd` — Ahrefs difficulty, floored at 5
- `effort_estimate` — 1 for comparison pages and listicles, 2 for deep how-to, 3 for original-research pieces
- `traffic_performance_multiplier` — 1.2 if there's GSC striking-distance overlap, 1.0 otherwise

Rank candidates by score. Split into:
- **Must-write** (top N to fill cadence)
- **Nice-to-write** (next N)
- **Refresh queue** (existing posts to update)

### 6. Sequence the calendar

Assign each must-write entry to a week based on:
- Cadence (e.g. 2 posts/week)
- Topic clustering (don't publish two posts from the same cluster in the same week)
- Seasonality if the user flagged any
- Any known product launches or events the user mentioned

### 7. Pre-seed briefs

For each must-write entry, create a lightweight seed in `briefs/<slug>.stub.md` with:
- Primary keyword
- Secondary keywords
- Estimated volume and KD
- Topic cluster
- Suggested title
- One-line angle

The user can later run the `content-brief` skill against each stub to expand it into a full brief.

### 8. Write the calendar file

Write to `calendar/<horizon>-<YYYY-MM>.md`:

```markdown
# Content Calendar — {horizon}

_Generated: {YYYY-MM-DD}_
_Own blog: {url}_
_Competitors: {n}_
_Cadence: {posts}/week_
_Horizon: {start} → {end}_

## Summary

- **New articles planned:** {n}
- **Refreshes planned:** {n}
- **Estimated traffic ceiling:** {n}/month
- **Top topic clusters to win:** {list}

## Must-write

| Week | Date | Title | Primary kw | Volume | KD | Cluster | Score | Brief stub |
|---|---|---|---|---|---|---|---|---|
| W1 | 2026-04-15 | {title} | {kw} | 2,400 | 32 | {cluster} | 48 | `briefs/{slug}.stub.md` |

## Nice-to-write (backlog)

| Title | Primary kw | Volume | KD | Why it didn't make the cut |
|---|---|---|---|---|

## Refresh queue

| Existing URL | Declining query | Current pos | Potential | Recommended change |
|---|---|---|---|---|

## Cluster coverage map

| Cluster | Existing posts | Planned | Competitor posts | Gap |
|---|---|---|---|---|

## Notes

- White-space topics: {list}
- Threats (user-dominated topics where competitors are gaining): {list}
- Sources used: Ahrefs {Y/N}, Firecrawl {Y/N}, GSC {Y/N}, GA4 {Y/N}
```

Also save raw scoring data to `calendar/<horizon>-<YYYY-MM>.raw.json`.

### 9. Print summary

One block: N articles planned, N refreshes queued, top cluster, path to calendar, path to stubs directory.

## Multi-agent mode

When the plugin's agents are available (see `${CLAUDE_SKILL_DIR}/../_shared/multi-agent-protocol.md`):

1. **Inventory, in parallel:** one `seo-researcher` for the user's own blog (step 1) and one per competitor blog (step 2), sent in one message. Reuse a recent `competitor-analysis` run instead where one exists.
2. **Keyword gap** (step 3) and **performance signals** (step 4): one `seo-researcher` each, also in parallel.
3. **One `content-strategist`** reads every file and does steps 5–8. Keyword ownership and cannibalisation checks happen here, before anything is scheduled.
4. The main thread verifies the must-write table has one row per slot and a stub per row.

## Lessons from production

- **Route each candidate by its SERP before scoring it.** Service pages ranking → landing page. A forum thread in the top two → first-person piece with real specifics. A calculator in the top five → lead magnet. Pick the format the SERP rewards, then score.
- **One owner per keyword across the whole plan** — blog, landing pages, and programmatic pages. Assert it in code, not by eye. Merge candidates that share 3+ top-10 URLs; do not merge on similar wording alone.
- **Check the user does not already have the page.** Match against titles and every H1–H3 with synonyms folded, and include pages on subdomains and outside the sitemap. Then run a second, independent check on the final rows.
- **Blank difficulty means no data, not easy.** In new categories difficulty reads near zero everywhere; count beatable slots on the SERP by the ranking domains' authority instead.
- **Score fast-moving topics on the last three months.** A 12-month average over-ranks a fading wave.
- **Do not sum Keyword Planner volumes** — it merges close variants. Keep a per-row volume source. Show zero volume as "<10", and label rows "checked, no data" separately from "not checked".
- **Ship the honest count.** If only 14 candidates survive, plan 14, not the 20 asked for.
- **Ask what the blog is for** before choosing keywords. Lead with money topics even when total volume falls, and say the trade-off out loud. Exclude job-seeker, pure-definition, and existing-customer support intent unless that is the goal.
- **Two plans beat one.** Plan A: refresh existing pages and rewrite low-CTR titles. Plan B: new pages. Refreshes usually win faster.
- **When the list is longer than the publishing pace, month labels are priority order**, not dates — say so in the file.
- **Never prune programmatic pages on impressions alone.** Check AI citations, leads, and referring domains first; use referring domains to decide delete versus redirect.

## Fallbacks

- **No Ahrefs MCP:** skip keyword scoring; rank candidates by (relevance × competitor_coverage_count). Clearly mark the calendar as "content-only prioritization" in the header.
- **No GSC / GA4:** skip performance signals; rely entirely on gap analysis. The traffic multiplier becomes 1.0 for everything.
- **Competitor blog scrapes time out:** work with partial competitor coverage; list which competitors were skipped.
- **No editorial guidelines pillars:** ask the user directly or derive pillars from the cluster analysis of their existing blog.

## Verification

1. Calendar file exists.
2. Must-write table has one row per planned slot in the horizon (no gaps).
3. Every must-write entry has a matching stub file under `briefs/`.
4. Raw JSON file present.
5. If re-run a month later, diffing the raw files should show what moved from backlog to must-write and which refreshes were completed.
