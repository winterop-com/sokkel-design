# Open questions

This page has:

- the decisions the owner needs to make, each with options and a recommendation
- the findings that need a call
- the questions that sokkel-tui's proposal leaves open
- what sokkel-ui has that the contract does not cover yet
- the tokens the specs ask for
- what does not fit egui's immediate mode.

## Decisions

Decided by the owner on 2026-11-14 (`sokkel-egui/docs/proposals/open-questions-decided.md`, D1 to
D10). Each entry gives what was decided and its state.

### 1. Where `tokens.json` lives: specs now, tokens at 1.0

Decided **b**. `tokens.json` stays in sokkel-ui until 1.0. sokkel-design reads it at the commit that
`sokkel-ui.json` pins. `check.py` fails a spec that names a token that version lacks. It also fails
a resolved file made from another commit. Done.

### 2. The resolver: in sokkel-design, in TypeScript

Decided **a**, and the TypeScript is kept. `scripts/resolve.ts` (with `resolve-tokens.ts` and
`paints.ts`) writes `tokens/tokens.resolved.json` here, with the tokens and the paints.
`verify-colors` runs in the CI of this repository (`.github/workflows/contract.yaml`). It compares
with the generated CSS of the pinned sokkel-ui, and includes the paints and elevations. Done. Next,
sokkel-egui takes the resolved file from here.

### 3. Versioning: one release train

Decided **a** before 1.0. The `version` of `index.json` is the sokkel-ui release that the contract
ships in (0.28.0). egui states the sokkel-ui version whose contract it meets. Look at this again at
1.0. Done.

Revised by the owner on 2026-12-17, from 0.43.0 (README, "Versions and status"):

- The contract and every renderer share the minor.
- The contract is tagged first, and the `x.y.0` of each renderer follows on the same day.
- Patch versions are each repository's own.
- A breaking change anywhere moves the train.

### 4. Parts: one contract version, a status, a changelog

Decided **a**: no version per part. Each part and pattern gives its status, `stable` or `preview`. A
part is `preview` if it is new in its round and its looks can still change (README, "Status").
`CHANGELOG.md` has a line for each change. Done.

### 5. Patterns: the shell now

Decided: the shell now, other patterns when an egui app needs them. Recorded in the README and
`patterns/shell.md`. The prompt followed when sokkel-ui had one (`patterns/prompt.md`, c6).

### 6. How a new app starts the same way on each target

Decided: the plan is one app shape as data (places, route ids, settings sections, commands,
shortcuts, words, appearance keys). Each renderer has starters in its `examples/`. The schema and
the fixtures of the shape come when a second app is ported. The tasks example of sokkel-ui will be
the first to read the shape.

There are no web pages inside an egui app, and no scaffolder yet. This is a plan, recorded in the
README. Nothing is built.

### 7. What egui must have before an egui app follows the shell

Decided: the listed minimum is the gate, and it includes behavior and accessibility.
`patterns/shell.md` ("Before an egui app follows the shell") lists it. This is egui's work.

### 8. Specimens

Decided: an egui story copies the data of the sokkel-ui story at its path, and this includes the
500-run tables. The pairs are a CI artifact until the format settles. This is egui's work.

### 9. Words as templates

Decided: sokkel-ui keeps its words as functions, and its parts test samples them. The `samples` of a
spec give what a word says at zero, one and many, and with each value that it interpolates.
`check.py` fails a templated or counted word that has no samples. Done in sokkel-ui.

### 10. Paints

Decided: every color and ring that a spec paints is drawn from the resolved paints. A check fails
local mixing on those paths. Sizes stay in `sizes`. Colors that an app supplies at run time stay
free. Recorded as principle 20.

sokkel-ui needed no change: its parts test reads every spec paint, mixes included, from the class
that draws it. The check that fails mixing in egui is egui's work.

### 11. What a native renderer may do its own way (2026-12-17)

Decided by the owner. The rule has these parts:

- A proposal can ask the contract to let a native renderer do what its platform forces. It can also
  ask for what does not change what a reader sees or can do. Then the spec allows it in the text of
  the part, and the drift goes.
- A proposal can let a renderer show or do less for a reader. This includes what a screen reader
  reads, a keyboard stop, a word and a state. Then it stays drift, and the part stays partial.
- A proposal can ask the spec to follow the shipped code of sokkel-ui. Then the spec follows the
  code, unless the code is plainly wrong.

Recorded as principle 25. The rule was applied to sokkel-egui's proposals f30 to f87 and to
sokkel-tui's c114 (CHANGELOG, contract 0.43.0). These other questions were settled with them:

- A pasted one-time code drops its separators (spaces, the hyphen, the dashes, the minus sign) and
  is not refused. sokkel-ui changed. sokkel-egui and sokkel-tui drop only spaces, which is drift.
- Money: the contract carries no locale data. It names a currency and its minor units by ISO 4217.
  Each renderer writes a sum with its own locale library (f7, c64). The ink and the text of a sum
  are as sokkel-ui draws them in that place (f8).
- A countdown's `start`, `end` and `now` are instants, a new option type (f15).
- In the schema form, a control with no mark of its own has the issue mark beside it. That mark is a
  button and a keyboard stop, as sokkel-ui's IssueMark is.
- The pattern of a schema is an ECMAScript regular expression. A renderer that cannot read one shows
  the `unchecked` banner and does not send the form (c82).
- There is no window width class in index.json (c77). sokkel-ui reads the window by a media query,
  and sokkel-egui reads it by the width of the window. Only a cell renderer gets a class from its
  app, because it never sees the window. `breakpoint-md` already names the line. Look at this again
  if a second renderer needs to get the class from its app.
- The blurred state of the chart covers the marks that a kind draws itself, at 25 percent (sokkel-ui
  changed).
- The presenter notes of a deck are at `text.base`, as in the code. The reason is in deck's anatomy.
- The current step of a steps slide reaches a screen reader (`aria-current="step"` on the web).

### 12. The second round under decision 11 (2026-12-18)

Delegated by the owner and decided by the rule of decision 11. The round covered:

- sokkel-tui's proposals c96 (item 4), c101, c115 and c116
- sokkel-egui's f28, f88 and f89
- the chart's calendar in cells
- two records that the last round left open.

The decisions are:

- **c96, item 4: accepted.** The contract ships the JSON Schema 2020-12 meta-schema as
  `vendor/json-schema-2020-12.json`. `resolve.ts` writes it out from sokkel-ui's
  `JSON_SCHEMA_2020_12` at the pinned commit, and `--check` makes sure that it stays the same. Thus
  the code editor of every renderer checks a schema against the same copy (`THIRD_PARTY_NOTICES.md`,
  BSD 3-Clause). sokkel-tui's copy is the same. If the app gives no answer for the dialect,
  sokkel-egui's editor checks nothing. The spec already asked for a check there, so sokkel-egui's
  code editor is partial.
- **c101: accepted.** In cells, the zoom of linked and the candlestick is a slider of two thumbs
  under the last panel. The window stays the app's (`parts/chart`'s cells note). The slider works in
  this way:
  - Each end is a Tab stop.
  - The arrows move an end by a category.
  - PageUp and PageDown move the whole window by its width.
  - Home and End move to the ends of the axis.
  - The pointer moves it where the terminal reports the pointer.
  - The status line says the window.
  - The web binds no key to its zoom. In cells, the keys are its way.
- **The chart's calendar in cells: settled.** It is a heatmap of days in `shades` in the token of
  `colors.value`. One month is a wall calendar: a day is four columns, its date and then two of its
  shade. More months have their weeks across: a day is two columns, or one where they do not fit.

  The names of weekdays and months come from the renderer's locale library. The day under the
  pointer is said.
- **c115: accepted** as recommended.
  - The wash of a toned zone or cone is a variant per tone (friend, hostile, neutral, unknown,
    pending, primary). It is resolved with its flat form over `card`, as C28 settled for picture
    zones.
  - A cone is one wash, the wash of its nearest band, whatever `bands` is.
  - Glows, the halo of the selected zone, the casing of a link and the glow of the sweep are not
    drawn in cells. A layer without them is built (principle 21).
  - Widths are light and heavy box lines.
  - The flow is comets of two cells on the app's clock.
  - If the opacity is above 0, the layer is drawn whole. At 0, it is not drawn.
  - A color that the app gives lays no wash.
  - sokkel-tui's `Link`, `Zone` and `Cone` gain fields for it (the primary tone, `colors`, `group`,
    the flow's `rate`). This change breaks code that builds them field by field. Thus the release
    that carries it moves the train to the next minor (decision 3). No release now.
- **c116: the column accepted, the glyph not.** The sentence title stands in the icon column of the
  entries. In cells, that is the column of the caps title too. The parenthetical is gone.

  A chevron glyph for the state of the fold button gives a reader a symbol, not a state. Thus the
  status line says what Enter does in words. The words come from the catalog: `foldingRail.unfold`
  (Unfold) or `foldingRail.fold` (Fold). Until sokkel-tui says them, its rail is partial.
- **f28: settled, spec text only.** Without `recent`, the emoji picker keeps the recent emoji where
  its platform keeps the state of an app between runs. That is the storage of the browser, or the
  persisted store of a native toolkit, never a temporary one. For egui it is the persisted memory,
  which is saved where the app turns on eframe's persistence. A renderer with nowhere to keep them
  (a terminal) leaves them to the app. sokkel-egui's drift (temporary data) stands.
- **f88: accepted.** The loading and failed states are where the scene stands. They are the engine's
  on the web, or the app's where the engine is compiled in. The failed word names the view, not the
  engine (`The 3D view could not be loaded.`, as `map.failed` names the map). It is in sokkel-ui's
  catalog as of b1dce7c, and in the contract's catalog from that pin on.
- **f89: accepted.** Two rings of the rotate tool are named pieces with paints. They are its view
  ring (`viewRing`, `warning/25`, as the web's `activeTransparent`) and its free ring (`freeRing`,
  `muted-foreground`). The free ring of the web is three.js's own gray, which `setColors` does not
  reach. A reader sees the same gray outline, and rendererSpecific says so.
- **parts/section, sokkel-egui: partial.** For a screen reader, the section is not a region labelled
  by its heading. A reader gets less, so the drift keeps the part partial.
- **parts/steps-slide, sokkel-tui: partial.** In a deck, the status line of the deck says the step
  (`Step 2 of 4`), which is the terminal's form of the mark. A slide that is given its own step
  outside a deck offers no words for it.

### 13. The third round under decision 11 (2026-12-18)

Delegated by the owner and decided by the rule of decision 11: sokkel-egui's proposals f90 to f93
and sokkel-tui's c117.

- **f90: accepted.** The library and the platform of egui force both behaviors, and a reader sees
  and does the same.
  - The drag of a docked tab is egui_dock's, which starts only on a move. The hold still gates it: a
    move before the end of the hold drags nothing. The tab lifts with the first move of the finger
    after the hold (`states.dragging`).
  - A remembered layout follows the app's own windows. This is a native app's form of the other tabs
    of the browser. Two running copies of a native app share the layout through what the toolkit
    saves. Each copy reads it at its next start, because eframe tells no other process of a change
    (`options.id`).
  - sokkel-egui's dock-layout is built.
- **f91: accepted.** A renderer with no diagram engine draws a mermaid fence as its source. It is a
  code block with its copy button, and with no toggle or expand. Decision 11 allowed math as its
  source in the same way (f62). The reader gets the words of the diagram and can copy them. A
  renderer of the contract does not have to carry a diagram engine. sokkel-tui already draws it so.
- **f92: accepted.** Some renderers cannot set a widget among the words of a line. An egui galley
  holds only glyphs, as with an image in a sentence (f63). There, a part whose marker stands in a
  sentence is drawn under the block of that sentence, 12 below it. The part is drawn and reached, in
  another place. sokkel-tui draws no part from a marker in a sentence, which gives a reader less.
  That is drift, and its markdown-view is partial.
