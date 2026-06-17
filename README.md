# Content Marketing Skills for Claude Code

A library of production-ready [Claude Code](https://claude.com/claude-code) Skills for B2B SaaS / GTM content marketers. Each skill is a self-contained folder with a `SKILL.md` that Claude Code loads on demand.

Skills are opinionated but overridable: the defaults assume a B2B SaaS audience, but every skill takes your `editorial-guidelines.md` and niche as runtime input.

## What's in the box

| Skill | What it does |
|---|---|
| [editorial-guidelines](editorial-guidelines/) | Interviews you and produces a reusable `editorial-guidelines.md` for your brand |
| [content-brief](content-brief/) | Turns a keyword into an outline with SERP analysis, entities, and PAA coverage |
| [blog-post](blog-post/) | Drafts a full article from a brief + your editorial guidelines + SEO rules |
| [proofreading-style-check](proofreading-style-check/) | Checks any article against your editorial guidelines and returns a diff + report |
| [social-post](social-post/) | Drafts LinkedIn and X posts from a source article, topic, or reviewed source packet; optional publish |
| [email-copy](email-copy/) | Drafts campaign and lifecycle emails with subject-line variants |
| [landing-page-copy](landing-page-copy/) | Drafts a full landing page (hero, sections, proof, CTA) |
| [competitor-analysis](competitor-analysis/) | Profiles up to 10 competitors on content, SEO, and backlinks |
| [content-calendar](content-calendar/) | Builds a quarterly calendar from gap analysis of your site vs competitors |
| [seo-audit](seo-audit/) | Runs a full technical + on-page audit with SE Ranking and PageSpeed |
| [repurpose-linkedin-carousel](repurpose-linkedin-carousel/) | Turns an article into a LinkedIn HTML carousel |
| [repurpose-threads-x](repurpose-threads-x/) | Turns an article into a Threads or X thread |
| [publish-webflow](publish-webflow/) | Publishes a draft to Webflow CMS via API |
| [publish-wordpress](publish-wordpress/) | Publishes a draft to WordPress via REST API |
| [content-marketing](content-marketing/) | Optional router — orchestrates multi-step flows (brief → draft → proof → publish) |

## Installation

```bash
# Clone into your Claude Code skills directory
git clone https://github.com/<you>/content-marketing-skills.git ~/.claude/skills/content-marketing-skills

# Or cherry-pick a single skill
cp -r ~/Downloads/content-marketing-skills/blog-post ~/.claude/skills/blog-post
```

Claude Code will auto-discover any `SKILL.md` it finds under `~/.claude/skills/`.

### Set up your environment

1. Copy `.env.example` to `.env` in the project where you run content work (not inside the skills folder itself).
2. Fill in only the keys for the skills you plan to use. Every key is optional — skills degrade gracefully when a key is missing.

```bash
cp .env.example .env
```

### Minimum useful setup

You can start with zero keys (the skills will still draft copy), but here's the stack I recommend:

- **Firecrawl** (`FIRECRAWL_API_KEY`) — unlocks SERP scraping, competitor content, and own-site crawls. Everything else works with it.
- **Ahrefs MCP** (`AHREFS_MCP_ENDPOINT`) — needed for real keyword data, backlinks, and gap analysis.
- **SE Ranking** (`SE_RANKING_API_KEY`) — needed only for `seo-audit` and `competitor-analysis` rank data.

Add CMS keys (`WEBFLOW_*` / `WORDPRESS_*`) only when you want to publish.

## How to use a skill

Open Claude Code in the folder where your content lives, then ask for what you want in natural language. Claude picks the right skill from its description. Examples:

- "Draft editorial guidelines for my brand" → `editorial-guidelines`
- "Write a brief for the keyword 'sales enablement tools'" → `content-brief`
- "Turn briefs/sales-enablement-tools.md into a full article" → `blog-post`
- "Check posts/draft.md against editorial-guidelines.md" → `proofreading-style-check`
- "Analyze these 5 competitors: a.com, b.com …" → `competitor-analysis`

## Dependencies on other skills

- `repurpose-linkedin-carousel` invokes the separate [`carousel` skill](https://github.com/anthropics/claude-code) (LinkedIn Carousel Generator). Install it first.
- The router skill `content-marketing` is optional — every skill also works standalone.

## Defaults and overrides

Every skill reads two files if they exist at the project root:

- `editorial-guidelines.md` — produced by the `editorial-guidelines` skill
- `.env` — API keys

If neither is present, skills fall back to the generic B2B SaaS voice in [`_shared/b2b-saas-voice-reference.md`](_shared/b2b-saas-voice-reference.md) and the SEO ruleset in [`_shared/seo-best-practices.md`](_shared/seo-best-practices.md).

## Optional X/Twitter source packets

For social posts built from market chatter rather than a finished article, start
with a reviewed source packet. [TweetClaw](https://github.com/Xquik-dev/tweetclaw)
can collect public X/Twitter posts, replies, author handles, URLs, visible text,
timestamps, and media notes before this library turns the packet into LinkedIn or
X copy.

Keep the packet factual:

- Include source URLs and timestamps.
- Mark direct quotes separately from paraphrases.
- Exclude private messages, cookies, tokens, and account state.
- Let these skills own the draft, voice, CTA, channel fit, and publish choice.

## Contributing

PRs welcome. Please don't commit real API keys or proprietary content.

## License

[MIT](LICENSE).
