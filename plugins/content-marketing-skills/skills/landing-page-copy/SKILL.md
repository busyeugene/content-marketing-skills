---
name: landing-page-copy
description: "Use when the user wants to draft landing page copy — product page, feature page, pricing page, lead magnet gate, or campaign page. Produces full copy for every standard section (hero, social proof, features, objections, FAQ, CTA) with optional variants."
version: 2.0.0
license: MIT
allowed-tools: [Read, Write, Edit, Glob, AskUserQuestion]
---

# Landing Page Copy

Draft a full landing page section by section, matching the brand's editorial voice. Produces a structured markdown file a designer or CMS can implement against.

## Setup

No keys required.

## Inputs

1. **Page type** — product / feature / pricing / lead magnet / campaign / use case / integration.
2. **Product or offer** — one sentence.
3. **ICP / target visitor** — who is this for and what problem brought them here? Inherit from `editorial-guidelines.md` if present.
4. **Awareness stage** — unaware, problem-aware, solution-aware, product-aware, most-aware (Eugene Schwartz).
5. **Primary outcome** — the one thing the page must make happen (demo booked, free trial started, download, waitlist signup).
6. **Proof points** — numbers, customer logos, quotes, case studies, awards, integrations. Ask the user to paste whatever they have.
7. **Key objections** — the top 3–5 reasons a qualified visitor would still not convert.
8. **Competitive differentiator** — what do we do that no one else does, in one sentence.
9. **Number of hero variants** — default 3.

Use `AskUserQuestion` for page type and awareness stage.

## Process

### 1. Load voice and context

- Read `editorial-guidelines.md` (or fall back).
- Read any linked assets (existing product page, competitor pages, internal brand doc).

### 2. Map awareness to message strategy

- **Unaware:** lead with the problem, not the product. The hero is a story or observation, not a feature claim.
- **Problem-aware:** lead with agitation + name the outcome. Product appears mid-page.
- **Solution-aware:** lead with the differentiator. Compare to alternatives within the page.
- **Product-aware:** lead with proof. The reader already knows what you are — they need reasons to pick you today.
- **Most-aware:** lead with the offer and remove friction. Shorter page, bigger CTA.

### 3. Draft sections

Standard section stack (include only the ones that fit the page type and awareness stage):

**Hero**
- **Headline** — the promise. Specific, outcome-focused, ≤12 words. Never generic ("Grow faster").
- **Subheadline** — the mechanism ("by doing X") and the proof or differentiator. ≤25 words.
- **Primary CTA** — verb + outcome ("Book a demo", "See it live", not "Learn more").
- **Secondary CTA** (optional) — low-commitment alternative.
- **Hero visual description** — one sentence for the designer.

**Social proof bar** — 4–6 customer logos or 1 strong stat.

**Problem / agitation** (unaware and problem-aware only) — 2–3 short paragraphs.

**Solution / how it works** — 3 steps, each with a one-line headline and a 1–2 sentence explainer.

**Features** — 3–6 feature blocks. Each block:
- Feature name (product language, not marketing fluff)
- One-sentence benefit (what the reader gets, not what the feature does)
- 2–3 bullet details
- Optional: small visual description

**Proof section** — customer quote + stat + linked case study. Repeat 2–3 times.

**Comparison** (solution-aware and product-aware) — head-to-head table against 1–2 named or unnamed alternatives.

**Objection handling** — 3–5 FAQ-style blocks addressing the objections the user provided. Phrase as the objection itself ("Isn't this just a spreadsheet with a pretty UI?") followed by a direct answer.

**FAQ** — 5–8 genuine questions, each with a 2–4 sentence answer. Answer in the first sentence; AI search engines quote these blocks.

**Closing CTA** — second pass at the primary CTA with a different framing. End the page on action, not a footer.

**Trust signals** — security, compliance, uptime, number of customers, integrations.

### 4. Variants

For the hero:
- Produce 3 headline + subheadline variants across different angles (outcome-led, mechanism-led, contrarian).
- Mark one as the recommended default with a one-line reason.

### 5. Voice and constraints

- Obey editorial guidelines banned words and voice.
- No hype adjectives in the hero — specificity beats enthusiasm.
- Every feature block must pass the "so what?" test — if the benefit isn't obvious, rewrite.
- Every claim tied to a number should cite the source (even if the source is "internal Q3 2026 data").
- Buttons always start with a verb.

### 6. Write the file

Write to `landing/<page-name>.md`:

