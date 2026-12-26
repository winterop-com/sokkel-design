# Code editor

A document in a language, colored by its tokens in the `code-*` colors. It has line numbers, a
shaded line for the caret, bracket matching, undo and Tab indenting. Marks wash a line or underline
a range in a tone. In JSON or YAML, a range can be the value at a path.

A JSON Schema checks a JSON or YAML document while the reader types it, and completes its keys and
values. A key whose object requires keys goes in whole, as a snippet. The editor offers the words of
the app while the reader types, and describes them on hover.

A find and replace bar, a fold gutter, brackets colored by depth and indent guides are options. Past a
megabyte, the fold gutter, the bracket colors, the indent guides and the links are off. The editor has a box like a field, fills a pane, or is one line at the
height of a control, as a query bar. In markdown, it completes `[[links]]` to other notes. A click
on a link with Mod held follows it. The structured spec is [`code-editor.json`](code-editor.json).

Sources: sokkel-ui `packages/core/src/components/CodeEditor.tsx` (`CodeEditor`, `CodeEditorProps`,
`CodeMark`, `CodeProblem`, `codeProblems`, `CodeCompletion`, `CodeRange`, `CodeLinks`,
`linkCompletions`, `wikiLinkAt`, `defineLanguage`, `loadCodeLanguage`, `languageForMediaType`,
`LARGE_DOCUMENT`, `codeReadOnly`, and the module's `HIGHLIGHT`, `THEME` and `SIZES`), `code/schema.ts`
(`SCHEMA_WORDS`, `schemaCompletion`, `requiredSnippet`, `schemaProblems`, `schemaHover`,
`pathRange`), `code/guides.ts`, `code/jq.ts`, `code/markdown.ts`, `code/shared.ts`,
`lib/issue-edge.ts` (`ISSUE_WITHIN_EDGE`), `lib/wiki-links.ts` and `lib/plugins.ts`.

## Where each look is set

There are two places, and the parts test reads each look from its own place:

- **The box** is Tailwind classes on the host (`data-slot="code-editor"`):
  `bg-field border border-input rounded-control`, `min-h-24` for `field`,
  `h-(--density-control) max-md:min-h-finger` for `line`, `bg-background` for `pane`,
  `focus-within:border-ring/80`, `ISSUE_WITHIN_EDGE.critical` while `invalid`, and the read-only
  ground through `--editor-paper`.
- **Everything inside** is CodeMirror's: the token colors are in `HIGHLIGHT` (a `HighlightStyle`,
  each tag group in a `var(--code-*)`). The chrome is in `THEME` (an `EditorView.theme`, where each
  rule names the variable of a token). The text size is in `SIZES`. The `.json` notes name the
  selector of each rule.

## Anatomy

| Piece | What it is |
|---|---|
| box | `field`: field ground, 1px `input` edge, `radius-control`, at least 96 tall; `pane`: `background`, no edge; `line`: `density.control` tall, a finger below md |
| text | Mono (`typeface-mono`), `foreground`, 8 over and under, lines 12 in at the sides; on the `editor-ground` wash |
| gutter | Line numbers in `editor-gutter-ink` on the `editor-gutter` wash, opaque; 12 before and 8 after, at least 40 wide |
| activeLine | `foreground/5` while focused (or always with `activeLine: 'always'`); the number of the caret's line in `foreground` |
| selection | `primary/28`, focused or not; one range |
| matchingBracket | While the text has the focus: the bracket beside the caret and its partner on `primary/22` with a 1px `primary/50` outline |
| lineMark | A whole line in its tone: `critical/14`, `warning/14`, `info/12` |
| rangeMark | A wavy underline in the tone, 0.2em under; the problem at the caret on `warning/18` |
| lintDot | An 8 dot in the tone, in a 16 wide gutter |
| tooltip | `popover`, 1px `border` edge, `radius-control`, `elevation-pop`, `text.xs`, padded 10 by 6. The message of a problem has a 3 wide start rule in its tone |
| completion | Mono rows 8 by 2, icon and detail in `muted-foreground`, matched letters at 500. The selected row is `accent` in `accent-foreground`. A deprecated word has a line through it |
| foldGutter, foldPlaceholder | Fold marks padded 4, `foreground` when the pointer is over them; a folded block on `muted` in `muted-foreground`, 6 across |
| searchPanel | On `muted`, a 1px `border` rule under it, `text.xs`, its pieces 8 apart and wrapping; the close in `muted-foreground` |
| searchField | The query and replace fields: `field`, an `input` edge (`ring` on focus), the placeholder in `muted-foreground` |
| searchButton | `background` with a `border` edge, `accent` when the pointer is over it |
| searchMatch | Each match `warning/24`, the current match `warning/48` |
| bracket | By depth in `code-bracket-1`, `-2`, `-3` |
| indentGuide | 1px `border` rule for each indent step |
| wikiLink | Underlined, with a hand as the pointer, while Mod is held |
| syntax-* | One piece for each token group (below) |

