# sokkel-design

> "Ideally I could create web / Tauri / Electron / egui apps all in a similar fashion, at least
> adhering to similar designs."

Web, Tauri and Electron apps already share one renderer: sokkel-ui. There, every example is one web app
in `web/`, `electron/` and `tauri/` shells. The native renderers are sokkel-egui, on egui (deprecated
since 2026-12-25), and sokkel-gpui, on gpui. The terminal renderer is sokkel-tui, on ratatui.
sokkel-design is the contract that the four renderers implement: the tokens, the rules and the specs of
the parts, written once.

It has the same shape as sokkel-api: one contract, an implementation per stack, and a check between
them. The contract decides, and each renderer stays idiomatic. When a renderer drifts, a check fails in
the CI of that renderer before any app sees the drift.

The contract covers 160 parts and three patterns. `index.json` lists each one with its status. The parts
are in these families:

- **The button.**
- **The frame:** rail, top bar, status line, page header, section, page state, no-access screen, side
  panel, shell panel, pane tabs, dock layout, banner, detail pane, board item panel, server menu, group
  label, unfoldable, tour, component section.
- **Fields:** text, secret, yes/no, date, time, number, slider, color, vector, tags, repeat, computed,
  rating, money, money choice, one-time code, hotkey, choice list, segmented, select, tree select, period
  picker, repeated group, property row, filter chip and filter bar, swatch picker, reference field, schema
  form.
- **Overlays:** dropdown menu, tooltip, key caps, dialog, settings dialog, settings page, series scope
  dialog, command palette.
- **Data:** table, tree, JSON tree, description list, progress cell, money, line items, phone number, code
  readout, countdown, markdown view, code editor, sortable grid, asset grid, item card, task card, badge,
  chip, stat, meter, issue count, API link, problem.
- **Messaging and calls:** composer, message composer, letter, emoji picker, reaction bar, notification
  inbox, call bar, call stage, call tile.
- **Time:** run timeline, clip timeline, playback timeline, agenda.
- **The chart family:** chart, dashboard panel, stat panel, time series panel, gauge panel, bar gauge,
  heatmap panel.
- **Maps and tracking:** street map, map compass, coordinates, follow, go-to, middle, search, area and
  ruler, track, zone, link and coverage layers, track card, glyph and roster, freshness.
- **Cameras:** camera wall, camera control, video follow, picture zones, detection overlay, timeline and
  gallery.
- **Titles over a video:** lower third, chapter badge.
- **The 3D viewport:** scene canvas, viewport overlay, axis gizmo, transform tools and transform space.
- **Walls:** status wall, alert ticker, departure board, line badge, service notice.

The patterns are the shell, the prompt (a dialog that asks for one value) and the kiosk (the frame of a
wall or kiosk view).

All of it is at the contract version that `index.json` names. The renderers share the minor of that
version (`CHANGELOG.md`). Every word that a part says has its message id, and the contract carries the ICU
catalogs of sokkel-ui (`messages/en.json`). Thus one translation serves every renderer.

Each renderer uses the contract in its own way:

- sokkel-ui checks its components against a pinned copy of the specs (`src/parts.test.ts`).
- sokkel-egui builds its widgets from the specs. It takes its resolved tokens and paints from
  `tokens/tokens.resolved.json`.
- sokkel-tui does the same in a terminal. It reads the opaque forms of the paints, the cells of each part
  and `glyphs.json`.
- sokkel-gpui builds its widgets from the specs. It embeds the resolved tokens and paints and the English
  catalog.

Each part says how far each renderer has built it (`renderers`).

## Layers

| Layer | What it holds | Here |
|---|---|---|
| Foundations | Tokens: themes in light and dark, the derived surfaces, density levels, text sizes, the parts tokens, text roles, the radius ladder. Also the focus and invalid rings, motion, layers, elevations, breakpoints and form-factor widths, the sixteen ANSI colors. The status vocabulary: the run and health states every status part knows, each in a color. For cells: the grid in columns, the check sizes, text roles in cells, color depths and glyphs | sokkel-ui's `tokens.json` at the commit `sokkel-ui.json` pins, resolved into `tokens/tokens.resolved.json`; `index.json` (`renderers`, `cells`, `colorDepth`, `statuses`); `glyphs.json` |
| Words | The English of every word as an ICU MessageFormat string by its message id, `<part>.<word>`. These are the catalogs of sokkel-ui, one per package, as one | `messages/en.json`, from the pinned commit; each spec's `messages` |
| Principles | Rules every renderer keeps, whatever its toolkit | `principles.md` |
| Parts | One spec per part: anatomy, options, sizes per density, states, tokens per state, keyboard, words | `parts/<id>.md` + `parts/<id>.json` |
| Patterns | Parts arranged into a whole: the app frame first | `patterns/<id>.md` + `patterns/<id>.json` |
| Specimens | The fixed list of Storybook story paths every renderer draws, compared by eye | `specimens.md` + `specimens.json` |
| Markdown tree | What a markdown text reads into. A server reads a note once, and every renderer draws the same tree. The tree is mdast with the nodes that linked notes add. This layer also has its schema, and texts with the trees they must read into | `markdown/README.md`, `schema/markdown-tree.schema.json`, `markdown/fixtures/` |