- **f93: accepted in part.** Beyond markdown's own looks, HTML is the layout of the browser, which a
  native renderer does not have.
  - An element that markdown has no look for (sup, sub, ins, q, details open, dl, div, span) is
    drawn as its words. The words of a block element are a block of their own.
  - An element that markdown does have a look for is drawn in that look, because its words alone
    give a reader less. Besides the looks that egui draws, these are:
    - `br`: a line break (markdown's hard break, not a space)
    - `blockquote`: a quote
    - `pre`: a code block
    - `table`: a table
    - an `input` checkbox: the box of a task
    - `mark`: highlighted.
  - sokkel-egui's markdown-view stays partial on those.
  - Every renderer must drop a script and a style with their content. The sanitizer of sokkel-ui
    strips the content of a script only (GitHub's schema in rehype-sanitize). Thus the rules of a
    style are drawn as words, which is plainly not text for a reader. sokkel-ui's markdown-view is
    partial until it strips style too.
  - sokkel-tui drops every tag and keeps every word, and this includes the words of a script. It is
    partial.
- **c117: accepted.** A terminal has no floating box. In a frame with no foot, the status line thus
  stands over the foot rows of the content. It does so only while it has something to say. At
  regular, the foot rows are the rule row and then its row. It can say:
  - the tip of a focused control
  - the reason of a disabled control
  - the issues of a field
  - the note of a key sequence while the sequence waits
  - what a move said.

  It stands over the page, and under the sheet of the panel, the drawer and the dialogs. The page
  keeps its rows and its place. The rows come back when there is nothing to say. This is written in
  principle 23 and in patterns/shell's cells note. sokkel-tui's shell stays built.

### 14. The fourth round under decision 11 (2026-12-19)

Delegated by the owner and decided by the rule of decision 11. The round covered the drift entries
that sokkel-tui and sokkel-egui had left and that the platform of a renderer may explain. Each entry
was read against the spec of the part and the renderer's code on its main (sokkel-tui e996bdf,
sokkel-egui cc609fb). sokkel-tui's proposals c13 (item 4), c25 (item 3) and c41 (item 7) are behind
three of them.

- **patterns/kiosk, scale (sokkel-tui, c41 item 7): accepted.** The size of a cell is the font of
  the reader's terminal, which the renderer cannot set. Thus `room` is drawn as `page`, with every
  piece in the same cells. The terminal of a wall takes a larger font for its distance, as the
  clock's cells note already says. The cells note said so since c41. `options.scale` now says it
  too, and the drift entry goes. sokkel-tui takes `KioskScale::Room` and draws it as `Page`.
- **patterns/shell, the sheet (sokkel-tui, c25 item 3): accepted.** Below lg, the panel toggle
  raises a sheet. In cells, the sheet stands in the rows of the content, under the top bar and the
  banner and down to the status line. It takes the width of the window less 6 columns, from the end
  of the window. The row of the top bar is under the scrim, with the toggle over its end.

  The sheet of sokkel-ui takes the full height of the window. The toggle is over the end of the
  sheet's head, which keeps 48 for it. In cells, the reader sees the same panel, head and toggle, in
  the same corner, and reaches them by the same keys. The columns of the head go to its tabs. Over
  the page, side-panel's cells already keep 1 column at the end of the head. On the web too, the
  sheet that the strip raises stands under the top bar.

  The content of the panel has fewer rows, by the rows of the top bar, and scrolls through them.
  Nothing in it is left out. This is written in the shell's cells note. Its drift entry goes.
- **parts/task-card, pending's chip (sokkel-tui, c13 item 4): drift kept, the paint to add.** A
  terminal mixes nothing (principle 20), but the resolver can. The contract resolves no chip paint
  for the wash of a status outside the five tones. Thus pending shows the neutral chip. In the dark
  schemes, the ground and ink of that chip differ from `status-pending/15` and `status-pending-ink`.
  The platform does not force that, and a reader sees another color than on the web, so it stays
  drift.

  The contract should resolve the paint of a status chip for every status in the `statuses` of
  `index.json`. sokkel-ui's `StatusChip` washes each at 15 percent in its ink. The paint is laid
  flat over `card`, as the chip's tones are. Open then: whether those paints are chip variants per
  status or a status chip's own pieces, and their names. This is settled below.
- **parts/coverage-layer, the sweep (sokkel-egui): accepted.** The painter of egui has no shading
  per pixel. Thus the glow behind the beam is calculated at the vertices of a mesh, every 2 degrees
  and 6 rings, and blended between them. The leading edge keeps its own vertices, so it stays sharp.
  The glow that a reader sees fades as the web's does. This is written in the anatomy of the sweep
  and in rendererSpecific.
- **parts/zone-layer, the glow (sokkel-egui): accepted.** egui has no blur. Thus the glow is nine
  faint lines, from 18 to 2 wide, along the edge moved outward. It is strongest along its middle,
  and its steps are faintly visible. It is a soft line around the zone in its tone, as on the web.
  This is written in the anatomy of the glow and in rendererSpecific.
- **parts/map-compass, the map that does not turn (sokkel-egui): accepted.** The map engine,
  walkers, draws north up and has no rotation. Thus sokkel-egui makes no map with `rotate`. For such
  a map, the spec already keeps the needle up and a press at north. The engine forces it. The
  compass shows and does what the spec gives a map that does not turn. This is written in the
  summary and in rendererSpecific.
- **parts/track-card, the thumbnail (sokkel-egui): accepted.** egui clips only to rectangles. Thus
  the corners of the picture are rounded: the ground beneath is painted over them. That ground is
  the card, the hover wash under the pointer, or the parent's ground if the card is unframed. The
  result is the same rounded picture. A thumbnail that sokkel-ui gets as an address is a picture
  with no words, so a screen reader reads nothing less.
- **parts/track-card, the detail (sokkel-egui): accepted.** The detail is a string drawn in the look
  of the detail (`text.help`, `muted-foreground`, tabular figures). It is the one quiet line that
  sokkel-ui draws its node as. Thus a reader sees, and a screen reader reads, the same words.
- **parts/call-bar, the tray's focus (sokkel-egui): drift kept.** If a press opens the tray, the
  focus stays where it was. The purpose is that no ring is drawn. The tray does not put the focus on
  its first reaction. egui does not force that. sokkel-egui's own `focus_visible` draws a ring only
  after a key, as the web's `:focus-visible` does.

  Thus the first reaction can take the focus on a press and show no ring.

  On the web, a reader who opens the tray by a press and goes on with the arrows starts on the first
  reaction. Here that reader starts nowhere, and the web's reader reaches it with less. If the keys
  or the action of a screen reader open the tray, the focus already goes to the first reaction.
- **parts/call-stage, presses on the overlay (sokkel-egui): accepted.** An egui ui has no
  pointer-events-none. Thus the overlay holds only what senses no press, which is pictures and
  words, and a press still reaches the tile under it. What the reader sees and can do does not
  change. This is written in the anatomy of the overlay and in rendererSpecific.
- **parts/departure-board, tabular figures (sokkel-egui): accepted.** Principle 3 already allows a
  renderer that cannot pick the tabular figures of a face to draw its own. sokkel-egui does better:
  each digit is in a slot as wide as the widest digit. The entry was stale. It goes, and
  rendererSpecific says it.
- **parts/departure-board, a row said as one (sokkel-egui): accepted.** Each row is one list item.
  Its name is its words joined by commas, in the words and order that sokkel-ui's row reads. Thus a
  screen reader reads the same departure. This is written in the anatomy of the row and in
  rendererSpecific. There was no drift entry.
- **parts/track-layer, clusters gathered on the screen (sokkel-egui): drift kept.** Not in this
  round. sokkel-egui gathers tracks on the screen in the order given, and fits the map to the tracks
  of a cluster at once. This gives other clusters and another move than the web's supercluster and
  its eased expansion zoom. A port of the web's clustering is the renderer's to do. The entry
  stands.

The allowances of principle 25 name the accepted ones. sokkel-tui has no drift left on the kiosk and
the shell. sokkel-egui has none left on coverage-layer, zone-layer, map-compass, track-card,
call-stage and departure-board. sokkel-tui's task-card entry and sokkel-egui's call-bar and
track-layer entries stand. Every renderer state stays as it was (each of these parts is built).

**Follow-up, the status chip's paints (2026-12-19).** They are chip variants. They are named as the
hues are, by the color they show:

- The color of a status can be one of the chip's tones (good, critical, warning, info, neutral).
  Such a status takes the variant of that tone, whose paints `StatusChip` shares already.
- Each run color has its own variant, `status-succeeded` to `status-completed-with-errors` (the name
  of the `status-*` token), at rest only. Its wash is at 15 percent behind its ink, and skipped has
  a dashed edge at 50. `StatusChip`'s `CHIP` draws them so in both schemes.

They resolve with the paint of every chip, flat over `background` and over the chip's `alsoStandsOn`
(`card` is one of these). Thus a terminal reads the `flatOn.card` of
`chip.status-pending.rest.container` and mixes nothing. The `statuses` of `index.json` name the
variant of each color in a new `chip` field, and `check.py` fails one that does not resolve. A
status chip is never removed, so the chip's new `variantsWithout` keeps the paints of the remove
button off these variants.

They are chip variants, and not pieces of a part of their own, for two reasons. The scope table of
the open questions already counts `StatusChip` as specified by `parts/chip`. Both other renderers
also draw a status chip with their chip.

The contrast check found three of them under 4.5:1 in tray's light scheme. On their wash,
`status-pending-ink` was 3.68, `status-completed-with-errors-ink` 3.71 and `status-waiting-ink`
4.48. sokkel-ui moved those inks a step darker (#1157), and the contract pins it. There is no new
token.

sokkel-tui draws them as of ebfa6e0 (its PR 129). The pending chip of its task card is in
`status-pending`'s own wash. Thus task-card's drift entry goes, and c13 item 4 is answered.
sokkel-egui reads them as of 43beebd (its PR 139) in place of its own mix.

### 15. The fifth round under decision 11 (2026-12-19)

Delegated by the owner and decided by the rule of decision 11. The round covered the drift entries
that sokkel-egui had left and that its platform or its API may explain. Each entry was read against
the spec of the part and sokkel-egui's code on its main (ef28444). sokkel-egui's proposal f2 is
behind one of them.

- **parts/alert-ticker, the system's reduced motion (sokkel-egui): drift kept.** egui and winit
  report no reduced-motion setting. Thus `Motion::System` moves as `Motion::On` does, and only the
  app's `Motion::Off` holds the slide and stops the pulse. The system does have the setting, and the
  renderer can read it where egui does not. A reader who asked their system for less motion gets it
  on the web. Here, they get it only if they ask the app too, which is less.

  What closes it: sokkel-egui reads the system's setting for `Motion::System` once, where `still`
  and the style's `animation_time` are set. Then every part that does not move with reduced motion
  follows it, not only the ticker. The settings to read are:

  - macOS: `accessibilityDisplayShouldReduceMotion`
  - Windows: the client area animation setting
  - GNOME: `enable-animations`
  - the browser, on wasm: `prefers-reduced-motion`.

  The entry stands on the ticker as the record for them all.
- **parts/freshness, the shared clock (sokkel-egui): accepted.** Without `now`, each mark reads the
  system clock as it is drawn. It then asks for a pass after its own tick. egui joins the requests
  into one repaint and draws every mark in it.

  Thus the marks change on the same frame, as with the web's one timer per period. The reads are
  microseconds apart within the pass, and the words change only at whole seconds and minutes. Thus
  what a reader sees is the same. This is written in `options.now` and rendererSpecific.
- **parts/repeat-field, a value of days (sokkel-egui): accepted.** Only the types of the Rust API
  differ. `RepeatRule` holds its last day and the first as days, and its interval as a whole number
  (1 for every one). `repeat_days` gives the days that a rule falls on, and the app puts the time of
  day of its first start on them. The field, its choices and its line are the same. This is written
  in `options.value` and rendererSpecific.
- **parts/task-card, times and text (sokkel-egui): accepted.** `startedAt`, `endedAt` and `now` are
  instants, the option type that decision 11 gave the countdown (f15). egui holds them as
  milliseconds.

  The title and the name of each end are text. On the web a node could hold a link, but the spec
  names no control in them (Tab reaches only the actions). Thus a reader sees, and a screen reader
  reads, the same words. Decision 14 took the detail of the track card as text in the same way. This
  is written in the options and rendererSpecific.
- **parts/tooltip, the finger hit area (sokkel-egui, f2): accepted.** As f2 asked, the spec already
  made the hit area the trigger's own. The part that draws the trigger gives the area. What was left
  is a trigger that the app draws itself.

  sokkel-ui's `TooltipTrigger` gives the area to an element that the app gives it. But an egui
  tooltip is laid on a `Response` after its trigger was drawn and sensed, and cannot make it wider.
  Immediate mode forces this. Every trigger that the library draws takes a finger itself, so the
  app's own control takes one in the same way. This is written in the anatomy of the trigger. f2 is
  answered.
- **patterns/kiosk, figures as stats (sokkel-egui): accepted.** `figures` takes the stats themselves
  and lays them out in the columns of the anatomy. The spec already asks for a row of stats, and the
  tiles drawn are the same. What is not a stat goes on the stage, the aside or the foot. This is
  written in `options.figures` and rendererSpecific.
- **parts/filter-bar, a date typed as text (sokkel-egui): drift kept.** The web's editor is the date
  input of the browser. A reader can type in it, and can also pick a day from a calendar.
  sokkel-egui's editor is a text input that takes `YYYY-MM-DD`. The value is the same, but a reader
  with a pointer gets no calendar, which is less.

  egui does not force it. The library's own `DateField` (parts/date-field) takes the same
  `YYYY-MM-DD` by typing, with its calendar beside it. Alt and the down arrow open the calendar.

  What closes it: the editor draws the value of a date, and the From and To of a between, with
  `DateField`. It reads the text of the filter as a `Day` and writes it back as `YYYY-MM-DD`. Today
  comes from the system clock or from an option for the bar's app.

The allowances of principle 25 name the accepted ones. sokkel-egui has no drift left on freshness,
repeat-field, task-card, tooltip and the kiosk. Its alert-ticker and filter-bar entries stand. Every
renderer state stays as it was (each of these parts is built).

**Follow-up, both closed (2026-12-19).** sokkel-egui did what closes each.

- **Reduced motion.** As of 4b5ff68 (its PR 144), `install` reads the system's reduced-motion
  setting for `Motion::System` where it sets egui's animation time. It reads macOS's
  `accessibilityDisplayShouldReduceMotion`, Windows' client area animations, GNOME's
  `enable-animations` as best it can, and the browser's `prefers-reduced-motion` on wasm. It reads
  the setting when first installed, and at most every five seconds after.

  Thus every part that does not move with motion off also does not move when the system asks for
  less. The records that say how a part stops moving say so as of that commit. They are
  alert-ticker, comparison-slide, coverage-layer, departure-board, freshness, link-layer,
  lower-third, map-follow, markdown-view, scene-canvas, status-line, status-wall, steps-slide,
  task-card, toast and track-layer.
- **Dates.** As of 47cc88d (its PR 145), the filter bar's editor draws the value of a date with a
  bare `DateField` and its calendar. It draws the From and To of a between in the same way. The text
  of the filter is read as a day and written back as `YYYY-MM-DD`. Today comes from the system clock
  or `FilterBar::today`.

Both drift entries are removed. Neither part has drift left.

**Follow-up, f46 (2026-12-19).** sokkel-egui's proposal f46 asks the same of the dropdown menu's
trigger as f2 asks of the tooltip's trigger. It was read against sokkel-egui's main (7ad17d7).

- **A trigger that the app draws itself: accepted.** The ruling on f2 holds. `DropdownMenu` is shown
  for a `Response` that is already sensed, and cannot make it wider. Immediate mode forces this.
  sokkel-ui's `DropdownMenuTrigger` gives a finger area to any element. This is written in the
  anatomy of the trigger.
- **The triggers of the library: this was drift.** The ground of f46 is that the library's triggers
  take a finger themselves. That was true only for `Button` and `IconButton`. The triggers that its
  parts drew by hand were 20 to 32 across, with no finger on a phone. The web's
  `DropdownMenuTrigger` gives each one a finger. These triggers were:

  - the menus of the board card, the item card and the stat panel
  - the card, list and row actions of the table
  - the actions of the tree and the rail
  - the add button of the reaction bar
  - the quality of the video player.

  egui does not force that, and a reader with a finger gets less, so it was drift. It closes when
  every one of them is sensed with a finger square on a phone.

Built as of 8bca380 (its PR 149). `finger_hit` senses each trigger with a finger square centered on
it below 768, and the trigger keeps its drawn size. `finger_hit` is public, so an app's own trigger
takes a finger in the same way. The popup stands by the drawn rect of the trigger, not by a wider
hit area. No drift entry is left. f46 is answered.

### 16. Checkbox and switch fields: parts of their own (2026-12-19)

Approved by the owner for this round. The question of the scope table was decided as recommended.
`CheckboxField` and `SwitchField` are each a part of their own, `parts/checkbox-field` and
`parts/switch-field`. The frame of `parts/text-field` does not grow.

- **Not text-field's frame.** sokkel-ui draws neither through `Field`. Each is one row that is all
  label. The control is beside the words, not under a label row. There is no help line under the
  control, no issue mark and no required mark. `CheckboxField`'s `dot` is a kind color before the
  label, not the required mark. Its `description`, and `SwitchField`'s `explain`, are not the help
  of the frame.

  If the frame grew, every renderer of text-field would get two layouts that it does not draw. If
  they were specified as sokkel-ui draws them, they would not fit the frame.
- **Two parts, not one.** They share only the row that is all label. One part would be a set of
  pieces, each drawn for one of them. They differ in these ways:

  - The box is at the start of its row. The switch is at the end of its row.
  - The checkbox field has a description under the label. The switch field has a help mark beside
    it.
  - The checkbox field has `tone`, `dot`, `quiet` and `indeterminate`. It says a reason in a
    tooltip, and the box is still a stop.
  - The switch field has `note`. It says a reason on a line, and the switch is disabled.

  Each is named by its component, which `renderers.py` reads, as every other field family is
  (number-field, date-field, yes-no-field). Both other renderers already name their switch field
  `SwitchField`.
- **The bare control is the part's piece.** The box is sokkel-ui's `Checkbox` and the field's
  `PlainCheckbox`, with one look. The track and thumb are `Switch`, at md and sm. They are specified
  once, with their invalid state, focus and hit area. The parts that draw one bare name it from
  there. These are the steps of board-item-panel and the box of component-section, and in time those
  of the table, the tree and the schema form. (component-section named the box of yes-no-field,
  which has none.)
- **One fix in sokkel-ui.** `SwitchField`'s help mark set no focus style. Thus keyboard focus drew
  the outline of the browser in `ring/50`, as FilterChip's did (C31). It now shows the focus outline
  that every control shows (sokkel-ui #1163, eb1edd1), and the spec gives it so. Nothing else
  differed.

Both are specified as sokkel-ui draws them, stable, with their stories as specimens. The parts test
of sokkel-ui holds both. The other two renderers are not complete:

- sokkel-egui is partial on both. Its `Checkbox` with `field()` lacks the description, the critical
  tone, the kind dot, quiet unchecked and the reason. Its `SwitchField` lacks the note and the
  reason. Its help mark is no Tab stop, and its switch is said as a checkbox.
- sokkel-tui draws no checkbox field (missing). Its `SwitchField` is as its proposal c46 read it. It
  is partial where it cuts the label and the reason to one row and makes the label of a shut field
  quiet.

Neither renderer is building them now. The drift says what is left.

### 17. Which native renderer is built, and the web's parts without a spec (2026-12-25)

Decided by the owner as recommended:

- **sokkel-egui is deprecated.** sokkel-gpui is the native renderer. sokkel-egui stays as it is, at
  contract 0.46.0. Its states in the specs continue to say what it draws, and a new spec records it
  as missing. Nothing new is built there.
- **The 24 entries of sokkel-ui without a spec wait for a use.** No example app uses them. Some of
  them are a terminal, a permission table, sign-up pages and a carousel. When an app needs one, it
  gets its spec, and its part in sokkel-gpui.

## Findings that need a call

These were found during the writing of the specs. Nothing was changed at that time. Each decision below
gives what was done after it.

| Where | Finding | Question |
|---|---|---|
| sokkel-ui `DataTable` | In the table view, no key sorted. The head buttons were not tab stops | **Decided:** sorting by keys. Up from the first row enters the head row. Left and Right choose a sortable head. Enter or Space turns its order (ascending, descending, as given). Down returns to the rows, and the table keeps one tab stop. Done in sokkel-ui (`parts/table`) |
| sokkel-ui `Rail` | Its expanded and collapsed entries had no focus ring of their own. The home link and the entries of the strip had a 2px `ring/50` ring. The collapse control had a 2px `ring` outline 2 off | **Decided:** one keyboard focus look for the controls of the frame. It is the look of the button: a 2px `ring` outline 2 off, on keyboard focus only. Done in sokkel-ui for the rail, the top bar, the panel toggle and the account control (`patterns/shell`) |
| sokkel-ui `Shell` top bar | The menu button had no hover ink and no focus ring of its own | **Decided:** it looks like the collapse control of the rail. It has a `hover` ground and `foreground` ink under the pointer, the focus look of the frame, and a finger square below 768. Done in sokkel-ui (`parts/top-bar`) |
| sokkel-ui `StatusLine` | It drew only the contents of the strip. `Shell` drew the strip, and the `Patterns/Status line` story built it again by hand | **Decided:** `StatusLine` owns its strip (`spacing-shell-foot` tall, `page-foot-ground`, a 1px `page-foot-line` rule over it, 12 across). `Shell` gives it the room and draws no strip of its own. Done in sokkel-ui, and the story draws the part alone (`parts/status-line`) |
| sokkel-ui `TopBar` | The button of the palette stands before the actions of the screen, which end the bar. egui puts the button of the palette last | **Decided:** actions last. The order is the search, the trail, the button of the palette, then the actions of the screen. There is 12 between those groups and 6 between actions. sokkel-ui already drew it so, and sokkel-egui follows as of dfb6079 (`parts/top-bar`) |
| sokkel-ui `Shell` | Its doc comment said that the head of the rail and the top bar share one rule, but the head draws none | **Decided:** no rule under the head of the rail, in the frame or the drawer. Done in sokkel-ui: `Shell`'s doc comment is corrected (`parts/rail`) |
| sokkel-ui `PageHeader` | Inside a `Shell` too, it drew `trail` over the title unless `trailInTop` was set. This is against principle 8 | **Decided:** inside a `Shell`, the page header draws no trail (`trailInTop` by default). Outside a `Shell`, it keeps the trail. Done in sokkel-ui (`parts/page-header`) |
| sokkel-ui `PageState` | With `frame={false}`, a warning kept its `warning/8` wash, where egui drew none | **Decided:** unframed means no ground and no edge, in every tone. Done in sokkel-ui (`parts/page-state`) |
| sokkel-ui `Section` | The title of the boxed head is `text.head`, the size, weight and tracking of the table head, but not its case | **Decided:** the boxed head of a section keeps the case of its title, so it can hold names such as job names. sokkel-ui already drew it so (`parts/section`) |
| sokkel-ui `PageHeader`, `Section` | A count beside a title was drawn in two ways. The page header's was in the body face, and a section's was in the code face | **Decided:** one look in both heads: `text.help`, the body face, tabular figures, `muted-foreground`, 8 after the title. The code face is for codes. Done in sokkel-ui, for the `meta` of every pane head (`parts/page-header`, `parts/section`) |
| sokkel-ui `Select` | A list padded its rows only inside a `SelectGroup` (4 all round). Thus the rows of `SelectField` and the theme select stood at the edge of the list with no room. The rows of a menu stand 4 in, and egui pads 4 | **Decided:** every select list pads its rows 4, in a group or not. A group has no pad of its own. Done in sokkel-ui (`parts/select`) |
| sokkel-ui `Select`, `DropdownMenu` | The rows of a list and a menu were 30 tall at both densities, but the trigger of the select follows `density.control` | **Decided:** a one-line row of a select or a menu is `density.control` tall (32, 28 compact), and a finger tall below 768. Done in sokkel-ui, and also for the rows of the context menu, menu bar, combobox and account menu (`parts/select`, `parts/dropdown-menu`) |
| sokkel-ui `Select` | The icon of an option stood 8 before its label in the list and 6 in the trigger. The swatch of a theme stood 8 in both | **Decided:** 8 between a lead (an icon or a swatch) and its label, in the trigger and the list. Done in sokkel-ui (`parts/select`) |
| sokkel-ui `ThemePicker` | The swatch of a theme was the theme picker's own lead, not an option of `Select` or `SelectField`. egui's `Select` takes `swatches` | **Decided:** a swatch is a general option lead of `SelectField` (`swatch`). The theme picker's part draws it (`ThemeSwatch`). Done in sokkel-ui (`parts/select`) |
| sokkel-ui tooltip | There were two looks. One was the inverted primitive. The other was on `popover` with `elevation-pop` (8 by 4, no arrow), for the collapsed entries of the rail and `SwitchField`'s reason | **Decided:** one tooltip, the inverted one: `foreground` ground, `background` ink, 12 by 6, `radius-md`, a 10 arrow, no edge or shadow. Done in sokkel-ui, and the tooltips of the rail and `SwitchField` moved to it (`parts/tooltip`, `parts/rail`) |
| sokkel-ui tooltip | A tooltip waited Base UI's 600 ms unless a `TooltipProvider` set 0. `Shell` holds no provider. egui waits 0.5 s | **Decided:** 500 ms under the pointer, the primitive's own default, with or without a provider. On keyboard focus, it opens at once. Done in sokkel-ui (`parts/tooltip`) |
| sokkel-ui tooltip | The box stood 4 from its trigger, but the 10 arrow reaches about 5 out past the edge of the box. sokkel-egui moved its gap to 6 in c82bd69 so that the arrow fits | **Decided** by the owner (2026-12-05): 6 between the trigger and the box (`sideOffset`, `layout.gap`). Done in sokkel-ui. sokkel-egui follows as of c82bd69, and its drift entry is gone (`parts/tooltip`) |
| sokkel-ui `Select`, `DropdownMenu` | The popups had Tailwind's `shadow-md` (a submenu `shadow-lg`) and a `foreground/10` ring. The menus of `AccountMenu` and `NavBar` gave the popup another style, with a `border-strong` edge and `elevation-pop` | **Decided:** every popup has `popover` and `popover-foreground`, `radius-surface`, a 1px `border-strong` edge and `elevation-pop`. It has no Tailwind shadow and no look of its own. Done in sokkel-ui (`lib/popup`), for the select list, the menus and submenus, and the account and NavBar menus. Done also for the combobox, popover and hover card (`parts/select`, `parts/dropdown-menu`, `parts/text-field`) |
| sokkel-ui `DialogShell`, `SettingsDialog` | A dialog became a full-screen sheet below 640, but the phone line of the frame is 768. From 640 to 767, a dialog was a box | **Decided:** one line, 768. Below it, a dialog is a full-screen sheet, and settings are a list of sections to go into. A ConfirmDialog stays a box with the size of its words. Done in sokkel-ui (`parts/dialog`, `parts/settings-dialog`, `patterns/shell`) |
| sokkel-ui dialogs | The backdrop blurred what was under it (`backdrop-blur-xs`), which egui cannot draw | **Decided:** no blur. Every renderer draws the same backdrop, with only the dim. Done in sokkel-ui, and the `rendererSpecific` entry is gone (`parts/dialog`) |
| sokkel-ui dialogs | A dialog had no shadow, only a 1px `foreground/10` ring. egui put `elevation-pop`'s shadow under its dialogs | **Decided:** a boxed dialog, the settings dialog and the palette have `elevation-dialog` and a 1px `border-strong` edge. A full-screen sheet has neither. Done in sokkel-ui (`parts/dialog`, `parts/settings-dialog`, `parts/command-palette`) |
| sokkel-ui `CommandPalette` | The active row had a `muted` wash in `foreground`, but the active rows of the menus and the select have `accent` in `accent-foreground` | **Decided:** one highlight for every list of choices: `accent` ground, and `accent-foreground` for its icon, label and meta. Done in sokkel-ui, and also for the search of the top bar, the async select, the filter lists and the mentions (`parts/command-palette`) |
| sokkel-ui `CommandPalette` | The palette and a select stopped at their ends, but a menu wrapped | **Decided:** every list of choices stops at its first and last row. Home and End reach them. Done in sokkel-ui: the menus, the search of the top bar and the mentions no longer wrap (`parts/dropdown-menu`, `parts/command-palette`) |
| sokkel-ui `CommandPalette` | cmdk's Ctrl+N, Ctrl+J, Ctrl+P and Ctrl+K moved the active row, but Ctrl+K is also the key of the palette | **Decided:** cmdk's vim keys are off. Mod+K toggles the palette, in a `Shell` or not, and this includes `usePaletteShortcut`. Done in sokkel-ui (`parts/command-palette`) |
| sokkel-ui `CommandPalette` | While the promise of a command was pending, Escape and a press outside closed the palette. The result of the promise was then ignored | **Decided**, as the owner refined it, and done in sokkel-ui. A palette whose command is running stays open (for Escape, a press outside, its Close and Mod+K). After `busy-release` (5000 ms, a token, and `busyRelease` on the part), a Stop waiting row appears and Escape closes the palette again. The result of the command is then ignored, and nothing is cancelled. A busy dialog confirm releases in the same way. Escape and Cancel, which says Stop waiting, come back, and the confirm is busy until the work settles (`parts/command-palette`, `parts/dialog`) |
| sokkel-ui `CommandPalette` | The `meta` of a one-line row was `muted-foreground`, and that of a two-line row was `faint` | **Decided:** a meta is `muted-foreground` on one line or two, and `accent-foreground` on the active row. A status tone stays. Done in sokkel-ui (`parts/command-palette`) |
| sokkel-ui `CallBar` | Under the pointer, a muted microphone or a camera turned off keeps its `critical/25` wash, but its icon changes to `foreground`. The hover ink of the ghost button replaces the off ink, which has no hover form | **Decided:** the critical ink stays under the pointer. Done in sokkel-ui (`parts/call-bar`, `off+hover`) |
| sokkel-ui `BoardChecklist` | The heading of the checklist is built as its title, a space and done/total (`Checklist 2/4`). It is not a word of its own, so an app cannot translate or reorder the count | **Decided:** the heading is a word said as a function, `title(done, total)`, "Checklist 2/4" by default, sampled. Done in sokkel-ui (`parts/board-item-panel`) |
| sokkel-ui `CheckboxField` | The row of a disabled checkbox fades to a literal 60 percent (`has-disabled:opacity-60`), and its box to `disabled-opacity` (0.5) | **Decided:** the row fades once at `disabled-opacity`, and its box with it. Done in sokkel-ui (`parts/board-item-panel`, `readOnly`) |
| sokkel-ui `DescriptionList` | A fact with no value is drawn as a hyphen, `-`, where principle 10 and `glyphs.json` name the dash, `—` | **Decided:** the dash, `—`. Done in sokkel-ui, in `DescriptionList` and the charts that drew a hyphen (`parts/detail-pane`). These are the cell of a data table, the gauge, `BarGauge`, the dual and parallel tooltips and `ChartLegend` |
| sokkel-ui `Letter`, `BoardItemPanel`, `BoardChecklist` | Their words objects were private to their modules, but every other part exports its `*_WORDS` | **Done** in this round, as every other part does. They are exported as `LETTER_WORDS`, `BOARD_ITEM_PANEL_WORDS` and `BOARD_CHECKLIST_WORDS`. Thus sokkel-ui's parts test reads them as it reads the others |
| sokkel-ui `CodeEditor` | The keys for folding are CodeMirror's. Ctrl+Shift+[ and ] fold and unfold, and Ctrl+Alt+[ and ] fold and unfold all. Principle 17 keeps `[` and `]` off the primary keys of a part, and the fold gutter is the only other way | **Decided:** the primary keys for folding need no bracket (Mod+. and Mod+Shift+., Mod+Alt+. and Mod+Alt+Shift+.). The bracket keys are kept second. Done in sokkel-ui (`parts/code-editor`) |
| sokkel-ui `TimeSeriesPanel` | It takes no `marks`. A target line is a threshold step drawn as a line, and category marks exist only on a chart's own spec. egui's TimeSeriesPanel draws a mark | **Decided:** `TimeSeriesPanel` takes `marks`, drawn as egui's mark: dashed across at a value, with its value at its end. The axis reaches it. Done in sokkel-ui (`parts/time-series-panel`, `parts/chart`'s `targets`) |
| sokkel-ui chart legend | The entry of a hidden series fades to a literal 60 percent (`opacity-60`), where a faded control uses `disabled-opacity` | **Decided:** `disabled-opacity`. Done in sokkel-ui (`parts/chart`) |
| sokkel-ui `DashboardPanel`, `StatPanel` | The tools of the panel keep their focus outline `focus-ring-offset` off, and the tools of the stat tile keep none. The edge of the panel is `border-strong`, and the tile's is `border` | **Decided:** one: the `border-strong` edge of the panel and the focus outline of its tools, `focus-ring-offset` off. Done in sokkel-ui (`parts/stat-panel`) |
| sokkel-ui `StatPanel` | The track and fill of the target meter are `bg-current` (the run-time tone of the reading) at 15 percent and in full, with no token | **Decided:** the track is `muted` (`on-fill` at 25 percent on a filled tile). The fill keeps the run-time color of the reading. Done in sokkel-ui (`parts/stat-panel`, `track`) |
| sokkel-ui `FilterChip` | The face of the chip and its remove button set no focus style. The `overflow-hidden` of the chip clipped the outline of the browser (`ring/50`) (C31) | **Done** in sokkel-ui, under `:focus-visible` only. Focus on the face draws a ring around the whole chip outside its edge, as a button's ring (`ring`, `focus-ring-width`, `focus-ring-offset`). The chip draws it, so its `overflow-hidden` cannot clip it. Focus on the remove draws a ring inside that button. These are now the effect of the focus state and the remove's `focus` paint (`parts/filter-chip`) |
| sokkel-ui `Composer` | `composerDictation.refused` said "Allow it for this site to dictate.". Only a browser has a site, and every renderer reads this catalog (principle 24). Thus a terminal or desktop app named a site that it does not have (C37) | **Done** in sokkel-ui, with the id unchanged: "The microphone is not allowed. Allow it to dictate." (`parts/composer`). `videoPlayer.unsupported` ("in this browser") and `map.unavailable` ("This browser cannot draw the map") name a browser too, but they stay, because they are browser-only wording. Only the web's video player and its WebGL map say them. Neither is a part of the contract, and a renderer without a browser has no such failure |

### The design-system review of 2026-12-10

This was a read-only review of the contract and sokkel-ui against `REVIEW.md`. Its evidence is the
specs, the resolved paints and the source of sokkel-ui. Two findings are done (sokkel-design #338,
sokkel-ui #1020):

- The paste of the tags field kept only the last tag.
- Enter committed a tag while an input method composed.

The owner accepted every recommendation below on 2026-12-10, with two corrections that the
measurements found:

- The primary of tidevann light already holds 4.5:1, so its hover only stops fading.
- The `muted-foreground` of darkroom (4.21:1) is raised too.

Each row is **Decided** as recommended, and is done as its round lands. Contrast figures are the
text of the resolved paints against the ground that it stands on.

| Where | Finding | Question, and the decision |
|---|---|---|
| `parts/camera-control` | The zoom buttons take focus but do nothing on Enter or Space, and the diagonal moves have no key (`tabIndex={-1}`). The keys of the pad cover the four straight moves | Should every move and the zoom work from the keyboard? **Decided:** yes. Enter or Space on a zoom button zooms while held, as a press does. The pad takes the diagonals on the corner keys of a held pair of arrows (Up with Left), and Home zooms out to the start |
| `parts/picture-zones` | A zone can be picked only by a click, inside an `aria-hidden` drawing. The points of a new zone are placed only by a press. The keys can only finish or cancel a drawing | How does a keyboard user pick and draw a zone? **Decided:** the zones are a list of one tab stop (arrows move between them, Enter picks one, as in the rows of a list). Drawing has a cursor. The arrows move it (Shift for a larger step), and Enter places a point at it |
| `parts/clip-timeline` | Only a drag trims the start or end of a clip. Its grips are `aria-hidden` and take no focus, but moving, splitting and deleting have keys (C27) | Should trimming have keys? **Decided:** yes, beside S, which splits at the playhead. I trims the start of each chosen clip to the playhead, and O trims its end. These are the in and out points that an editor knows. They stay within the source and the neighbors of the clip, as a drag does. Alt with the arrows already moves clips, and no bracket key is used (principle 17) |
| `parts/scene-canvas` | No object can be picked or moved from the keyboard. Picking is the ray of the pointer, and the handles are three.js's, for the pointer only | Must the viewport itself be keyboard operable, or is the inspector the keyboard's way? **Decided:** both, lightly. Tab and the arrows in the focused viewport cycle through the objects (in the order of the hierarchy). The transform of the picked object is edited in the fields of the inspector, which already take keys. The handles of the viewport stay pointer only, and the spec says so |
| `parts/tour` | The page under the dim still takes presses (the dim is the shadow of the spotlight, with no hit area). The popover of the card is not modal, so focus can leave it | Should a tour hold the page? **Decided:** yes. A real backdrop takes the presses outside the spotlight. Focus stays in the card, and returns to where it was when the tour ends. The spotlit target stays pressable only when the step says so |
| `parts/detection-timeline` | A press seeks to any moment on a lane, but the keys reach only the start of a detection. A lane with no detections has no key at all | **Decided:** the position is a slider, as `parts/playback-timeline` has it. Arrows step, Shift steps further, Home and End reach the ends |
| `parts/button` (`default.hover`), `parts/composer` (`send.hover`) | The primary fill fades to `primary/80` under the pointer and keeps its ink: 3.83:1 in tidevann light, 2.71:1 in darkroom dark | What contrast does text keep in every state? **Decided:** 4.5:1 for text under 18.66 px bold or 24 px, and 3:1 above, in every theme, scheme and state. A check over the resolved paints in `check.py` holds this. The hover gets a paired fill and ink that keep it |
| Principle 3, `parts/group-label` and the quiet text of thirteen more parts | `faint` is used for words that a reader needs (heads, hints, counts, the missing dash): 2.65:1 in darkroom dark, 4.10:1 in tidevann light | **Decided:** quiet text that is read takes `muted-foreground` or a new contrast-safe quiet ink. `faint` stays for decoration and inactive pieces, and principle 3 says which is which |
| `parts/call-bar` (`leave`), `parts/rail` (`cornerCount`) | `critical-foreground` on the critical fills of the dark themes: 2.60:1 in tokyo dark | **Decided:** each theme resolves its critical foreground against its own critical fill and its hover, as a pair |
| `parts/chip` (`hue-1` to `hue-5`), `parts/line-badge` (`hue-*`, preview) | The numbered hues write in the chart colors over a wash of the same color (2.78:1 in paper light). The line badge writes in `background` over a chart color (3.29:1 in tidevann light) | **Decided:** categorical inks of their own, one per chart color and theme, as the named kinds already have. They are for the text of the chip and the code of the badge |
| `parts/status-line` (`note`), `parts/stat` (`change`), `parts/stat-panel` (`delta`) | Small words and figures in a status tone use the fill colors, but the inks of the tones exist. `warning` on the foot is 2.39:1 in steel light | **Decided:** words and figures take the ink of the tone. The fill colors stay for dots, bars and washes |
| Sixteen parts' `focus` and `keyFocus` paints (`text-field`, `date-field`, `time-field`, `secret-field`, `issue-count`, `emoji-picker`, `reaction-bar`, `message-composer`, `notification-inbox`, `camera-control`, `camera-wall`, `color-field`, `detection-gallery`, `detection-overlay`, `picture-zones`, `rating`) | They keep the half-strength `ring/50` ring that the controls of the frame no longer use | **Decided:** the decided focus look throughout (`ring`, `focus-ring-width`, offset). An inset form is specified where an edge would clip it, as the filter chip's remove does |
| `parts/tags-field` (suggestions), `parts/chart` (`tooltip`) | The suggestions of the tags field wrap at their ends, have no Home or End, highlight in `hover` and take no row height. They and the tooltip of the chart draw their own popup edge and corner. The suggestions are on a layer of their own | **Decided:** both follow the decided popup and list of choices. These are: stops at the ends, Home and End, the `accent` highlight, `density.control` rows, `radius-surface`, `border-strong` and the popup layer |
| Principle 5; `parts/rating`, `parts/chip` (`sm`), `parts/picture-zones` (`handle`), `parts/detection-timeline` (`lane`) | Some targets are below the finger size on phones, with no larger hit area. They are stars of 14 and 20, a 20 tall interactive chip, 12 zone handles and a 20 lane | **Decided:** a finger-sized hit area below 768 for each, drawn no larger. The areas of neighbors meet and do not overlap |
| `index.json` | `Terminal` (the terminal add-on), sokkel-ui's `Board` and the toast are public. They are in neither the contract nor the scope list below | **Decided:** the terminal goes in the scope list, as an engine add-on like the maps. The toast and the board are specified next round, the toast first, because every renderer shows one. **Done** for the terminal: its row is in Scope below. The toast is specified (`parts/toast`) and the board (`parts/board`) |

### Words and their message ids, and this round's findings

**Done** (the owner's standing instruction is to fix them; sokkel-ui #689, #690, #691). Every
English count word groups its thousands as the ICU messages do ("1,200 errors"). A number in a plain
ICU argument is written in the locale, and a year with `::group-off`. The samples of the specs say
"1,200".

The words that had no catalog message now have one:

- `letter.to` (the recipients listed in the locale)
- `secretField.replaceLabel` (given the label as it reads mid-sentence)
- `repeatedGroup.item` (the place from 1) with `itemAction`, `first` and `last`
- every schema issue (`schema.*`, `sayIssue`)
- the column names of the panel (`panel.*`).

`secretField.setWhen` takes the live relative time as a node, which the message puts in its place
(`Set {when}`). `schemaForm.say` says through `schemaIssue.*` (sokkel-ui's locale round,
2026-12-07).

In the same round, the agenda's `day` and the repeat field's `weekly`, `yearly`, `weekday`,
`weekdayName`, `describe` and `lastDay` got messages. A phrase that formatted its values now takes
them worked out (the weekdays listed in the locale, the frequency and count chosen). It writes its
dates as date arguments. The English writes a date as the messages do in en-US ("Thursday, December
3"). `filterBar.number` and `date` stay `null`, because they only write a value in the locale and
have no word to translate.

The findings of the parts are also done:

- SecretField shows the issue edge and the invalid ring in a field.
- YesNoField draws the edge of the issue on its choice, and PeriodPicker draws it on its trigger
  (`data-field-edge="own"`).
- RepeatedGroup's shut Moves stay reachable and say why.
- TreeSelect drops `actions`, and its Clear has the focus outline.
- Problem's mark is in the ink of its tone, on its logical sides.
- SidePanel writes in `sidebar-foreground`.
- JsonTree says the `items` of a folded list.

## Open for the terminal

This section comes from sokkel-tui's proposal (`sokkel-tui/docs/proposals/sokkel-design-tui.md`,
section c). What the contract could hold without a new decision is in it now:

- each part's `renderers`
- `standsOn`, with the `flat` and `faded` forms of the paints
- `cells` in `index.json` and in the first parts
- `colorDepth` with the `ansi-*` tokens and the 256-color rule
- `glyphs.json`
- principles 17, 21, 22 and 23.

Section c2 of the proposal asked for more, and this is now in the contract too:

- the opaque forms of paints over each other surface that a part names (`alsoStandsOn`, `flatOn`,
  `fadedOn`; the button first)
- every combination that a spec paints, resolved (`page-state`'s warning frame is one of them)
- glyphs for the heavy rule of a critical section and the dot grid of the graph tone
- from c3, cells notes for the dialog, the menus, the select, the palette and the settings dialog.

T1 to T5 are decided and written in.

### C4 to C7. The dashboard, the banner, a masked field, health states

These are from sections c4 to c7 of the proposal, and were answered in this round:

- **c4, the dashboard in cells:** written as the `cells` of the chart family
  (`parts/dashboard-panel`, `parts/stat-panel`, `parts/time-series-panel`, `parts/chart`), as
  sokkel-tui reads them. `glyphs.json` holds `spark-levels`, `stale` and `swatch`. Done. The notes
  give:
  - the grid of twelve by its own width (wide from 122 columns, tablet-wide from 76)
  - the one-row head of the panel, and its tools, 3 columns each
  - the spinner in the place of the content during a load
  - the rows of the stat tile by what it holds
  - the meter on `rule-heavy`, and the sparkline in `spark-levels`
  - lines in braille, and one area in blocks.
- **c5, a banner part:** `parts/banner`. Its four tones are painted as sokkel-ui draws them (the
  tone at 12 percent over the surface, its edge at 35, its ink). Thus the resolver writes their
  opaque `flat` forms. Its `cells` give one row, the mark of the tone, the actions and the dismiss.
  The words are cut short, and the status line says them whole. Done.
- **c6, a masked field:** `parts/secret-field`, sokkel-ui's `SecretField` as it is. It is masked
  with a Show and Hide reveal, or sealed with Replace and Cancel. `mask` is in `glyphs.json`.

  The `Prompt` pattern: resolved. sokkel-ui has `PromptDialog`, and the contract has
  `patterns/prompt`. `PromptDialog` is on `DialogShell` with one field: a `TextField`, or with
  `secret` a `SecretField`. Enter submits, and the busy and failed states are the dialog's. Done.
- **c7, health states:** sokkel-ui #687 added `ok` (good), `warn` (warning), `fail` and `error`
  (critical) beside the run states. Every status part knows them without a map. The `statuses` of
  `index.json` hold the vocabulary: the color and ink of each state, the run and health states, and
  which are live. `colorDepth.ansi16.paints` maps the run states' own tokens by hue. Done.

  The question was whether `error` (the check could not run) takes a color of its own beside `fail`.
  **Decided** by the owner (2026-12-05), as recommended: `error` keeps the color of critical, and
  its words make it different from `fail`, until an app asks for something else. The reason is that
  a check that cannot run needs the same attention. Done.

### C15. The live pulse in cells

This is from section c15 of the proposal (ops parts in cells). Critical alerts, a down tile, a live
reading and a server that is asked move with the live pulse. A cell cannot pulse without a blend.

- **a.** Drawn still, as where motion is reduced.
- **b.** Stepped between two opaque inks (the dot and `faint`) on a motion token.

**Decided a** by the owner (2026-12-05). In cells, the live pulse is drawn still, as where motion is
reduced. It is never stepped between inks. The color, the glyph and the words say the state that it
marks, as at rest.

In a terminal, a part that draws its pulse still is built, not partial. alert-ticker, freshness,
status-wall and server-menu stand built as c15 reads them. This is written into principle 21 and the
cell rules of `index.json`. Done.

### C10. The video parts in cells

This is from section c10 of the proposal. detection-timeline, camera-control, detection-overlay,
video-follow, camera-wall and detection-gallery are stable and built in sokkel-ui. They had no
`cells`, and a cell holds no picture.

**Decided a** by the owner (2026-12-05), sokkel-tui's reading as it stands:

- **The picture.** A picture (a feed, a poster, a crop, a preview clip, the followed view) is the
  app's. A renderer that cannot draw it leaves the cells of the picture to the app, and draws the
  rest around and over them. With no picture, the area is on terminal's ground.
- **The shape.** A picture of a fixed shape takes its rows by the shape of the cell. A row is two
  columns tall (`cells.pxPerRow`, 16.8 beside `pxPerColumn` 8.4). A 16:9 picture w columns wide is
  round(w * 9 / 32) rows, and a square is round(w / 2).
- **Held controls.** Where the terminal does not report the release of a key, a control that acts
  while held acts while presses continue to come. It stops 500 ms after the last press. Where the
  kitty keyboard protocol reports the release, it stops at the release.
- **The trail.** A renderer in cells may leave out the trail of the overlay.

This is written into principle 21, the cell rules of `index.json`, the `cells` of each of the six
parts, and `glyphs.json`. The glyphs are:

- arrow-left, arrow-right, house, zoom-in, zoom-out, crosshair, scan-eye, maximize-2 and minimize-2,
  with their Nerd Font codicons
- the four diagonals and video-off, which no codicon draws
- the heavy box for a selected outline.

These changes to the paints let their opaque forms over terminal resolve:

- the chips and the wake of camera-wall stand on terminal
- the confidence of detection-gallery is painted on terminal
- the `steppedBack` state of detection-overlay fades a mark to 45 percent.

The forms of the tag, the selected wash, the banner and the selected tile were already there.

Done, with two forms not yet resolved. The resolver lays a paint only over an opaque token, and the
paints of a part name one color for every affiliation. The two forms are:

- the span of the detection timeline at 85 percent over the flat ground of the lane (the lane is
  `muted/60`, not a token);
- each track color's own forms (`track-<affiliation>` at 85 percent over the lane, at 15 percent and
  at 45 percent over terminal). The paints resolve them for `primary`, a detection without an
  affiliation. **Question:** a resolver key for a paint's family of colors (the five track colors
  and critical), or a variant per affiliation?

**Decided** by the owner (2026-12-05) on the second: in cells, a track color's own forms are not
resolved per affiliation. There is no resolver key and no variant.

The forms are:

- its stepped-back form (`track-<affiliation>` at 45 percent over terminal)
- its selected wash (at 15)
- the crosshair of a lost follow.

A renderer in cells draws them in the resolved forms of `primary`. For detection-overlay, these are
its `faded.steppedBack` and the flat ground of its selected mark. A track color keeps its full
strength where it is drawn so. This is a mark at rest, its outline, the dot of a tag and the
crosshair of a track that is followed.

This is written into the `cells` of detection-overlay and video-follow.

**Decided** by the owner (2026-12-05) on the first. In cells, the span of a detection timeline is
drawn in its full-strength form, which is its hover form. That is critical on the lane of the
alerts, and otherwise its track color, or `primary`. It is the same at rest and under the pointer,
and never at 85 percent over the lane. The lane under it is `muted/60`, which is translucent, so the
form of the span over it cannot be resolved.

This is written into detection-timeline's `cells`. C10 is done.

### C16, item 9. The mention list's Home and End

This is from section c16 of the proposal, item 9: the mention list of both composers in cells. The
proposal asked for a `cells` note on the composer's `mentionList`. It also asked whether Home and
End belong to the open list or to the caret (sokkel-ui leaves them to the caret).

**Decided** by the owner (2026-12-05). Home and End belong to the open mention list and reach its
first and last person. The caret stays where it is. The reason is that every list of choices stops
at its ends, and Home and End reach them. This was decided above for the menus, the palette, the
search of the top bar and the mentions.

This is written into the `keyboard` of `parts/composer` and `parts/message-composer`. The `cells` of
the list are as sokkel-tui reads it (`parts/composer`'s `cells.pieces.mentionList`):

- a popup in the paints of the dropdown menu, over the line of the caret, 30 columns, at most 15
  rows
- a row for each person, with the name, the detail and `@handle`
- the chosen row on `accent`
- the empty and searching words.

Done in the contract. sokkel-ui does not give Home and End to the list yet.

### C25 and C26. The shell's panel toggle, the panel's strip and xl in cells

These are from sections c25 and c26 of the proposal. They are answered as sokkel-tui reads them, and
the shell of sokkel-ui agrees:

- **c25, the toggle's glyph:** `glyphs.json` names `panel-right`, the icon that sokkel-ui's toggle
  draws (lucide `PanelRight` at 16). It is Nerd Font `nf-cod-layout_sidebar_right` (U+EBF4), `◨`,
  ASCII `]`. It is the same open or shut, and its ink says which. The cells of the toggle are the
  shell's `cells.pieces.panelToggle`. They are three columns, with the toggle's ring in the column
  before it and the last column of the window.

  Done in the contract. sokkel-tui still draws its own `◨` by hand (the shell's drift).
- **c26, xl in columns:** the `breakpoints.xl` of `index.json` is 1280 px. At this width,
  sokkel-ui's `Shell` stops narrowing the rail beside an open panel (`(min-width: 80rem)`,
  Tailwind's xl). `cells.breakpoints.xl` is 150 columns, read down from about 152, as md (91 to 90)
  and lg (122 to 120) are. The tokens have no `breakpoint-xl`, so xl is a value with no token until
  sokkel-ui adds one. `check.py` takes a breakpoint that gives its px where it has no token. Done.
- **c26, the strip's cells and paints:** the shell's `cells.pieces.panelStrip`, as sokkel-tui reads
  it. sokkel-ui's `PanelTabStrip` uses the paints of side-panel:
  - The strip is `bg-sidebar` with a `border-strong` rule on top.
  - A tab is `muted-foreground` at rest, and `hover` and `foreground` under the pointer.
  - The open tab is `secondary` and `foreground`.
  - The focus ring is also side-panel's.

  Thus the strip names them by reference, `side-panel.base.rest.panel` and
  `side-panel.base.<state>.tab`, and needs no paints of its own. Done.

### C27. The clip timeline in cells

This is from section c27 of the proposal. clip-timeline is stable and built in sokkel-ui and
sokkel-egui. It had no `cells`, and sokkel-tui drew it by its own reading. **Decided** (2026-12-06),
on the owner's delegation, point by point. It is written into clip-timeline's `cells`, its paints
and `glyphs.json`:

- **The note:** clip-timeline's `cells`, which are sokkel-tui's reading where it holds:
  - The box has the column of the headers ruled at its end, and a one-row ruler over a rule row.
  - A track is two rows, with rule rows between tracks.
  - A clip takes the columns from round(start) to round(end), and a chosen clip is in the heavy box.
  - The note also gives the landing, the snap line and the card of the drag.
- **640:** in cells, this is the timeline's own width, under 76 columns, not the width of the
  window. sokkel-ui and sokkel-egui read the window, but a part drawn in cells is not given it. The
  headers take their room from the part's own width. The grid of the dashboard reads its own width
  in the same way (C4).
- **tickRoom:** in cells, it is the larger of 10 columns (88 px) and the width of the timecode plus
  two. The two are the column of the tick and a blank one, which makes 13 for HH:MM:SS:FF. The
  reason is that 10 cannot hold a timecode of 11 and its tick.
- **The waveform:** spark-levels stand for it in one row. A bar rises from the foot of the row, and
  stands for the wave mirrored about the middle. Each column is the loudest sample, in eighths
  rounded up, and a silent column is blank.

  Its 60 percent has an opaque form now. The ink of the waveform is `inherit` (sokkel-ui fills it
  `fill-current`), so the paints key it by color (`clip-timeline.<color>.rest.waveform`). The remove
  button of a chip is keyed in the same way. The waveform's `solid` ink is over the clip's flat
  ground.
- **The grip's 25 percent:** no form. It is a wash of the clip's own ink (`bg-current/25`), which
  the grammar of the paints cannot key by color without a new resolver rule. It is only a one-column
  hover hint that nothing in cells relies on (section e, 1). The hovered grip is on the flat edge of
  the clip, which is sokkel-tui's reading.
- **Faded:** resolved, not dropped. `states.faded` fades each color's own paint
  (`effect: {piece: container, opacity: 0.5}`). Thus `clip-timeline.<color>.rest.container` holds
  `faded.faded`, the wash, edge and ink at half strength over card. The `opacity-50` of the web
  composites to the same. `check.py` takes `container` as the piece of an effect in a part with
  variants, as paints.ts already keys a variant's own paint. The waveform of a faded clip takes the
  faded edge, which is the nearest form resolved.
- **Keys:** in cells, `,` and `.` move the chosen clips by a frame, in place of Alt with the arrows
  (principle 17). They are typed alike on a Norwegian and an American keyboard.

  A step of a second is on PageDown and PageUp, a slider's larger step that reaches every terminal
  unmodified. It is also on Shift with an arrow where the terminal reports it, as most do.

  Ripple delete stays Shift with Delete or Backspace where the terminal reports the Shift. It has no
  typed key: a single character typed by mistake must not close gaps across a track, and plain
  Delete still removes. Where Shift does not arrive, the app offers the ripple among its commands.
  The zoom is the app's, and the wheel scrolls.
- **Glyphs:** `glyphs.json` names the icons that sokkel-ui draws. The Unicode and ASCII forms are
  sokkel-tui's own.
  - `film` (nf-cod-device_camera_video, `▤`, `V`)
  - `audio-lines` (nf-cod-pulse, `∿`, `~`)
  - `type` (nf-cod-text_size, `T`)
  - `volume-2` (nf-cod-unmute, `♪`, `s`)
  - `volume-x` (nf-cod-mute, `⊘`, `x`)
  - `lock` (nf-cod-lock, `▣`, `L`) and `lock-open` (nf-cod-unlock, `□`, `l`)
  - `playhead-knob` (`▼`, `v`)
  - `dashed-across` (`┄`, `-`) and `dashed-down` (`┆`, `:`)
  - the `teeTop`, `teeBottom` and `cross` of the box in each form (`┬` `┴` `┼`, heavy `┳` `┻` `╋`,
    ASCII `+`).
- **The playhead over a label:** the column of the playhead can cross a cell with a letter of a
  clip's label or a waveform level. That cell keeps its glyph, and takes the primary of the playhead
  as its ink on the clip's ground. Thus the label keeps its letter, and the column can still be seen
  through it. On the web, the 1 px line leaves the letter under it legible in the same way. Reverse
  video is ruled out, because it is the focus fallback on the label row of a clip.

sokkel-tui differs where clip-timeline's `drift` says. The differences are:

- the faded and waveform forms
- the step of a second and ripple delete (its key presses carry no Shift)
- glyphs drawn by hand
- the playhead over a label.

Done in the contract.

### C28. Picture zones in cells

This is from section c28 of the proposal. picture-zones is stable and built in sokkel-ui and
sokkel-egui. It had no `cells`, and sokkel-tui drew it by its own reading. **Decided** (2026-12-06),
on the owner's delegation, point by point. It is written into picture-zones' `cells`, its paints,
`glyphs.json` and the cell rules of `index.json`:

- **The note:** picture-zones' `cells`, which are sokkel-tui's reading where it holds:
  - The zones are over the app's picture and keep its grounds (C10).
  - Outlines are stepped through cells, with a row twice as tall as a column. A picked outline is in
    the heavy box. A dashed line has two cells of three.
  - The name is a one-row chip above the first point of its zone, and no line crosses it. A handle
    is one cell.
  - Drawing goes point by point, with the hint and the inset ring.
  - The diagonals are named in `glyphs.json`, `line-rising` (`╱`, `/`) and `line-falling` (`╲`,
    `\`), with no heavier form. The across and down lines are the box's.
- **Each tone's fill:** resolved. sokkel-ui fills a region in its tone (`primary`, `warning` or
  `critical`) at 12 percent, or at 25 when it is picked. Thus the paints key each tone as a variant,
  `picture-zones.<tone>.rest.container` and `picture-zones.<tone>.selected.container`, with the tone
  as edge and their flat grounds over terminal. `picture-zones.base.rest.region` no longer holds
  them. A track color can have an app override (C10). A tone is one of three tokens with no app
  override, as the tones of a banner are (C5).

  The fill is laid only where no picture is drawn, because over the app's picture it would be a
  blend. It is also not laid in sixteen colors (`mapWash`'s reading). In both cases, the edge shows
  the region.
- **The arrow's least step:** a cell. An arrow moves a corner to the middle of the next cell, or by
  a hundredth of the picture where that is farther. The reason is that a hundredth often moves
  nothing that a reader sees, below 100 columns or in a picture a few rows tall.
- **Shift's larger step:** not "never reached", as C27 decided for the clip timeline. Shift with an
  arrow takes it where the terminal reports it, as most do (sokkel-tui's key presses carry it now).
  Keys that reach every terminal unmodified take it too. A point moves both ways, so PageUp and
  PageDown move it up and down, and Home and End move it left and right. The part binds none of
  them. The step is five hundredths, or the middle of the fifth cell where that is farther.

  This is true for more than one part, so it is a cell rule in `index.json` and principle 17. One
  axis takes PageUp and PageDown, and two axes take Home and End across as well. If the spec of a
  part binds those keys to something else, that part keeps only Shift with the arrow.
- **The crosshair pointer:** no cell form that a renderer must draw. Where the terminal takes a
  pointer shape (OSC 22), a renderer may ask for the crosshair. Otherwise the hint says that the
  layer draws.
- **The double press:** a press on the cell of the last point finishes the zone. It stands for the
  web's two presses at one point. Enter finishes too. Points in one cell are one point.

sokkel-tui differs where picture-zones' `drift` says:

- The fill is still read from the key that the paints no longer hold. Thus warning and critical
  regions have no fill, and a picked region keeps the rest fill.
- No key takes the larger step.
- The line glyphs are drawn by hand.

Done in the contract.

### C29. The rail's strip without labels, its compact account and reordering in cells

This is from section c29 of the proposal. It covers the strip of the rail without labels
(`labels={false}`), and the compact face of the account in the foot of a strip (`stripAccount`).
sokkel-tui drew these by its own reading, because the `cells` of the rail said nothing of a strip,
its foot or a link home. It also covers the reordering of the rail, whose keys are Alt chords.
**Decided** (2026-12-06), on the owner's delegation, point by point. It is written into rail's
`cells`, the cell rules of `index.json` and principle 17:

- **The strip's width:** without labels, it is the collapsed width, 7 columns. It is drawn as the
  collapsed rail is (`layout.collapsedWidth` says that the web's strip is as wide). With labels, its
  72 px are 9 columns by the rule. Each entry is then two rows: its icon over its short label, cut
  to the columns between the padding. There is no blank row between entries.

  The last column of either strip is the edge. It is drawn and takes no focus, because a strip does
  not resize. The tile of the strip is the three columns of the mark, because 32 and 36 px are one
  tile in cells. This is sokkel-tui's reading.
- **The account's compact face:** sokkel-tui's reading, as rail's `cells.pieces.stripAccount`. Only
  the tile is drawn (its letter on its color, three columns), centered on the foot row, and never
  the name. While it has focus, the name is in the status line (principle 23). `focus-mark` in
  `ring` is then at the start of the row, as on an entry.

  Enter, Space or a press opens the same account menu beside the strip. The menu starts from the
  column after the edge of the strip, as a flyout opens. Its last row is level with the foot row
  (`align` end). The 8 px `sideOffset` is no column.
- **The foot's other items:** a reading, so that a renderer that takes them has one. Each item is
  one row. They are stacked up from the foot row in the order given, with the last on it. There is
  no blank row between them (4 px is none, by the cell rule). At regular, the rule of the foot cell
  is over the topmost item. An icon alone is centered, named in the status line, and focused as an
  icon entry.

  sokkel-tui's foot holds only the account (`RailFoot`), which its drift records.
- **The link home:** named in the note, as rail's `cells.pieces.home`. In a strip, it is the tile.
  In the expanded head, it is the mark and the name. The mark of a collapsed rail stays the control
  that expands it. The link is the first Tab stop of the rail, with `focus-mark` in `ring` at the
  start of the head row. In a strip, its name is in the status line while the tile has focus.

  This is sokkel-tui's reading.
- **Reordering:** `,` and `.`, as C27 chose for the small move of the clip timeline. It is now one
  cell rule for every move that a spec gives Alt with an arrow. `,` moves an entry a place earlier
  (up), and `.` moves it a place later (down). The focus stays on the entry. Both are typed
  unshifted and side by side on a Norwegian and an American keyboard.

  Two other chords were not taken. Shift with an arrow would need a fallback anyway where the
  terminal does not report it. On the clip timeline, it is also already the step of a second. Ctrl
  with an arrow is often the system's (macOS moves between spaces with it).

  The row reordering of the table (`Alt+ArrowUp` and `Alt+ArrowDown`) is the same pattern, and the
  rule applies to it. A table can also open an editor on a typed character. There, `,` and `.` stay
  the move's, and any other character, Enter or F2 opens the editor. In the date and time fields,
  Alt with ArrowDown opens their list and is no move. In cells, their pick button, a Tab stop, opens
  it, and no rule is needed.

sokkel-tui differs where rail's `drift` says: no reordering, and a foot with only the account. Done
in the contract.

### C30. The table's row grip, its Columns button and menu in cells

This is from section c30 of the proposal. The `cells` of the table named `grip-vertical` but did not
say where a grip stands. They also said nothing of the bar's Columns button or its menu, which
sokkel-tui drew by its own reading. **Decided** (2026-12-06), on the owner's delegation, point by
point. It is written into table's `cells`, `glyphs.json`, the cell rules of `index.json` and
principle 17:

- **The grip:** two columns, the glyph and a gap, as sokkel-tui reads it and as the select column is
  read (`cells.pieces.grip`). Its place is the web's. In a row, it is at the start of the first
  cell, after the select column and before the chevron of a detail. In a card, it is at the start of
  the title line, before the box. In a card, sokkel-ui draws grip, box, chevron. In a cell, it draws
  the grip before the tree control.

  The first label of the head stands two columns in to match.

  The grip is `muted-foreground` at rest. It is `foreground` on hover under the pointer and while a
  press holds it, as the web's held grip keeps its hover look. It is not `ring`: in cells, that is
  the ink of keyboard focus (T4), and the row's own `focus-mark` is two columns away. The grip is no
  stop, and `,` and `.` are its keys (C29).

  A drag moves the held row a place each time the pointer passes another row. Thus the row stands
  where it will land, and no drop line is drawn.
- **The Columns button's glyph:** `glyphs.json` names `columns-3`, the icon that sokkel-ui draws
  (lucide `Columns3` in an `icon-sm` button). It is Nerd Font `nf-cod-split_horizontal` (U+EB56),
  `▥`, ASCII `|`. No codicon draws three columns, so the box split side by side stands for them.

  The button is only that icon, as C25 gave the panel toggle its icon. It is three columns, with its
  glyph a column in from each end, as the menu button of the top bar. On focus, its name (`columns`)
  is in the status line (the glyphs' rule for an icon alone). The words would draw a button nine
  columns wide that the web does not have. The bar also holds the search and the count.
- **Reaching it:** a Tab stop of its own, as every control in the bar is on the web. The table stays
  one stop for its head and rows, which the keyboard list already says. The keyboard list needs no
  line, because the controls of the bar are ordinary stops. Up from the head row (or from the first
  row where no head sorts) does not reach the button, for these reasons:

  - On the web, Up does nothing there. If only one renderer offers a path, a reader cannot learn it
    from another.
  - Escape closes the menu onto its button, so the button must hold focus as a stop anyway.
- **The menu:** sokkel-tui's reading, with one change (`cells.pieces.columnsMenu`). sokkel-ui draws
  a popover of check boxes and two move buttons a row, each a Tab stop. In cells, it is read as the
  popup of a dropdown menu:

  - It is 30 columns (256 px), under the button and lined up with its end.
  - Its title is a label row, and each column has a check row.
  - Up, Down, Home and End move the highlight. Space or Enter shows or hides the column. Escape
    closes the menu onto the button.
  - A column that does not hide keeps its tick in `muted-foreground`, as the web's disabled box. It
    is not an inset row, which would read as a hidden column.
  - The move chevrons stand at the end of the row. Where the first or last row has no such move, the
    place is blank.

  `,` and `.` move the highlighted column a place up and down, in place of its two buttons. The C29
  rule names a move that a spec gives Alt with an arrow. It now names the move buttons of a menu row
  too, in the cell rules of `index.json` and principle 17. The status line names the moves with
  their keys.
- **Stacked cards:** no columns menu, as on the web. sokkel-ui offers it only in the table view, and
  stacked cards are its grid, with every column a line of the card. The web keeps the bar over
  stacked cards (the search, the count and the sort menu of the grid), which sokkel-tui does not
  draw yet. That stays with the grid view in the drift.

sokkel-tui differs where table's `drift` says:

- The grip is after the chevron of a detail and after the box of a card, and in `ring` while it is
  held.
- The Columns button is drawn as its words, and Up reaches it, not Tab.
- A column that does not hide is an inset row.
- As before, the date editor and the grid view differ.

Done in the contract.

### C31. The filter bar in cells

This is from section c31 of the proposal. sokkel-ui's `FilterBar` and `FilterChip` had no part here,
only their words in the catalog (`filterBar.*`, `filterChip.*`). sokkel-tui drew the filter bar of
the track roster by its own reading. **Decided** (2026-12-06), on the owner's delegation, point by
point. It is written into two new parts, `parts/filter-chip` and `parts/filter-bar` (each stable, as
sokkel-ui draws it, with its `cells`), their resolved paints and `glyphs.json`:

- **Two parts, not one:** `FilterChip` is a component of its own, with words of its own
  (`filterChip.*`). It is also used outside the bar (a toolbar's chip with its own options and
  menu). Thus it is a part, as the dropdown menu is a part that a select and a chip open. The bar is
  the other part. Its chips are parts/filter-chip by reference, as the track roster names
  parts/track-card for its rows. The bar of `parts/track-roster` now names parts/filter-bar.
- **1, the bar in cells:** sokkel-tui's reading, with one change (filter-bar's `cells`). The bar is
  one row of pieces a column apart (8 px). They flow onto more rows, with no blank row between. The
  chips come first. Then Add and Clear all are one piece for the flow, as the web's span keeps them
  together. Thus Clear all never starts a row alone.

  The bar draws no rule. The bar of the roster has its own rule under it. The padding of the
  container gives the focus ring of the first piece its column.
- **2, the chip's paints:** resolved, not dropped, as C27 and C28 resolved theirs.
  `parts/filter-chip` paints its two looks as variants:

  - `unset` is `field`, `input` and `foreground`, the rest control of the text field, as the web's
    classes say.
  - `set` is `accent`, `primary/40` and `foreground`.

  Thus `filter-chip.set.rest.container` holds the opaque form of the set edge, primary at 40 percent
  laid over accent (`#85b9d7` in tidevann light, `#345f7c` dark). It holds the form over card, a
  popover and the sidebar too. The hover and open wash of the face (`hover` over each look) is keyed
  by look (`filter-chip.set.open.face`), as the remove of a chip is. The rule of the remove,
  `primary/30`, has its flat form but no cell. No renderer draws the edge as `primary` itself.
- **3, Add and Clear all:** ghost buttons at the web's default size (in cells `sm` and `default` are
  the same cells). The quiet ink is the bar's paint, because sokkel-ui sets `text-muted-foreground`
  on both. Thus `filter-bar.base.<state>.add` and `.clear` are `muted-foreground` at rest. On hover,
  they are the ghost's `hover` ground and `foreground`. For Add, this is also so while its menu is
  open.

  `glyphs.json` names `list-filter` (Nerd Font `nf-cod-list_filter`, U+EB83; `▽`; ASCII `Y`). With
  no filter, Add draws it, a column and `Filter`. In ASCII the icon is left out, as an icon beside
  its own word is. With filters, Add is only `plus`, three columns, with `addMore` in the status
  line.
- **4, the menus:** the fields menu and an editor are each read as the popup of one dropdown menu.
  They are 30 and 38 columns (256 and 320 px), under Add or the chip and lined up with its start.

  - **The rows of an editor.** Where the field offers more than one operator, the operators are
    radio rows. These are the choices of the segmented Compare. A separator follows. Then the values
    of a set are check rows with their icons. The value of a text, number or date field is the
    control row of a text field.
  - **The keys.** Space or Enter picks or ticks, and the menu stays open. Escape closes it onto the
    chip. Tab closes it and moves on. If a menu is closed with nothing filled in, its filter is
    removed, and focus goes to Add.
  - **The search.** It is kept where a list is long. A list of more than eight rows starts with a
    search row (FilterChip's own threshold for its search). What is typed narrows the list, and
    Enter picks (Space then types). A list of eight or fewer has no search row, and the typeahead of
    the menu reaches a row.
  - **ArrowDown.** On the face of a chip or on Add, it opens the menu in cells, as on the trigger of
    a dropdown menu. The web's popover does not do this.
- **5, focus:** sokkel-tui's reading. Tab goes to the face of each chip, its remove, then Add and
  Clear all, which is the web's order. The ring of a chip is `focus-ring-start` and `focus-ring-end`
  beside its ends (T4). The ring of a remove is in the column before its X and the end column of the
  chip. When a filter is removed, focus goes to the chip now in its place, or else to Add. After
  Clear all, it goes to Add.

  Finding for sokkel-ui: the face and the remove of its chip set no focus style. The
  `overflow-hidden` of the chip clipped the outline of the browser (`ring/50`). **Resolved** in
  sokkel-ui, under `:focus-visible`. The face draws a ring around the whole chip outside its edge,
  as a button's ring, and the remove draws a ring inside itself. The focus state of `filter-chip`
  has the ring as its effect, and the remove has its `focus` paint.
- **6, the words:** sokkel-tui's reading, as sokkel-ui's `saidFilter`:

  - One value has `is` or `is not`. More values have `is any of` or `is none of`.
  - One or two labels are said, or the first and `more` (`Friend +2`).
  - A number or a date is formatted in the locale (`number`, `date`, no catalog message). A range
    has `range`. An open end has `since`, `until`, `at least` or `at most`.

  The status line says the facet, operator and value of a chip whole, and `remove` on its remove
  (`Remove Kind`). In the bar, the remove of a chip is `filterBar.remove`, not the chip's own
  `filterChip.clear`. The fields of the roster are its `affiliation`, `kind` and `state` words.

sokkel-tui differs where the `drift` of the two parts says:

- It has set fields only, and no search row.
- Add and Clear all are in the ghost's own ink. Add has no `list-filter`, and each wraps alone.
- The set edge is `primary` itself, and the unset chip is read from the paint of the text field.
- The face of an open chip has no wash.

sokkel-egui draws both (`FilterBar`, `FilterChip`), partially: no search, colors from `color_at`,
fixed English words, no focus outline on a chip. Done in the contract.

### C32. The table's grid view, the bar over cards and the date editor in cells

This is from section c32 of the proposal. The `cells` of the table read the stacked card, the
Columns button and its menu, and said that stacked cards are the web's grid view. They said nothing
of these, which sokkel-tui drew by its own reading:

- the grid view itself
- the bar over cards, its sort menu and its view switch
- the editor of a date cell.

**Decided** (2026-12-06), on the owner's delegation, point by point. It is written into table's
`cells` and `glyphs.json`:

- **1, cards under the bar:** sokkel-tui's reading (`cells.pieces.card`). Stacked or in the grid,
  cards stand in the frame of the table under its bar, as sokkel-ui's do (its `gridView` is
  `chosenGrid || stacked`).

  - The web's `pt-4` is a blank row under the bar at regular. It is none at compact, where the blank
    row of a card also goes.
  - The cards are a column in from the frame, the table's `padX`. They are not 2 in, to which `px-4`
    would round, because the cards' own edges set them apart.
  - The range and the pager are on the bottom line of the frame.
  - Unframed and without a bar, the cards start at the top of the box.
- **2, the grid view:** sokkel-tui's reading, with three things added (`cells.pieces.gridCard`). A
  card draws the row as the stacked card does, because a terminal app gives the table no node.

  - A line has as many cards as are at least `cardWidth` wide (12rem, 23 columns), and they share
    what is left. They are 2 columns apart (16 px), and a blank row apart at regular, none at
    compact.
  - Every card is one height: the lines of the stacked card, with each value on one line. The 16rem
    of `cardHeight` as 15 rows would be mostly blank, and one height keeps a line of cards one step.
  - A narrow card gives its names at most half its width.
  - There is no head row, no detail and no cell editing, as on the web.

  These three things are said beyond the proposal:

  - Where groups are given, a group head is a row across the grid before its cards, as on the web.
  - During a load, placeholder cards fill a line (or the view where nothing is drawn), as the web's
    grid draws them. Empty and failed are drawn as in the table.
  - The active card takes `focus-mark` in `ring` at the start of its title line, as a row does (T4).
- **3, the sort menu:** sokkel-tui's reading (`cells.pieces.sortButton`, `sortMenu`), with one
  addition. The web's sort menu also stands in the table view where rows are drawn without heads
  (`columnHeads` false), so the note says so.

  The button is a ghost `sm`. It has the arrow of the order (`arrow-up-down`, `arrow-up`,
  `arrow-down`) and the header of the sorted column or `sort`. The arrow shows the order, so it is
  kept in ASCII. An icon beside its own word is not.

  The menu is the popup of a dropdown menu, 23 columns at least (`w-48`), under the button and lined
  up with its end. `sort` is a label row. `unsorted` and the columns that sort are radio rows. While
  a column sorts, a separator, `ascending` and `descending` follow. Space or Enter chooses, the menu
  stays open, and a new column keeps the order. Escape closes the menu onto the button, and Tab
  moves on.
- **4, the view switch:** the two glyphs, not the words (`cells.pieces.viewSwitch`). `glyphs.json`
  names the icons that sokkel-ui draws (lucide `TableIcon`, `LayoutGridIcon`):

  - `table` (Nerd Font `nf-cod-table`, U+EBB7; `▤`; ASCII `=`)
  - `layout-grid` (`nf-cod-extensions`, U+EAE6, because no codicon draws a grid of squares; `⊞`;
    ASCII `#`).

  Each is an icon alone, three columns, a column apart so that each focus ring has its cells. On
  focus, `tableView` and `gridView` are in the status line, as C25 and C30 gave the panel toggle and
  the Columns button theirs. The words would make the switch thirteen columns, on a bar that also
  holds the search, the count and the sort button.

  sokkel-tui's look is kept. The view shown is on `secondary`. The web has a muted group around a
  pressed button on `background`. One row tall, this reads as neither.

  The other view is in `muted-foreground`. That is the web's quiet ink on both, not the ghost's own.
  In sixteen colors and without color, the shown view is reverse video. The `reverse` rule of
  colorDepth already gives a pressed ground this, so there is no new rule.
- **5, the bar's stops:** sokkel-tui's reading, which extends C30's (table's `cells.note`). Each
  control is a Tab stop in its order along the bar, before the one stop of the table. The order is
  the sort button, Table, Grid and the Columns button, for those that are drawn. Shift+Tab from the
  table reaches the last one. Enter or Space presses a control. Down also opens the sort menu, as
  the trigger of a dropdown does.
- **6, the date editor:** sokkel-tui's reading, with one change (`cells.pieces.dateEditor`). The
  input of the date field is bare in the cell, with the edges of the ring beside it. They are
  `critical` while what is typed does not read. The pick (`chevron-down`, as proposal c12 read the
  date field) is at the end of the cell. A date column with the size of its content keeps 2 columns
  more.

  Enter, F2 or a press opens the editor on its value. Backspace or Delete opens it empty. A typed
  character does not open it, as sokkel-ui's `table-editing` does for a date or a time. (Any other
  character, in the C29 rule, opens a text or number cell.)

  Down opens the calendar. The change is that the calendar is the popup of the date field, as the
  web's is a popover. It is not held inside the frame. It is under the cell and lined up with its
  start, over the rows, and past the frame where it must be. It is above the cell where the window
  has no room below.

  In the calendar, the arrows move the day. Enter or a press picks and saves. Escape goes back to
  the input. In the input, Enter saves and moves down, Tab saves and moves on, and Escape drops the
  edit. A date that does not read keeps the editor open, with its issue in the status line.

What sokkel-tui changes to follow:

- The view switch is only the two icons, with their names in the status line. The other view is in
  `muted-foreground`.
- The calendar is placed as a popup, and not kept inside the frame.
- Where it does not draw them yet, it draws these:
  - placeholder cards during a load in the grid
  - the `focus-mark` of the active card
  - the group heads of a grid where groups are given
  - the sort button in a table without heads.

Its renderer record moves with its next record batch. Done in the contract.

### C35. An arranged grid's tools in cells

This is from section c35 of the proposal. The anatomy of dashboard-panel names the grip, size and
remove of an arranged grid among the tools of the head. Its `cells` list `grip-vertical`. But they
did not say where the tools stand, what they draw, their keys or how a narrow head holds them.
sokkel-design has no part for the arranged grid (sokkel-ui's `DashboardArrange`,
`PanelToolsProvider`, words `dashboardArrange.*`).

**Decided** (2026-12-06), on the owner's delegation, point by point. It is written into
dashboard-panel's `cells` and `keyboard`, `glyphs.json`, the cell rules of `index.json` and
principle 17. The arranged grid stays without a part of its own. Its tools stand in the head of the
panel, and that is where the note reads them. The palette, the end drop zone and the arranging
outline wait for a renderer that draws them.

- **1, the tools:** sokkel-tui's reading, with one addition (`cells.pieces.tool`). They come after
  expand and the button of the menu, in sokkel-ui's order. Each is a three-column tool, a column
  apart:

  - the grip (`grip-vertical`, `dashboardArrange.move`)
  - the configure tool, where the app gives `onConfigure` (`settings`,
    `dashboardArrange.configure`), which the proposal left out
  - the size tool (`stretch-horizontal`, `dashboardArrange.size`)
  - remove (`x`, `dashboardArrange.remove`).

  On focus, each is named in the status line. At rest, each is in `muted-foreground`. Remove keeps
  the paint of the tool at rest. Under the pointer, it takes button's `destructive-hover` paint
  (`critical-ink` on the flat form of the critical wash), as sokkel-ui's `IconButton destructive`
  does. There are no tools in the expanded dialog.
- **2, the size glyph:** `glyphs.json` names `stretch-horizontal`. Its forms are:

  - Nerd Font `nf-cod-arrow_both` (U+EA99). No codicon draws stretched bars, and the arrow both ways
    stands for a width.
  - `⇔`, as sokkel-tui drew it. It is one cell and not an emoji. An emoji font may draw `↔`.
  - ASCII `=`, not `-`. It is the two bars of lucide's `StretchHorizontal`, but `-` reads as a minus
    beside remove.
- **3, the grip's keys:** sokkel-tui's reading. The arrows stay the keys of the grip, as on the web
  (Left and Up earlier, Right and Down later). `,` and `.` are accepted too. The C29 rule now says
  so in the cell rules of `index.json` and in principle 17. A move that a spec gives the plain
  arrows on a focused handle keeps the arrows, and `,` and `.` move it too. Thus every move by a
  place in cells answers the same two keys, and no key that the web gives is taken away.

  Enter and Space do nothing on the grip in cells. The keyboard pick-up of the web exists to carry a
  panel past others with a preview. A cell has no preview, and every arrow already moves a place.
  There is no larger step, because the web has none. The status line says `dashboardArrange.moved`
  until the next key, and focus stays on the grip.

  The `keyboard` list of the spec gets the web's keys. They are the arrows and Enter or Space on the
  grip, and the opening keys of the size tool.
- **4, the pointer:** sokkel-tui's reading (`cells.pieces.grip`). A press holds the grip on the
  hover paint of the tool. A drag carries the panel live, and it takes the place of another panel as
  it passes. Thus there is no drop line, as with the held row of the table (C30). There is no 40
  percent copy and no dashed outline, which a cell cannot draw.
- **5, the size menu:** sokkel-tui's reading (`cells.pieces.sizeMenu`), but with the widths that the
  grid offers, not six. sokkel-ui lists the spans that it is given (`dashboardArrange.spans.*`). The
  menu is the popup of a dropdown menu, with radio rows, and the panel's own width is chosen. It is
  under the tool and lined up with its end. Enter, Space or Down on the tool opens it.
- **6, a narrow head:** sokkel-tui's reading (`cells.pieces.head`). The head can be too narrow for
  one row. One row needs the sum of 15 columns (the 128 px of the title group), a column, the stale
  mark, the actions and the tools. If the room of the head less its padding is under that sum, the
  head takes two rows.

  Then the title and the subtitle keep the first row. The rest take a second row, with the stale
  mark at its start and the tools at its end. The rule is under both.

  If the head is still too narrow, tools are left out from the start. The panel's own tools (expand,
  then the button of the menu) are left out before those of the arranged grid. Thus moving, sizing
  and removing stay reachable.

What sokkel-tui changes to follow:

- the configure tool where the app gives one
- the `destructive-hover` paint of remove under the pointer
- the widths of the size menu as the grid offers them
- the ASCII `=` for the size glyph.

Its renderer record moves with its next record batch. Done in the contract.

### C33. The code editor's selection, bracket matching and find bar in cells

This is from section c33 of the proposal. code-editor had no `cells` (c12 point 4 asked for one).
sokkel-tui drew the selection, the matching bracket and the find and replace bar by its own reading.
**Decided** (2026-12-07), on the owner's delegation, point by point. It is written into
code-editor's `cells`, `keyboard`, pieces and paints, and the `colorDepth.ansi16.faintWash` of
`index.json`:

- **1, the selection:** sokkel-tui's reading (`cells.pieces.selection`). Each selected cell is on
  the flat ground of the selection and keeps its syntax ink. A selected line break is the one cell
  after the last character of its line, as a terminal editor shows it. In sixteen colors and without
  color, it is reverse video.

  The toggle is now a sixteen-color rule (`faintWash`). A mark can be drawn in reverse video on a
  line that is already reversed (the focused active line, a line mark). The mark then turns the
  reversal back. Thus its cells are drawn plain, and the mark still shows. The `focus` paint of the
  selection is gone. sokkel-ui draws the selection alike with focus or without, and the ring that
  the paint held was the bracket's.
- **2, the matching bracket:** sokkel-tui's reading, on a piece of its own. `matchingBracket` is now
  a piece with a `focus` paint, `primary/22` and a 1px `primary/50` ring, as sokkel-ui's
  `.cm-matchingBracket` draws it. Thus `code-editor.base.focus.matchingBracket` holds its flat
  ground and flat ring (`#c7deea` and `#80b5cf` in tidevann light).

  Both brackets take that ground, and are underlined in the flat color of the ring, which is the
  reading of the outline in a cell. In sixteen colors, they are in reverse video and underlined
  (`faintWash` names it). Thus a pair is different from a selection of one character. A bracket in a
  string or a comment is not a matching bracket. One with no partner is not marked, as sokkel-ui's
  editor draws no `nonmatchingBracket` paint.
- **3, the keys:** sokkel-tui's reading, in `keyboard`, which listed no selection keys before:

  - Shift with an arrow, Home, End, PageUp, PageDown, Mod+Home or Mod+End extends the selection
    (CodeMirror's standard keymap).
  - Mod+A selects everything.
  - `selectLine` is Alt+L on the web (Ctrl+L on a Mac), and Ctrl+L in cells. There, no binding is an
    Alt chord (principle 17). Thus a terminal that loses Shift with Home or End still reaches a
    selection.
  - Mod+C, Mod+X and Mod+V copy, cut and paste.

  In cells, while a selection is held, Ctrl+C copies and does not quit. The terminal's own paste
  arrives as bracketed paste, and is put in as typed.
- **4, the find bar:** sokkel-tui's reading, with three changes (`cells.pieces.searchPanel`,
  `searchField`, `searchButton`). The bar is the top rows inside the box, across the gutters, on the
  flat ground of `searchPanel`. Its pieces are a column in and a column apart, and wrap as the web's
  flex does. A rule row is under the bar in its rule. In sixteen colors, this row also separates the
  bar from the text.

  A field is a one-row control, 24 columns down to a third of the bar and at least 12, with its
  phrase as the placeholder. A switch is `checkbox-off` or `checkbox-on` and its phrase.

  The three changes are:

  - The fields and buttons of the bar have their own pieces and paints, `searchField` and
    `searchButton`, as sokkel-ui's `.cm-textfield` and `.cm-button` draw them. They do not use those
    of the outline button, whose dark ground (`input/30`) and hover (`hover`) differ from the web's
    `background` and `accent`.
  - The close is the `x` icon (`glyphs.json` has no `close`), in `muted-foreground` at the end of
    the first row. On focus, its phrase is in the status line.
  - `regexp` stays in the order of the bar. A renderer without a pattern engine leaves it out as
    drift, because the renderer lacks it, not the grid.

  Where a renderer holds one selection range, `all` is left out. sokkel-ui's editor also holds one,
  because it sets no `allowMultipleSelections`. Thus its `all` and Mod+Shift+L make the one main
  range. Finding for sokkel-ui: its bar shows an `all` button that selects one match.
- **5, the matches:** resolved, not dropped, as C27, C28 and C31 resolved their washes. sokkel-ui
  washes a match `warning/24` and the current one `warning/48`. Thus `searchMatch` is now a piece,
  `code-editor.base.rest.searchMatch` and `code-editor.base.selected.searchMatch`, with their flat
  grounds (`#f0e2c9` and `#e1c493` in tidevann light, `#3b2e18` and `#735525` dark).

  The current match differs from a selection. It is drawn on its own `selected` ground, as the web
  lays the mark over the selection that it is. The underline stays for sixteen colors only, where a
  wash takes the plain ground (`faintWash`). There, a match is underlined in warning's index. The
  current match is in reverse video and underlined, as the selection that it is.
- **6, the words:** not spec words. sokkel-ui's catalog (`messages/en.json`) has no message for the
  find bar. Its words are CodeMirror's `phrases`, which the app passes keyed by their English, with
  no message id to check. `appText.phrases` now lists them all, keyed by the phrase, so every
  renderer names them alike:

  - those of the find bar (Find, Replace, next, previous, all, match case, regexp, by word, replace,
    replace all, close)
  - those said to a screen reader (current match, on line, replaced $ matches, replaced match on
    line $)
  - those of go to line and of the fold marks.

  They become words with ids when sokkel-ui's catalog carries them.
- **7, focus:** sokkel-tui's reading, with one change. With focus in the bar, the box keeps its
  focus edge. The active line, its number and the matching bracket wait for the focus of the text.
  Escape closes the bar into the text, and keeps its query for the next Ctrl+F. In the query, Enter
  and Shift+Enter move between matches. In the replace field, Enter replaces.

  The change: Tab does not go around the bar. It goes through the controls of the bar in their
  order, and from the close into the text. The text follows the bar in the web's order. Shift+Tab
  from the query field leaves the editor backward. The line variant has no bar.

What sokkel-tui changes to follow:

- The ground and underline of the bracket pair are read from
  `code-editor.base.focus.matchingBracket` (its `flat.ground` and `flat.ring`), in place of
  `focus.selection`, which is gone.
- The matches are on the flat grounds of `searchMatch`. The current one is on its `selected` ground,
  not the selection's. The warning underline is in sixteen colors only.
- The fields and buttons of the bar are read from `searchField` and `searchButton`.
- The close is drawn as the `x` icon.
- Tab leaves the bar for the text, and does not go around it.
- `regexp` is left out as drift.

Its renderer record moves with its next record batch. Done in the contract.

### C36. The chart's other kinds in cells

This is from section c36 of the proposal. chart lists 28 kinds, and its `cells.pieces.plot` read
only lines and areas. sokkel-tui drew six more (`ChartPanel` with `ChartKind`) and sokkel-ui's
`BarGauge` by its own reading, each on the pieces of the time series (c4, c14). **Decided**
(2026-12-07), on the owner's delegation, point by point. It is written into:

- chart's `cells` (its `plot`, `series`, `tooltip` and legend notes and `cells.note`)
- chart's `hidden` state
- `glyphs.json`
- the `colorDepth.none` of `index.json`.

The points are:

- **1, bars up:** sokkel-tui's reading (`cells.pieces.plot`). A category is a band of the columns of
  the plot. A fifth is left between categories. The bars of a category are centered, and each is at
  most 3 columns (`barMaxWidth`, 28 px). Grouped series are side by side, a column apart where the
  band has the room.

  A bar goes up from the zero line in the eighths of `spark-levels`, and down below that line. Where
  the scale starts above zero, it goes up from the foot of the axis. Stacked series share the bar,
  with positives up and negatives down.
- **2, bars along:** sokkel-tui's reading. The categories are at the start in `muted-foreground`,
  right-aligned, and cut at a third of the width. The axis line goes down after them (the box's
  `down`). Each bar is a row, and grouped series are a row each. A blank row is between categories
  where there is room, and stacked series share a row.

  Value figures are under the plot at its start, middle and end. `grid-dot` goes down at the middle
  and the end. Targets and steps are `dashed-down`, and marks are `dashed-across`. `glyphs.json`
  gains `bar-levels`, the eight left blocks (`▏` to `█`). Their ASCII forms are what rounding to a
  whole cell gives (a blank under half, `#` from half), not sokkel-tui's `@`. Thus a whole bar cell
  in ASCII is `#` here and in `shades`.
- **3, a bar that starts inside a cell:** the contract says this, and it keeps eighths further than
  the proposal did (`cells.pieces.series`).

  - **Truecolor and 256 colors.** The lower part-block is in the ground below, as ink over the color
    of the bar as ground. That ground is the panel's, or the color of the lower segment. Stacked
    time series draw in the same way.
  - **Sixteen colors.** This is the change. The ground of the panel is the terminal's own, which no
    index names as an ink, but reverse video draws it. The cell is reversed with the index of the
    bar as its ink. Thus the block shows in the ground of the terminal, and the eighths stay.
  - **ASCII, and without color where one cell would hold two shades.** Ends round to whole cells. A
    stack rounds each boundary from the start of the bar, so its whole stays true.
- **4, without color:** sokkel-tui's reading, with one change, and the rule that the proposal asked
  for. `colorDepth.none` now says that the series of a chart take a shade each, by their order from
  the darkest (`glyphs.json` `shades`, `█▓▒░`, ASCII `#+:.`). A fifth series takes `█` again. Their
  legend swatches are drawn in that shade.

  The change: the first series, `█`, keeps its eighths at a free end. The reason is that a
  part-block in the default ink on the default ground needs no color. The others end on whole cells.
  Grouped bars keep their column apart.
- **5, a waterfall:** sokkel-tui's reading, with sokkel-ui's numbers. The bars are those of bars up.
  Each one goes from where the last one ended to its running total. They are 5 columns at most (the
  web's `min(40, 62% of the band)`, not `barMaxWidth`).

  Rises are `good`, falls are `critical`, and the total is `chart-2` (`tones` in
  `legend-waterfall.ts`; not the first of the spec's palette). `colors` names others for the words
  Rise, Fall and Total. `dashed-across` in `muted-foreground` joins each step to the next bar, on
  the row that holds the end of the step. The legend has Rise, Fall and Total. The words said are
  `10  Change -18, Total 18`, and a rise has its `+`, as the web's tooltip writes it.
- **6, a gauge:** sokkel-tui's reading, for every dial shape (`arc`, `ring`, `half`, `bands`,
  `needle`). It draws these rows from the top:

  - the figure in the statistic role, in the color of its step, with its unit
  - the name under it in `muted-foreground`
  - a blank row
  - the meter of the stat tile (c4), with the colors of the steps as a row of `rule` under it
  - the ends of the scale under that.

  Where the body is short, rows drop in that order. No figure is the missing glyph over an empty
  track.
- **7, a bar gauge:** the reading is sokkel-tui's, recorded in chart's `cells.note` with one number
  set. The name is cut at 11 columns (the web's 6rem), and the figure is 5 columns at least (its
  `min-w-10`). `gradient` and `basic` are both flat.

  **No `bar-gauge` part now.** sokkel-ui's `BarGauge` is a dashboard panel of its own. It is
  `ChartFrame` around a list of meters, not an ECharts kind. The staging of the chart family puts it
  in stage 2 with `GaugePanel` (Scope, the chart family, staged). There is one spec each where a
  kind adds pieces of its own.

  That stage is not specified yet. Thus a part written for the cells reading of one renderer would
  come before the web's spec. The reading waits in chart's cells. It moves into the stage-2 spec
  when that stage lands (likely its own part, as stat-panel and time-series-panel are).

  **Landed (2026-12-19):** stage 2 made it `parts/bar-gauge`, which holds the reading now. The
  readings of the gauge (6) and the heatmap (8) moved into `parts/gauge-panel` and
  `parts/heatmap-panel`.
- **8, a heatmap:** sokkel-tui's reading, with the scale of several tokens refined. Each series is a
  row. Each category is a band of columns, a column apart where the band is 3 or wider.

  - **A scale of one token** (the web's ramp from the card in seven steps): yes, in the four glyphs
    of `shades` in that token. The coverage of the glyph stands for the mix, which a cell cannot
    draw.
  - **A scale of several tokens.** On the web, it starts with the first token at 10 and 45 percent
    into the card. Then comes each token (`scaleColors` in `kinds/categories.ts`). In cells, the
    first two levels are the `░` and `▒` of the first token. Each token after that is a whole block.
    Thus not every level is a whole block.

  Without color, it uses the four shades. `showScale` is a row under the axis. A missing cell is the
  missing glyph. The words said are `08, Mon  12`. `glyphs.json` gains `shades` (`░▒▓█`, ASCII
  `.:+#`), lightest first.
- **9, a donut:** sokkel-tui's reading. It is a bar of its slices in `bar-levels`, two rows where
  there is room. The total is over it in the statistic role with the `total` word. The legend has
  the figure of each slice under it. A hidden slice leaves the bar, and the others share the bar, as
  the web's ring does.

  The change: the pie is read too, and not left out. It is the same bar without the total, which
  sokkel-ui leaves to the ring (`pie = slices(false)`).
- **10, a funnel:** sokkel-tui's reading. Every stage is in `chart-2` (or its own color from
  `colors`). The web fades each stage (`chart-2` from 80 down to 35 percent into the card,
  `stageColor`). That is a mix with no resolved paint, so a cell cannot draw it (principle 20). It
  is said with `chart.ofFirst`.
- **11, heights:** sokkel-tui's reading, in chart's `cells.note`. Lines and areas take the same
  eight-row plot as bars up.
- **12, left out:** sokkel-tui's reasons are kept, with the pie taken in (9) and step read as the
  stepped line of the time series (c14).

  - Scatter, histogram, boxplot, bullet, range, fan, stream, dual, linked and the candlestick wait
    for a later round.
  - Radar, rose, rings, sunburst, treemap, sankey and parallel are not read at the size of a panel.
  - Calendar follows the heatmap.
- **The hidden legend entry:** the web fades the whole entry (`opacity-disabled` on the button of
  the list legend). Thus chart's `hidden` state now has that fade as an effect on `legendItem`. The
  resolver gives `chart.base.hidden.legendItem` a `faded.hidden` form (`#acafb3` in tidevann light,
  `#595f67` in dark), as the faded states of other parts have one. sokkel-tui's `faint` stand-in
  goes.

  The hidden swatch is hollow, as on the web. `glyphs.json` gains `swatch-hollow` (`□`, ASCII `o`),
  in the faded ink. It shows the state without color and in ASCII, where a struck name cannot. The
  `means` of the state said 60 percent. It is `disabled-opacity`, 0.5.

What sokkel-tui changes to follow:

- `bar_levels` and `shades` are read from `glyphs.json` (`bar-levels`, `shades`). The ASCII bar cell
  is `#` with ends rounded, not `@`.
- A hidden legend entry is in the `faded.hidden` ink of `chart.base.hidden.legendItem`, with the
  `swatch-hollow` glyph.
- In sixteen colors, the part-cell is in reverse video, and does not round.
- Without color, the eighths of the first series are kept at a free end.
- The bars of a waterfall are at most 5 columns, and its total is in `chart-2`.
- A heatmap of several tokens has the two shades of the first token.
- The pie is the bar of the donut without the total.

Its renderer record moves with its next record batch. Done in the contract.

### C37. The composer's drop, dictation and video dialog in cells

This is from section c37 of the proposal. composer's `cells` held only the mention list.
sokkel-tui's record said "Not yet: dictation, the drop overlay and the video dialog". A terminal has
no drag over it, no microphone and no video of its own. **Decided** (2026-12-07), on the owner's
delegation, point by point. It is written into composer's `cells` (its note and the `attach`,
`dictate`, `dictationStrip`, `failure`, `fileChip`, `videoChip` and `audioChip` pieces), its words
and `glyphs.json`:

- **1, the drop is a paste of paths:** sokkel-tui's reading, as message-composer's cells already say
  (c21). With `onAttach`, a paste of nothing but paths to files that exist is the drop, wherever
  focus is in the composer. It is never typed. If any word is not such a path, the paste stays text.
  `accept` is read by the name, because a terminal gives a path and no type. From the same paste,
  the taken files go to `onAttach` and the rest go to `onRefuse`.
- **2, no over state and no overlay:** sokkel-tui's reading. A terminal reports no drag over it, so
  the `over` state and `dropOverlay` are not drawn. `drop` belongs in the tip of attach. While
  attach has focus, the status line says the name of attach and then `drop`
  (`Attach files  Drop files to attach them`). It must be somewhere: a drop that a reader cannot
  learn of is a feature lost, and attach is where files come in.
- **3, dictation is the app's:** sokkel-tui's reading, with one change. The app records, changes
  speech into text and gives the state. The composer draws the state, takes its keys and puts the
  text in at the caret, as `insertTranscript` does.

  These are as proposed:

  - the microphone, and its check while it listens
  - its faded stop while it transcribes (still a Tab stop, principle 13)
  - the cancel in the place of attach
  - the strip and the failure rows
  - the Escape, after that of the mention list.

  The change: the level is in `primary`, as the web's bars during listening (`BarVisualizer`), not
  `foreground`. The words heard are in `muted-foreground`, as the web's.

  **`dictation.refused`:** the word is sokkel-ui's (`composerDictation.refused` in its catalog,
  "Allow it for this site to dictate."). Every renderer reads that catalog (principle 24). Thus the
  contract does not change the word, and allows no renderer a phrase of its own. It was a finding
  for sokkel-ui (Findings that need a call): word it for any renderer.

  **Resolved** in sokkel-ui: "The microphone is not allowed. Allow it to dictate." The contract
  carries this from its pin.
- **4, the video:** sokkel-tui's reading. It is the row of a file with `play` before its name, one
  stop as every file is. Enter and Space play it, and Delete and Backspace remove it. When it plays,
  it is parts/dialog at `lg`, titled by the file and closed by `close`. Its 16:9 body (C10) is on
  `terminal`, and the app gets that body for the video and its controls (principle 21).

  **The word:** no media player is a part of the contract (Scope). But the composer already names
  its chip with the video player's own message, `videoPlayer.play` (sokkel-ui's chip says
  `${play} ${name}`). Thus composer's words gain `player.play`, Play, keyed by that id. A word that
  a part takes from another part keeps the id of that part (principle 24). There is no
  `video-player` part now. sokkel-ui's `VideoPlayer` and `AudioPlayer` and sokkel-egui's
  `VideoPlayer` are a family of their own, noted in Scope.

  **The glyphs:** `glyphs.json` gains `play` (nf-cod-play, `►`, ASCII `>`; not `▶`, which an emoji
  font may draw). It also gains `mic` (nf-cod-mic, sokkel-tui's own `⌽`, ASCII `m`, c16 item 8),
  which the microphone draws. The struck microphone and the other call glyphs of c16 item 8 stay
  open.
- **5, audio:** the row of a plain file, with no waveform. Its duration (m:ss) is its detail where
  it has none.

  The web's waveform is not a picture of the recording. It is the scrubber of the player. It is
  filled to where the sound has reached, and a press on it seeks the sound. The sound is the app's,
  so a renderer in cells has nothing to fill or seek. A waveform drawn there would be a control that
  does nothing.

  clip-timeline's `spark-levels` waveform is the content of a clip on a track, which a cell can
  show. This one is a player's.

What sokkel-tui changes to follow:

- The level is drawn in `primary`, and the words heard in `muted-foreground`.
- `mic` and `play` are read from `glyphs.json`, and not drawn by hand.
- The refused failure says the catalog's `composerDictation.refused` (or the app's own), with no
  phrase of sokkel-tui's.
