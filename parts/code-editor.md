# Code editor

A document in a language, colored by its tokens in the `code-*` colors, with line numbers, the
caret's line shaded, bracket matching, undo and Tab indenting. Marks wash a line or underline a
range (in JSON or YAML the value at a path) in a tone; a JSON Schema checks a JSON or YAML document
as it is typed and completes its keys and values, a key whose object requires keys going in whole as
a snippet. The app's words are offered while typing and described on hover. A find and replace bar,
a fold gutter, brackets colored by depth and indent guides are options, dropped past a megabyte. It
is boxed like a field, fills a pane, or is one line at a control's height as a query bar. In markdown
it completes `[[links]]` to other notes and follows one clicked with Mod held. The structured spec is
[`code-editor.json`](code-editor.json).

Sources: sokkel-ui `packages/core/src/components/CodeEditor.tsx` (`CodeEditor`, `CodeEditorProps`,
`CodeMark`, `CodeProblem`, `codeProblems`, `CodeCompletion`, `CodeRange`, `CodeLinks`,
`linkCompletions`, `wikiLinkAt`, `defineLanguage`, `loadCodeLanguage`, `languageForMediaType`,
`LARGE_DOCUMENT`, `codeReadOnly`, and the module's `HIGHLIGHT`, `THEME` and `SIZES`), `code/schema.ts`
(`SCHEMA_WORDS`, `schemaCompletion`, `requiredSnippet`, `schemaProblems`, `schemaHover`,
`pathRange`), `code/guides.ts`, `code/jq.ts`, `code/markdown.ts`, `code/shared.ts`,
`lib/issue-edge.ts` (`ISSUE_WITHIN_EDGE`), `lib/wiki-links.ts` and `lib/plugins.ts`.

## Where each look is set

Two places, and the parts test reads each from its own:

- **The box** is Tailwind classes on the host (`data-slot="code-editor"`): `bg-field border
  border-input rounded-control`, `min-h-24` for `field`, `h-(--density-control)
  max-md:min-h-finger` for `line`, `bg-background` for `pane`, `focus-within:border-ring/80`,
  `ISSUE_WITHIN_EDGE.critical` while `invalid`, and the read-only ground through `--editor-paper`.
- **Everything inside** is CodeMirror's: the token colors in `HIGHLIGHT` (a `HighlightStyle`, each
  tag group in a `var(--code-*)`), the chrome in `THEME` (an `EditorView.theme`, each rule naming a
  token's variable), the text size in `SIZES`. The `.json` notes name each rule's selector.

## Anatomy

| Piece | What it is |
|---|---|
| box | `field`: field ground, 1px `input` edge, `radius-control`, at least 96 tall; `pane`: `background`, no edge; `line`: `density.control` tall, a finger below md |
| text | Mono (`typeface-mono`), `foreground`, 8 over and under, lines 12 in at the sides; on the `editor-ground` wash |
| gutter | Line numbers in `editor-gutter-ink` on the `editor-gutter` wash, opaque; 12 before and 8 after, at least 40 wide |
| activeLine | `foreground/5` while focused (or always with `activeLine: 'always'`); the caret's number in `foreground` |
| selection | `primary/28`, focused or not; one range |
| matchingBracket | While the text has focus, the bracket beside the caret and its partner on `primary/22` with a 1px `primary/50` outline |
| lineMark | A whole line in its tone: `critical/14`, `warning/14`, `info/12` |
| rangeMark | A wavy underline in the tone, 0.2em under; the problem at the caret on `warning/18` |
| lintDot | An 8 dot in the tone, in a 16 wide gutter |
| tooltip | `popover`, 1px `border` edge, `radius-control`, `elevation-pop`, `text.xs`, padded 10 by 6; a problem's message with a 3 wide start rule in its tone |
| completion | Mono rows 8 by 2, icon and detail in `muted-foreground`, matched letters at 500; the chosen row `accent` in `accent-foreground`; a deprecated word struck through |
| foldGutter, foldPlaceholder | Fold marks padded 4, `foreground` under the pointer; a folded block on `muted` in `muted-foreground`, 6 across |
| searchPanel | On `muted`, a 1px `border` rule under it, `text.xs`, its pieces 8 apart and wrapping; the close in `muted-foreground` |
| searchField | The query and replace fields: `field`, an `input` edge (`ring` on focus), the placeholder in `muted-foreground` |
| searchButton | `background` with a `border` edge, `accent` under the pointer |
| searchMatch | Each match `warning/24`, the current one `warning/48` |
| bracket | By depth in `code-bracket-1`, `-2`, `-3` |
| indentGuide | 1px `border` rule per indent step |
| wikiLink | Underlined, pointer a hand, while Mod is held |
| syntax-* | One piece per token group (below) |

## Languages and their colors

`json`, `yaml`, `jq` and `markdown` are carried; `sql`, `shell` and `jinja` load the first time an
editor shows one; `text` colors nothing. An installed domain plugin adds its languages by name and
media type. A language may also be a CodeMirror `LanguageSupport` or a named stream parser.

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
| headings (600) | `code-heading` |
| links, addresses, `[[links]]`, `![[embeds]]` | `code-link`; markdown `#tags` `code-attribute` |
| inserted (and markdown `==highlights==`), deleted | `code-inserted`, `code-deleted` |
| invalid | `code-invalid` |

Strong text is drawn at 500, emphasis italic, strikethrough struck, all in the text's ink.

## Options

`language`, `value` or `doc` (a shared document), `variant` (`field`, `pane`, `line`), `size` (`sm`
at `text.xs`, `md` at `text.sm` on `leading-code`, `lg` at `text.base`), `readOnly`,
`lineNumbers`, `activeLine` (`true`, `false`, `always`), `wrap`, `marks`, `completions`,
`languageWords`, `links`, `onFollowLink`, `hover`, `onRun`, `keys`, `search` with `defaultSearch`,
`folding`, `bracketColors`, `indentGuides`, `schema` with `deferred` and `resolveSchema`, `reveal`,
`onProblems`, `onDocument`, `yamlVersion` (`1.2`, `1.1`: the YAML version plain values are read
by, for the schema check, hover, completion and `onDocument`), `invalid`, `placeholder`, `label`,
`id`, `phrases`, `words`.

**Schema completion.** With a schema, a JSON or YAML document's property names and enum values are
offered while typing, the required ones first; a key with a default goes in with the default
selected; a key whose object requires keys goes in as a snippet holding the whole object, each
required key with its default, its constant or first choice, or a field for the type it takes, Tab
going from field to field. Keys already written are not offered again; a key's type and description
show on hover.

## States and tokens

| State | Paint |
|---|---|
| rest | the box on `field` with an `input` edge; the text in `foreground` on `editor-ground` |
| focus (any) | the edge `ring/80`; the caret's line `foreground/5`, its number `foreground` |
| invalid | the edge `critical/80`; with focus `critical` and the `invalid-ring` ring, `invalid-ring-width` |
| readOnly | outside a pane, the ground `mix-oklab(muted 40%, background)` |
| always | the caret's line shaded without focus |
| held | `[[links]]` underlined, the pointer a hand |
| error, warning, info | a mark or problem in `critical`, `warning` or `info` |

## Keyboard

- Mod+Enter runs (`onRun`); in the `line` variant Enter runs too, and never breaks the line.
- Tab and Shift+Tab indent; Escape then Tab leaves the editor. Mod+Z, Mod+Y and Mod+Shift+Z undo
  and redo, one history across a shared document's editors.
- Shift with an arrow, Home, End, PageUp, PageDown, Mod+Home or Mod+End extends the selection;
  Mod+A selects everything, Alt+L (Ctrl+L on a Mac and in cells) the caret's line, again the next.
  Mod+C, Mod+X and Mod+V copy, cut and paste.
- Ctrl+Space opens the completion list; the arrows and Page keys move in it, Enter puts the word in,
  Escape closes it; Tab and Shift+Tab move between a snippet's fields.
- With `search`: Mod+F opens the bar, F3 or Mod+G and Shift+F3 or Mod+Shift+G move between
  matches, Escape closes it, keeping its query; in the query field Enter and Shift+Enter move
  between matches, in the replace field Enter replaces; Tab goes through the bar's controls and from
  the close into the text. Mod+D, Mod+Shift+L and Mod+Alt+G select the next occurrence, every
  occurrence, or go to a line.
- With `folding`: Ctrl+Shift+[ and Ctrl+Shift+] (Cmd+Alt+[ and ] on a Mac) fold and unfold the
  block, Ctrl+Alt+[ and ] every block. These are CodeMirror's own keys on `[` and `]`, which
  principle 17 keeps off a part's primary keys; the fold gutter is the other way in
  (open-questions.md).
- Mod+click follows a `[[link]]` with `onFollowLink`.

## Words

The schema check's words, `SCHEMA_WORDS` in `code/schema.ts`, merged with `words`: `say(issue)`
says each issue kind (written here as `issue.<kind>`, with `exclusiveMinimum` and
`exclusiveMaximum` for the exclusive limits): Missing the property {property}, {property} is not a
known property, Expected {a} {expected}, Expected one of {values}, Expected {value}, Must be at
least or more than {limit}, Must be at most or less than {limit}, Use at least or at most {count}
characters, Must match {pattern}, Expected the {format} format, Needs at least or Holds at most
{count} items, Each item only once, the deprecated sentence, The schema cannot be checked:
{reason}, and the checker's own message with its first letter raised. `syntax(language)` says Not
valid JSON or Not valid YAML; `deprecated` stands beside a deprecated key offered in completion.
The editor's own word, `CODE_EDITOR_WORDS` (`codeEditor.leave`), also merged with `words`: `leave`,
Tab indents. Press Escape, then Tab, to move on., read to a screen reader on the editable text
(its `aria-describedby`) while the editor is editable and not one line (whose Tab moves on, as a field's), so a keyboard user learns how to leave an
editor whose Tab indents.
CodeMirror's own words (the find bar, the fold marks) are passed through `phrases`, keyed by their
English: the find bar's Find, Replace, next, previous, all, match case, regexp, by word, replace,
replace all and close, and current match, on line, replaced $ matches and replaced match on line $
said to a screen reader. sokkel-ui's catalog has no message for them, so they are not this spec's
words (`appText.phrases` lists them all); a renderer that carries them as words keys them so.

## In cells

The cells note in `code-editor.json`, from sokkel-tui's proposal c33 (open questions, C33):

- **The selection:** each selected cell on the selection's flat ground, keeping its syntax ink; a
  selected line break is the one cell after the line's last character. In sixteen colors reverse
  video, turned back to plain on a line already reversed (the focused active line, a line mark).
- **The matching bracket:** both brackets on `matchingBracket`'s flat ground, underlined in its
  ring's flat color, the outline's reading; in sixteen colors reverse video and underlined. None in
  a string or a comment, none for a bracket with no partner.
- **The find bar:** the top rows inside the box, across the gutters, on `searchPanel`'s flat ground,
  its pieces a column in and a column apart and wrapping, a rule row under it. Its stops: the query
  field, next, previous, match case, regexp, by word, then where editable the replace field,
  replace and replace all, and the close (the `x` icon in `muted-foreground` at the first row's
  end). A field is a one-row control in `searchField`'s paints, 24 columns down to a third of the
  bar and at least 12; a button one in `searchButton`'s; a switch `checkbox-off` or `checkbox-on`
  and its phrase. `all` is left out where a renderer holds one range, as sokkel-ui's editor does.
- **Matches:** on `searchMatch`'s flat grounds, the current one on its `selected` ground. In sixteen
  colors a match is underlined in warning's index on the plain ground, the current one reverse video
  and underlined.
- **Focus:** with focus in the bar the box keeps its focus edge; the active line, its number and the
  matching bracket wait for the text's focus. Escape closes the bar into the text.
- **Folding** (proposal c89): the fold gutter two columns after the numbers, `chevron-down` on a
  line a block opens on and `chevron-right` on one folded, in `foldGutter`'s ink, `foreground` under
  the pointer, a press on the mark folding or unfolding. The blocks are sokkel-ui's: JSON's objects
  and lists, the outermost that opens on the line; YAML's pairs, items and block scalars, and its
  flow collections; none for SQL, shell, plain text or markdown. A folded row is the line to where
  its block opens, the `ellipsis` on `foldPlaceholder`'s ground, and the line it ends on from there;
  Left and Right step over it whole, and the caret landing inside opens it. Mod+. and Mod+Shift+.
  are Ctrl+. and Ctrl+Shift+. where the terminal reports them.
- **Wiki links** (c89): held is read from the pointer, Ctrl with its last move, press or drag over
  the editor underlining each `[[link]]`, and Ctrl with a press following one.
- **Completion** (c90): Ctrl+Space, a word typed or `[[` opens a box in `tooltip`'s paints under the
  word, its edge two columns before it, over it where there is no room below; each row the label in
  `completion`'s ink and its detail in `muted-foreground`, the chosen row on `completion`'s
  `selected` paints, a deprecated one struck through. The order is CodeMirror's: what starts with
  the typed letters first, then the boost, then the label. The chosen offer's docs are said in the
  status line.
- **Hover** (c90): a box over the word once the pointer has rested 300 ms by the app's clock, at
  most 56 columns: a problem's message with its start edge in its tone, else a schema key's type
  over its description, else the app's `hover`. The same words for the word at the caret are said in
  the status line.
- **Schema problems** (c91): placed as sokkel-ui places them, over a one-line value, else its key; a
  missing property on the key of the object that lacks it; a key not allowed on itself; a document
  that is not the language one mark where it stops being it. Errors, and a deprecated key a warning.
  Completion puts a key in as sokkel-ui's does: in JSON quoted with its colon and its default or
  `{}`, `[]` or `""`; in YAML with `: ` and its default, or a new line under it for an object or a
  list.
- **Bracket colors and indent guides** (c95): each bracket that is structure in its depth's color,
  `code-bracket-1` to `-3` and round again, the depth counted from the document's start and drawn
  over the syntax's ink; a bracket in a string or a comment keeps its ink. An indent guide is the
  box's `down` in `indentGuide`'s rule in each two-column step's first column of a line's leading
  whitespace, on a line with text after it.
- **Wrap** (c95): a long line goes on in the rows under it, broken after the last space that fits or
  else at the room's edge; its number, fold mark and lint dot on its first row; Up and Down by drawn
  rows, Home and End to the drawn row's ends.
- **Keys** (c95): Ctrl+, and Ctrl+Shift+, fold and unfold every block, as Mod+Alt+. and
  Mod+Alt+Shift+. are Alt chords. The app's `keys` stand over the editor's own while the text has
  focus; a name with Alt or Cmd is never matched. Ctrl+D selects the word at the caret; with one
  selection range there is no next occurrence to add, as on the web. Past a million characters the
  aids, folding and link following are dropped.
- **Documents** (c96): a failed `anyOf` or `oneOf` says only the branch that fits the value, as
  sokkel-ui narrows ajv's; a `oneOf` more than one branch passes is said through `issue.other`.
  `onDocument` (300 ms after an edit) and `resolveSchema` (500 ms after the address last changed)
  are told by the app's clock; the editor fetches nothing.
- **Reveal** (c108): drawn each frame, a part in a cell grid takes `reveal` as a call the app makes,
  reading the range as sokkel-ui's `range` and `pathRange` read it (a whole line; columns on it from
  1; offsets into the document from 0; a JSON or YAML value's path, selected with its key; a line
  given with a path that reads nothing, whole). It selects the range, opens a fold the caret lands
  in, gives the text the focus and brings the range's start to the middle of the view, no further
  than the last row stands at the foot; calling it again goes there again, as a new object does.
- **The language's words** (c108): with `languageWords` jq's built-ins and keywords are offered at a
  name outside strings and comments and not after `.`, `$` or `@`, after the app's completions and
  without one whose label the app gives, in the line variant too.
- **A pattern across lines** (c108): matched as CodeMirror's `RegExpCursor` matches it, across the
  document where the pattern can match a line break (`\s`, `\W`, `\D`, `\n`, `\r`, `[^`), else a
  line at a time; a match across lines drawn on `searchMatch` in each line's part of it. The query's
  and the replacement's `\n`, `\r`, `\t` and `\\` are the characters they name.
- **The 2020-12 dialect** (c96): a document naming it that the app answers none for is checked
  against the copy of the meta-schema the contract ships, `vendor/json-schema-2020-12.json`
  (sokkel-ui's `JSON_SCHEMA_2020_12`, written by `resolve.ts` from the pinned commit), so every
  renderer checks against the same one.
- **Open** (c96): a word of its own for the `oneOf` more than one branch passes; whether the pauses
  become values the contract names. (c108): whether `offsets` name the unit each renderer counts, as the web's are
  UTF-16 code units and a Rust renderer's bytes of UTF-8.

## Renderer notes

- **sokkel-ui:** CodeMirror 6 is its one code editing engine. Settings that change are compartments
  reconfigured in place, so the document, the caret and the history stay. The schema checker and
  three languages load on first use. A document's `$schema` address is untrusted: the editor
  fetches nothing, `resolveSchema` decides.
- **sokkel-egui:** draws the `code-*` colors, the marks and the problems from this spec with an
  engine of its own choice.

## Where sokkel-egui differs today

As of 2668f52, built. A document naming the 2020-12 dialect that the app answers none for, or
with no resolver at all, is checked against the contract's `vendor/json-schema-2020-12.json`, which
`make tokens` copies in beside the resolved tokens.

## Where sokkel-tui differs today

As of f6995f7, built. Built: the field, pane and line variants (line: one row, no gutter, Enter
runs, Tab moves focus); JSON, YAML, SQL and shell colored into the code-* colors by a small scanner,
other languages in the text's ink; the line-number gutter (at least 5 columns) and activeLine; line
and range marks in their tones, a lint gutter with a status dot, the message in the status line;
invalid, placeholder, readOnly and onRun (Ctrl+Enter); scrolling that keeps the caret in view; Tab
and Shift+Tab indenting by two spaces, undo and redo, Escape then Tab leaving, words.leave in the
status line. As its cells note reads them (C33): the selection on its flat ground, a selected line
break the cell after the line, reverse video in sixteen colors and plain on a line already reversed;
Shift with the moving keys, Ctrl+A, Ctrl+L and Ctrl+C, Ctrl+X, Ctrl+V within the editor; the bracket
pair on focus.matchingBracket's flat ground underlined in its flat ring, reverse video and
underlined in sixteen colors; the find and replace bar over the text on searchPanel's ground with
its rule, its fields in searchField's rest and focus paints and its buttons in searchButton's, the
switches match case and by word, the close as x in muted-foreground named in the status line;
matches on searchMatch's rest ground and the current one on its selected ground, underlined in
warning only in sixteen colors and without color; Ctrl+F, F3, Ctrl+G, Enter and Shift+Enter in the
query, Enter in the replace field, replaced $ matches in the status line, Tab through the bar's
controls and from the close into the text, Shift+Tab from the query leaving the editor. Left out as
the cells note allows: all, with one selection range. As its cells note reads them (c89, c90, c91):
the regexp switch after match case, its replacement filling $& and $1 on; a find bar button on
searchButton's hover under the pointer; with folding the fold gutter's two columns (chevron-down,
chevron-right, foreground under the pointer, a press folding or unfolding), a folded row with the
ellipsis on foldPlaceholder's ground, JSON's objects and lists and YAML's blocks by indent, a folded
block stepped over whole and opened where the caret lands in it, Ctrl+. and Ctrl+Shift+. where the
terminal reports them; markdown colored by a small scanner, its [[links]] underlined while the
pointer reports Ctrl over the editor and followed by Ctrl with a press (EditorEvent::Follow); with a
schema, JSON and YAML checked as typed in the spec's words (CodeSchemaWords), an error or a
deprecated key's warning placed as the web places it, the problems given to the app
(CodeEditor::problems); completion on Ctrl+Space, a word typed or [[, from the schema's keys and
values, the app's completions and the links, a key whose object requires keys put in as a snippet
whose fields Tab and Shift+Tab go through; hover after 300 ms of the app's clock (CodeEditor::tick,
HOVER_MS), the same words said in the status line for the word at the caret. As its cells note reads
them (c95, c96): bracket colors by depth from the document's start, over the syntax's ink; indent
guides in the box's down at each two-column step; wrap, broken after the last space that fits, the
arrows, Home and End going by drawn rows; jq and Jinja colored as sokkel-ui's stream parsers read
them; Ctrl+, and Ctrl+Shift+, folding and unfolding every block; the app's keys by CodeMirror's
names over the editor's own, a name with Alt or Cmd left unmatched (EditorEvent::Bound); the aids,
folding and link following dropped past LARGE_DOCUMENT; a failed choice narrowed to the branch that
fits, a oneOf more than one branch passes said through issue.other; YAML by 1.2's core schema or
1.1's types (yaml_version), tags read past, explicit keys and a stream's documents each checked;
onDocument and resolveSchema on the app's clock (READ_MS 300, RESOLVE_MS 500; EditorEvent::Document
and Resolve, EditorState::resolve), the editor fetching nothing; a SharedDocument of one text and
one history, each editor keeping its own caret, selection, folds and scroll. Its own: markdown folds
a heading's section, where sokkel-ui's markdown gives CodeMirror no blocks to fold. As its cells
note reads them (c108): reveal as a call (CodeEditor::reveal with a Reveal: a whole line, columns on
it from 1, bytes of the document from 0, or a JSON or YAML value's path selected with its key, a
line given with a path that reads nothing taken whole), selecting the range, opening a fold the
caret lands in, giving the text the focus with the find bar keeping its words, and bringing the
range's start to the middle of the view at the next frame, no further than the last row stands at
the foot; jq's built-in filters, their arguments beside them and what each does in the status line,
then its keywords, offered with language_words (on by default) at a name outside strings and
comments and not after ., $ or @, after the app's completions and without a label the app gives, in
the line variant too; the query matched as CodeMirror's RegExpCursor matches it, a pattern that can
match a line break (\s, \W, \D, \n, \r or [^) across the document, ^ and $ at each line's ends, any
other a line at a time, read by fancy-regex with lookarounds and backreferences (one with them given
up past a million steps back), a match across lines on searchMatch in each line's part of it; the
query's and the replacement's \n, \r, \t and \\ the characters they name, $1 and on the longest run
of digits that names a group; by word as CodeMirror tests it; Ctrl+D selecting the word at the
caret, and with a selection bringing its next occurrence (round the end, a whole word where the
selection is one) into view, the selection kept until the next key. Its own: reveal's offsets count
bytes, where the web's count UTF-16 units. As of 6c966a1: \d, \w, \b and their opposites read in
ASCII, as ECMAScript's RegExp without the u flag reads them (in a class too, \w without the Kelvin
sign and the long s where case does not match). A document naming the 2020-12 dialect that the app
answers none for checked against sokkel-ui's flattened JSON_SCHEMA_2020_12 (json_schema_2020_12,
the contract's vendor/json-schema-2020-12.json, fetched with the tokens at the pin since c92d0cf,
c96), the checker following $dynamicRef and reading propertyNames and the uri, uri-reference and
regex formats.

## Folding's keys

Mod+. folds the block at the caret and Mod+Shift+. unfolds it; Mod+Alt+. folds every block and
Mod+Alt+Shift+. unfolds them (`FOLD_KEYS` in `CodeEditor.tsx`). CodeMirror's bracket keys,
Ctrl+Shift+[ and ] and Ctrl+Alt+[ and ], stay as the second keys, as principle 17 asks of a part that
offers a bracket.

## Where sokkel-gpui differs today

As of e224d77: built.

- The words of the find bar have no message ids: `CodeEditor::phrases` gives them in the app's
  language.
- The web's `doc` is a `SharedDocument` that `CodeEditorState::shared` makes editors of, in one
  window or several; `SharedDocument::set_text` forgets what was undone.
- Markdown's headings and strong words are semibold and emphasized ones italic, through a family
  that holds every cut of the code face.
- With the line numbers off, a line with a problem has no dot, as the gutter goes with them.
- Text past 1 MB has no colors and no checks.
