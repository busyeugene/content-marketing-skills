---
description: "Multi-agent campaign: anchor asset (article or landing page) → reviewed → parallel email, social, carousel and thread assets → consistency review"
argument-hint: "<campaign topic or product feature> [--anchor article|landing] [--keyword <kw>]"
---

# Campaign pipeline

Launch a campaign around `$ARGUMENTS`: one anchor asset, then every supporting asset in parallel, all telling the same story with the same facts.

## Rules

1. Read `${CLAUDE_PLUGIN_ROOT}/skills/_shared/multi-agent-protocol.md` first.
2. Steps in order, outputs on disk, CHECKPOINTs via AskUserQuestion, stop on failure. Nothing is sent or published.
3. Spawn agents as `content-marketing-skills:<agent>` (fallback: `general-purpose` + agent file).

## Pre-flight

1. Parse topic and anchor type (ask if missing). Run ID = `<YYYY-MM-DD>-campaign-<slug>`.
2. Collect the campaign facts once into `facts.md`: the offer, the CTA and URL, approved claims and their sources, proof points, dates. Ask the user for anything missing. Every agent works only from this file and the anchor.

### CHECKPOINT 1 — approve facts.md

## Step 1 — Anchor

- **Article anchor:** run the `/content-marketing-skills:article` steps 1–5 (research, brief, draft, review, fix).
- **Landing anchor:** spawn 1 × `content-writer` with the `landing-page-copy` skill and `facts.md` → `landing/<slug>.md`; then in parallel 1 × `fact-checker` and 1 × `editor`; then one fix round.

### CHECKPOINT 2 — approve the anchor

## Step 2 — Supporting assets (parallel)

In one message, spawn:
- 1 × `content-writer` with `email-copy`: announcement email + 2-step follow-up → `emails/<slug>-campaign.md`
- 1 × `social-repurposer` with `social-post` → `social/<slug>-linkedin.md`
- 1 × `social-repurposer` with `repurpose-linkedin-carousel` → `social/<slug>-carousel-*`
- 1 × `social-repurposer` with `repurpose-threads-x` → `x/<slug>-v1.md`

Each gets the anchor, `facts.md`, and the angle list showing what its siblings use.

## Step 3 — Consistency review

Spawn 1 × `editor` reading every asset together against `facts.md`: same CTA and URL everywhere, no claim missing from `facts.md`, no repeated hooks, voice consistent. Route fixes to the owning agent once.

## Report

Every file with a one-line "what to do with it", in launch order. Set `state.json` to `complete`.
