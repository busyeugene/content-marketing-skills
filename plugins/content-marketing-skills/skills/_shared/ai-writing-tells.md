# AI-writing tells

Readers and editors spot machine-written copy from patterns more than from single words. Every writing and reviewing skill checks against this list. Treat it as a default: a brand's `editorial-guidelines.md` can deliberately allow an item, and that wins.

## Words and openers

- The usual suspects: delve, dive deep, unlock, supercharge, leverage (verb), seamless, robust, game-changer, cutting-edge, best-in-class, landscape, realm, tapestry, testament, navigate (figurative), elevate, empower, streamline (with no stated outcome).
- Crutch openers: "That said", "Ultimately", "Notably", "Importantly", "Moreover", "In today's…", "It's worth noting".
- Consulting jargon: "directional", "value capture", "move the needle", "north star".
- Announcing the article: "This article will cover…", "In this guide, we'll…", or restating the headline as the first sentence.
- Signpost link phrases: "For more on…", "Check out our…". Test: delete the link and its anchor text; a real sentence must remain.

## Sentence and paragraph patterns

- "It's not X, it's Y" / "The real question isn't X" reversals.
- Trailing participle clauses: ", highlighting the…", ", underscoring…", ", marking a shift…".
- Four or more short declaratives in a row. Also the opposite: every sentence the same length. Mix in at least one very short sentence and one long one per section.
- Lists of exactly three, everywhere.
- "**Label:** text" bullet lists where prose would do.
- A summary sentence at the end of every section.
- Paragraphs that do not connect to the one before. Each should pick up a thread from the last.
- A brand mention bolted on as its own sentence that restates the previous one. Merge it into an existing sentence instead.
- Recommendations with no failure condition. Say when the advice stops working.

## Structure and formatting

- Generic headings: "Why this matters", "Key considerations", "Final thoughts", "Conclusion".
- Caption-style lead-ins to images that repeat the next paragraph.
- Fake first-person memoir openers ("When I first started testing these tools…") in roundups nobody actually tested.
- Em dashes used as all-purpose punctuation, curly/straight quote mixes, and escape artifacts like `\!` or `\-` left from document exports.
- Self-awarded star ratings or "Best for:" labels on every entry.

## Batch footprints

When several pieces are written at once (a series, sibling articles, a campaign):

- The same sentence or 8-word run appearing in more than one piece. Measure it; do not eyeball it.
- The same product description repeated verbatim across pieces.
- Parallel writers handed the same correction converge on identical wording. Give them the facts and tell each to phrase it differently from its siblings.

## How to check

- Match banned words as whole words, case-insensitive. Substring matching produces false hits.
- Count with a script and print the matches before reporting a number. A checker that returns zero on its first run may never have fired; test it on a sentence that should match.
- Readability scores are meaningless on line-broken social posts, where every line counts as a sentence.
- Text inside images and diagrams is copy too.
- Re-run the checks after every rewrite pass. Late defects mostly come from late edits.
