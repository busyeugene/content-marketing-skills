# SEO best practices — canonical checklist

Referenced by `content-brief`, `blog-post`, `seo-audit`, `proofreading-style-check`, `landing-page-copy`. This is the default ruleset; each skill should let the user override per run.

## 1. Search intent match

Before writing anything, classify the target query:

- **Informational** — "what is", "how to", "guide", "examples". Goal: educate. Format: long-form article, listicle, tutorial.
- **Navigational** — brand or product name. Goal: direct to the right page. Format: hub/overview.
- **Commercial investigation** — "best", "vs", "alternatives", "review". Goal: compare options. Format: comparison table + verdict.
- **Transactional** — "buy", "pricing", "demo", "free trial". Goal: convert. Format: landing page.

The content format must match the intent of the top-ranking results. If the SERP is 10 listicles and you write a long-form essay, you will not rank.

## 2. Title tag

- 50–60 characters (≤600 px).
- Primary keyword in the first 60% of the title.
- One emotional or specificity hook (number, year, proof word). Avoid clickbait.
- Unique across the site — never duplicate a title.

## 3. Meta description

- 140–160 characters.
- Include the primary keyword once (naturally).
- Include a clear value proposition and, where appropriate, a CTA verb.
- Not used as a ranking signal, but drives CTR.

## 4. URL slug

- Lowercase, hyphen-separated.
- 3–5 words max, contains the primary keyword.
- No stop words unless they change meaning.
- No dates, no category nesting unless the site's IA requires it.

## 5. Heading structure

- Exactly one `<h1>`, matching the title intent (not necessarily identical text).
- `<h2>` for main sections, `<h3>` for subsections. Never skip levels.
- Each `<h2>` should map to a user sub-question or SERP PAA.
- Include the primary keyword in the `<h1>` and at least one `<h2>`; use semantic variants elsewhere.

## 6. On-page content

- **First 100 words** must contain the primary keyword and state what the reader will get.
- **Entity coverage**: include the top 10–15 entities that appear across the top-ranking pages (extract from the SERP scrape).
- **PAA coverage**: answer every "People Also Ask" question in a dedicated sub-section.
- **Word count**: match the median of the top 10 results ±20%. Do not pad.
- **Readability**: Flesch ≥ 60 for B2B SaaS. Short sentences. Active voice.
- **Originality**: include at least one piece of information not present in any competing article (data point, opinion, framework, case study).

## 7. Internal linking

- Every new article links to 3–5 existing pages using descriptive anchor text.
- Every new article receives at least one link from an existing high-authority page (update the referrer post after publish).
- Link to pillar/hub pages from cluster pages and vice versa.

## 8. External linking

- 2–4 outbound links to authoritative sources (studies, official docs, primary research).
- `rel="noopener"` for all external links opening in new tabs.

## 9. Media

- One hero image with descriptive `alt` (not keyword-stuffed).
- Every screenshot/diagram has alt text describing its content.
- File names: `hyphen-case-descriptive.webp`. Serve as WebP/AVIF.
- Lazy-load below the fold.

## 10. Schema

- `Article` / `BlogPosting` for blog posts; `Product` or `SoftwareApplication` for product pages; `Organization` site-wide with `sameAs` links.
- `FAQPage` and `HowTo` no longer produce rich results for most sites. Use them only if they describe the visible page; never treat adding them as an SEO fix.
- Include `author`, `datePublished`, `dateModified`.
- Every value in the markup must be visible on the page. No self-awarded ratings, no third-party ratings about yourself, no placeholder phone numbers or addresses.

## 10b. Keyword ownership

- One primary keyword has exactly one owner page across the whole site (blog, landing pages, programmatic pages).
- Two keywords that share 3+ of their top-10 ranking URLs are one intent: one page.
- A secondary keyword with more search volume than its page's primary is a red flag — usually a homograph or a wrongly chosen primary.

## 11. Core Web Vitals targets

- LCP < 2.5s
- INP < 200ms
- CLS < 0.1

## 12. E-E-A-T signals

- Named author with a bio page and credentials.
- Original research, quotes, or first-hand experience where possible.
- Last-reviewed date visible on the page; refresh at least annually.
- Reviewer/fact-checker attribution for YMYL-adjacent topics.

## 13. Anti-patterns to avoid

- Keyword stuffing, exact-match anchor spam, AI-generated filler with no point of view, thin content <500 words for informational queries, orphan pages with no internal links, duplicate titles, pages that answer the query only below the fold.
