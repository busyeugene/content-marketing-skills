---
name: repurpose-linkedin-carousel
description: "Use when the user wants to turn a blog post or article into a LinkedIn carousel. Extracts the key points, sequences them into slide copy, then renders a 1080px HTML carousel ready for PDF export (or hands off to an installed carousel/design skill)."
version: 2.0.0
license: MIT
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash, AskUserQuestion]
---

# Repurpose → LinkedIn Carousel

Turn any article into a LinkedIn carousel. This skill handles the content strategy side (what the carousel should say) and renders a self-contained HTML carousel. If you have a dedicated carousel or design skill installed, it hands rendering off to that instead.

## Setup

No keys required. Optional: Chrome or Playwright for automatic PDF export.

## Inputs

1. **Source** — path to a blog post file, or a URL (fetched via the shared scraping chain).
2. **Slide count** — 5, 6, 8, 10. Default 8.
3. **Carousel angle** — the single takeaway the carousel must deliver. If the user doesn't know, propose 3 angles from the article and let them pick.
4. **CTA** — what the final slide asks for (follow, comment, link click, lead magnet download).
5. **Design preset** — optional: `minimal`, `editorial`, or `brand` (uses colours and fonts from `editorial-guidelines.md`). Passed through if an external carousel skill does the rendering.

Use `AskUserQuestion` for slide count and angle selection.

## Process

### 1. Load voice and source

- Read `editorial-guidelines.md` if present — the carousel must match the brand voice.
- Read the source article (or scrape the URL).

### 2. Extract the spine

From the source, pull:
- The single strongest claim
- The 5–10 supporting points that could each fill one slide
- The 2–3 numbers or data points that could anchor a slide
- The one-line closer that ties the carousel to the reader's next action

### 3. Pick the angle

If the user didn't specify, propose 3 candidate angles:
- **Listicle** — "N things about X" (crowd favorite, safe)
- **Contrarian** — "Why most people get X wrong" (high engagement, higher risk)
- **Framework** — "The X-step framework for Y" (high shareability, higher effort)

Each proposal names the likely hook slide text. The user picks.

### 4. Sequence the slides

Standard LinkedIn carousel structure:

1. **Cover slide** — the hook. One big claim or number. Must stop scroll in 1 second.
2. **Context slide** — the "why this matters to you" in one sentence + one data point.
3. **Slides 3 through N–2** — the body. One point per slide. Each slide:
   - Slide headline (≤7 words, big type)
   - Slide body (≤25 words, supporting the headline)
   - Optional: tiny footer with page number ("2/10")
4. **Penultimate slide** — the summary: the 5-second version of the carousel.
5. **Final slide** — the CTA. One instruction, one link or handle.

### 5. Write slide copy

Draft copy for every slide respecting:
- Editorial guidelines voice and banned words
- LinkedIn mobile readability (big type = short lines)
- No marketing fluff — specificity beats enthusiasm
- Avoid orphan words on the last line of each slide

Save the slide copy as intermediate input at `social/<slug>-carousel-copy.md`:

```markdown
# Carousel copy — {slug}

**Angle:** {angle}
**Slide count:** {n}
**CTA:** {action}

---

## Slide 1 — cover

**Headline:** {big text}
**Subline:** {optional}
**Visual note:** {one line for designer or for the carousel skill's default visual}

---

## Slide 2 — context
{same structure}

---

{…}

## Slide {N} — CTA

**Headline:** {ask}
**Body:** {1 line}
**Link / handle:** {…}
```

### 6. Render the carousel

**If a dedicated carousel/design skill is installed** (for example one named `carousel`), invoke it with the slide copy file, the optional design preset, and the output path `social/<slug>-carousel.html`, and request a PDF if it supports one.

**Otherwise, render it yourself** as a single self-contained HTML file at `social/<slug>-carousel.html`:

- One `<section class="slide">` per slide, each exactly 1080×1080px (or 1080×1350 for 4:5), with `page-break-after: always; break-after: page;`.
- `@page { size: 1080px 1080px; margin: 0; }` so print-to-PDF produces one slide per page.
- Brand colours and fonts from `editorial-guidelines.md` if listed; otherwise a neutral palette: one background, one text colour, one accent used only for emphasis.
- Every slide shows the counter ("03 / 08") and the handle.
- Inline all CSS; load web fonts only from Google Fonts and wait for them before export.

Then export the PDF if a headless browser is available (Chrome or Playwright `page.pdf()` with `preferCSSPageSize: true`) to `social/<slug>-carousel.pdf`. If not, tell the user to open the HTML and print to PDF with margins set to none.

### 7. Draft the LinkedIn post that accompanies the carousel

Optionally invoke the `social-post` skill in `carousel-teaser` mode to produce a 3-variant LinkedIn post that introduces the carousel. Save under `social/<slug>-carousel-post.md`.

### 8. Print summary

One block: slide copy path, carousel HTML path, optional PDF path, optional teaser post path.

## Lessons from production

- **Six to eight slides is the default.** Three to five (cover plus picks) works for simple pick-lists. One idea per slide.
- **Every slide carries a counter ("03 / 08") and the author's handle.** The cover has the hook plus a swipe cue; the last slide is one action.
- **Slide copy runs 30–40% shorter than the post.** At most three font sizes and three text colours; the accent colour only marks meaning.
- **Design for feed size.** A square slide displays at roughly 360px wide on mobile, so the smallest text lands near 9px. Blurred shadows turn to smudge, and a 12-row list is illegible. Review on a contact sheet rendered at feed width.
- **The cover headline must not repeat the document title**, which LinkedIn prints next to it.
- **PDF export:** every slide gets `page-break-after: always; break-after: page;`, the print page size equals the slide size, and margins are zero. Upload as a Document post, not images.
- **Rendering gotchas:** wait for web fonts before capture; use a fresh browser profile per headless render or you may get a stale image back; avoid manual `<br>` in headlines and use `text-wrap: balance` to prevent one-word last lines; prefix your CSS classes so shared styles do not restyle them.
- **Never let an image model draw text or logos.** Generate the scene, then set type in HTML.
- **Show two or three visual directions with one proof slide first.** A correct, clean design can still be rejected as soulless; calibrate before producing the full deck.

## Fallbacks

- **Source unavailable:** ask the user to paste the article or point to a local file.
- **Rendering fails:** still write the slide copy file so the user can render it later.
- **PDF export unavailable:** provide the HTML and the print-to-PDF instruction.

## Verification

1. Slide copy file exists with exactly the requested number of slides.
2. Every slide has a headline and body.
3. Cover slide's headline is ≤7 words.
4. Final slide has a single, clear CTA.
5. An HTML file exists at `social/<slug>-carousel.html` with one section per slide, and every slide shows a counter.