The `.md` file is for people. It explains the part and cites where sokkel-ui does each thing. The `.json`
file is what a renderer tests against. When the two disagree, the JSON wins and the `.md` is fixed.
Each part and each pattern has both files, and the `.md` names each option of the JSON in a code span.


```
sokkel-design/
    README.md  REVIEW.md  principles.md  specimens.md  specimens.json  open-questions.md  CHANGELOG.md  THIRD_PARTY_NOTICES.md
    index.json                  contract version, renderers, breakpoints, widths, cells, color depth, every part and pattern with its status
    glyphs.json                 each glyph a part draws in cells, Unicode and ASCII, and icons with their Nerd Font form
    sokkel-ui.json              the sokkel-ui commit whose tokens.json and catalogs the contract reads
    messages/en.json            sokkel-ui's English catalogs at that commit, every word's ICU message by its id
    messages/fil.json, nb.json  its translations at that commit, by the same ids
    schema/part.schema.json     JSON Schema 2020-12 for parts/*.json and patterns/*.json
    schema/paints.schema.json   the resolved paints renderers read
    schema/markdown-tree.schema.json   what a markdown text reads into
    markdown/   README.md (the tree) and fixtures/ (texts and the trees they read into)
    parts/      <id>.md + <id>.json, one pair per part in index.json
    patterns/   shell  prompt  kiosk                                (.md + .json)
    tokens/     tokens.resolved.json: the tokens and the paints, for renderers that read no CSS
    vendor/     json-schema-2020-12.json (the meta-schema a code editor checks a schema against, sokkel-ui's copy at the pin) and nerd-fonts.json
    scripts/    the resolver, verify-colors, check.py, contrast.py, renderers.py, fmt.py (scripts/README.md)
    .github/workflows/contract.yaml   the checks, against the pinned sokkel-ui
    .github/workflows/sokkel-ui.yaml  sokkel-ui's own test of the specs, on the specs of a change
    .github/workflows/renderers.yaml  each renderer's recorded state against its default branch
    .github/workflows/pages.yaml      the specs site
    .github/workflows/release.yaml    the tag and the release when index.json's version moves
    .github/workflows/scorecard.yaml  OpenSSF Scorecard
```

## The part format

There is one JSON file per part, so a change to one part stays in one diff. `index.json` lists the parts,
the contract version and the foundations that every part refers to. `schema/part.schema.json` validates
every part and pattern file. serde reads the files into typed structs, or a build step turns them into
Rust constants. This follows the format that the egui side asked for
(`sokkel-egui/docs/proposals/sokkel-design-egui.md`, section c).

| Key | Holds |
|---|---|
| `id`, `kind`, `status` | `button`; `part` or `pattern`; `stable` or `preview` (see "Versions and status") |
| `nativeOnly` | Why a browser cannot have the part, for a part that only a native renderer can draw (see "Versions and status") |
| `renderers` | For `sokkel-ui`, `sokkel-egui`, `sokkel-tui` and `sokkel-gpui`: `{ state, as_of, note }`. The state is `missing`, `partial` or `built`, as of a commit of that renderer's repository. `built` means that the part is drawn from the spec with nothing left in `drift` |
| `sources` | The files from which each renderer draws the part today, by repo |
| `anatomy` | Each named piece and what it is; paint and sizes refer to these names |
| `standsOn` | The surface that each piece (or variant) stands on, with `default` for the rest. It is an opaque color token. The resolver lays the paints over it for a renderer that cannot blend |
| `alsoStandsOn` | Optional: the other surfaces that a piece (or variant) may stand on, by piece with a `default`. An example is a ghost button in a section's head or a popover. The resolver lays each paint over each of them too (`flatOn`, `fadedOn`) |
| `options` | What an app sets (variant, size, busy, ...), with values and default. CSS context styling becomes an explicit option here (see the rules below) |
| `sizes` | Per size: `height`, `padX`, `gap`, `icon`, `text`, `radius`, `phoneMinHeight`, `phoneHitArea`, `phoneHitHeight`, ... `phoneHitArea` is a finger's square hit area that does not make the target larger. `phoneHitHeight` is a finger tall across the target's width, where neighbors stand close |
| `layout` | Lengths that are not per size: insets, gaps, widths, breakpoints the part reads |
| `cells` | Optional: the part in a cell grid. It has `rows`, `padX`, `padY` and `gap` in rows and columns (or `{ regular, compact }`), how its `width` is found, and what `density` changes. It has the same by `sizes` and `pieces`, and the `glyphs` that the part draws (names in `glyphs.json`) |
| `states` | Every state: what it means, how it is reached, and its part-wide effect (opacity, ring, offset, focusable) |
| `variants` / `pieces` | A paint map per variant (button) or per anatomy piece (text field, table): `state -> { ground, edge, ink, ring, ... }`. A state left out paints as `rest` |
| `variantsWithout` | Optional: by piece, the variants that never draw it (a status chip has no remove button). These variants get no paints of a piece in their ink |
| `keyboard` | A list of `{ keys, does, when }` |
| `words` | `key -> English default`, the same keys in every renderer; a count takes `{ "one": ..., "other": ... }` |
| `messages` | For every word, by its key, `{ id, en, with? }`. `id` is its message id in the catalogs of sokkel-ui, and `en` is its English there, as an ICU MessageFormat string. `with` holds the values that a word fixes. It is there where the word is one form of a message that takes more (the other branch of a select). The entry is `null` where the catalog holds no message for the word. See "Words by message id" |
| `samples` | For each word that interpolates or counts: `[{ "with": { "count": 0 }, "says": "0 rows" }, ...]`. This is what the word says at zero, one and many, and with each value it interpolates |
| `appText` | Text the app gives (a label, a reason), never defaulted |
| `rendererSpecific` | What only one renderer does, by repo. Some looks can be drawn by one renderer only (the web's blur under a dialog's backdrop). Such a look is recorded here and kept out of every paint, so no renderer has to draw it |
| `drift` | Where a renderer differs from the spec today: `{ renderer, what, spec, today }` |