- The row of a recording is a file's, with its duration and no waveform.

Its renderer record and drift move with its next record batch. Done in the contract.

### C38. The camera wall's asleep wake and facts in cells

This is from section c38 of the proposal. camera-wall's `cells` ended "the asleep state, its wake
and the facts are not yet read for cells". But the resolved file holds their paints: `wake` at rest,
hover and focus, and `fact`, each with a flat form over `terminal`. sokkel-tui drew both by its own
reading.

**Decided** (2026-12-07), on the owner's delegation, point by point. It is written into
camera-wall's `cells` (its pieces `wake`, `fact`, `enlarge` and `picture`) and `keyboard`, and
`glyphs.json`. No paint changes, because every form named is resolved already.

- **1, the asleep picture:** sokkel-tui's reading (`cells.pieces.picture`). The poster or last frame
  is the app's like any other picture, and is left to the app with the rest. Its dimming to 60
  percent is the app's too. A renderer in cells lays no opacity over cells that another draws, and
  mixes nothing (principle 20). The dot of the state chip is `terminal-faint`, as offline's is.
- **2, the wake:** sokkel-tui's reading for its place and look (`cells.pieces.wake`). It is one row
  in the middle of the picture cells, clear of the row of the chips and the row of the name. It has
  a pad column, `moon`, a column, the words cut with an ellipsis, and a pad column. It is at most
  nine tenths of the tile, on `wake`'s flat ground.

  It does not read as mere text where that matters. Over the app's picture, the row is a band of
  `terminal` across it, which is the ground of the button. With no picture drawn, the web's own
  button also cannot be seen against the tile (`terminal/75` over `terminal`). Thus the cells read
  as the web does.

  Under the pointer, the wake is not left as it resolves. `wake`'s hover (`terminal/90`) and rest
  both flatten to `terminal`, and the tile has no darker ground. Thus a cell cannot show the web's
  darkening. The wake under the pointer takes the tile's own hover flat ground
  (`camera-wall.base.hover.tile`'s flat form, `terminal-foreground` at 5 percent over `terminal`).
  This is the one lift toward the ink that a cell can show, and the button of the tile already takes
  it. In sixteen colors and without color, it is reverse video, as the tile's hover is by
  `faintWash`.

  This is a cells reading of a paint that exists, as C10 drew the span at its hover form, and not a
  new key. The washes of C27, C28 and C31 had no opaque form at all. The forms of the wake are
  resolved, and are only the same. On the web, over a poster, the darker hover is still the spec.
- **3, the moon alone:** `terminal-faint`, as proposed, not a resolved form. `terminal-foreground`
  at 60 percent has no resolved form, and offline's `video-off` at 50 is read as `terminal-faint`
  already. `terminal-faint` is also the ink of the asleep dot, so the asleep tile is quiet in one
  ink. A new piece for one cell of a lone mark is not worth the key.
- **4, enlarge after the wake:** yes, its own Tab stop after the wake, as the web's is
  (`cells.pieces.enlarge`). Under a wake, sokkel-ui leaves out the tile's own button. But on a tile
  that draws the app's picture, it keeps the `IconButton`, and its DOM puts it after the wake. One
  stop per tile cannot hold both. Enter on the wake wakes, so only the pointer could reach enlarge.

  The focus of enlarge is the ring beside its three columns in the flat ring of the button (T4), or
  reverse video without color. `enlarge`'s words are in the status line. A tile without the app's
  picture keeps the wake as its one stop. The wake itself is sokkel-tui's reading: a stop whether or
  not the wall has `onFocusChange`, with the ring of the tile left off. The `keyboard` of the spec
  now says so, with Enter on the wake.
- **5, the moon:** `glyphs.json` names `moon` among the glyphs, not the icons: `☾` (U+263E, one
  cell, no emoji form) and ASCII `z`, sokkel-tui's own. It has no Nerd Font form. The icons are
  codicons (`vendor/nerd-fonts.json`), and no codicon draws a moon. The closed eye
  (`nf-cod-eye_closed`) reads as hidden, not asleep. For the same reason, `video-off` has none.
- **6, the facts:** sokkel-tui's reading as the `fact` piece of the note. They are chips after the
  name on the foot row. The name keeps its width, and the facts are right-aligned in what is left.
  Only whole chips are drawn, and the last one goes first. Their spacing separates them, because
  `fact` flattens to the name row's own `terminal`.
- **7, a fact's icon:** not named from `glyphs.json`. The web's icon is a node that the app gives.
  The facts are the app's own and open-ended (battery, signal, how far behind live, whatever else a
  camera reports). If the contract named three, they would read as a closed set that the part does
  not have.

  The icon stays the app's glyph, measured, one cell, and is left out where none is given. An app
  that wants the contract's forms names any `glyphs.json` icon (`clock` is there), and its renderer
  draws it in the set of the reader. The status line says the label under the pointer, as the web's
  title shows on hover.

