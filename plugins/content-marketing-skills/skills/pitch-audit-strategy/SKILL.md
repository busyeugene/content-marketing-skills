---
name: pitch-audit-strategy
description: "Use when the user wants to win or onboard an SEO / content client: audit a prospect's site, analytics and AI visibility, then write a client-ready strategy (roadmap document, 10-row summary table, SERP-checked content plan, 12-month projection) and, optionally, a one-page pitch site to present on a sales call. Triggers on 'audit this prospect', 'pitch for {domain}', 'SEO strategy for a new client', 'roadmap for {client}', 'something to show on a call'. Not for a single workstream on its own (use seo-audit, competitor-analysis or content-calendar)."
version: 1.0.0
license: MIT
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash, WebFetch, WebSearch, AskUserQuestion]
---

# Pitch, audit and strategy

Take a prospect from a domain name to a strategy you can defend live on a sales call: what is broken, what the analytics actually say, who the search engines and AI engines name instead of them, what to publish, what to expect, and a page to present it from.

This is the simplified version of a process run on dozens of B2B SaaS, agency, e-commerce and local-business audits. Every rule below exists because skipping it once produced a figure a client could check and prove wrong.

## The end results

| File | What it is |
|---|---|
| `{Client} - SEO & Content Roadmap.md` | The deliverable. Written to the client, copy-paste-ready fixes, the source of truth for everything else |
| `{Client} - Roadmap Table.csv` | Exactly 10 rows: `Action,Description,Timeline,Priority,Outcomes,Deliverables` |
| `{Client} - Content Plan.csv` | Every planned page with keyword, volume, what ranks today, AI Overview yes/no, page type, month |
| `{Client} - Tech Fix List.csv` | Optional: check, result, evidence, fix, priority |
| `{Client}/site/index.html` | Optional: the pitch page, one self-contained file, deployed to its own URL |
| `{Client}/raw/` | Every export, API response and script output the figures came from. Never deleted |

## Setup

Every key is optional. With none, the skill still runs on WebFetch, WebSearch, curl and whatever exports the client sends, and says which figures it could not get.

| Tool | Used for | Key |
|---|---|---|
| Google Search Console + GA4 | The traffic picture, the baseline for the projection | Client's own exports (CSV), or `GSC_*` / `GA4_*` service accounts, or an MCP that reads them (e.g. SEO Gets) |
| Ahrefs | Keyword volume, KD, organic keyword count, competitors, backlinks | Ahrefs MCP, or the client-side UI export (the most trusted volume source) |
| SE Ranking | Cheap first-pass keyword volumes and ideas | `SE_RANKING_API_KEY` |
| DataForSEO | Live Google SERPs (AI Overview + the URLs it cites), Google Ads volume, one-off AI-engine answers | `DATAFORSEO_LOGIN`, `DATAFORSEO_PASSWORD` |
| Jina Reader / Firecrawl | Reading pages as text, heading outlines of what ranks, a second reader to confirm a defect | `JINA_API_KEY`, `FIRECRAWL_API_KEY` |
| An AI-visibility tracker | Repeated prompt scans across ChatGPT, Gemini, Perplexity, Google AI Overviews and AI Mode | Your tracker's token; or DataForSEO's LLM endpoints for a one-off baseline |
| Vercel (or any static host) | Publishing the pitch page | The Vercel CLI login |
| Headless Chrome | Screenshots of the page before it ships | none |

Before any paid run, check the balance. The expensive surprises are keyword-ideas endpoints (billed per returned keyword) and Google Ads volume (billed per task).

## Ask first, in one message

Use `AskUserQuestion` (or the first reply) for these, because each one changes the document:

1. **The Search Console and GA4 page exports, last 28 days.** Ask even if you expect a no. Plan on Search Console clicks: it is the number the client can check themselves next month.
2. **Who runs the strategy?** With you, or the client alone. If alone: no "From us / From you" next steps, task owners are the client's own roles, and you hand them a list of searches to track.
3. **Is social in scope, and which channels?** "No" means no social section at all.
4. **Is a pitch page wanted, and for what?** A leave-behind keeps the document's order; a live pitch leads with competitors.
5. **The client's own asks.** Each becomes its own section, never buried in a bigger one.

## Run order

Create `{Client}/` and `{Client}/raw/` first. Anything the client sends goes straight into `raw/`. Record every check in `raw/research-notes.md` as check → result → evidence (the exact command, URL or header).

### 1. Search the brand on its own

Before anything else, search the bare brand name. The top result, or the AI Overview, is sometimes a different business with the same name. That is a P0 finding, and only a fresh search shows it.

### 2. Read the site

Homepage, sitemap, 2 to 3 key pages: what they sell, to whom, pricing, CTAs, proof, the CMS. Look for previous domains or storefronts still live without redirects. If the site blocks fetches, say so: it may block Googlebot and AI crawlers too.

### 3. Analytics first