## Languages and their colors

`json`, `yaml`, `jq` and `markdown` are included. `sql`, `shell` and `jinja` load the first time
that an editor shows one. `text` colors nothing. An installed domain plugin adds its languages by
name and media type. A language can also be a CodeMirror `LanguageSupport` or a named stream parser.

| Token group | Color |
|---|---|
| keywords (definition, modifier, control, module); markdown callout markers | `code-keyword` |
| operators | `code-operator` |
| punctuation, separators, brackets; markdown list marks and the frontmatter's `---` lines | `code-punctuation` |
| strings, characters; markdown inline code | `code-string` |
| regular expressions, escapes | `code-regexp` |
| numbers | `code-number` |
| booleans, null, atoms, named constants | `code-constant` |
| comments (italic); markdown quotes and HTML comments | `code-comment` |
| functions, macros | `code-function` |
| special variables, self (`$`, `@` names) | `code-variable` |
| types, classes, namespaces | `code-type` |
| property names (JSON and YAML keys, markdown frontmatter keys) | `code-property` |
| tag names | `code-tag` |
| attribute names, labels | `code-attribute` |
| headings (500) | `code-heading` |
| links, addresses, `[[links]]`, `![[embeds]]` | `code-link`; markdown `#tags` `code-attribute` |
| inserted (and markdown `==highlights==`), deleted | `code-inserted`, `code-deleted` |
| invalid | `code-invalid` |

Strong text is drawn at 500, emphasis in italic, and strikethrough with a line through it. All are
in the ink of the text.

## Options

`language`, `value` or `doc` (a shared document), `variant` (`field`, `pane`, `line`), `size` (`sm`
at `text.xs`, `md` at `text.sm` on `leading-code`, `lg` at `text.base`), `readOnly`, `lineNumbers`,
`activeLine` (`true`, `false`, `always`), `wrap`, `marks`, `completions`, `languageWords`, `links`,
`onFollowLink`, `hover`, `onRun`, `keys`, `search` with `defaultSearch`, `folding`, `bracketColors`,
`indentGuides`, `schema` with `deferred` and `resolveSchema`, `reveal`, `onProblems`, `onDocument`,
`yamlVersion` (`1.2`, `1.1`), `invalid`, `placeholder`, `label`, `id`, `phrases`, `words`.

`yamlVersion` is the YAML version that plain values are read by, for the schema check, hover,
completion and `onDocument`.

**Schema completion.** With a schema, the editor offers the property names and enum values of a JSON
or YAML document while the reader types. The required names are first. A key with a default goes in
with the default selected.

A key whose object requires keys goes in as a snippet that contains the whole object. In it, each
required key has its default, its constant or first choice, or a field for the type that it takes.
Tab moves from field to field. The editor does not offer again the keys that are already written.
The type and the description of a key show on hover.

## States and tokens