**Token references** use the resolved names, as `tokens.resolved.json` names them. Each name is the CSS
custom property without `--` (`primary`, `radius-control`, `spacing-finger`). Density lengths are
`density.<name>` (`density.row`, which is CSS `--density-row`). Text roles are `text.<role>`
(`text.action`, which is the CSS class `text-action`). Every text size is a role. The plain sizes
(`text.sm`, `text.graph-title`) are at weight 400 where the token names no weight.

Each key takes one kind of name. The schema and the check fail any other kind:

| Keys | Take |
|---|---|
| `ground`, `edge`, `ink`, `rule`, `mark`, `placeholder`, `ring.color` | A color name in the value grammar below; never a text role or a density name |
| `height`, `width`, `padX`, `padXWithIcon`, `padY`, `gap`, `icon`, `phoneMinHeight`, `phoneMinWidth`, `phoneHitArea`, `phoneHitHeight`, `ring.width`, `ring.offset` | px, a length token (`spacing-finger`, `focus-ring-width`) or a density name (`density.row`) |
| `layout.*` | As the lengths, or a duration token (`motion-fast`) |
| `opacity` | A number, or a number token (`disabled-opacity`) |
| `breakpoints.*.width` | `below` or `from`, and px or a breakpoint token (`below breakpoint-md`) |
| `radius` | A corner role (`radius-control`) |
| `text` | A text role (`text.body`), only here |

**Values** (the authoring form; renderers read the resolved paints, below).
- A color is a token name. `primary/80` is that token at 80 percent alpha, as Tailwind's `bg-primary/80`
  and egui's `color_at("primary", 0.8)` paint it.
- `mix(secondary, foreground 5%)` is a mix in oklch, and `mix-oklab(critical 8%, card)` is a mix in oklab.
  Such mixes are in the components of sokkel-ui today, not in the tokens.
- `none` is transparent.
- `inherit` is the ink of what the piece stands on. It is kept only where a part follows its surroundings
  (an outline or ghost button, the quiet select, the live dot of the status line). It is foreground on the
  page, popover-foreground in a popup, sidebar-foreground on the rail, and the ink of the note in a status
  line. Each such piece says so in its note. A renderer without inheritance passes the ink of the surface
  down to the piece. Where a part always stands on one surface, its spec names that ink instead.
- A parts token such as `page-title-ink` is a color in every theme. Where a theme sets none, the token
  falls back to `foreground` in the tokens themselves.
- A length is one of these: px (1rem = 16px = 1 egui point at scale 1), a length token name, or
  `{ "regular": n, "compact": n }`.
- The focus ring is `focus-ring-width` wide and `focus-ring-offset` off. The invalid ring is `invalid-ring`
  and `invalid-ring-width`. A part that cannot be used is at `disabled-opacity`. A spec names these tokens,
  not their values.
- A paint may carry `dark: { ... }` for what changes in the dark scheme beyond the tokens themselves.
- A paint map key joins states with `+` for their combination (`invalid+focus`). Each state named
  must be in `states`.
