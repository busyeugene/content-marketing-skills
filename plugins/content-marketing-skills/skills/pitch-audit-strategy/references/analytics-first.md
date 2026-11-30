# Analytics first

Read before the crawl and before any keyword work. The analytics decide which problems matter; a crawl alone ranks them by how they look.

## What to ask for

Two exports, both the last 28 days, pages report:

- **Search Console → Performance → Pages**: page, clicks, impressions, CTR, position. Ask for the **Domain property**, not a URL-prefix one.
- **GA4 → Engagement → Pages and screens** (or Landing page): page, sessions, engagement rate, key events.

Save both in `raw/` untouched. If the client has neither, say so in the document and plan on keyword estimates, labelled as estimates.

## Before quoting a single figure

- **Match the export host to the live host.** Compare the URLs in the Search Console export with the canonical host. A `https://www.` URL-prefix export on a site that redirects to non-www is almost certainly not the real total. Ask once for the Domain property; if that never comes, it becomes a question in the document's next steps.
- **Since mid-September 2025 impressions dropped on many sites** when Google stopped supporting the `num=100` results parameter (scraper impressions vanished). CTR and position look better for free. Compare clicks across that date, not impressions.
- **Query rows do not sum to page totals**, and large pulls silently drop rows.

## Run the script

```bash
python "${CLAUDE_SKILL_DIR}/scripts/ga4_gsc.py" --ga4 "raw/ga4_pages.csv" --gsc "raw/gsc_pages.csv" --host https://www.example.com > raw/ga4_gsc_report.txt
```

Column names differ between export versions; the script accepts the common variants and stops with a clear message listing the columns it found if one is missing. Pass `--sections blog,docs,pricing` to name your URL sections, or let it group by first path segment.

## The five analyses that pay off

1. **Sitewide CTR and the upside table.** "If sitewide CTR reaches X%, today's impressions become Y clicks a month" costs no new content. It is often the cheapest win in the document.
2. **Clicks and impressions by URL section.** Dead layers show up here: a section with tens of thousands of impressions and a dozen clicks.
3. **The CTR-leak list.** Pages with at least 3,000 impressions, average position 12 or better, and below-average CTR. That list is month one: title and meta rewrites, written out in the document.
4. **Clicks against conversions, by section. Do this on every client.** When the section that gets most of the clicks produces almost none of the conversions, and a small section produces most of them, every page in the first needs a handoff block into the second.
5. **Twin pages in real clicks.** Two URLs on the same topic (`/blog/x` and `/x-guide`) splitting impressions. Pass candidate pairs with `--pairs pairs.csv` and the document can say "these two compete" with proof.

## How the numbers are used later

- **The projection's Today column** comes from here: Search Console clicks, not estimated sessions, and the document says so.
- **Every figure names its source** in the document: "Search Console, last 28 days" beside the number.
- **Search Console plans; keyword tools explain.** Keyword tools sample a keyword universe; Search Console sees the whole tail. Use keyword tools for which keyword sits where, never for the traffic total.