| State | Paint |
|---|---|
| rest | the box on `field` with an `input` edge; the text in `foreground` on `editor-ground` |
| focus (any) | the edge `ring/80`; the caret's line `foreground/5`, its number `foreground` |
| invalid | the edge `critical/80`; with focus `critical` and the `invalid-ring` ring, `invalid-ring-width` |
| readOnly | outside a pane, the ground `mix-oklab(muted 40%, background)` |
| always | the caret's line is shaded without focus |
| held | `[[links]]` are underlined, the pointer is a hand |
| error, warning, info | a mark or problem in `critical`, `warning` or `info` |

## Keyboard

- Mod+Enter runs (`onRun`). In the `line` variant, Enter also runs, and never breaks the line.
- Tab and Shift+Tab indent. Escape, then Tab, leaves the editor. Mod+Z, Mod+Y and Mod+Shift+Z undo
  and redo, with one history across the editors of a shared document.
- Shift with an arrow, Home, End, PageUp, PageDown, Mod+Home or Mod+End extends the selection. Mod+A
  selects everything. Alt+L (Ctrl+L on a Mac and in cells) selects the caret's line, and a second
  press the next line. Mod+C, Mod+X and Mod+V copy, cut and paste.
- Ctrl+Space opens the completion list. The arrows and Page keys move in it, Enter puts the word in,
  and Escape closes it. Tab and Shift+Tab move between the fields of a snippet.
- With `search`: Mod+F opens the bar.
  - F3 or Mod+G moves to the next match, and Shift+F3 or Mod+Shift+G to the previous match. Escape
    closes the bar, which keeps its query.
  - In the query field, Enter and Shift+Enter move between matches. In the replace field, Enter
    replaces. Tab goes through the controls of the bar, and from the close into the text.
  - Mod+D selects the next occurrence, Mod+Shift+L selects every occurrence, and Mod+Alt+G goes to a
    line.
- With `folding`: Mod+. and Mod+Shift+. fold and unfold the block, and Mod+Alt+. and Mod+Alt+Shift+.
  every block. The second keys are CodeMirror's own: Ctrl+Shift+[ and Ctrl+Shift+] (Cmd+Alt+[ and ] on a
  Mac) for the block, and Ctrl+Alt+[ and ] for every block. Principle 17 does not permit `[` and `]` as the
  primary keys of a part. The fold gutter also folds.
- Mod+click follows a `[[link]]` with `onFollowLink`.

## Words

The words of the schema check are `SCHEMA_WORDS` in `code/schema.ts`, merged with `words`.
`say(issue)` gives the words of each issue kind (written here as `issue.<kind>`, with
`exclusiveMinimum` and `exclusiveMaximum` for the exclusive limits):

- Missing the property {property}
- {property} is not a known property
- Expected {a} {expected}
- Expected one of {values}
- Expected {value}
- Must be at least or more than {limit}
- Must be at most or less than {limit}
- Use at least or at most {count} characters
- Must match {pattern}
- Expected the {format} format
- Needs at least or Holds at most {count} items
- Each item only once
- the deprecated sentence
- The schema cannot be checked: {reason}
- the checker's own message, with its first letter as a capital.

`syntax(language)` gives Not valid JSON or Not valid YAML. `deprecated` is beside a deprecated key
that completion offers.

The editor's own word is `CODE_EDITOR_WORDS` (`codeEditor.leave`), also merged with `words`:
`leave`: Tab indents. Press Escape, then Tab, to move on. A screen reader reads it on the editable
text (its `aria-describedby`). It is there while the editor is editable and is not one line, because
Tab in one line moves on, as in a field. Thus a keyboard user learns how to leave an editor in which
Tab indents.

CodeMirror's own words (the find bar, the fold marks) go through `phrases`, keyed by their English.
Those of the find bar are Find, Replace, next, previous, all, match case, regexp, by word, replace,
replace all and close. A screen reader reads current match, on line, replaced $ matches and replaced
match on line $. The catalog of sokkel-ui has no message for them, so they are not words of this
spec (`appText.phrases` lists them all). A renderer that includes them as words keys them in the
same way.

## In cells

This is the cells note in `code-editor.json`, from sokkel-tui's proposal c33 (open questions, C33):

