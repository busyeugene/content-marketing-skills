# Competitors and AI visibility

Who the search engines and AI engines name instead of the client, and which pages they cite to do it.

## Competitors

- **Rank rivals inside the client's market only.** Sort every results page by which business it belongs to before reading any figure. A count across the whole category mixes businesses.
- **Read the client's own partner, integration and supplier pages first.** A "{rival} alternatives" post can end up attacking a supplier. Check before planning a page against anyone.
- **The tracked list misses category leaders.** Count the big names in the AI answers themselves before calling your competitor table the whole field.
- **Never repeat one rival's claim about another** ("they shut down") as fact. Ship it as "reported", with the source.

The document's competitor table: rival, what they own (page types, topics, citations), and what to take from it.

## The prompt set

20 to 40 prompts, written the way a buyer asks, not the way a marketer would:

- **List prompts** ("best {category} for {use case}", "{category} for {industry}") carry the score.
- **Comparison prompts** ("{client} vs {rival}", "alternatives to {rival}").
- **Brand-check prompts** ("what is {client}") are reported apart: a prompt naming the client names it by construction.

Avoid near-duplicates and multi-question prompts; each prompt should test one thing.

## Running it

- **With a tracker:** pull per scan date into its own folder, never all-time, or runs pool invisibly. Judge completeness from per-engine done/expected counts, not a status label.
- **One-off baseline:** ask the prompt set through DataForSEO's LLM endpoints (ChatGPT, Gemini, Perplexity, Google AI Mode). Probe with 2 prompts first for cost. It carries no history, so label it a baseline, and hand the client the prompt list to track.

## Reading the answers

- **Check the brand spelling and every variant** before trusting a mention count: grep for the brand and the domain and report both.
- **A rival's match pattern must not be a generic phrase.** Match the domain or the exact name with its punctuation; case-insensitive two-word names match sentences.
- **Mentions come from the answer text; citations come from the source list.** Keep them apart and say which basis each sentence uses.
- **Say which engines answered.** A blank cell is often "no answer", not "you were left out". State the denominator.
- **Before writing "engine X never cites you", check it cited anyone at all.** No sources for any host is "not captured", never 0.
- **Not every cited URL is a source.** Exclude search, grounding-redirect and image-CDN hosts, but resolve redirect wrappers first: they hide the real pages.
- **One row per page, not per URL variant.** Strip tracking parameters and fragments, keep `?page=N`, sum citations, union the prompts.

## What it turns into in the document

1. **The scoreboard:** client vs rivals, mention rate per engine, list prompts only.
2. **Pages to get onto:** cited listicles and roundups that name rivals and not the client. One row per page, with the editor-facing reason. Directories are profile work (reviews, completeness), not outreach.
3. **Reddit and forum threads** the engines already cite, if any.
4. **Pages to build or fix** so the engines have something of the client's to cite (comparison pages, a clear pricing page, docs that render without JavaScript).

A bot wall answers 200 with a few hundred bytes. A page you could not read carries no verdict, never "does not name you".
