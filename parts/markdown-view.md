# Markdown view

A markdown text drawn as prose. It reads GitHub-flavored markdown with callouts, math, diagrams, the
app's own parts, links between notes, and tags. It also reads notes as a vault writes them
(frontmatter, comments, titled and folded callouts, highlights, embeds).

Raw HTML shows as it was typed unless the app allows it, and then it is sanitized. Text that other
people wrote is held to what the app allows. Every color and size comes from the theme. The
structured spec is [`markdown-view.json`](markdown-view.json).

Sources: sokkel-ui `packages/core/src/components/markdown-view.tsx` (`MarkdownView`,
`MARKDOWN_WORDS`, `splitFrontmatter`, `markdownSection`, `markdownHeadings`), `Markdown.tsx` (with
math and diagrams), `PlainMarkdown.tsx` (without them), `MermaidDiagram.tsx` (the diagram frame),
`ui/code-block.tsx` (a fence's frame and copy), and `lib/wiki-links.ts`, `lib/highlighter.tsx`,
`lib/math.ts`, `lib/markdown-html.ts`.

## Text and tree

A text is read once into its tree, and the tree is drawn. The tree holds what the text says (mdast
with the nodes that linked notes add, [`markdown/README.md`](../markdown/README.md)). What the app
allows is applied when the tree is drawn. `tree` draws a tree that was read elsewhere, such as on a
server that reads each note once for every renderer. It draws exactly as the text would: sokkel-ui's
tests hold the two the same.

`line` opens the text at a line of its source, as a check that names `notes/x.md:174` does. It finds
the innermost block written across that line, or the first block after it. That block is scrolled
into view, marked on `warning/10` for 2 seconds and given the focus. A tree has the lines in the
`position` of its nodes (mdast's, 1-based). A text is read with them while `line` is set.

## What is drawn for each kind of node

| Node | Drawn as |
|---|---|
| body | `text.sm` on relaxed lines in `foreground`. The first child of a block has no space above, and its last none below. With `measure`, prose stops at `reading-measure`, while tables, code, diagrams, math and parts take the full width. With `measureAlign` `center`, the prose, code, diagrams and math are in that column in the middle of the pane. The column is measured at the body's size, so headings center on it too. A table is then centered, as wide as its columns ask, up to the pane |
| heading | By level and scale, as below. h5 and h6 are in the body's text. With `anchors`, a heading has an id from its words, and a repeat is numbered `-1`, `-2` |
| paragraph | 8 above and below. A single line break is a space (CommonMark) |
| list | Disc or decimal, 20 in, 8 above and below, items 2 apart. The checkbox of a task item is read only |
| quote | A 2 wide `border-strong` rule, 12 in, in `muted-foreground` |
| rule | A 1px `border` rule, 16 above and below |
| table | Scrolls sideways inside itself. Cells have a 1px `border` edge, and are padded 10 across and 4 down. The head row is on `muted`, and its text is a column head (one step above the cells). A head row of empty cells is left out. Code in a cell stays on one line, and the prose of the cells wraps instead |
| code in a sentence | `chip` on `muted` (default), `plain`, or `wash` (on `secondary`, no fill in a table) |
| fence | The code block in the `code-*` colors, with a copy. These languages are built in: bash, c, cpp, csharp, css, dart, diff, dockerfile, go, hcl, html, java, javascript, jq, json, jsx, just, kotlin, lua, makefile, markdown, php, proto, python, ruby, rust, scala, scss, sql, swift, toml, tsx, typescript, xml, yaml, zig, and ansi output |
| diagram | A `mermaid` fence in the theme's colors. The slices of a pie and the bars and lines of an xychart are in `chart-1` to `chart-5`, in order. Its frame has a diagram and source toggle, a copy, and an expand into a window. Bad source shows the source and `failed`, and while the text streams, the source shows. A renderer with no diagram engine draws the fence as its source. That is a code block with its copy and no toggle or expand (sokkel-egui's proposal f91) |
| math | `$...$`, `\(...\)`, `$$...$$`, `\[...\]` and a `math` fence. A lone `$` is math only as Pandoc reads it. A formula that does not parse is its source in the failed ink. A renderer without TeX layout draws a formula as its source in the code face. It draws a display formula as a code block without a copy button (sokkel-egui's proposal f62) |
| link | `primary-ink`, underlined. In-page links stay in the page, `onLink` keeps the app's own, and others open a new tab. If a scheme is not allowed, only the words are drawn |
| `[[link]]` | With `links`: followed through `onOpen`, with the heading after a chevron, and a missing note at 60 percent. A link with no label of its own shows the words that `label` gives, as text |
| `#tag` | With `onTag`: a chip on `primary/12` |
| `@handle` | With `mentions`, a handle that names one of its people is a chip on `primary/12` in `primary-ink`. When it names the reader, it is on `warning/20` in `foreground` (`me`, the piece mentionMe). It is a button with `onOpen`. It is never drawn inside code, links or math |
| image | Its own size, at most the view's width. With `images` off, its alt text and address show, and nothing is fetched. Some renderers cannot set a picture in a line of text. There, an image among words is its alt text and address, and a paragraph of images alone is the images (sokkel-egui's proposal f63) |
| `![[...]]` | A note through `links.embed`, set off by a 2 wide `border-strong` rule. Without that, it is the note's link in a 1px `border` frame, with the words of `label` where it has no label of its own. An image file is an image (`|300` a width, `|300x200` both, other words its alt). Any other file is a link. There is never a stray `!` |
| callout | `[!kind]` on its first line: the kind's wash, edge, icon and title. The title is the rest of the marker's line, or the kind's word. `-` folds it closed and `+` folds it open. The title comes first, then the fold's control with a chevron |
| frontmatter | A YAML block at the top whose lines read as properties: `hide` (default), `show` as YAML code above the text, or `markdown` |
| comment | `<!-- ... -->`: never drawn, with HTML allowed or not |
| HTML | With `allowHtml`, sanitized by GitHub's schema. A script and a style are dropped with their content. A renderer with no HTML layout of its own draws what is kept in markdown's own looks: `b`, `strong` bold; `i`, `em` italic; `del`, `s`, `strike` struck; `code`, `kbd`, `samp`, `tt` code; `mark` highlighted; `a` with an `href` a link held to `linkSchemes`; `img` with a `src` an image; `h1` to `h6` headings; `hr` a rule; `ul`, `ol`, `li` a list; an `input` checkbox a task's box; `blockquote` a quote; `pre` a code block; `table` a table; `br` a line break. Markdown has no look for some elements (`sup`, `sub`, `ins`, `q`, `details` open, `dl`, `div`, `span` and the like). Such an element is its words, and a block element's words are a block of their own (sokkel-egui's proposal f93) |
| `==words==` | A highlight on `warning/25` in the text's own ink |
| search match | With `highlight`: on `primary/15` in `primary-ink`, outside code and math |
| part | `<!-- part:ID -->`: the app's part. On its own line it is a block (12 above and below), and in a sentence it is inline. Some renderers cannot set a part among the words of a line. There, a part in a sentence is drawn under the block of that sentence (a paragraph, a list item, a table). It is 12 below that block (sokkel-egui's proposal f92) |
| footnotes | References are superscript links. The notes are at the end, each with a link back |
| caret | With `caret`, while the text streams: a 6 by 16 `foreground` block after the last words, which pulses |

These are not read, so they show as typed: `%%comments%%`, inline footnotes `^[...]` and block ids
`^id`.

## Prose text roles

The contract adds no prose roles: headings take the page's own roles. Thus the h1 of a document
matches a page title, and the largest heading of a reply matches a detail title.

| Level | `message` scale | `document` scale |
|---|---|---|
| h1 | `text.detail-title`, 20 above, 8 below | `text.page-title`, 24 above, 12 below |
| h2 | `text.section-title` at 500, 16 above, 8 below | `text.detail-title`, 20 above, 8 below |
| h3 | `text.section-title`, 12 above, 6 below | `text.section-title`, 16 above, 6 below |
| h4 | `text.head`, 12 above, 4 below | `text.head`, 12 above, 4 below |
| h5, h6 | the body's | the body's |

## Callout kinds

| Kind | Wash | Edge | Ink | Icon | Further markers drawn as it |
|---|---|---|---|---|---|
| note | `info/8` | `info/45` | `info-ink` | info | info, todo, abstract, summary, tldr, example, quote, cite |
| tip | `good/8` | `good/45` | `good-ink` | lightbulb | hint, success, check, done |
| important | `kind-violet/8` | `kind-violet/45` | `kind-violet-ink` | message-square-warning | question, help, faq |
| warning | `warning/8` | `warning/50` | `warning-ink` | triangle-alert | attention |
| caution | `critical/8` | `critical/45` | `critical-ink` | circle-alert | danger, error, failure, fail, missing, bug |

A further marker with no title is titled with its own word, capitalized (`Todo`). Any other marker
leaves a quote. Each box is padded 12 across and 10 down. Its icon is 16, and 10 from the title.

## Options

`content` or `tree`, `scale` (`message`, `document`), `inlineCode` (`chip`, `plain`, `wash`),
`frontmatter` (`hide`, `show`, `markdown`), `streaming`, `caret`, `allowHtml`, `images`,
`linkSchemes`, `resolveUrl`, `inline`, `headingOffset`, `anchors`, `math`, `measure`,
`measureAlign`, `parts`, `partMarker`, `links`, `mentions`, `live`, `highlight`, `line`, `onLink`
and `words`, as the JSON says.

`live={false}` draws every link as its words, and `highlight` marks the words of a search. Together
they draw the line of a backlink in the row that opens its note.

`links.label(target, heading)` gives the words that a `[[link]]` with no label of its own shows, such as a note's title for its path. For example, `[[runbooks/sync-inventory]]` reads "Syncing the inventory". It is not asked for a link with a label (`[[runbooks/sync-inventory|the runbook]]` keeps its words). If it gives none or empty words, the link keeps its own: the target, with the heading after a chevron.

`target` is what is before the link's first `#`, trimmed and as written. Thus a vault's prefix stays in it (`harbor:runbooks/sync-inventory` in `[[harbor:runbooks/sync-inventory#Retries]]`). `heading` is what is after that `#`, trimmed (`Retries`), or none. They are the tree's `target` and `heading` on its `wikiLink` or `embed`. An embed holds no label in the tree. Its words are its own where they are not the target's (with the heading after a chevron).

The words are drawn as text, never read as markdown or HTML. This also applies in the framed link of a note embed and with `live={false}`. Only the words that are drawn change: `onOpen`, `href`, `exists` and `embed` still get the target (`packages/core/src/components/markdown-view.tsx`, `MarkdownLinks.label`).

## Words

The titles of the callouts: `note`, `tip`, `important`, `warning`, `caution` (`markdown.*`). The
copy of a fence says `codeBlock.copy` and `codeBlock.copied`. The frame of a diagram says
`mermaidDiagram.*` (`source`, `diagram`, `failed`, `expand`, `close`, `away`, `copy`, `copied`).

## Cells

The padding of a mention, 2 across, is a column on each side. The 500 weight of a mention is not drawn bold.

## Renderers

sokkel-ui draws it with react-markdown, KaTeX and Mermaid (`rendererSpecific`).

sokkel-egui, as of 4b5ff68, built. It has a markdown widget of its own, built before this spec. It
draws these:

- tables, mentions, comments, marks, callout titles and folds, and embeds
- frontmatter (hidden, shown or as markdown)
- footnotes (raised numbers, the notes at the end with a link back)
- images (at their own size from egui's image loaders, an image inside a sentence as its alt text
  and address, proposal f63)
- math as its source in the code face (proposal f62)
- the app's parts by marker
- streaming with its caret
- the tree read ahead
- linkSchemes, resolveUrl, headingOffset and inlineCode after the spec
- a diagram as its source in a code block with a copy (f91)
- a part inside a sentence under its block (f92)
- allowed HTML in markdown's own looks, as the spec allows (f93).

In that HTML, `br` is a line break, `blockquote` a quote, `pre` a code block and `table` a table. An
`input` checkbox is a task's box, and `mark` is highlighted. Other elements are their words.

sokkel-tui, as of 42ad68a, built. It draws the view in cells as its proposal c13 reads it
(`renderers`). A diagram is its source with its copy (f91), and a part in a sentence is under the
block of that sentence (f92). Allowed HTML is in markdown's own looks, and a script and a style are
dropped with their content (f93).

`links.label` is drawn by sokkel-ui as of 6cc9f2e, sokkel-tui as of b0432de and sokkel-egui as of
ed5558c.

sokkel-gpui, as of 1b8b3f2, built. It has these properties:

- A diagram is drawn as its source in a code block with its copy. The spec permits this for a renderer
  with no diagram engine (f91). An engine that draws Mermaid diagrams in Rust adds 25 MB to a program.
- A formula is laid out after KaTeX's rules and painted in KaTeX's faces.
- An image among words is its alt text and address, and a part among words is under them.
- The link back from a footnote is named in English unless the app gives `back_name`, because no
  message holds it.
- If a text has more than 100 rows, only the rows in sight are drawn.