- **The selection:** each selected cell is on the flat ground of the selection and keeps its syntax
  ink. A selected line break is the one cell after the last character of the line. In sixteen
  colors, the selection is in reverse video. On a line that is already reversed (the focused active
  line, a line mark), it is plain again.
- **The matching bracket:** both brackets are on the flat ground of `matchingBracket`. They are
  underlined in the flat color of its ring, which stands for the outline. In sixteen colors, they
  are in reverse video and underlined. A bracket in a string or a comment, or a bracket with no
  partner, gets no mark.
- **The find bar:** the top rows inside the box, across the gutters, on the flat ground of
  `searchPanel`. Its pieces are a column in and a column apart, and wrap, with a rule row under
  them.
  - Its tab stops are the query field, next, previous, match case, regexp and by word. Where the
    text is editable, the replace field, replace and replace all follow. The close is last (the `x`
    icon in `muted-foreground` at the end of the first row).
  - A field is a one-row control in the paints of `searchField`. It is 24 columns wide, and can
    become as narrow as a third of the bar, but at least 12. A button is a one-row control in the
    paints of `searchButton`. A switch is `checkbox-off` or `checkbox-on` and its phrase.
  - `all` is left out where a renderer keeps one range, as sokkel-ui's editor does.
- **Matches:** they are on the flat grounds of `searchMatch`, and the current match is on its
  `selected` ground. In sixteen colors, a match is underlined in the index of warning on the plain
  ground. The current match is in reverse video and underlined.
- **Focus:** while the focus is in the bar, the box keeps its focus edge. The active line, its
  number and the matching bracket show only when the text has the focus. Escape closes the bar, and
  the text gets the focus.
- **Folding** (proposal c89): the fold gutter is two columns after the numbers.
  - It has `chevron-down` on a line that a block opens on, and `chevron-right` on a folded line.
    They are in the ink of `foldGutter`, and in `foreground` when the pointer is over them. A press
    on the mark folds or unfolds.
  - The blocks are those of sokkel-ui. In JSON, they are the objects and lists, the outermost that
    opens on the line. In YAML, they are the pairs, items and block scalars, and the flow
    collections. SQL, shell, plain text and markdown have none.
  - A folded row starts with the line up to where its block opens. Then come the `ellipsis` on the
    ground of `foldPlaceholder`, and the rest of the line that the block ends on. Left and Right
    step over the block whole, and it opens when the caret lands inside it.
  - Mod+. and Mod+Shift+. are Ctrl+. and Ctrl+Shift+. where the terminal reports them.
- **Wiki links** (c89): the pointer gives the held state. When its last move, press or drag over the
  editor was with Ctrl, each `[[link]]` is underlined. Ctrl with a press follows a link.
- **Completion** (c90): Ctrl+Space, a typed word or `[[` opens a box in the paints of `tooltip`
  under the word.
  - The edge of the box is two columns before the word. If there is no room below, the box is over
    the word.
  - Each row has the label in the ink of `completion` and its detail in `muted-foreground`. The
    selected row is on the `selected` paints of `completion`, and a deprecated row has a line
    through it.
  - The order is CodeMirror's: first the labels that start with the typed letters, then by the
    boost, then by the label.
  - The status line shows the docs of the selected offer.
- **Hover** (c90): a box over the word when the pointer has stayed for 300 ms by the clock of the
  app. It is at most 56 columns wide. It shows the message of a problem, with its start edge in its
  tone. If there is no problem, it shows the type of a schema key over its description. If there is
  no such key, it shows the app's `hover`. The status line shows the same words for the word at the
  caret.
- **Schema problems** (c91): they are placed as sokkel-ui places them, over a one-line value, else
  over its key.
  - A missing property is on the key of the object that lacks it, and a key that is not allowed is
    on itself.
  - A document that is not the language has one mark, where it stops being the language. The
    problems are errors, and a deprecated key is a warning.
  - Completion puts a key in as sokkel-ui does. In JSON, the key is in quotes, with its colon and
    its default or `{}`, `[]` or `""`. In YAML, the key has `: ` and its default, or a new line
    under it for an object or a list.