- A spec names only tokens that the pinned sokkel-ui has. A new token goes into sokkel-ui first. Then the
  pin moves (`bun scripts/resolve.ts --ref <ref>`). After that, a spec may name the token.

**Words said as functions.** sokkel-ui keeps its words as functions (`rows: (count) => ...`), and the spec
writes them as templates. A word that interpolates or counts has `samples`. They give what the word says at
zero, one and many, and with each value it interpolates. Many is 1200, so the sample shows whether the
thousands are grouped. A count that the part never says at zero is sampled at one and many. An example is
the issue count of a form, which is not drawn at zero.

The parts test of sokkel-ui calls each function with the values of each sample and compares the result.
`check.py` fails such a word without samples.

**Words by message id.** sokkel-ui gives every word a message id, `<part>.<word>`. The id is the words
constant of the part in camel case, and the key of the word (`DATA_TABLE_WORDS.rows` is `dataTable.rows`).
A nested word has its path (`emojiPicker.groups.recent`). A word that a part takes from another part keeps
the id of that part (`field.required`, `issueCount.errors`), so it is translated once.

The English catalog of each package (`packages/<package>/messages/en.json`) holds every word as an ICU
MessageFormat string:

- A count is a plural (`{count, plural, one {# row} other {# rows}}`).
- A choice is a select.
- Numbers and dates are `{count, number}` and `{at, date, ::MMMd}`.

The resolver writes the catalogs as one, `messages/en.json`, from the pinned commit. It writes the
translations in the same way: `messages/nb.json` (Norwegian) and `messages/fil.json` (Filipino). The
translations are made in sokkel-ui, and never edited here. The `messages` of each
spec name the id of each word and its English, as the catalog holds it. `check.py` fails an id that the
catalog does not have, English that is not the English of the catalog, and a word with no entry.

Renderers key their strings by these ids and read the same catalogs. The translation of an app is spread
over the English catalog. Thus one translation serves all the renderers (principle 24). A word whose catalog
entry is missing (`null`) is a phrase that formats rather than says. `open-questions.md` lists these words.

**Keys by name.** Each rule in `keyboard` has an `id`, such as `enter-space-card-control`. No other rule of the
part has it. The tests of a renderer name the rule by its `id`. Thus better words in `when` or `does` do not
break a test. Keep the `id` when you change the rule, also when its keys change. A new rule gets a new `id`.

**Rules for writing a spec** (section e of the egui side, made rules):
1. **Today's behavior, cited.** A spec states what sokkel-ui does now, with file and prop. A change is
   written as a `drift` entry or in `open-questions.md`. It is never put into the spec without a record.
2. **Context becomes an option.** CSS takes some styling from context (`:has()`, `in-data-[slot=...]`,
   `aria-expanded`, `has-data-[icon=...]`). This styling is an explicit option or state of the part, so that
   an app can give it to an immediate-mode renderer.
3. **Fixed sizes where a part flows in a row.** egui wraps a row only before a child whose size it
   knows. A part that sits in a flowing row (chips, badges, tiles, buttons in a toolbar) states its
   height and how its width is found.
4. **Focus says how it was reached.** Each focus state says `on: "keyboard"` (`:focus-visible`) or
   `on: "any"`. A browser shows the ring of a text input on any focus. For keyboard-only focus, a renderer
   must track the last input kind, a key or a pointer, as a browser does.
5. **Breakpoints as values.** `md` is `breakpoint-md` (768) and `lg` is `breakpoint-lg` (1024). `xl` is
   1280, a value until the tokens have `breakpoint-xl`. The finger size is `spacing-finger` (44). If a part
   has a layout by its own box (the table), the spec states it as px of that box, never as window width.

## Resolved paints: renderers never mix colors

The color grammar above is how a spec is written. No renderer evaluates it (principle 20). The resolver
(`scripts/resolve.ts`, `scripts/paints.ts`) resolves every color and ring that a spec names, alpha and mix
alike, for every theme and scheme. It writes the results into a `paints` section of
`tokens/tokens.resolved.json` (`schema/paints.schema.json`):

```json
"paints": { "tidevann": { "light": {
    "button.default.hover.container": {"ground": "#005b91", "edge": "#00000000", "ink": "#f9fafb",
        "flat": {"edge": "#005b91"}},
    "button.outline.invalid+focus.container": {"ground": "#f9fafb", "edge": "#c92f33cc", "ink": "inherit",
        "ring": {"color": "#c92f3333", "width": 3}, "outline": {"color": "#006aa0", "width": 2, "offset": 2},
        "flat": {"edge": "#d2585b", "ink": "#0e1217", "ring": "#efd1d3"}},
    "text-field.base.invalid+focus.control": {"ground": "#ffffff", "edge": "#c92f33", "ink": "#0e1217",
        "placeholder": "#555b63", "ring": {"color": "#c92f3333", "width": 3}, "flat": {"ring": "#efd1d3"}}
} } },
"paintSources": { "light": {
    "button.default.hover.container": {"ground": "primary-hover", "edge": "none", "ink": "primary-foreground",
        "standsOn": "background"},
    "button.outline.invalid+focus.container": {"ground": "background", "edge": "critical/80", "ink": "inherit",
        "ring": "invalid-ring", "outline": "ring", "standsOn": "background"}
} }
```

