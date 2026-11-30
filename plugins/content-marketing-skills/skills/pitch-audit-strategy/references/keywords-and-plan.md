# Keywords and the content plan

The plan is a SERP-checked table, never a bare list of titles.

## Sources, and how far to trust each

| Source | Use it for | Trust |
|---|---|---|
| Ahrefs UI export | Final volumes, KD, parent topic, SERP features | Highest for volume. When an export is coming, no other figure decides a cut |
| SE Ranking API | Cheap first pass on thousands of candidates, ideas from seeds | A sieve. Its volumes are not Ahrefs volumes |
| Google Ads volume (DataForSEO) | Second source when the others are thin | Close variants share one figure (`price` / `cost` / `costs`): never sum them |
| Search Console queries | What the site already ranks for, striking-distance pages | The client's own truth |
| Live SERP (DataForSEO) | What ranks, AI Overview present, URLs the Overview cites, forum box | The only proof of intent |

- **First-pass volumes do not predict the verified figure, in either direction.** A first-pass figure in the thousands can verify in double digits, and the reverse happens too. When the plan mixes sources, add a `Volume checked` column: Verified / First pass / No figure yet.
- **`null` or "no data" is not zero searches.** A keyword with no figure ships as "no figure", and a verified zero ships as `<10`.
- **Traffic potential never selects a keyword.** Quote volume; use traffic potential only as a tiebreaker.
- **API volume fields:** pick the averaged `volume`, not last month's raw count, and check whether CPC is in cents.

## Read the results page before trusting a keyword

**The biggest number is usually another business.** A keyword that shares a word with the client's category can belong to a different industry, a consumer product or a place. Open the live results page for every keyword you plan, and keep the cuts with their reason in `raw/cuts.csv` so nobody re-adds them.

## SERP-check every planned keyword

- **Every PLANNED keyword gets a SERP check**, not just the ones with measurable volume. Derive the SERP list from the finished plan, then assert no row says "not checked".
- **DataForSEO SERPs are 10 deep by default.** "Not in the top 100" cannot come from that data; check the depth before quoting one.
- **An AI Overview item carries no rank or URL at its top level.** Collect it by type; a clean "0 of N AI Overviews" is the tell that the collector missed them.
- **Two keywords with the same results page are one post.** Group keywords that share 3 or more of the top 10 URLs, make the highest-volume one the primary, and list the rest as also-targets.
- **Compare every secondary with its primary.** A secondary bigger than its primary is usually another business, or the wrong primary.

## Check against what already exists

Before planning a page, check the client's sitemap titles and headings for one that already covers it. Match directionally: a broad keyword must not be marked covered by a narrow page. Overlaps become "update" rows, not "new" rows.

## Page types to consider

Blog articles, listicles and roundups (the format AI engines cite most), alternatives and comparison pages, feature, use-case, industry and integration pages, glossary or pSEO sets (one project at a time, each read in Search Console before the next), and lead magnets (calculators, templates, checklists) wherever the keyword set has tool-shaped searches.

## Phase by evidence

Phase 1: proven demand and an answerable SERP. Phase 2: thin data. Phase 3: no data, a brand play. The unevenness is itself a finding: a cluster with no measurable demand is not resourced like a traffic play.

## The CSV

`{Client} - Content Plan.csv`:

```
Month,Type,Title,Primary keyword,Volume,Volume checked,Also targets,What ranks today,AI Overview,Intent,New or update,URL
```

"What ranks today" names the top 2 to 3 results by type ("vendor listicles", "a forum thread at #2"), not tool names. Aim for at least 60 real topics in the strategy itself, not a candidate pool plus a promise.

## Default cadence for the scope box

12 to 16 new articles a month, 4 to 8 updates, one pSEO project at a time. Change it to the client's budget and say that changing the scope moves the projection.
