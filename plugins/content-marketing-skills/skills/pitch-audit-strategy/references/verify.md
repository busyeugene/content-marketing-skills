# Verify before anything ships

These documents get defended live on a call, and the client checks the numbers. A wrong figure they can check costs more than a finding you never made.

## 1. Re-derive every figure

Write `raw/verify.py`. For every number in the `.md`, recompute it from the files in `raw/` and assert it appears in the sentence or table cell that claims it. A stat you cannot reproduce from `raw/` is recounted or cut.

Make the checks able to fail:

- **`check(a or b)` cannot fail** while either half holds. Match label and figure in one cell, or split it into two checks.
- **A presence test is not a figure check.** `"12" in text` passes on `120`, on a date, on a CSS value. Anchor the figure to its own sentence and use word boundaries.
- **A check satisfied somewhere else in the file is no check.** Assert the occurrence count, and assert named near-miss values are absent.
- **The same figure in a table and in prose needs two checks.**
- **Negative-test the verifier.** Copy the document, break five figures, and require every break to be caught. A verifier that has never failed is untested. Restore from a `finally`, never edit the shipped file in place.

## 2. Diff the files against each other

The `.md`, the CSVs and the page must say the same thing. List every figure that appears in one file and not the others: a figure in one place only is almost always a correction applied once. Fix the `.md` first, then re-render the rest.

## 3. Sweep what must be absent

Across every client-facing file (the `.md`, every CSV, the page):

- tool names, credits, units, quotas
- your own pricing, retainers and fees
- other clients' names and domains
- internal notes: `TODO`, `CHECK:`, `DECIDE:`, a Notes column written for you
- your house punctuation rules, counted on the finished file (for example, no em-dashes in your own text, counted by codepoint)

Assert each pattern is found in a planted test string first, so the zero you get on the real files means something.

## 4. Check every URL

Every URL in every deliverable: live status with redirects off, and sitemap presence for the client's own pages. Report bot-blocked 403s apart from real breaks. Never truncate a URL in an evidence column; the client will try to open it.

## 5. One cold read

Give a fresh agent the finished files and the `raw/` folder, not your reasoning, and ask it to find claims the data does not support. An agent handed your conclusion tends to confirm it. Fix what it finds, then re-run steps 1 to 4.