These are the values of tidevann in light. `primary-hover` is `#005b91`. `critical` is `#c92f33`, so
`critical/80` is `#c92f33cc`. A mix such as `mix(secondary, foreground 5%)` resolves to one opaque color in the
same way. The example leaves out the `flatOn` of the two buttons (see "Opaque forms" below).

- **Key:** `<part>.<variant>.<state>.<piece>`. `variant` is `base` for a part without variants.
  `piece` is `container` for a variant's own paint. `state` is a state key, `+` joined for a
  combination.
- **Complete:** each paint already has its layers laid over each other. A renderer takes one paint and
  draws it. The order of the steps is: rest, each state that the key joins, then the joined key. Each step
  lays these layers, in this order:
    1. the part-wide piece (`pieces.container`), then its `dark` layer in dark
    2. the variant's or piece's own paint, then its `dark` layer in dark
    3. the effect ring of the state.
- **Rings and outlines:** a ring with an `offset` is an `outline`, drawn that far outside the box
  (keyboard focus). It stacks with a `ring`. Every other ring replaces the ring before it, as CSS
  box-shadow rings do. Ring widths and offsets are resolved to px.
- **Sparse:** only `rest` and the states that a spec paints are present. For another state, a renderer
  takes `rest`. This selects a paint and does not mix one. The overlay of an option (`destructive-hover`, a
  variant whose rest paints nothing) is marked `overlay`. It holds only its own fields and is laid over by
  field.
- **No density key:** nothing that a paint holds varies by density. Lengths per density stay where they
  are in the resolved file.
- **Checked:** `paintSources` keeps the expression of each field once per scheme, because it is the same in
  every theme. For each theme and scheme, `verify-colors` draws that expression in Chromium
  (`color-mix(in oklab, var(--primary) 80%, transparent)` for `primary/80`). It uses the CSS of sokkel-ui at
  the pinned commit. It fails a paint that is off by more than 2/255, and does the same for every color
  token and elevation.
- **Opaque forms:** a renderer that cannot blend (a terminal) reads `flat[field]`, else the field.
    - `flat` holds each field that is not opaque, or is `inherit`. The field is laid over the surface that
      the piece stands on, in sRGB, as a browser composites. That surface is the `standsOn` of the spec, kept
      in `paintSources` as `standsOn`.
    - The ground is laid over the surface. The edge, ink, rule, mark, placeholder and an inset ring are laid
      over that flat ground. A ring or outline outside the box is laid over the surface. `inherit` is the
      surface's own ink.
    - `faded` holds, by state, every color field drawn at the opacity that the effect of a state sets
      (`disabled` at `disabled-opacity`). It is on the key of that state where the spec paints it, else on
      rest. In a part with variants, an effect on `container` fades each variant's own paint (the faded clips
      of clip-timeline).
    - An example is `button.outline.invalid+focus.container` in tidevann light: `"flat": {"edge": "#d2585b",
      "ink": "#0e1217", "ring": "#efd1d3"}`.
    - verify-colors draws both forms in Chromium, with the surface filled on a canvas and the layers over it.
- **Over other surfaces:** a part that may stand on more than one surface names the others in
  `alsoStandsOn`. Each paint carries the same two forms over each of them: `flatOn[surface]` and
  `fadedOn[surface]`, with `inherit` as the ink of that surface. A renderer that cannot blend reads the form
  for the surface that the piece is drawn on, else `flat`, else the field. verify-colors draws these too.
- **A piece in its variant's ink:** this is a piece of a part with variants whose ink is `inherit` (the
  remove button of the chip).
    - The piece is also keyed by each variant, over each state that the variant paints. The state of the
      variant is joined first: `chip.good.rest.remove`, `chip.good.selected+hover.remove`. A variant that
      `variantsWithout` names for the piece is left out (`chip.status-pending` has no remove).
    - Its `inherit` is the ink of the variant. Its `flat` is laid over the flat ground of the variant (kept in
      `paintSources` as `under`).
    - At an opacity below 1, `solid` holds every color field drawn at that opacity over that ground.
      `solidOn[surface]` holds the same over another surface.
    - A renderer that cannot blend reads `solid[field]`, else `flat[field]`, else the field. verify-colors
      draws these too.
- **Every combination painted:** a `+` key that a piece or variant paints is resolved, whether or not the
  `states` of the part list it (`page-state.base.failed+warning.frame`).