```markdown
# Landing — {page name}

**Type:** {product/feature/…}
**Audience:** {ICP}
**Awareness stage:** {stage}
**Primary outcome:** {goal}
**Differentiator:** {one sentence}

## Hero variants

### Variant 1 (recommended) — {angle}
- **Headline:** {…}
- **Subheadline:** {…}
- **Primary CTA:** {…}
- **Secondary CTA:** {…}
- **Visual:** {…}
- **Why this one:** {1 line}

### Variant 2 — {angle}
{…}

### Variant 3 — {angle}
{…}

## Social proof bar

{content}

## Problem

{content}

## How it works

**Step 1 — {name}**
{explainer}

**Step 2 — {name}**
{explainer}

**Step 3 — {name}**
{explainer}

## Features

### {Feature name}
**What you get:** {benefit}

- {detail}
- {detail}
- {detail}

**Visual:** {one line for designer}

{repeat}

## Proof

> {customer quote}
> — {name}, {role}, {company}

**Stat:** {number + context}
**Case study:** [{title}]({url})

{repeat}

## Comparison

| | Us | Alt 1 | Alt 2 |
|---|---|---|---|
| {dimension} | ✅ | ❌ | ✅ |

## Objections

### "{objection phrased as the reader would say it}"
{answer, 2–4 sentences}

{repeat}

## FAQ

### {question}
{answer}

{repeat}

## Closing CTA

**Headline:** {…}
**Subhead:** {…}
**CTA button:** {…}

## Trust signals

- {signal}
- {signal}
```

### 7. Print summary

One block: path, section count, recommended hero variant, any sections skipped.

## Multi-agent mode

For one page, this skill runs fine in a single thread; add review agents at the end. For a set of pages (industries, integrations, alternatives), use the plugin's agents (see `${CLAUDE_SKILL_DIR}/../_shared/multi-agent-protocol.md`):

1. **Write one pilot page yourself** and get it approved. It calibrates every later page.
2. **Assign before you spawn.** Generate a table — one row per page: its single question, its one-sentence argument, the neighbour page it must stay clear of, and its proof assets (testimonial, stat, case study). Cap each asset at about two pages.
3. **One `content-writer` per page**, each with its own row, the pilot, and its own output file.
4. **Review in parallel:** a `fact-checker` against live sources, and an `editor` reading on a phone-width mental model. Then run a cross-page sameness check in the main thread (repeated openings, repeated arguments, repeated sentences).
5. **Fix lists give meaning, not wording.** Prescribed wording makes parallel writers produce the same line.

## Lessons from production

- **Pages built from one template with swapped nouns read as near-copies.** Readers notice a repeated argument more than a repeated phrase. Give each page a different argument, not just different nouns.
- **Example sentences in a brief become openings everywhere.** Do not prescribe sentence shapes; to fix a repeated opening, change the structure, not the first noun.
- **Re-run keyword checks after every claim fix.** Fixing a claim often deletes the only instance of the keyword.
- **"X alternative" (singular) is a landing page; "X alternatives" (plural) is a listicle.** Read the SERP first; acronyms often belong to another industry.
- **Honesty about a specific limit persuades; doubt about overall worth kills the page.** Put limits in a "Not for you if…" block or the FAQ, never next to a CTA, and make every "not for" row true.
- **Could a competitor write this heading about themselves?** Then rewrite it. Keep SEO and research jargon out of visible copy.
- **One CTA, repeated.** Ranking pages often run several competing CTAs; that is not a reason to copy them.
- **Use real screenshots.** A drawn mockup is a claim about the product.
- **Never self-award ratings** or add rating schema about yourself.
- **Proof discipline.** Never invent a metric, logo, or quote; leave `{TODO: proof needed}` or `[CLIENT TO CONFIRM: …]` and list them at the end. Agents assemble believable quotes from fragments — verify every quote appears word for word in a saved source. Re-pull every number before launch; proof cards drift from the case studies they cite.
- **Comparison pages.** Re-check each rival's live site before writing. Include a row that shows your own limit and concede the rival's real wins. No false crosses. Write "compare", not "switch from", unless customers actually switched, and never imply an integration that does not exist. Write "doesn't list X", not "doesn't have X".
- **Match voice by measurement** against an approved page (contraction rate, sentence length), not by impression.

## Fallbacks

- **Unclear ICP or awareness stage:** ask before drafting. Generic copy is worse than no copy.
- **No proof points provided:** include `{TODO: proof needed}` placeholders and list them explicitly at the end of the file so the user can backfill.

## Verification

1. File exists under `landing/`.
2. Contains all applicable sections for the page type.
3. 3 hero variants with one marked recommended.
4. No banned words.
5. Every CTA button text starts with a verb.
6. Proof/stat placeholders explicitly called out if proof wasn't provided.
