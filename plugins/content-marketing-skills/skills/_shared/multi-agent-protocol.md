# Multi-agent protocol

Every pipeline command and every skill with a "Multi-agent mode" section follows these rules. They exist because hand-offs between agents lose detail, and an agent that is handed a hypothesis tends to come back with it confirmed.

## The team

| Agent | Model | Owns | Never does |
|---|---|---|---|
| `seo-researcher` | sonnet | SERP scrapes, keyword data, competitor page extraction | Writes copy or recommendations |
| `content-strategist` | opus | Angles, briefs, calendars, prioritisation | Scrapes the web in bulk |
| `content-writer` | sonnet | Articles, landing pages, emails from an approved brief | Invents stats, quotes, or customer names |
| `fact-checker` | sonnet | Verifying every claim, number, quote, link, product name | Edits for style |
| `editor` | sonnet | Voice, structure, SEO compliance, AI-writing tells | Adds new facts |
| `seo-auditor` | sonnet | Technical and on-page audits, GSC analysis | Fixes the site |
| `social-repurposer` | sonnet | LinkedIn, X, Threads, carousels, newsletter blurbs | Publishes |
| `cms-publisher` | sonnet | Webflow / WordPress writes, dry run first | Publishes live without a fresh "yes" |

Spawn them with the Agent tool as `subagent_type: "content-marketing-skills:<agent>"`. If that type is not available (plugin installed as loose skills), spawn `general-purpose` and paste the agent file from `${CLAUDE_PLUGIN_ROOT}/agents/<agent>.md` at the top of the prompt.

## Run directory

Each pipeline run writes to `.content-runs/<run-id>/`, where `run-id` is `<YYYY-MM-DD>-<slug>`. The orchestrator keeps `state.json` there:

```json
{ "pipeline": "article", "slug": "...", "status": "in_progress",
  "current_step": 3, "completed_steps": [1, 2], "files": [], "started_at": "", "last_updated": "" }
```

On start, if a `state.json` with `in_progress` exists for the same slug, offer to resume or start fresh.

## Hand-off contract

1. **Files, not memory.** Every agent writes its full output to the run directory and returns only a summary of 15 lines or fewer: the path, the verdict, counts, and blockers. The orchestrator reads files from disk; it never relies on what an agent said in chat.
2. **Self-contained prompts.** An agent knows only its prompt. Include the goal, the input file paths, the output path, the guidelines path, and what has already been ruled out.
3. **Give the material, not the conclusion.** Ask the fact-checker to verify the draft, not "confirm the stats are right". Ask reviewers to review the file, not to agree with the writer.
4. **One owner per file.** Parallel agents never write the same file. Reviewers write findings to their own file; only the writer edits the draft.
5. **Sources or it didn't happen.** Every number, quote, and named customer in a deliverable traces to a source the user gave or a URL a researcher fetched. Anything else becomes `{TODO: source needed}` — never a plausible guess.
6. **Report what fired.** Each research output ends with a "Sources used" block naming which tools and APIs actually returned data.

## Parallelism

- Fan out only independent work: one researcher per competitor or per batch of SERP URLs; reviewers on separate dimensions; repurposers on separate formats.
- Send parallel agents in a single message so they run at once.
- Cap at about 6 parallel agents per step, and 3 concurrent scrapes per host.
- Sequential where outputs feed each other: brief → draft → review → fix.

## Checkpoints and failure

- Stop at every `CHECKPOINT` and ask the user with AskUserQuestion. Approval covers that step only.
- If an agent fails or returns empty, stop, show the error, and ask how to proceed. Do not silently continue or fill the gap yourself.
- Never retry a write to an external system automatically.

## Review loop

Draft → parallel review (`fact-checker` + `editor`) → writer applies fixes → re-review only the changed sections. Stop after 2 loops; anything still open goes to the user as a list.
