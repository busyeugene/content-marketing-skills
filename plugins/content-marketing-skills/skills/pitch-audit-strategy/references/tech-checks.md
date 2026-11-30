# Technical checks

The short battery for a pitch audit. For a full crawl with SE Ranking, PageSpeed and on-page scoring, run the `seo-audit` skill and fold its findings in here.

Record every result in `raw/research-notes.md` as check → result → evidence.

## 1. The battery

```bash
D=example.com
curl -sI -A "Mozilla/5.0" https://$D/                     # platform headers, redirects
curl -sI -A "Mozilla/5.0" https://www.$D/                 # which of www / non-www is live?
curl -s -o /dev/null -w "%{http_code}\n" https://$D/robots.txt
curl -s -o /dev/null -w "%{http_code}\n" https://$D/sitemap.xml
curl -sL -A "Mozilla/5.0" https://$D/ -o raw/home.html
for p in about blog pricing contact privacy; do           # do the nav pages exist?
  echo "$(curl -s -o /dev/null -w '%{http_code}' -L https://$D/$p)  /$p"; done
```

Then parse `raw/home.html` with a real HTML parser (not grep) for: title, meta description, canonical, H1 count, JSON-LD `@type`s, internal link count. Zero internal links means zero crawl paths.

## 2. Three hosts must agree

Compare the **canonical host**, the **sitemap `<loc>` host** and the **host that actually serves** (200, no redirect). One base-URL setting in the framework config can point every canonical, sitemap entry and `og:url` at a host that redirects. Each page looks fine on its own; only the three side by side show it, and it can leave nearly the whole site unindexed.

## 3. Prove indexation three ways

Before writing "not indexed": `site:{domain}`, `site:{domain}/{biggest-section}`, and the organic keyword count from a rank tool. One `site:` number is a rough instrument; three agreeing is evidence. A site nobody cites in AI answers and nobody ranks is usually a site nobody has indexed, so check this before recommending any AI-visibility work.

## 4. What crawlers and AI engines actually receive

On a JavaScript app (`<div id="root">`, Vite, client-side React):

```bash
for ua in "GPTBot" "ClaudeBot" "PerplexityBot" "Googlebot"; do
  for u in $(cat raw/sitemap_urls.txt | head -20); do
    curl -s -A "Mozilla/5.0 (compatible; $ua)" "$u" | md5sum; done; done | sort | uniq -c
```

Every route hashing to the same value as the homepage means AI crawlers, which run no JavaScript, see one page with one title. That is the headline of an AEO audit. The fix is often already in the codebase (whatever pre-renders the blog). In the document, say how to see it: View Source (Ctrl+U) shows what a crawler gets; Inspect Element shows the repaired DOM.

## 5. Quick extras worth a line each

- **Infinite thin pages:** request `/blog/page/999` and `/tag/made-up-slug`. A 200 that is self-canonical and indexable means unlimited thin URLs.
- **Old domains and storefronts** still live without redirects.
- **Schema:** compare every JSON-LD block against the visible page (copied blocks and placeholder phone numbers are common). Never mark up third-party ratings as the site's own.
- **Bot walls:** a 403 or a tiny 200 to a script is usually a bot block, not a dead page. Retry with a browser User-Agent and a pause before reporting it.

## 6. The root cause

Users report symptoms; sell them the cause. Before writing, look for the one thing behind most of the list (a single-page architecture, a wrong base URL, a CMS template) and lead the technical section with it, plus a table: symptom → why it happens → the one fix.

## The fix list CSV (optional)

`{Client} - Tech Fix List.csv`: `#,Issue,Evidence,Fix,Affected pages,Priority,Effort`. Group by template: one template bug on 400 URLs is one row. Re-run every row live before it ships.