What sokkel-tui changes to follow:

- The wake under the pointer is not drawn the same as at rest. It is on the hover flat ground of the
  tile (reverse video in sixteen colors).
- enlarge is a Tab stop of its own after the wake, on a tile that draws the app's picture.
- `moon` is read from `glyphs.json`, not its own.

Its renderer record moves with its next record batch. sokkel-egui draws in pixels, and draws the
wake and facts already. This cells reading asks nothing of it. Done in the contract.

### C39. The kiosk in cells

This is from section c39 of the proposal. patterns/kiosk (preview) had no `cells` note. sokkel-tui
drew the frame by its own reading and asked for that reading as the note. **Decided** (2026-12-07),
on the owner's delegation, point by point. It is written into kiosk's `cells` (its pieces `frame`,
`head`, `actions`, `clock`, `figures`, `stage`, `aside` and `foot`) and `keyboard`. There are no
paint changes and no new glyphs.

The `cells.sizes` of the schema are keyed by the `sizes` of the spec. Thus the wide and stacked
paddings are those of the frame piece (2 columns from md), and its note gives the stacked column.
The page of the shell gives its two insets in the same way.

- **1, the breakpoint:** sokkel-tui's reading. The room's 768 is md's 90 columns. It is measured on
  the frame's own width, not the window's, as the web's container query is. From 90 columns, the
  aside stands beside the stage and the side padding is 2 columns (16). Below that, everything
  stacks and the padding is 1 column (12).

  Down, the padding and the gaps are a blank row at regular and none at compact, wide or not. The
  reason is that 12 and 16 are both one row by the cell rules.
