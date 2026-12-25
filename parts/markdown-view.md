# Markdown view

A markdown text drawn as prose: GitHub-flavored markdown with callouts, math, diagrams, the app's own
parts, links between notes and tags, and notes as a vault writes them (frontmatter, comments,
titled and folded callouts, highlights, embeds). Raw HTML is shown as typed unless the app allows
it, and then it is sanitized. Text other people wrote is held to what the app allows. Every color
and size is the theme's. The structured spec is [`markdown-view.json`](markdown-view.json).

Sources: sokkel-ui `packages/core/src/components/markdown-view.tsx` (`MarkdownView`,
`MARKDOWN_WORDS`, `splitFrontmatter`, `markdownSection`, `markdownHeadings`), `Markdown.tsx` (with
math and diagrams), `PlainMarkdown.tsx` (without them), `MermaidDiagram.tsx` (the diagram frame),
`ui/code-block.tsx` (a fence's frame and copy), and `lib/wiki-links.ts`, `lib/highlighter.tsx`,
`lib/math.ts`, `lib/markdown-html.ts`.

## Text and tree

A text is read once into its tree, and the tree is drawn. The tree holds what the text says (mdast
with the nodes linked notes add, [`markdown/README.md`](../markdown/README.md)); what the app allows
is held as it is drawn. `tree` draws a tree read elsewhere, such as on a server that reads each note
once for every renderer, exactly as the text would draw: sokkel-ui's tests hold the two the same.

`line` opens the text at a line of its source, as a check that names `notes/x.md:174` does: the
innermost block written across it, or the first after it, is scrolled into view, marked on
`warning/10` for 2 seconds and given the focus. A tree carries the lines in its nodes' `position`
(mdast's, 1-based); a text is read with them while `line` is set.

## What is drawn for each kind of node

| Node | Drawn as |
|---|---|
| body | `text.sm` on relaxed lines in `foreground`; a block's first child has no space above, its last none below. With `measure`, prose stops at `reading-measure` while tables, code, diagrams, math and parts take the full width; with `measureAlign` `center`, the prose, code, diagrams and math stand in that column in the middle of the pane (measured at the body's size, so headings center on it too), and a table is centered, as wide as its columns ask up to the pane |
| heading | By level and scale, below; h5 and h6 in the body's text. With `anchors`, an id from its words, a repeat numbered `-1`, `-2` |
| paragraph | 8 above and below. A single line break is a space (CommonMark) |
| list | Disc or decimal, 20 in, 8 above and below, items 2 apart; a task item's checkbox is read only |
| quote | A 2 wide `border-strong` rule, 12 in, in `muted-foreground` |
| rule | A 1px `border` rule, 16 above and below |
| table | Scrolls sideways inside itself; cells with a 1px `border` edge, 10 across and 4 down; the head row on `muted`, its text a column head (one step above the cells); a head row of empty cells left out; code in a cell stays on one line, the cells' prose wrapping instead |
| code in a sentence | `chip` on `muted` (default), `plain`, or `wash` (on `secondary`, no fill in a table) |
| fence | The code block in the `code-*` colors, with a copy. Built in: bash, css, diff, html, javascript, jq, json, jsx, markdown, python, rust, sql, tsx, typescript, xml, yaml, and ansi output |
| diagram | A `mermaid` fence in the theme's colors, a pie's slices and an xychart's bars and lines in `chart-1` to `chart-5` in order, in its frame: a diagram and source toggle, a copy and an expand into a window. Bad source shows the source and `failed`; while streaming, the source. A renderer with no diagram engine draws the fence as its source, a code block with its copy and no toggle or expand (sokkel-egui's proposal f91) |
| math | `$...$`, `\(...\)`, `$$...$$`, `\[...\]` and a `math` fence; a lone `$` is math only as Pandoc reads it; a formula that does not parse is its source in the failed ink. A renderer without TeX layout draws a formula as its source in the code face, a display formula as a code block without a copy button (sokkel-egui's proposal f62) |
| link | `primary-ink`, underlined; in-page links stay, `onLink` keeps the app's own, others open a new tab; a scheme not allowed draws the words |
| `[[link]]` | With `links`: followed through `onOpen`, the heading after a chevron, a missing note at 60 percent; one with no label of its own shows the words `label` gives, as text |
| `#tag` | With `onTag`: a chip on `primary/12` |
| `@handle` | With `mentions`, naming one of its people: a chip on `primary/12` in `primary-ink`, on `warning/20` in `foreground` when it names the reader (`me`, the piece mentionMe); a button with `onOpen`. Never inside code, links or math |
| image | Its own size, at most the view's width; with `images` off its alt text and address, nothing fetched. A renderer that cannot set a picture in a line of text draws an image among words as its alt text and address, and a paragraph of images alone as the images (sokkel-egui's proposal f63) |
| `![[...]]` | A note through `links.embed`, set off by a 2 wide `border-strong` rule, else its link in a 1px `border` frame, its words `label`'s where it has no label of its own; an image file as an image (`|300` a width, `|300x200` both, other words its alt); any other file a link. Never a stray `!` |
| callout | `[!kind]` on its first line: the kind's wash, edge, icon and title. The title is the rest of the marker's line, or the kind's word. `-` folds it closed and `+` open, the title then the fold's control with a chevron |
| frontmatter | A YAML block at the top whose lines read as properties: `hide` (default), `show` as YAML code above the text, or `markdown` |
| comment | `<!-- ... -->`: never drawn, HTML allowed or not |
| HTML | With `allowHtml`, sanitized by GitHub's schema, a script and a style dropped with their content. A renderer with no HTML layout of its own draws what is kept in markdown's own looks: `b`, `strong` bold; `i`, `em` italic; `del`, `s`, `strike` struck; `code`, `kbd`, `samp`, `tt` code; `mark` highlighted; `a` with an `href` a link held to `linkSchemes`; `img` with a `src` an image; `h1` to `h6` headings; `hr` a rule; `ul`, `ol`, `li` a list; an `input` checkbox a task's box; `blockquote` a quote; `pre` a code block; `table` a table; `br` a line break. An element markdown has no look for (`sup`, `sub`, `ins`, `q`, `details` open, `dl`, `div`, `span` and the like) is its words, a block element's a block of their own (sokkel-egui's proposal f93) |
| `==words==` | A highlight on `warning/25` in the text's own ink |
| search match | With `highlight`: on `primary/15` in `primary-ink`, outside code and math |
| part | `<!-- part:ID -->`: the app's part, a block on its own line (12 above and below), inline in a sentence. A renderer that cannot set a part among a line's words draws one in a sentence under that sentence's block (a paragraph, a list item, a table), 12 below it (sokkel-egui's proposal f92) |
| footnotes | References as superscript links; the notes at the end, each with a link back |
| caret | With `caret` while streaming: a 6 by 16 `foreground` block after the last words, pulsing |