After the paints are resolved, each renderer uses them in its own way:

- sokkel-ui continues to draw with CSS, where its classes give the same expressions (`hover:bg-primary-hover`).
  Its parts test checks that each paint expression has the class it expects.
- sokkel-egui reads `paints`. For anything that a spec paints, it drops its own `color_at` and gamma blends.
- sokkel-tui reads the opaque forms of the paints.
- sokkel-gpui reads `paints` and blends them itself.

## How each renderer consumes it

| | sokkel-ui (React, CSS) | sokkel-egui (Rust, egui) | sokkel-tui (Rust, ratatui) | sokkel-gpui (Rust, gpui) |
|---|---|---|---|---|
| Tokens | `scripts/build-tokens.ts` writes `tokens.css`, `themes/*.css` and `theme-list.ts` from `tokens.json`; the browser settles `var()`, `color-mix()` and `calc()` | sokkel-design's resolver settles every value to plain sRGB hex, px, numbers, ms, easing curves, elevation layers and text roles in `tokens/tokens.resolved.json`, which `tokens.rs` embeds | The same resolved file, at a pinned sokkel-design commit; colors from the paints' `flat` and `faded` forms, at the terminal's depth (`colorDepth`) | The same resolved file, copied by `make tokens` and embedded, which `tokens.rs` reads; colors from `paints`, blended by gpui |
| Parts | Components keep their idiom (Tailwind classes, Base UI). A test reads `parts/*.json` and checks what can be read from code. It checks that words equal the component's defaults, and each word's message id and its English in the catalogs. It checks each paint expression's class, the sizes in its class strings, and the keys it binds | Widgets read sizes and words from the spec and colors from `paints`, so most drift cannot be written; kittest checks state paint and keys | Widgets read words and keys from the spec, rows and columns from `cells`, glyphs from `glyphs.json`; tests draw into a buffer | Widgets read colors from `paints` and words from the catalog. Their sizes are written from the spec. The tests compare a saved picture of each story |
| Words | `LocaleProvider` and `useWords`: a part's own `words`, then the app's catalog, then English | Each word is looked up by its message id in the app's catalog over `messages/en.json`. An ICU MessageFormat library formats it in the app's locale | The same as egui | Each word is looked up by its message id in the app's catalog over the embedded English. Plural forms, numbers and days follow the app's locale (CLDR through ICU4X). A message that the catalog does not have is in English, with its numbers and days |
| Specimens | The story at each specimen's path, captured by Playwright | The egui story at the same path, captured by egui_kittest | The same path drawn into a buffer at the check sizes, as text and SVG | Stories of its own, drawn without a window and compared with saved pictures; they are not at the specimens' paths yet |

**Drift checks.**

