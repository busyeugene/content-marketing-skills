# Content Marketing Skills for Claude Code

A multi-agent content team for [Claude Code](https://claude.com/claude-code), built for B2B SaaS and GTM marketers: 16 skills, 8 specialist agents, and 5 pipelines that take a keyword to a researched, fact-checked, edited, and published article, turn one post into a week of channel content, or take a prospect's domain to an audit, a strategy and a pitch page.

The rules inside come from production work across dozens of B2B content programs. Each skill has a **Lessons from production** section listing the failures it guards against: invented statistics, cannibalised keywords, CMS writes that return 200 and store nothing, audit false positives, and the writing patterns that make copy read as AI-generated.

## What's in the box

### Pipelines (multi-agent)

| Command | What happens |
|---|---|
| `/content-marketing-skills:article <keyword>` | Parallel SERP research → brief → **you approve** → draft → parallel fact-check + edit → fix loop → **you approve** → optional publish |
| `/content-marketing-skills:content-plan <domain> <competitors>` | One researcher per competitor, in parallel → competitor report → scored, de-cannibalised calendar with brief stubs |
| `/content-marketing-skills:content-audit <domain>` | Parallel audit streams (crawl, Core Web Vitals, Search Console, on-page, AI crawlers) → every critical re-verified → prioritised fix list |
| `/content-marketing-skills:repurpose <post>` | One source → LinkedIn, X/Threads, carousel, newsletter in parallel, each on a different angle, with a cross-format duplication check |
| `/content-marketing-skills:campaign <topic>` | Approved fact sheet → anchor asset → email, social, carousel, and thread in parallel → consistency review |

Each pipeline writes its working files to `.content-runs/<run-id>/`, stops for your approval at checkpoints, and can resume an interrupted run.

### Agents

| Agent | Job |
|---|---|
| `seo-researcher` | SERP scrapes, keyword data, competitor extraction, run several at once |
| `content-strategist` | Angles, briefs, calendars, prioritisation |
| `content-writer` | Drafts from an approved brief; the only agent that edits the draft |
| `fact-checker` | Verifies every number, quote, product claim, and link against a source |
| `editor` | Voice, structure, SEO rules, AI-writing tells |
| `seo-auditor` | One audit stream, with findings re-checked before they are reported |
| `social-repurposer` | One source → one channel format |
| `cms-publisher` | Webflow / WordPress writes: dry run, backup, draft, verify by reading back |

Agents hand off through files, not chat. Reviewers never see each other's findings, because an agent handed someone else's conclusion tends to confirm it. The full protocol is in [`_shared/multi-agent-protocol.md`](plugins/content-marketing-skills/skills/_shared/multi-agent-protocol.md).

### Skills (work standalone too)

| Skill | What it does |
|---|---|
| [editorial-guidelines](plugins/content-marketing-skills/skills/editorial-guidelines/) | Interviews you and writes a reusable `editorial-guidelines.md`: voice, measured style, approved claims, competitor policy |
| [content-brief](plugins/content-marketing-skills/skills/content-brief/) | Keyword → brief with SERP analysis, entities, real FAQs, keyword ownership, and a "must include" box |
| [blog-post](plugins/content-marketing-skills/skills/blog-post/) | Brief + guidelines → publication-ready draft |
| [proofreading-style-check](plugins/content-marketing-skills/skills/proofreading-style-check/) | Article → inline diff + findings report (mechanical, SEO, voice, facts) |
| [social-post](plugins/content-marketing-skills/skills/social-post/) | LinkedIn and X posts, with 10 proven post archetypes |
| [email-copy](plugins/content-marketing-skills/skills/email-copy/) | Campaigns, sequences, courses, newsletters |
| [landing-page-copy](plugins/content-marketing-skills/skills/landing-page-copy/) | Full landing page, including comparison and alternatives pages |
| [competitor-analysis](plugins/content-marketing-skills/skills/competitor-analysis/) | Up to 10 competitors on content, SEO, backlinks, positioning |
| [content-calendar](plugins/content-marketing-skills/skills/content-calendar/) | Scored calendar from gap analysis, with refreshes and new pages planned separately |
| [seo-audit](plugins/content-marketing-skills/skills/seo-audit/) | Technical + on-page audit with SE Ranking, PageSpeed, Search Console |
| [pitch-audit-strategy](plugins/content-marketing-skills/skills/pitch-audit-strategy/) | Prospect or new client → GA4 + Search Console analysis, tech check, AI-visibility baseline, SERP-checked content plan, 12-month projection, client-ready roadmap + 10-row table, optional pitch page |
| [repurpose-linkedin-carousel](plugins/content-marketing-skills/skills/repurpose-linkedin-carousel/) | Article → slide copy → 1080px HTML carousel → PDF |
| [repurpose-threads-x](plugins/content-marketing-skills/skills/repurpose-threads-x/) | Article → X or Threads thread |
| [publish-webflow](plugins/content-marketing-skills/skills/publish-webflow/) | Markdown draft → Webflow CMS (API v2) |
| [publish-wordpress](plugins/content-marketing-skills/skills/publish-wordpress/) | Markdown draft → WordPress (REST API) |
| [content-marketing](plugins/content-marketing-skills/skills/content-marketing/) | Router: describe a goal, it picks the pipeline or skill |

## Installation

### As a plugin (recommended — includes agents and pipelines)

Inside Claude Code:

```
/plugin marketplace add busyeugene/content-marketing-skills
/plugin install content-marketing-skills@content-marketing-skills
```

If you were given access to a private copy of this repo, Claude Code uses your existing git credentials. Run `gh auth login` and `gh auth setup-git` first if you use HTTPS.

### Skills only (no agents or pipelines)

Copy each skill folder **and** the `_shared` folder directly into `~/.claude/skills/`:

```bash
git clone https://github.com/busyeugene/content-marketing-skills.git
cp -r content-marketing-skills/plugins/content-marketing-skills/skills/* ~/.claude/skills/
```

Claude Code only discovers skills one level deep (`~/.claude/skills/<skill>/SKILL.md`), so do not clone the repo into the skills folder itself. Without the plugin, every skill runs in single-agent mode.

### Set up your environment

1. Copy `.env.example` to `.env` in the project where you do content work (not inside the plugin folder).
2. Fill in only the keys for the skills you plan to use. Every key is optional, and skills that need a missing key fall back to something simpler.

You can start with zero keys (the skills will still draft copy). The recommended stack:

- **Firecrawl** (`FIRECRAWL_API_KEY`): SERP scraping, competitor content, site crawls.
- **Ahrefs MCP**: keyword data, backlinks, and gap analysis. Connect it in Claude Code's MCP settings; it authenticates with OAuth.
- **SE Ranking** (`SE_RANKING_API_KEY`): needed for `seo-audit`, optional for rank data.

Add CMS keys (`WEBFLOW_*` / `WORDPRESS_*`) only when you want to publish.

## How to use it

Open Claude Code in the folder where your content lives.

1. Start with `"Draft editorial guidelines for my brand"`. Every other skill reads that file.
2. Then run a pipeline, for example `/content-marketing-skills:article sales enablement tools`.
3. Or ask in plain language and let Claude pick: "Check posts/draft.md against our guidelines", "Analyze these 5 competitors: …", "Turn this post into a LinkedIn carousel".

## Defaults and overrides

Every skill reads two files from the project root if they exist:

- `editorial-guidelines.md`, produced by the `editorial-guidelines` skill
- `.env`, for API keys

If they are missing, skills fall back to the shared defaults in [`_shared/`](plugins/content-marketing-skills/skills/_shared/): the B2B SaaS voice reference, the SEO checklist, and the AI-writing tells list. Your guidelines override all three.

## Safety defaults

- Nothing is published, sent, or scheduled without your explicit approval in the current session.
- CMS writes default to draft, dry-run first, back up before updating, and verify by reading the item back.
- No agent invents statistics, quotes, logos, or customer names. Missing proof becomes a visible `{TODO}`.

## Credits

The multi-agent structure (plugin layout, orchestrator commands with state files and approval checkpoints, specialist agents with model tiers) follows the patterns in [wshobson/agents](https://github.com/wshobson/agents).

## License

[MIT](LICENSE).