Not read, so shown as typed: `%%comments%%`, inline footnotes `^[...]` and block ids `^id`.

## Prose text roles

The contract adds no prose roles: headings take the page's own roles, so a document's h1 matches a
page title and a reply's largest heading a detail title.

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

A further marker with no title written is titled with its own word, capitalized (`Todo`); any other
marker leaves a quote. Each box is 12 across and 10 down, its icon 16 and 10 from the title.

## Options

`content` or `tree`, `scale` (`message`, `document`), `inlineCode` (`chip`, `plain`, `wash`), `frontmatter` (`hide`,
`show`, `markdown`), `streaming`, `caret`, `allowHtml`, `images`, `linkSchemes`, `resolveUrl`,
`inline`, `headingOffset`, `anchors`, `math`, `measure`, `measureAlign`, `parts`, `partMarker`, `links`, `mentions`, `live`,
`highlight`, `line`, `onLink` and `words`, as the JSON says. `live={false}` draws every link as its words,
and `highlight` marks a search's words: together they draw a backlink's line in the row that opens
its note.

`links.label(target, heading)` gives the words a `[[link]]` with no label of its own shows, such as
a note's title for its path: `[[runbooks/sync-inventory]]` reads "Syncing the inventory". It is not
asked for a link with a label (`[[runbooks/sync-inventory|the runbook]]` keeps its words), and none
or empty words keep the link's own, the target with the heading after a chevron. `target` is what
stands before the link's first `#`, trimmed and as written, so a vault's prefix stays in it
(`harbor:runbooks/sync-inventory` in `[[harbor:runbooks/sync-inventory#Retries]]`), and `heading`
what stands after that `#`, trimmed (`Retries`), or none: the tree's `target` and `heading` on its
`wikiLink` or `embed`. An embed holds no label in the tree, so its words are its own where they
are not the target's (with the heading after a chevron). The words are drawn as text, never read as markdown or HTML, in a note
embed's framed link too and with `live={false}`. Only the words drawn change: `onOpen`, `href`,
`exists` and `embed` still get the target (`packages/core/src/components/markdown-view.tsx`,
`MarkdownLinks.label`).

## Words

The callouts' titles: `note`, `tip`, `important`, `warning`, `caution` (`markdown.*`). A fence's copy
says `codeBlock.copy` and `codeBlock.copied`; a diagram's frame says `mermaidDiagram.*` (`source`,
`diagram`, `failed`, `expand`, `close`, `away`, `copy`, `copied`).

## Cells

A mention's 2 of padding across is a column each side; its 500 weight is not drawn bold.

## Renderers

sokkel-ui draws it with react-markdown, KaTeX and Mermaid (`rendererSpecific`). sokkel-egui, as of
4b5ff68, built: a markdown widget of its own, built before this spec; it draws tables, mentions,
frontmatter (hidden, shown or as markdown), comments, marks, callout titles and folds, embeds,
footnotes (raised numbers, the notes at the end with a link back), images (at their own size from
egui's image loaders, an image inside a sentence as its alt text and address, proposal f63), math as
its source in the code face (proposal f62), the app's parts by marker, streaming with its caret,
the tree read ahead, linkSchemes, resolveUrl, headingOffset and inlineCode after the spec, a
diagram as its source in a code block with a copy (f91) and a part inside a sentence under its block
(f92) and allowed HTML in markdown's own looks, `br` a line break, `blockquote` a quote, `pre` a
code block, `table` a table, an `input` checkbox a task's box and `mark` highlighted, other
elements their words (f93), as the spec allows. sokkel-tui, as of 42ad68a, built: it draws it in
cells as its proposal c13 reads it (`renderers`), a diagram as its source with its copy (f91), a
part in a sentence under that sentence's block (f92), and allowed HTML in markdown's own looks, a
script and a style dropped with their content (f93). `links.label` is drawn by
sokkel-ui as of 6cc9f2e, sokkel-tui as of b0432de and sokkel-egui as of ed5558c.

## Where sokkel-gpui differs today

As of e224d77: partial.

- A diagram is drawn as its source, a code block: what draws Mermaid's in Rust adds 25 MB to a
  program.
- A formula is laid out after KaTeX's rules and painted in KaTeX's faces.
- An image among words is its alt text and address, and a part among words stands under them.
- The link back from a footnote is named in English unless the app gives `back_name`, as no message
  holds it.
- A text of more than 100 rows draws only those in sight.