| Side | Check | Fails when |
|---|---|---|
| sokkel-design | `check.py` (schema, references, words, message ids, samples, statuses, renderers, surfaces, cells, glyphs, pages) | A part file breaks the schema, names a token the pinned sokkel-ui lacks, or paints a state the part does not list. A counted or templated word has no samples. A word has no message id, or one the pinned catalogs lack, or English that is not the catalog's. A stable part is not built in sokkel-ui, or a piece stands on a surface that is not opaque in every theme. A part names a glyph `glyphs.json` lacks, the index's cells or color depth are incomplete, or a part has no `.md` page. A page does not name an option of its JSON, or the resolved file was made from another commit than the pin |
| sokkel-design | `renderers.py` (CI, `.github/workflows/renderers.yaml`: daily, on main and on pull requests, against each renderer's default branch) | A part or pattern is recorded missing for a renderer whose code has its public symbol. Or a path in its `sources` is no file there. The symbol is the id in PascalCase: `pub struct`, `enum`, `fn` or `type` in Rust, an exported component in sokkel-ui, or a name that `scripts/renderer-symbols.json` gives. On a pull request only the parts it changes fail. A part recorded built or partial with no symbol is a warning |
| sokkel-design | `resolve --check`, `verify-colors` (CI, `.github/workflows/contract.yaml`) | The resolved file (tokens and paints) is not what the pinned `tokens.json` and the specs make. `messages/en.json` is not the pinned catalogs. A resolved token color, paint color or elevation is off from Chromium's by more than 2/255, in every theme and both schemes. The flat and faded forms of a paint color are included |
| sokkel-ui | `bun run tokens --check` | The CSS is not what `tokens.json` makes |
| sokkel-ui | `parts.test.ts` | A component's word default or sample is not the spec's. A word's message id, or its English in the catalog, is not the spec's. A paint class, a size or a key binding is not the spec's |
| sokkel-egui | `make tokens-check` (exists) | The embedded resolved file is not the contract's |
| sokkel-egui | `tests/parts.rs` (new) | A widget's measured size, state paint or key handling is not the spec's |
| sokkel-tui | `make tokens-check` (exists) | The embedded resolved file is not the contract's at the pinned commit |
| sokkel-gpui | `make tokens-check` (CI) | The embedded resolved file or the English words are not those on this repository's main |
| Every renderer | Specimens | Nothing fails automatically. The side-by-side page is a plan (`specimens.md`) |

**How a change flows.** A change goes through these steps:

1. A token changes in the `tokens.json` of sokkel-ui (until 1.0, see D1). A part spec or a principle changes
   here, in a PR with a changelog line under the version it ships in.
2. The pin moves to that sokkel-ui commit (`bun scripts/resolve.ts --ref <ref>`), which writes the resolved
   file again.
3. Each renderer takes the new version. sokkel-ui moves its `design/` pin. sokkel-egui, sokkel-tui and
   sokkel-gpui take the resolved file. Each renderer runs its checks.
4. A widget or component that no longer matches fails its own check in its own repo. The renderer is then
   fixed, or the spec is questioned here.
5. Each renderer makes its own pictures again, and a person looks at what changed.
6. A renderer that builds or finishes a part moves the `renderers` entry of that part here, to its own
   commit.

## From Rust

There is no `sokkel-design` crate yet. It comes at 1.0 (see "Where things live"). Until then, each Rust
renderer copies `tokens/tokens.resolved.json` and `messages/en.json` into its own repository and embeds them
(see "How each renderer consumes it"). A widget looks up a paint by its key, such as
`button.default.hover.container`, and reads plain colors. It looks up a token only for a color that is not
in the paints of a spec.

The rest of this section is the plan for the crate. It will hold hand-written serde types for the part
files and the resolved file (`Part`, `Size`, `State`, `Paint`, `Paints`), and it will embed both. Types
generated from the schema would not agree with the idiom of Rust, and the gain is small at this size. The
value grammar will parse into one enum:

```rust
enum ColorRef {
    Token { name: String, alpha: Option<u8> },          // primary, primary/80
    Mix { space: Space, a: String, b: String, pct: u8 }, // mix(...), mix-oklab(...)
    None,
    Inherit,
}
fn paint(color: &ColorRef, tokens: &Tokens) -> [u8; 4] // sRGB with alpha
```

`paint` will be for tools and tests, such as a check of a resolved paint against its `source`. A renderer
does not call it, because the paints are resolved before the build.

## Where things live

| What | Now | At 1.0 |
|---|---|---|
| `tokens.json` | `sokkel-ui/packages/core/tokens/tokens.json`, read here at the commit `sokkel-ui.json` pins | Moves here with the open-sourcing, published as `@winterop-com/sokkel-design` and as a crate `sokkel-design` |
| CSS from tokens | `sokkel-ui/scripts/build-tokens.ts` | Stays in sokkel-ui, which reads the contract's `tokens.json` |
| The resolver | `sokkel-design/scripts/resolve.ts`, `resolve-tokens.ts`, `paints.ts` | Here |
| `tokens.resolved.json` | `sokkel-design/tokens/`; each Rust renderer copies it from here | Here, embedded by the crate |
| `verify-colors` | `sokkel-design/scripts/verify-colors.ts`, in this repository's CI against the CSS the pinned sokkel-ui's build makes | Here |
| Part specs | `sokkel-design/parts/`, with a pinned copy in sokkel-ui's `design/` | Here |

## Versions and status

**One release train** (D3, D4). The contract and its renderers share the minor version. These renderers are
sokkel-ui, sokkel-tui and sokkel-gpui. sokkel-egui is archived since 2026-12-26 and has no more releases. A
contract minor starts a train. The contract is tagged first. Then each
renderer releases `x.y.0` against it the same day, and names the sokkel-design commit that it meets.

Patch versions are each repository's own. A contract patch needs no renderer release, and a renderer's patch
needs no contract release. Before 1.0, a breaking change in the contract or in any renderer moves the whole
train to the next minor, the contract first. sokkel-rs keeps its own versions.

Parts have no version of their own. `CHANGELOG.md` says what each version changed, part by part. When the
version moves on main, `.github/workflows/release.yaml` tags that commit `vX.Y.Z`. It releases the commit
with the changelog section of that version.

**Status.** Nothing in the contract is a draft (owner's rule). Every part and pattern is `stable` or
`preview`, in its file and in `index.json`, and `check.py` fails any other status.

- `stable` means that the contract holds the part as sokkel-ui draws it. A change to it is a changelog line,
  and the renderers follow.
- `preview` is a part new in its round. It is specified in full, as it landed (its words, options, sizes,
  paints and keys). But its sizes, paints and layout may still move while its looks settle.

The `parts.test` of sokkel-ui checks only the words, messages, options, keys and routes of a preview part. The
other renderers may wait before they port it. The part becomes `stable` with a changelog line once its looks
settle. Preview is never a reason to leave any of the spec out.

A preview part may start in a native renderer, with sokkel-ui recorded `missing`. This is only for what only a
program on the desktop does (settings in a window of their own, keys heard in every program). The part cannot
be `stable` before sokkel-ui draws it.

There is one exception: a part that no browser can have. Its `nativeOnly` says why, in one sentence. It can be
`stable` when a native renderer has built it, and the contract holds it as that renderer draws it. A part that
sokkel-ui only does not have yet gets no `nativeOnly`. hotkey-field is such a native part, because a browser
cannot get keys that are pressed in other programs.

The status of a part does not say whether a renderer has built it and compared it side by side. The
`renderers` and `drift` of the part say what is built and what is not compared yet. Status belongs to the
contract. Thus a third renderer does not block a part, and is not left out of it.

A part that is added or changed in sokkel-ui is specified here in the same round, as it landed, never as a
draft. If a renderer has not built it yet, its spec says so in a `drift` entry for that renderer and in
`renderers`. The renderer then builds it from the spec. `section` and `text-field`, drafts from before that rule, are
stable too. Their `drift` says what each renderer has not compared yet.

**Map layers by meaning.** The spec of a map layer gives what a reader sees and what an app sets. This is its
pieces, the periods and trails of what moves, its tokens, and which states move and which hold still. It never
gives a drawing constant. Examples are the edge width of a shader, the steps of an arc, the blur of a glow and the
exponent of a fade. Those stay in the code of each renderer, so a renderer draws the meaning its own way.

**A map's scheme.** Over a dark basemap in the light scheme, a map takes the dark scheme, in the theme of the
page. Its layers, labels, chips, legend and controls take the paints of the dark set. Thus they are readable on
the ground they stand on, as the basemap's own place names are. A light basemap in the dark scheme is dimmed to
a dark ground, so the map keeps the scheme of the page. The paints of a map part are read in the scheme that
its map takes.

## Plans

- **Patterns (D5).** The shell and the prompt are here now. Other patterns (forms with their issue count, list
  beside detail, dashboards) come when an egui app needs them.
- **One app shape (D6).** The plan is one app shape as data, which every target reads. It holds the places, the
  route ids, the settings sections, the commands of the palette, the shortcuts, the words and the appearance
  keys. Each renderer has a starter in its `examples/`. The schema and fixtures of the app shape come when a
  second app is ported. The tasks example of sokkel-ui is the first to read it. There are no web pages inside
  an egui app, and no scaffolder yet.
- **The shell's gate (D7).** `patterns/shell.md` lists what egui must have before an egui app follows the shell,
  behavior and accessibility included.
- **Specimens (D8).** An egui story copies the data of the sokkel-ui story at its path, the 500-run tables
  included. The side-by-side pairs are not built yet.

## Order toward an egui app that follows the shell

This section is a record. sokkel-egui is archived since 2026-12-26, and sokkel-gpui is the native renderer. The
order came from the egui side (proposal, section a). Each step was a spec here first, then a widget there.

| Step | Parts | Spec here |
|---|---|---|
| 1 | Shell, Rail, TopBar, StatusLine | `patterns/shell`, `parts/rail`, `parts/top-bar`, `parts/status-line` (stable) |
| 2 | PageHeader, Section, page states | `parts/page-header`, `parts/page-state`, `parts/section` (stable) |
| 3 | DataTable, the list variant first | `parts/table` (stable) |
| 4 | Select, Dialog with SettingsDialog, DropdownMenu, Tooltip, CommandPalette | `parts/select`, `parts/dropdown-menu`, `parts/tooltip`, `parts/dialog` (with ConfirmDialog), `parts/settings-dialog`, `parts/command-palette` (stable); the settings route in `patterns/shell` |
| 5 | The field family: number, date and select fields | `parts/text-field` (stable) sets the frame they share; `parts/select` holds the select field's control; `parts/date-field` (stable) |
| 6 | Toast, Callout, Banner | `parts/banner`, `parts/toast` (stable) |
| 7 | Add-ons (charts, maps), as the patterns ask | Charts begun: `parts/chart`, `parts/dashboard-panel`, `parts/stat-panel`, `parts/time-series-panel`, `parts/gauge-panel`, `parts/bar-gauge`, `parts/heatmap-panel` and the dashboard around them. The dashboard is `parts/dashboard-grid`, `parts/dashboard-row`, `parts/dashboard-arrange`, `parts/variables-bar`, `parts/time-range-picker`, `parts/refresh-control`. All of these are stable. The rest of the family is staged in `open-questions.md`. Maps: `parts/map-area` and the other map parts |
| - | The code editor | `parts/code-editor` (stable) |

Button came first because every step uses it. Text field sets the frame that the whole field family
shares.
