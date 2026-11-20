# Markdown → HTML conversion gotchas

Used by `publish-webflow` and `publish-wordpress`. Every item below has failed silently on a real article: the API returned success and the page looked broken.

## Constructs that break naive converters

- Image paths in angle brackets: `![alt](<path with spaces.png>)`.
- Bold links: `**[text](url)**` leaving literal asterisks.
- Inline code and fenced code blocks — pull fences out before splitting on blank lines, or a blank line inside a code block splits it.
- A `---` horizontal rule in the body being read as frontmatter.
- Label lines with counts, like `**Meta title (47):**`, leaking from a brief into the body.
- Backslash escapes left by document exports (`\!`, `\-`, `\.`) and a stray space before paragraph breaks.
- Blank lines between list items (common in exports) turning one list into many.
- A closing paragraph after the last FAQ getting swallowed into the last answer.
- Nested lists — some CMS rich-text fields cannot store them. Flatten and report it.
- Tables — Webflow rich text needs an embed wrapper; WordPress classic editor accepts raw `<table>`.

## Checks to run on every conversion

1. Count stray `*` and `_` characters in the output HTML; anything above zero is a missed emphasis.
2. Warn for every image path that does not resolve to a file or URL.
3. Compare counts between source and output: headings, links, images, list items, table rows.
4. Fail on any placeholder-like paragraph (`TODO`, `CTA →`, `[insert`, `{`) that the spec does not list. Otherwise it ships into the live post.
5. Strip HTML comments.

## When you change the converter

Convert every existing article with the old and new versions and diff the output. Only files that contain the construct you fixed may change.

## Images from document exports

Exported documents often number images differently from the files on disk. Match by aspect ratio, then by perceptual hash — never by export order. Screenshots that sit above the heading they illustrate usually belong just below it.
