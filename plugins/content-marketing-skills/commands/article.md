---
description: "Multi-agent article pipeline: parallel SERP research → brief → draft → parallel fact-check + edit → fixes → optional publish"
argument-hint: "<target keyword> [--refresh <url>] [--publish webflow|wordpress] [--skip-brief briefs/<slug>.md]"
---

# Article pipeline

Produce a publication-ready article for `$ARGUMENTS` with a team of agents. You are the orchestrator: you spawn agents, read their files, and stop at checkpoints. You do not write the article yourself.

## Rules

1. Read `${CLAUDE_PLUGIN_ROOT}/skills/_shared/multi-agent-protocol.md` first and follow it.
2. Execute steps in order. Each step writes its files to `.content-runs/<run-id>/` (or the skill's normal output path) before the next starts. Read prior outputs from disk.
3. Stop at every CHECKPOINT and ask with AskUserQuestion.
4. If an agent fails or returns empty, stop and ask. Do not fill the gap yourself.
5. Spawn agents as `content-marketing-skills:<agent>`; if unavailable, use `general-purpose` with the agent file pasted in.

## Pre-flight

1. Parse the keyword and flags from `$ARGUMENTS`. Slug = kebab-case keyword. Run ID = `<YYYY-MM-DD>-<slug>`.
2. Check `.content-runs/<run-id>/state.json`; offer resume or fresh start if it is `in_progress`.
3. Check `editorial-guidelines.md` exists. If not, offer to run the `editorial-guidelines` skill first, or continue with the shared voice reference.
4. List which data sources are live (Ahrefs MCP, Firecrawl, SE Ranking, Search Console). Print missing ones up front.
5. Check for cannibalisation: search the user's sitemap or `posts/` for a page already targeting this keyword. If one exists, recommend `--refresh` and ask.

## Step 1 — Research (parallel)

Skip if `--skip-brief` was given.

In one message, spawn:
- 1 × `seo-researcher`: keyword data, related terms, questions, SERP top 10 → `research-keywords.md/.json`.
- After it returns the top-10 URL list, spawn 3–4 × `seo-researcher`, each with 2–3 URLs to scrape and extract per `${CLAUDE_PLUGIN_ROOT}/skills/content-brief/SKILL.md` step 3 → `research-serp-<n>.md/.json`.
- If `--refresh` was given: 1 × `seo-researcher` to fetch the current page and, if Search Console is configured, its queries → `research-current.md`.

Check the files: all URLs covered or failures listed, no uniform/broken extractions.

## Step 2 — Brief

Spawn 1 × `content-strategist` with every research file path and the `content-brief` skill. Output: `briefs/<slug>.md`.

Verify: outline sums within ±20% of target, competitor table complete, "Must include" box filled, "Keywords kept off this page" present.

### CHECKPOINT 1 — approve the brief

Show the title options, angle, outline, and open questions. Options: approve / request changes / stop. Lock the outline once approved.

## Step 3 — Draft

Spawn 1 × `content-writer` with the brief, guidelines path, and the `blog-post` skill. Output: `posts/<slug>.md`. Reject the draft and re-run if its headings differ from the approved outline.

## Step 4 — Review (parallel)

In one message, spawn:
- 1 × `fact-checker` → `review-facts.md`
- 1 × `editor` → `review-editorial.md`

Give each the draft and the brief, nothing about the other's work.

## Step 5 — Fix loop

Spawn the `content-writer` again with both review files. Then re-run the reviewers on changed sections only. Maximum two loops. Re-verify every remaining critical yourself.

### CHECKPOINT 2 — approve the draft

Show word count, review verdicts, open `{TODO}` markers, and any findings the writer rejected with reasons. Options: approve / another fix round / stop.

## Step 6 — Publish (optional)

Only if `--publish` was given or the user asks now. Spawn 1 × `cms-publisher` with the platform skill. It dry-runs first; show the payload summary.

### CHECKPOINT 3 — approve the write

Ask: create as draft / publish live / stop. Live requires an explicit yes for this item.

## Report

List every file created in order, the review verdicts, open TODOs, and the published URL if any. Set `state.json` to `complete`.