- **Bracket colors and indent guides** (c95): each bracket that is structure is in the color of its
  depth. The colors are `code-bracket-1` to `-3`, and then from the first again. The depth is
  counted from the start of the document, and the color is drawn over the ink of the syntax. A
  bracket in a string or a comment keeps its ink. An indent guide is the box's `down` in the rule of
  `indentGuide`. It is in the first column of each two-column step of the leading whitespace of a
  line, on a line with text after it.
- **Wrap** (c95): a long line continues in the rows under it. It breaks after the last space that
  fits, or else at the edge of the room. Its number, fold mark and lint dot are on its first row. Up
  and Down move by drawn rows, and Home and End go to the ends of the drawn row.
- **Keys** (c95): Ctrl+, and Ctrl+Shift+, fold and unfold every block, because Mod+Alt+. and
  Mod+Alt+Shift+. are Alt chords.
  - While the text has the focus, the app's `keys` have priority over the editor's own. A name with
    Alt or Cmd is never matched.
  - Ctrl+D selects the word at the caret. With one selection range, there is no next occurrence to
    add, as on the web.
  - Past a million characters, the aids, folding and link following are dropped.
- **Documents** (c96): a failed `anyOf` or `oneOf` gives only the problems of the branch that fits
  the value, as sokkel-ui narrows those of ajv. If more than one branch of a `oneOf` passes,
  `issue.other` gives the words. The app's clock times `onDocument` (300 ms after an edit) and
  `resolveSchema` (500 ms after the last change of the address). The editor fetches nothing.
- **Reveal** (c108): a part in a cell grid is drawn each frame, so `reveal` is a call that the app
  makes.
  - It reads the range as sokkel-ui's `range` and `pathRange` read it. The range can be a whole
    line, columns on a line from 1, or offsets into the document from 0. It can also be the value at
    a JSON or YAML path, selected with its key. If a line is given with a path that reads nothing,
    the whole line is the range.
  - The call selects the range, opens a fold that the caret lands in, and gives the text the focus.
    It brings the start of the range to the middle of the view, but stops where the last row is at
    the foot. A second call goes there again, as a new object does.
- **The language's words** (c108): with `languageWords`, the editor offers jq's built-ins and
  keywords at a name. It does not offer them in strings or comments, or after `.`, `$` or `@`. They
  come after the completions of the app, and without a word whose label the app gives. The line
  variant offers them too.
- **A pattern across lines** (c108): it is matched as CodeMirror's `RegExpCursor` matches it. If the
  pattern can match a line break (`\s`, `\W`, `\D`, `\n`, `\r`, `[^`), it is matched across the
  document. If not, it is matched one line at a time. A match across lines is drawn on `searchMatch`
  in the part of each line that it covers. In the query and the replacement, `\n`, `\r`, `\t` and
  `\\` are the characters that they name.
- **The 2020-12 dialect** (c96): if a document names the dialect and the app answers no schema for
  it, a copy of the meta-schema is used. The document is checked against the copy that the contract
  ships, `vendor/json-schema-2020-12.json`. This is sokkel-ui's `JSON_SCHEMA_2020_12`, which
  `resolve.ts` writes from the pinned commit. Thus every renderer checks against the same copy.
- **Open** (c96): a word of its own for a `oneOf` that more than one branch passes. Also open is
  whether the pauses become values that the contract names. Open (c108): whether `offsets` name the
  unit that each renderer counts. Those of the web are UTF-16 code units, and those of a Rust
  renderer are bytes of UTF-8.

## Renderer notes

- **sokkel-ui:** CodeMirror 6 is its one code editing engine. Settings that change are compartments
  that are reconfigured in place, so the document, the caret and the history stay. The schema
  checker and three languages load on first use. The `$schema` address of a document is not trusted:
  the editor fetches nothing, and `resolveSchema` decides.
