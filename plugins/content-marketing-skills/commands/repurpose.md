---
description: "Multi-agent repurposing: one source article → LinkedIn posts, X/Threads thread, carousel, and newsletter blurb in parallel, with a cross-format collision check"
argument-hint: "<path or URL to source> [--formats linkedin,x,threads,carousel,newsletter]"
---

# Repurpose pipeline

Turn the source in `$ARGUMENTS` into several channel formats at once.

## Rules

1. Read `${CLAUDE_PLUGIN_ROOT}/skills/_shared/multi-agent-protocol.md` first.
2. Outputs on disk, CHECKPOINT via AskUserQuestion, stop on failure. Nothing is published by this pipeline.
3. Spawn agents as `content-marketing-skills:social-repurposer` (fallback: `general-purpose` + agent file).

## Step 1 — Angles (main thread)

1. Read the source (local file, or fetch the URL via the scraping chain).
2. Extract 6–10 candidate angles: strongest number, most contrarian claim, one practical tactic, a failure story, a short framework, a quotable line. Record which numbers exist in the source — no other numbers may appear in any output.
3. Assign a different primary angle to each format. Write `angles.md` with the assignment table.

### CHECKPOINT 1

Show the angle table. Options: go / swap angles / drop formats.

## Step 2 — Draft (parallel)

In one message, spawn one `social-repurposer` per format (default: linkedin, x, carousel, newsletter). Each gets the source path, `angles.md`, its own angle, the angles its siblings own, and its skill:

| Format | Skill | Output |
|---|---|---|
| linkedin | `social-post` | `social/<slug>-linkedin.md` |
| x / threads | `repurpose-threads-x` | `x/<slug>-v1.md` / `threads/<slug>-v1.md` |
| carousel | `repurpose-linkedin-carousel` | `social/<slug>-carousel-copy.md` + `.html` |
| newsletter | `email-copy` (newsletter issue) | `emails/<slug>-newsletter.md` |

## Step 3 — Cross-format check (main thread)

Read every output yourself. Check with a script: every number appears in the source; no 8-word run repeats across formats; hooks are distinct; character limits hold. Send failures back to the owning agent once.

## Report

Each file with its angle and a one-line "how to use it". Set `state.json` to `complete`.
