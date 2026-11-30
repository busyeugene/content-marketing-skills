# The pitch page

Only when asked. The `.md` comes first; the page renders the same strategy and is never a different one.

## Pick the shape

| Shape | For | Length |
|---|---|---|
| Full roadmap page | A leave-behind the client reads alone | The whole document, sidebar navigation |
| Short version | A 10 to 15 minute slot on a call | Every section kept, one screen each |
| Prospect strategy page | A prospect before any audit | 3 to 5 screens, flowchart first |

Ask what it is for. A leave-behind keeps the document's order; **a live pitch leads with competitors**: a grid of what each rival owns and what to take from it, so every later section answers a gap the prospect can already see.

### Short version

- **Keep every section, cut inside each one.** Dropping sections makes the client ask what went missing; dropping detail does not.
- **One screen per section**, always the same shape: eyebrow, heading, one lede sentence, ONE compact element (a 4 to 6 row table, a stat row, or a chart), and a closing "What we do" line.
- **Each section links to its counterpart** in the full page, so cutting hard loses nothing.
- **A time budget on each part** ("3 sections, about 2 minutes") makes it presentable, not just shorter.
- A row of stats is a third the height of a card grid carrying the same facts.

### Prospect strategy page

1. Screen one is the whole strategy as a flowchart, ideally in the prospect's own diagram style: buyer searches → page types → the path to a booked call, with the one step only this prospect can do highlighted.
2. The page types: one row each, with job, status (new / extend / exists, with link) and real volumes as chips.
3. How they lift each other (visitors, authority, AI citations).
4. Measurement beyond clicks: sessions by source, AI prompts across the five engines, booked calls.
5. Build order in the closing card. No dates, no projections, signed with your name.

## Build it

- **One self-contained `index.html`**: inline CSS, no framework, no external data files.
- **In the client's own brand.** Pull the real colour, font and radius tokens off their live CSS; do not guess from a screenshot.
- **Tables and figures are lifted from the `.md` by a script**, not retyped, so the two cannot drift.
- **Proposed free tools get a working demo** where you can honestly run one in the browser. Anything that would need the client's data is a request builder that says it holds no key and makes no request; it never returns an invented record for a real input.
- **An HTML comment inside `<style>` swallows the next CSS rule.** Use CSS comments there.
- **Screenshot every section at 1440px and at phone width, and read the screenshots**, not just the HTML. Headless Chrome will not lay out narrower than about 500px, so check phone width in a 390px iframe.

## Publish it

Each page is its own git repo and its own hosting project, never inside your private workspace repo.

1. `.gitignore` and `.vercelignore` go in **before the first `git add`**. `git ls-files` should list only the HTML and the ignore files. The client's raw CSVs must return 404 on the live URL.
2. Deploy (`vercel --prod`), then confirm the new build is live by fetching the page and finding a string only the new version contains. A push is not a deploy.
3. Check the live `<title>`, every anchor link, and that `noindex` is set if the page should stay out of search.
4. Run the absence sweep from `references/verify.md` on the live HTML.

## Password (only when asked)

Use the host's own project-level protection, not code in the page. Never put the password in a committed file, a script or a reply. Prove it: 200 before, 401 after, the right password reaches the real `<title>`, a wrong one still gets 401. Then tell the user that everyone already holding the link, including the client, now needs the password.