Run `${CLAUDE_SKILL_DIR}/scripts/ga4_gsc.py` on the two exports before the crawl and before any keyword work. Read `references/analytics-first.md`. It gives you the five numbers the whole strategy rests on: sitewide CTR and its upside, clicks by section, the CTR-leak list, clicks against conversions by section, and twin pages in real clicks.

Check the export's host against the live canonical host before quoting a figure. A URL-prefix property on the wrong host undercounts silently.

### 4. Technical check, then the one root cause

Run the battery in `references/tech-checks.md` (the `seo-audit` skill goes deeper if needed). Then look for the **one problem behind all the problems** and lead with it, with a table mapping each symptom to that cause. One architectural fix reads as decisive; ten tickets read as a chore list.

### 5. Competitors and AI visibility

Read `references/ai-visibility.md`. Build a prompt set from real buyer questions, run it across the five engines (tracker, or a one-off baseline), and record who gets named and which pages get cited. Before naming any rival in the document, check it is not the client's partner, supplier or integration.

### 6. Keywords and the content plan

Read `references/keywords-and-plan.md`. Every planned keyword is SERP-checked, volumes name their source, the biggest number is usually another business, and two keywords with the same results page are one post. Aim for 60+ real topics in the strategy, phased by evidence.

### 7. The 12-month projection

Read `references/projection.md`. Bottom-up from the scope, Today column measured, ranges only, outcomes conservative, deliverables honest.

### 8. Write the roadmap, then the table

Read `references/roadmap-template.md` for the document spine and the 10-row CSV. The `.md` is written first and is the source of truth: the CSVs and the page are rendered from it, never the other way round.

### 9. Verify before anything ships

Read `references/verify.md`. Re-derive every figure from `raw/`, diff the `.md`, the CSVs and the page against each other, check every URL, and run one cold read-through by a fresh agent that has not seen your reasoning.

### 10. The pitch page (only if asked)

Read `references/pitch-page.md`. One self-contained HTML file in the client's own brand, its own repo and URL, raw data 404ing on the live site, optional password.

### 11. Reply

Short: links to the files, 2 to 3 sentences on what you found, each client ask mapped to where it lives in the document, every judgment call and caveat (blocked fetches, missing exports, unverified volumes), and the live URL if a page shipped.

## Rules for the client documents

- **"You" is the client.** Our research, their findings. No meta notes, no "as you asked".
- **No tooling talk** in anything the client reads: no tool names, credits, quotas, units or scrapers. Say "search volume", not "the Ahrefs figure".
- **No intro letter.** The document opens on what is in it.
- **Name what already works.** Credit makes the criticism read as an assessment, not a sales pitch.
- **Every problem gets the fix written out**: the actual title tag, the filled-in template, the schema block, the sample outline.
- **Never invent** inventory, features, figures, customer names or examples. An unknown stays a visible `{placeholder}` and becomes a numbered question for the client.
- **Ranges, never promises.** A zero-volume keyword ships as `<10`. Quote search volume, never "traffic potential".
- **Flag gaps out loud.** "The keyword data held almost no buyer-intent terms, so we need a second pull" reads as candour; papering over it reads as a hole when the client finds it.
- **Your own pricing never reaches the client document** unless you put it there on purpose.
- **Keep clients apart.** Never name one client in another's deliverable, and check a "competitor" is not another client of yours before planning a page against it.

## Lessons from production

- **A clean "0 of N" is a failed fetch until proved otherwise.** Check the status code, the row count, whether money was charged for nothing, and whether your collector could see the item at all. "No figure" is not zero.
- **A 200 proves nothing.** Catch-all apps, bot walls and redirects all answer 200. Probe with redirects off, read the content type and the body size.
- **Summarising fetchers summarise; they do not prove.** Every finding gets a check, a result and evidence, and is re-run live before it ships. Sites change mid-engagement.
- **Parse HTML with a parser**, never a regex, and confirm any extraction defect with a second reader before reporting it. If a finding turns out to be your bug, say so.
- **When a tool's estimate and the client's analytics disagree, the analytics win**, and the document says which is which.
- **A client's claim is checked before it is acted on**, even when they are certain. It is still their call; you still say what you found.
- **A brief saying "we have no X pages" is grep-checked against the sitemap.** The slug is often not the one you expect.
- **Never mark up a third party's rating as the client's own `aggregateRating`.** Google's review-snippet guidance forbids aggregating ratings from other sites. Raise it with the client; do not quietly do it.
- **Start content in month 1, in parallel with the fixes.** A plan that queues content behind a fixes month looks slow on a sales call.
- **A count typed into prose drifts.** Every figure in the document comes from a script over `raw/`, and the sentence holding it is written after the data.

## Verification

1. The roadmap, the 10-row CSV and the content plan exist in `{Client}/`.
2. `raw/` holds every source a figure in them came from, and `raw/research-notes.md` has a check → result → evidence row for every technical finding.
3. `references/verify.md` checks all pass, including the negative test of the verifier itself.
4. A grep of the client files for tool names, your pricing and other clients' names returns nothing.
5. If a page shipped: the live URL returns the page's real `<title>`, and `raw/` files return 404 on it.