- **sokkel-egui:** draws the `code-*` colors, the marks and the problems from this spec, with an
  engine that it selects itself.

## Where sokkel-egui differs today

As of 2668f52, built. A document can name the 2020-12 dialect when the app answers no schema for it,
or when there is no resolver. Such a document is checked against the contract's
`vendor/json-schema-2020-12.json`. `make tokens` copies that file in beside the resolved tokens.

## Where sokkel-tui differs today

As of f6995f7, built. Built are the field, pane and line variants (line: one row, no gutter, Enter
runs, Tab moves focus). A small scanner colors JSON, YAML, SQL and shell into the code-* colors, and
other languages are in the ink of the text. There is the line-number gutter (at least 5 columns) and
activeLine. Line and range marks are in their tones, with a lint gutter with a status dot, and the
message in the status line.

There are invalid, placeholder, readOnly and onRun (Ctrl+Enter). Scrolling keeps the caret in view.
Tab and Shift+Tab indent by two spaces, and there are undo and redo. Escape, then Tab, leaves, and
the status line shows words.leave.

These follow its cells note (C33). The selection is on its flat ground, and a selected line break is
the cell after the line. In sixteen colors, the selection is in reverse video, and plain on a line
that is already reversed. Shift with the moving keys, Ctrl+A, Ctrl+L, and Ctrl+C, Ctrl+X and Ctrl+V
within the editor are built. The bracket pair is on the flat ground of focus.matchingBracket,
underlined in its flat ring. In sixteen colors, it is in reverse video and underlined.

The find and replace bar is over the text, on the ground of searchPanel with its rule. Its fields
are in the rest and focus paints of searchField, and its buttons in those of searchButton. It has
the switches match case and by word. The close is x in muted-foreground, and the status line shows
its name. Matches are on the rest ground of searchMatch, and the current match is on its selected
ground. They are underlined in warning only in sixteen colors and without color.

The keys of the bar are Ctrl+F, F3 and Ctrl+G, Enter and Shift+Enter in the query, and Enter in the
replace field. The status line shows replaced $ matches. Tab goes through the controls of the bar
and from the close into the text, and Shift+Tab from the query leaves the editor. One thing is left
out, as the cells note allows: all, with one selection range.

These also follow its cells note (c89, c90, c91). The regexp switch is after match case, and its
replacement fills $& and $1 on. A find bar button is on the hover of searchButton when the pointer
is over it.

With folding, the fold gutter has its two columns (chevron-down, chevron-right, foreground when the
pointer is over them), and a press folds or unfolds. A folded row has the ellipsis on the ground of
foldPlaceholder. The blocks are JSON's objects and lists, and YAML's blocks by indent. The caret
steps over a folded block whole, and the block opens where the caret lands in it. The keys are
Ctrl+. and Ctrl+Shift+. where the terminal reports them.

A small scanner colors markdown. Its [[links]] are underlined while the pointer reports Ctrl over
the editor, and Ctrl with a press follows one (EditorEvent::Follow). With a schema, JSON and YAML
are checked while the reader types, in the words of the spec (CodeSchemaWords). An error, or the
warning of a deprecated key, is placed as the web places it. The app gets the problems
(CodeEditor::problems).