- **2, the head:** sokkel-tui's reading, with one detail settled. The head is one row, in this
  order:

  - the mark, at the columns that the app gives it, and then a column
  - the title in the page-title role, cut with the ellipsis, which takes the room left
  - the actions and the clock, each a column after what is before it.

  The 4 of the actions rounds up to the column that a focus ring stands in. If the ends do not fit
  when the title gets no room, they go onto a second row. There is no blank row before that row (4
  is under 12). The order in which they go is the web's flex wrap, with the last item first. Thus
  the clock goes alone, then the actions go with it. Both are from the start of the second row, a
  column apart (sokkel-egui's parked frame does the same).
- **3, the clock's size:** it stays one row. A renderer may not draw it larger. Block figures over
  several rows are not taken up, for four reasons:

  - A cell has one size (`cells.rules`). The reader's terminal sets how large text is. A terminal on
    a wall gets a larger font for its distance, which makes every piece larger together. On the web,
    the statistic role is large beside a page title that is large too. Figures of three or five rows
    would make only the clock larger, out of the proportion of the frame.
  - A terminal has few rows. Point 6 leaves the stage 8 rows in an 80 by 24 window. A five-row clock
    would take the row of the head and four of those, or force the head to wrap.
  - Neither `glyphs.json` nor the cell rules have block figures. A set of them would be a typeface
    of the contract's own for one piece. It would have ten figures, a colon and a space, in Unicode
    and ASCII, at a stated height.
  - The clock is app text that the reader may select or that a screen reader may read. Figures drawn
    from blocks are neither.

  Thus from md, the clock is the statistic role (bold). Below md, text.page at 500 is the page role
  (plain), as proposal c11 reads the number of a plain stat. Its weight and its place at the end of
  the head make it stand out.
- **4, counters per row:** sokkel-tui's reading. The 144 is 17 columns, and the 12 is one. There are
  as many equal columns as fit, at most as many as there are counters, and one column where the room
  is narrower. Each row is filled to its ends, and its tiles are as tall as the tallest of the row.
  Rows are a blank row apart at regular. There are four in a row at 80 columns, six from 111, and
  ten at 200.
- **5, the aside's width:** sokkel-tui's reading: 30, 38 and 46 columns. The aside is 2 columns
  after the stage and as tall as it. It scrolls by itself, with the scroller in its last column.
  When stacked, it is under the stage at the rows that it asks for. What a status wall shows in it
  is the status wall's own layout.
- **6, the stage's least rows:** 8, as sokkel-tui keeps. The 288 is 17 rows. That is more than an 80
  by 24 terminal has with a head, counters and a strip. The 8 is a third of 24, enough for the
  outline of a map or a short list. The frame scrolls down under it, and does not make it smaller.
- **7, scrolling:** the keys go into the `keyboard` of the pattern for every renderer, not only for
  cells. Nobody points at a wall, and the web already has the keys. The frame is a scroll container
  (`overflow-y-auto`), and the browser moves the scroller nearest the focus with PageUp, PageDown,
  Home and End. It does so wherever the focused element does not take them, and it moves the aside
  while focus is inside it.

  The keyboard list now says so, where the focused stop does not take the key:

  - While the focus is in the aside beside the stage, the keys scroll the aside.
  - Otherwise, they scroll the frame.
  - While the frame fits its room, they scroll the aside beside the stage. This is sokkel-tui's
    reading for that case, where the web's keys would reach the document instead.

  The keys never scroll sideways. In cells, the scroller is in the last column of the room, and the
  content is a column narrower, as in a scroll view.
- **8, the rest:** sokkel-tui's reading, as the pattern says:

  - The frame is on `background` in `foreground`.
  - The actions are the app's buttons, as a rule icon buttons, quiet in `muted-foreground` until the
    pointer is over them. Their names are in the status line while they have focus.
  - Tab goes through the actions, then the stage, the aside and the foot, in the order in which the
    app names its stops.
  - The foot is the rows that the app asks for, and never becomes smaller.
  - The label is not said, because a terminal has no reader to say it to.

  On a wall, the place of the frame is the full screen of the shell. The page then has no inset from
  the edges of the content, because the frame pads itself.

What sokkel-tui changes to follow: while the focus is in the aside beside the stage, PageUp,
PageDown, Home and End scroll the aside. Today, its `Kiosk::handle` gives them to the frame first,
and to the aside only while the frame fits. Thus the app tells it where the focus is. Its head
already wraps in the web's order. It draws the rest as the note now stands.

What sokkel-egui changes to follow: its parked frame takes PageUp, PageDown, Home and End where the
focused widget does not. The reason is that egui's `ScrollArea` has no paging keys of its own. While
the focus is in the aside beside the stage, they scroll the aside, and otherwise the frame. Its
clock, breakpoint and stage height are in pixels and do not change.

sokkel-ui scrolls by the browser's own keys while the focus is in the frame. With nothing focused,
or with the frame fitting and the aside taller, the browser sends them to the document. This is a
gap for its next round.

No renderer record moves here. Each moves with its next record batch. Done in the contract.

### T1. The sixteen-color paints

The `ansi-*` tokens say what each of the sixteen indices looks like in a sokkel terminal. They do
not say which index the paint of a part takes when a renderer has only sixteen colors. There, the
terminal's own theme decides what the indices look like, so the nearest by color has no meaning.

- **a.** A role map. Grounds and inks take the terminal's defaults. `critical` and `destructive` are
  red, `warning` is yellow, and `good` and succeeded are green. `primary`, `ring` and the accent are
  blue, and `muted-foreground` and `faint` are bright black. Hover, selection and the active row are
  reverse video.
- **b.** The nearest of the sixteen `ansi-*` colors of the current theme, by OKLab, for each paint.
- **c.** No sixteen-color mode: below 256 colors, draw as with no color.

**Recommendation: a**, written as a `colorDepth.ansi16.paints` map from token to index. Then the
meaning of a part stays the same in any terminal theme, and agrees with what principle 22 asks
without color. Option b looks right only in a terminal whose palette is sokkel's.

**Decided a** by the owner (2026-11-17). The `colorDepth.ansi16.paints` of `index.json` maps each
color token that a paint names to one of these:

- `default` (the terminal's own)
- `reverse` (hover, the accent, a selection, the active row)
- an `ansi-*` index:
  - critical and destructive red
  - warning yellow
  - good green
  - info, primary and the ring blue
  - the quiet inks and edges bright black
  - the kind colors by hue.

A token that the map leaves out takes `default`. This is written into principle 22. `check.py` holds
the map to colors and indices. Done.

### T2. The scrim in cells

This is about what is under a dialog, a drawer or the palette, in cells. The scrim (`scrim`,
`shade/10` under a dialog) covers cells of any color. These may be the app's own run-time colors, so
the result cannot be resolved ahead of time.

- **a.** The colors of each cell are flattened under the scrim at run time, sRGB source-over as a
  browser composites. This is the one blend that a renderer is allowed, an exception written into
  principle 20.
- **b.** The faint attribute on every cell under the layer.
- **c.** Every cell under the layer is drawn in two resolved colors, the scrim flattened over
  `background` and `faint` over that. The glyphs are kept.

**Recommendation: a** in truecolor and 256 colors. The blend is a single known operation that the
resolver already does (the `flat` of the paints), and the web draws exactly that. **c** in sixteen
colors and with no color, where there is nothing to blend. Option b is ruled out: faint varies by
terminal, which is the reason that disabled inks became `faded`.

**Decided** by the owner (2026-11-17), as recommended:

- In truecolor and 256 colors, each cell under the layer is flattened under the scrim at run time,
  sRGB source-over. This is the one blend that principle 20 allows.
- In sixteen colors and with no color, every cell under it is drawn in two fixed colors. They are
  `ansi-bright-black` ink on the default ground, and plain without color.

This is written into principles 20 and 22 and the `colorDepth.underLayer` of `index.json`. The cells
notes of the overlays no longer wait on it. Done.

### T3. An edge on a one-row control

A button or the control of a field is one row in cells (principle 21). This leaves no room for an
edge above and below. An outline button then looks like a ghost button, and only the ground of a
field sets it apart.

- **a.** Brackets in the flat color of the edge at the ends, `[` and `]`, inside the padding.
- **b.** One-eighth blocks (`▏`, `▕`) at the ends in the color of the edge, brackets in ASCII.
- **c.** No edge in cells, only the ground.

**Decided b** by the owner (2026-11-17): the one-eighth blocks at the ends in the flat color of the
edge, inside the padding. The ground keeps its width. In ASCII, they are `[` and `]`.

This is written into principle 21, the cell rules of `index.json`, and `glyphs.json` as `edge-start`
and `edge-end`. The cells of the one-row parts name them. Done.

### T4. Keyboard focus in cells

There is no room outside a cell for the focus outline. The spike marks a focused row with a bar at
its start.

- **a.** The `focus-mark` glyph in `ring` at the start column of the piece, with the paints of the
  piece unchanged. Reverse video where a piece has no start column of its own (a button in a row).
- **b.** Reverse video always.

**Decided** by the owner (2026-11-17), refining a:

- **A one-row control** (a button, the control of a field, the trigger of a select). When focused,
  it draws a bar (`┃`; `>` and `<` in ASCII) in `ring` in the cell beside each end, outside its
  width. The bar is in the one-column gap that the parts' cells keep between controls, as
  `focus-ring-offset` keeps the outline off the box. It stays visible where the ring and the ground
  are one color (tidevann dark's default button). Without color, the control is in reverse video.
- **A row of a table or a list.** It takes `focus-mark` in `ring` at its start. Thus a focused row
  and a selected row stay different.

This is written into principle 21, the cell rules of `index.json`, and `glyphs.json` as
`focus-ring-start` and `focus-ring-end`. Done.

### T5. One name for the egui renderer

**Done** (owner, 2026-11-17). The egui renderer is `sokkel-egui` everywhere, and its repository is
`github.com/winterop-com/sokkel-egui`. `sources`, `rendererSpecific` and `drift` take `sokkel-egui`
as `renderers` does, and the schema does too. `index.json` no longer notes a second name. A renderer
that reads those keys takes the new name with its next contract pin.

## Scope: what the contract does not cover yet

sokkel-ui changed or added these on 2026-11-17, and none of them is a part that the contract
specifies. Each is noted here, and is not specified in passing. The owner decides when each family
enters the contract.

| What landed | Where it would go | Question |
|---|---|---|
| `CountryLayer` (maps): countries filled by a value per ISO 3166-1 alpha-3 code; `MapView`'s `export` control, `fallbackBasemap` and `handle`; `Basemap`'s `geometry` | No map part was specified on that date. The contract now has the parts over a map, such as `parts/map-area` and `parts/map-search`. It does not have the parts in the first column | Should the maps add-on enter the contract, and when? A `map-view` part with its controls, words and basemap fallback would be first, and the layers after |
| `NetworkGraph`'s `layout="force"`, `GraphCanvas`'s `onNodeDrag` | No graph part is specified | Same question for the graph add-on |
| A chart spec's `statuses` | **Decided:** charts enter the contract (owner, 2026-11-17). `parts/chart` covers `statuses` | Done. The rest of the family is staged below |
| `CheckboxField`'s `dot` and `quiet` | **Decided** (decision 16): parts of their own. They are `parts/checkbox-field` (with `CheckboxList` and the bare box) and `parts/switch-field` (with the bare switch). The frame of `text-field` does not grow, and `board-item-panel`'s steps name `parts/checkbox-field` | Done |
| `TimeRangePicker`'s `times` and `clock`; its `min`, `max` and `maxDays`, with `RangePreset`'s `days`. (2026-12-19: the calendar offers no day outside them, or further from a first day than `maxDays` reach. A preset that reaches back further is turned off. The longest span is said as `timeRange.longest`) | **Specified:** `parts/time-range-picker`, with the time range of the dashboard (charts, stage 3 below). `parts/date-field` holds the calendar that it opens | Done |
| `CodeEditor`'s `onFollowLink`, `activeLine: 'always'` and required-key snippets | `parts/code-editor` (stable) | Done |
| `Chip` (its tones, hues, sizes, toggles, removal and menu), with `StatusChip`, `FilterChip` and `TagChips` | **Specified:** `parts/chip`. `FilterChip` and `FilterBar` are `parts/filter-chip` and `parts/filter-bar` (C31) | Done |
| `Tree`'s `openOnChoose`; `TrackList`'s `href` and windowing | None of these is specified | Leave them out until an egui or terminal app needs one? |
| `Markdown`'s `live` and `highlight` | **Decided:** specified in `parts/markdown-view` with the rest of the markdown view | Done |
| The media players: sokkel-ui's `VideoPlayer` and `AudioPlayer` (`components/media`), sokkel-egui's `VideoPlayer` | No part is specified. composer names the chip of a video with `videoPlayer.play` (C37), and passes the rest through `words.player` | Should the media players enter the contract as parts of their own (their controls, words and captions), and when? |
| The terminal add-on (`packages/terminal`), with `TerminalView` and `Terminal`. `TerminalView` is a full xterm.js terminal. It sends keys and paste through `onData`, and takes output through the `write` of its handle (`readOnly` for a view). The connection is the app's. `Terminal` is commands and what they wrote after a prompt, streamed, with copy and clear in a title bar (`terminal.*` words, `exited` a message). Both paint from the tokens of the theme, the terminal face and the sixteen `ansi-*` colors (`colorDepth.ansi16`) | No part is specified. It is an engine add-on on xterm.js, as the maps are on MapLibre. Its words are in the catalog (principle 24) and its colors are tokens, so a renderer reads those already | Should it enter the contract as a part of its own (its frame, toolbar, words and states), and when? A terminal renderer is a terminal already and draws none of it |

### Parts sokkel-ui has, specified

sokkel-egui built some parts before they had a spec. All of them are specified now, as they are in
sokkel-ui 11f3a2b:

- `group-label`, `unfoldable`, `choice-list`
- `badge` (with `kind`)
- `stat` (with size `lg`)
- `description-list` (with `columns`)
- `api-link`, `issue-count`, `server-menu`, `item-card` and `sortable-grid`.

Each has egui's state in its `renderers` and `drift`. `Badge`, `Stat` and `DescriptionList` had no
spec of their own to extend, so each is a part. `EntryGrid` is no part. sokkel-ui draws it as
`parts/table` grouped, banded and editable, and the table spec now names `editing` and `cellFocus`.

### The chart family, staged

The owner decided on 2026-11-17 that charts enter the contract, specified as they are in sokkel-ui
(`packages/charts`, `docs/charts.md`). The first stage is in. It is what egui builds first, and what
every later stage is based on.

| Stage | Parts | State |
|---|---|---|
| 1 | `chart` (the look that every kind shares: axes, grid, the series palette and `statuses`, the tooltip, the legend, the missing dash), `dashboard-panel` (the frame: head, tools and menu, states), `stat-panel` (with thresholds and the target meter), `time-series-panel` (series, fills, threshold lines and `ThresholdLegend`) | Specified, stable |
| 2 | The kinds that egui needs next, one spec each where a kind adds pieces of its own: `gauge-panel` (`GaugePanel` and the gauge kind's five dials), `bar-gauge` (`BarGauge`), `heatmap-panel` (`HeatmapPanel` and the heatmap kind's cells and scale). Bar, line and area add no pieces, so their options are in `chart` (`stack`, `stacks`, `horizontal`, `gap`, `quiet`, `baseline`, `fill`, `smooth`, `fit`, `dashed`) | Specified, stable |
| 3 | The dashboard around the panels: `dashboard-grid` (`DashboardGrid`), `dashboard-row` (`DashboardRow`), `dashboard-arrange` (`DashboardArrange` and its edit mode, `useDashboardEdit` and `DashboardEditActions`), `variables-bar` (`VariablesBar`), `time-range-picker` (`TimeRangePicker` with its presets and limits), `refresh-control` (`RefreshControl`, `useRefresh`) | Specified, stable |
| 4 | The other kinds and panels: donut, pie, scatter, histogram, boxplot, waterfall, funnel, bullet, radar (`RadarPanel`), rose, rings, dual (`ComboPanel`), treemap, sunburst, sankey, calendar, parallel, stream, step, range, fan, linked; `ChartPanel`'s data view and export, `ChartGrid`, `ScoreTable`, `BarPanel` | To come |

Each stage is specified as sokkel-ui draws it, with its stories as specimens. egui and the terminal
record their states as they build.

Stage 3 is in (2026-12-19), as sokkel-ui 9f4ff04 draws it, with its stories in `specimens.json`. The
grid has a part of its own, so its widths are said once. A span reads the grid's own width. It is
wide from 896 px and tablet-wide from 672 (Tailwind's `@4xl` and `@2xl` containers), which in cells
are 107 and 80 columns. The cells note of dashboard-panel had read them as 1024 px (122 columns) and
640 px (76). It now points to the grid's note, and sokkel-tui's reading is drift on
`parts/dashboard-grid`.

The JSON of each part gives its state in each renderer. sokkel-gpui has built all of stage 3.
sokkel-egui (archived) has built all of it except a part of the range picker. sokkel-tui has built the
grid, the row, the variables bar, the range picker and the refresh control, and the arranged tools in
part.

Its proposals c123 to c125 and c130 to c133 give the forms of these parts in cells. In the contract,
only the grid has a `cells` reading. A message id may now hold a hyphen after its first dot
(`dashboardArrange.spans.two-thirds`), because the catalogs key the spans by their names.

The terminal read the kinds of stages 2 and 4 that a cell can hold before their specs (C36). The
readings of stage 2 are now in the `cells` of the gauge, bar gauge and heatmap panels. Those of
stage 4 stay in chart's `cells`.

## Tokens the specs ask for

**Landed in sokkel-ui 0.25.0:** the control heights per size, `density.control-xs`,
`density.control-sm`, `density.control` and `density.control-lg`. They are 24/28/32/36 at regular
and one step smaller at compact. Every control reads them, and they resolve in
`tokens.resolved.json`.

**Decided and adopted in sokkel-ui 0.28.0** (2026-11-14). Each is defined in sokkel-ui's
`tokens.json`, used there in place of the literal, and named by the specs:

| Token | Value |
|---|---|
| Focus ring | `focus-ring-width` 2 and `focus-ring-offset` 2; the invalid ring `invalid-ring` (`critical` at 20 percent in light, 40 in dark) and `invalid-ring-width` 3 |
| Disabled | `disabled-opacity` 0.5 |
| Motion | `motion-fast` 100 ms, `motion-base` 200 ms, `motion-ease` ease-out (Tailwind's curve, 0, 0, 0.2, 1). All of them stop when motion is reduced |
| Busy release | `busy-release` 5000 ms: how long a busy palette or dialog stays before it offers Stop waiting (F23, as refined). It is not motion, so it never stops |
| Layers | `layer-drawer` 40, `layer-dialog` 50, `layer-popover` 60, `layer-toast` 70, so a popup opened in a dialog shows over it |
| Elevation | Structured: each `elevation-*` is layers of x, y, blur, spread and color (`elevations` in the resolved file). `elevation-dialog` is added, and is `elevation-pop` until a theme sets its own |
| Inks | `page-title-ink` and `section-head-ink` fall back to `foreground`, so the `a\|b` fallback is gone from the grammar |
| Breakpoints | `breakpoint-md` 768 and `breakpoint-lg` 1024, the values Tailwind's `md` and `lg` use |
| Scroll bar | `scrollbar-width` 10, on a solid track whose room is kept |

**Asked by sokkel-tui, landed in sokkel-ui #659:** `ansi-black` to `ansi-bright-white`, the sixteen
ANSI colors that `TerminalView` gives xterm. They are defined in `tokens.json`. The terminal add-on
reads them in place of its own map (`colorDepth.ansi16`).

**Later:** a named spacing scale (until then, the specs keep exact part spacings), and the state
mixes (`secondary-hover`, `row-critical`, `row-warning`). The mixes are resolved as paints until a
theme needs them.

**CSS-only, by design:** `density.page-inset` and `scrollbar`. The first is a `cqi` clamp, and egui
takes its wide and narrow ends by the width of the content. The second is the colors of the
browser's own scroll bars.

## What does not fit egui's immediate mode

| Web | egui | In the specs |
|---|---|---|
| Styling from context (`:has()`, `in-data-[slot=...]`, `aria-expanded`) | Every one must be passed | Rule 2: explicit options (`iconPlace`, `inGroup`, `opensMenu`, `inRow`, `inSection`) |
| A part sized by its content in a wrapping row | Wraps only before a child of known size | Rule 3: fixed heights and width rules |
| `:focus-visible` | Focus is focus. For keyboard-only focus, the renderer must track the last input kind, a key or a pointer, and draw the ring only after a key | Rule 4: `on: keyboard` or `any` per focus state. Specimens reach focus by Tab |
| A disabled button that is still focusable, its reason on focus | Disabled widgets are not focusable, and tooltips show on hover | `Sense::focusable_noninteractive` (sokkel-egui does this now), and the tooltip shown on focus |
| A scroller whose bar keeps its room | Bars float over the content unless the scroll style is solid | The shell gives the bar of the content `scrollbar-width` (10) and a solid track |
| How long a new page's heading is waited for before focus moves (3 s) | Its own frame timing | Renderer-specific (`Shell`'s `routeKey`). It is not in the contract |
| Transitions, `animate-pulse`, spinners | Explicit animation, and a repaint each frame | Durations are `motion-fast` and `motion-base` on `motion-ease`. Specimens run with motion stopped |
| Media queries and container queries | Only the available rect | Breakpoints as px (rule 5). The table stacks by its own width, which egui knows. The page inset takes its two ends |
| A route (`#/settings`), Back, deep links | No URL | A route is app state with a back stack. settings-open keeps the page under it |
| An inert page under a dialog, focus returned on close | `Modal` blocks input. The widget must return the focus | The shell spec lists Escape order and focus return |
| Hover known at once | Hover comes from the rects of the last frame, one frame behind | Specimen runners run frames until the board settles |
| Fonts | Applied a frame after they are set | Handled in egui. Runners skip the first frame |
| A 16px text input on a phone (zoom guard) | No such zoom | Web-only, listed as renderer-specific |
| Accessible names from the DOM | AccessKit from `WidgetInfo` | Specimen targets are role and name, so custom-painted parts (table rows) must report theirs |
