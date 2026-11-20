---
description: "Multi-agent SEO audit: parallel crawl, Core Web Vitals, Search Console, on-page and AI-crawler streams → verified, prioritised fix list"
argument-hint: "<domain or URL> [--depth quick|standard|full] [--refresh-queue]"
---

# Content audit pipeline

Audit `$ARGUMENTS` with parallel auditors, then verify and prioritise in the main thread.

## Rules

1. Read `${CLAUDE_PLUGIN_ROOT}/skills/_shared/multi-agent-protocol.md` and `${CLAUDE_PLUGIN_ROOT}/skills/seo-audit/SKILL.md` first.
2. Steps in order, outputs on disk, CHECKPOINTs via AskUserQuestion, stop on failure.
3. Spawn agents as `content-marketing-skills:<agent>` (fallback: `general-purpose` + agent file).

## Pre-flight

1. Parse target and depth (default standard). Run ID = `<YYYY-MM-DD>-audit-<domain>`.
2. Resume check on `state.json`.
3. List which sources are live: SE Ranking, PageSpeed key, Search Console, Firecrawl. Streams without a source are skipped and named in the report.
4. Build the URL sample once, centrally (sitemap + top pages), and save `sample.json`. Every stream uses the same sample.

## Step 1 — Audit streams (parallel)

In one message, spawn one `seo-auditor` per stream from the seo-audit skill's multi-agent table: `crawl`, `cwv`, `gsc` (if configured), `onpage-1..n` (≈10 URLs each), `ai-crawlers`. Each writes `audit-<stream>.md/.json`.

## Step 2 — Verify and merge (main thread)

1. Group template-level issues across streams.
2. Re-fetch every critical finding yourself (browser User-Agent, redirects off). Drop or downgrade anything you cannot reproduce, and say so.
3. If several streams report the same outage-like failure, check whether the site was simply down during the run before reporting it.
4. Score and write `audits/<date>-<domain>.md` + `.raw.json` per the skill's template.

### CHECKPOINT 1

Show the score, the top 10 actions, and anything downgraded during verification. Options: done / build a refresh queue / stop.

## Step 3 — Refresh queue (optional)

If `--refresh-queue` was given or chosen: spawn 1 × `content-strategist` with the audit and the `content-calendar` skill in refresh-only mode → `calendar/refresh-<YYYY-MM>.md`.

## Report

Report path, criticals, striking-distance count, findings dropped at verification. Set `state.json` to `complete`.