Completion opens on Ctrl+Space, a typed word or [[. It offers the keys and values of the schema, the
completions of the app and the links. A key whose object requires keys goes in as a snippet, and Tab
and Shift+Tab go through its fields. Hover comes after 300 ms of the app's clock (CodeEditor::tick,
HOVER_MS). The status line shows the same words for the word at the caret.

These also follow its cells note (c95, c96). Bracket colors are by depth from the start of the
document, over the ink of the syntax. Indent guides are in the box's down at each two-column step.
Wrap breaks after the last space that fits, and the arrows, Home and End go by drawn rows. jq and
Jinja are colored as sokkel-ui's stream parsers read them. Ctrl+, and Ctrl+Shift+, fold and unfold
every block.

The app's keys, by CodeMirror's names, have priority over the editor's own, and a name with Alt or
Cmd is not matched (EditorEvent::Bound). Past LARGE_DOCUMENT, the aids, folding and link following
are dropped. A failed choice is narrowed to the branch that fits, and issue.other gives the words
for a oneOf that more than one branch passes. YAML is read by 1.2's core schema or 1.1's types
(yaml_version). Tags are read past, and explicit keys and each document of a stream are checked.

onDocument and resolveSchema go by the app's clock (READ_MS 300, RESOLVE_MS 500;
EditorEvent::Document and Resolve, EditorState::resolve), and the editor fetches nothing. A
SharedDocument has one text and one history, and each editor keeps its own caret, selection, folds
and scroll. One thing is its own: markdown folds the section of a heading, where sokkel-ui's
markdown gives CodeMirror no blocks to fold.

These also follow its cells note (c108). reveal is a call (CodeEditor::reveal with a Reveal). A
Reveal is a whole line, columns on it from 1, or bytes of the document from 0. It can also be the
value at a JSON or YAML path, selected with its key. If a line is given with a path that reads
nothing, the whole line is taken.

The call selects the range and opens a fold that the caret lands in. It gives the text the focus,
and the find bar keeps its words. At the next frame, it brings the start of the range to the middle
of the view. It stops where the last row is at the foot.

With language_words (on by default), the editor offers jq's built-in filters, then its keywords. The
arguments of a filter are beside it, and the status line shows what each one does. They are offered
at a name outside strings and comments and not after ., $ or @. They come after the app's
completions, without a label that the app gives, and in the line variant too.

The query is matched as CodeMirror's RegExpCursor matches it. A pattern that can match a line break
(\s, \W, \D, \n, \r or [^) is matched across the document. There, ^ and $ match at the ends of each
line. Any other pattern is matched one line at a time.

fancy-regex reads the pattern, with lookarounds and backreferences. A pattern that has them is given
up past a million steps back. A match across lines is on searchMatch in the part of each line that
it covers.

The \n, \r, \t and \\ of the query and the replacement are the characters that they name. $1 and on
take the longest run of digits that names a group. By word is tested as CodeMirror tests it.

Ctrl+D selects the word at the caret. With a selection, it brings the next occurrence into view
(round the end, a whole word where the selection is one). The selection stays until the next key.
One thing is its own: the offsets of reveal count bytes, where those of the web count UTF-16 units.

As of 6c966a1: \d, \w, \b and their opposites are read in ASCII, as ECMAScript's RegExp without the
u flag reads them. This is also so in a class, and \w does not include the Kelvin sign and the long
s where case does not match. If a document names the 2020-12 dialect and the app answers no schema
for it, it is checked against sokkel-ui's flattened JSON_SCHEMA_2020_12. This is
json_schema_2020_12, the contract's vendor/json-schema-2020-12.json, fetched with the tokens at the
pin since c92d0cf (c96). The checker follows $dynamicRef, and reads propertyNames and the uri,
uri-reference and regex formats.

## Folding's keys

Mod+. folds the block at the caret, and Mod+Shift+. unfolds it. Mod+Alt+. folds every block, and
Mod+Alt+Shift+. unfolds them (`FOLD_KEYS` in `CodeEditor.tsx`). CodeMirror's bracket keys,
Ctrl+Shift+[ and ] and Ctrl+Alt+[ and ], stay as the second keys. Principle 17 asks this of a part
that offers a bracket.

## Where sokkel-gpui differs today

As of e224d77: built.

- The words of the find bar have no message ids: `CodeEditor::phrases` gives them in the language of
  the app.
- The web's `doc` is a `SharedDocument`. `CodeEditorState::shared` makes editors of it, in one
  window or in more than one. `SharedDocument::set_text` removes the undo history.
- The headings and strong words of markdown are semibold, and the emphasized words are italic. They
  are drawn through a family that has every cut of the code face.
- With the line numbers off, a line with a problem has no dot, because the gutter is then also off.
- Text past 1 MB has no colors and no checks.
