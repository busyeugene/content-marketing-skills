# The roadmap document and the 10-row table

## The document

Written to the client ("you"), dense and practical, as long as the asks need. Use `# PART n` dividers when it runs long. Tailor names and order to the business; keep the spine.

```markdown
# {Client}: SEO & Content Roadmap

## What is in this document
- 5 to 8 bullets that carry the whole shape on their own. This is the first thing they read.
(One line under it if the data has a caveat: "Traffic figures: Search Console, last 28 days.")

## Table of contents
1. [The 60-second summary](#the-60-second-summary)
...

## The 60-second summary
**Where you stand.** 3 to 4 sentences, with the measured figures and their source.
**The opportunity.** The one root cause and the biggest upside, in numbers.
**What we'll do, in one breath.**
1. ...
**What to expect.**
- Month 1 to 3: ...
- Month 4 to 6: ...
- Month 7 to 12: ...

## What is already right
Credit, specifically. It makes everything after it read as assessment.

## Who you are (the short version)
## Who we're up against            (competitor table: who / what they own / what to take from it)
## Who we want to reach            (2 to 4 buyer personas, each with "What they search:" bullets)

# PART 2: The plan
## {One section per client ask}     (each ask gets its own, never buried)
## {1 to 2 of your own extensions, framed as recommendations}
## The one problem behind the list  (root cause + symptom table)
## Technical SEO and schema         (always, even briefly; fixes written out)
## AI visibility                    (scoreboard, pages to get onto, pages to build)
## Content plan                     (the SERP-checked table, phased by evidence; full list in the CSV)
## Lead magnets                     (when the keyword set has tool-shaped searches)
## Internal linking                 (a tree diagram in a code fence + 3 to 5 rules)
## Links and citations              (easy wins → outreach → earned)
## Conversion                       (CTA, trust signals, forms, the handoff from content to the page that converts)
## Social media plan                (ONLY if social is in scope)
## Platform note                    (stay or migrate, with reasons)

# PART 3: How we'll run it
## The 90-day roadmap               (week by week; content, fixes and pages in parallel from month 1;
                                     ends with "End of 90 days, what good looks like:")
## Measuring what works             (5 to 7 metrics in a table + the monthly report outline)
## Deliverables                     (Strategy / Done on the site / Growth / Reporting)
## Next steps                       ("From you, day 1" + "From us, day 1". NOT when the client runs it alone)
## What to expect                   (the 12-month projection + scope box, the only copy)

## One last thing
Two or three warm, plain sentences. Sign-off with your name.
```

### Writing rules

- **Every problem gets its fix written out**: the new title tag and meta, the filled-in page template, the JSON-LD block, a sample outline. If a section only describes a fix, replace it with the fix.
- **"From us" ends with** "A content plan for the next 90 days, for your verification": every new article and update, month by month, with keyword, volume and what ranks today, so the client confirms topics before anything is written.
- **When the client runs the strategy alone:** no Next steps section, no "for your approval", task owners are their roles, open decisions go into week 1 of the 90-day plan, and the projection stays to show the pace. Ship a `{Client} - Searches to Track.csv` so they can measure alone.
- **Pages a buyer checks before contacting them** (team and bio pages, pricing, "how to start", case studies) get their own section when the business is service-led.
- Voice: the repo's `_shared/b2b-saas-voice-reference.md` and `_shared/ai-writing-tells.md`, unless `editorial-guidelines.md` overrides them.

## The 10-row table

`{Client} - Roadmap Table.csv`. Exactly 10 rows, these columns in this order:

```
Action,Description,Timeline,Priority,Outcomes,Deliverables
```

- Each row consolidates one major section of the document into one action.
- Description: one sentence. Quote any field with commas.
- Priority mix: typically 5 to 7 High, 2 to 4 Medium, 0 to 2 Low.
- Outcomes are ranges taken from the projection; Deliverables are commitments taken from the scope box. Every figure in the table also appears in the document.
