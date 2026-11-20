---
description: "Multi-agent content plan: parallel competitor + own-site research → gap analysis → scored, de-cannibalised calendar with brief stubs"
argument-hint: "<own domain> <competitor1,competitor2,...> [--horizon month|quarter|half] [--cadence N/week]"
---

# Content plan pipeline

Build a competitor analysis and a content calendar for `$ARGUMENTS` with a team of agents. You orchestrate; agents research and decide.

## Rules

1. Read `${CLAUDE_PLUGIN_ROOT}/skills/_shared/multi-agent-protocol.md` first and follow it.
2. Steps in order, outputs on disk, CHECKPOINTs via AskUserQuestion, stop on failure.
3. Spawn agents as `content-marketing-skills:<agent>` (fallback: `general-purpose` + agent file).

## Pre-flight

1. Parse own domain, competitors (max 10), horizon (default quarter), cadence. Run ID = `<YYYY-MM-DD>-plan-<domain>`.
2. Resume check on `state.json`.
3. If no competitors were given, spawn one `seo-researcher` to suggest organic competitors, split by market, and ask the user to confirm the list. Flag any that look like partners or suppliers.
4. Ask what the blog is for (pipeline, signups, authority, support deflection). This changes scoring.
5. Reuse `competitors/<date>-raw.json` if it is under 30 days old.

## Step 1 — Research (parallel)

In one message (max 6 at a time; batch if more):
- 1 × `seo-researcher` per competitor → `competitor-<domain>.md/.json` (per `competitor-analysis` skill, steps 2–5 for that domain).
- 1 × `seo-researcher` for the own domain: content inventory with H1–H3 per URL, plus the same metrics → `own-site.md/.json`.
- 1 × `seo-researcher` for keyword gap and, if configured, Search Console signals → `gaps.md/.json`.

Check that every file exists, metrics share one tool and country database, and failures are listed.

## Step 2 — Competitor report

Spawn 1 × `content-strategist` with all files and the `competitor-analysis` skill → `competitors/<date>-report.md` + raw JSON.

### CHECKPOINT 1

Show the executive summary and top plays. Options: continue to calendar / adjust competitors or focus / stop.

## Step 3 — Calendar

Spawn 1 × `content-strategist` with the same files, the report, and the `content-calendar` skill. It must route each candidate by SERP format, enforce one owner per keyword, check the own-site inventory for existing pages, and split Plan A (refreshes) from Plan B (new pages) → `calendar/<horizon>-<YYYY-MM>.md` + stubs.

Verify in the main thread with a script: no keyword owned twice, one stub per must-write row, row count equals slots (or an honest shortfall is stated).

### CHECKPOINT 2

Show the summary. Options: approve / re-weight priorities / stop. Then offer to run `/content-marketing-skills:article` for the first must-write entry.

## Report

Files created, biggest gap, biggest threat, number of new pages vs refreshes. Set `state.json` to `complete`.
