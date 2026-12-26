# The markdown tree

A markdown text is read once into a tree, and every renderer draws the tree. A server can read a
note and send the tree to web, egui and terminal apps alike. They then agree on what the note holds:
its headings and links, its callouts, its embeds and its properties.

sokkel-ui's `parseMarkdown` (`lib/markdown-tree`) is the reference reader. Its `Markdown` draws a
tree with `tree` as it draws text. The schema is
[`schema/markdown-tree.schema.json`](../schema/markdown-tree.schema.json).

## What the tree holds

The tree holds what the text says, never what an app allows. Each renderer decides these when it
draws the tree, from the options of the app (`parts/markdown-view`):

- whether a link is live
- whether an image is fetched
- which schemes are allowed
- where an address points (`resolveUrl`)
- whether raw HTML is read.

The same tree drawn under two policies draws in two ways.

The tree is [mdast](https://github.com/syntax-tree/mdast). It has CommonMark and GitHub-flavored
markdown (tables, task items, strikethrough, footnotes, autolinks), math (`math`, `inlineMath`), and
the nodes below. Every node is a plain object. It has no `data`, and it has `position` only where a
reader is asked to keep it.

If a reader is asked to keep it, the reader also places the nodes that notes add. A `wikiLink`,
`embed`, `tag` or `highlight` spans what was written for it (`[[...]]`, `![[...]]`, `#tag`,
`==...==`), and this includes escapes and character references. A text cut from another text keeps
the place of its own words. The words that a link or embed shows are made from it, and have no
place.

Text next to text is one node. A renderer that gets a tree draws no node's `data`, which in mdast
can name any element and property to draw. What is drawn comes only from the node types. Link
references stay references, as mdast has them. When they are drawn, their `definition` resolves
them.

| Node | Fields | Read from |
|---|---|---|
| `yaml` | `value`, `properties`? | The frontmatter: `---` on the first line, closed by `---` or `...` on a line of its own. Every line between them must read as YAML properties: blank, a comment, indented, a list item, or a key and a colon. The letters of the key are read with their combining marks. The node is first in the root. Its `value` has `\n` line ends, whatever the text was written with. `properties` is the YAML read as JSON values when it is a mapping |
| `callout` | `kind`, `marker`, `fold`?, children | A quote whose first line starts `[!marker]`: the marker lowercased, the kind it draws as, `+` (open) or `-` (closed) after it |
| `calloutTitle` | children | The rest of the marker's line, first in its callout. A further marker with nothing written after it has its own word as its title, capitalized (`Todo`). One of the five kinds with nothing written has no title, and a renderer says the word of the kind |
| `wikiLink` | `target`, `heading`?, `label`?, children | `[[target#heading\|label]]`. The children are the words shown: the label, else the target, with ` › ` and the heading. A `[` written escaped (`\[[`) opens none |
| `embed` | `kind: note`, `target`, `heading`?, children | `![[note]]`. It is a block where it stands alone in a paragraph (it takes the place of the paragraph), and inline in a sentence. An escaped `\!` leaves the `!` a word and the `[[note]]` a link |
| `embed` | `kind: image`, `target`, `alt`, `width`?, `height`? | `![[file.png\|300]]` or `\|300x200`. Other words after the bar are its alt text, else the target is |
| `embed` | `kind: file`, `target`, children | `![[file.pdf]]`: any other file ending but `.md` |
| `tag` | `tag` | `#tag` after the start, a space or an opening mark. It has letters with their combining marks (`#हिंदी` is one tag), digits, `_`, `-` and `/`. At least one of them is not a digit. A `#` written escaped (`\#`) opens none |
| `highlight` | children | `==words==` on one line, with a non-space after the opening `==` and before the closing one. Its words may run through inline nodes (`==a **b** c==`), with the two `==` in texts of the same parent. An `=` written escaped (`\=`) neither opens nor closes one |
| `part` | `id` | `<!-- part:ID -->` (or another word that a reader is given). It is a block where its parent holds blocks, and inline in a sentence |

Callout markers draw as the five kinds:

- note: `note`, `info`, `todo`, `abstract`, `summary`, `tldr`, `example`, `quote` and `cite`
- tip: `tip`, `hint`, `success`, `check` and `done`
- important: `important`, `question`, `help` and `faq`
- warning: `warning` and `attention`
- caution: `caution`, `danger`, `error`, `failure`, `fail`, `missing` and `bug`.

Any other marker leaves a quote. This includes a word that every object of the renderer's language
has (`constructor`, `toString`).

Image file endings: apng, avif, bmp, gif, jpg, jpeg, png, svg and webp.

These are never read into the tree:

- HTML comments. They are dropped.
- `%%` comments. They are dropped, from a `%%` to the next. A comment can be inline or over any
  number of lines, and this includes the blank lines and blocks inside it. A `%%` stays words if it
  is inside code, is written escaped as `\%%`, or is left open with no `%%` after it.
- Anything inside code. There are no links, tags or highlights there.
- Links between notes inside the words of a markdown link.
- `[[#heading]]` with no note.

What a comment leaves stands as written: `a %%x%% b` reads `a  b`. If a comment leaves a paragraph
with no words, it is no paragraph.

These are read as text, and left for later: inline footnotes `^[...]`, block ids `^id`. A single
line break is a space in the text, as CommonMark has it.

## Math

A `$` is math as Pandoc reads it. A non-space is after the opening `$`. A non-space is before the
closing one, and no digit is after it. Both are on one line. Thus prices stay prices.

`\(...\)` is inline math. `$$...$$`, `\[...\]` and a `math` fence on lines of their own are display
math. This is also so inside a quote or callout, where the markers of the quote are no part of the
formula.

Inside a sentence, `\[` and `\]` are escaped brackets, as CommonMark has them. Thus a citation's
`\[45\]` or a `\[[[link]] ...\]` stays words and a link (fixture `math-brackets`). A renderer that
draws the reply of a chat model may read `\[...\]` inside a sentence as inline math, as models write
it (sokkel-ui's `inlineBracketMath`). A tree is always read without this. A `$` inside an autolink
or a raw HTML tag is neither math nor a price. It stays as written.

## Fixtures

[`fixtures/`](fixtures) holds texts (`.md`) and the trees that they read into (`.json`), read with
every option on and positions off. A reader of the tree reads each text into its tree exactly.
sokkel-ui checks its own trees against them, and `scripts/check.py` holds each tree to the schema. A
new rule comes with a fixture that shows it.
