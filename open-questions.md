# Open questions

These are the decisions the owner needs to make, each with options and a recommendation. Then
findings that need a call, the questions sokkel-tui's proposal leaves open, what sokkel-ui has that
the contract does not cover yet, the tokens the specs ask for, and what does not fit egui's
immediate mode.

## Decisions

Decided by the owner on 2026-11-14 (`sokkel-egui/docs/proposals/open-questions-decided.md`, D1 to
D10). Each says what was decided and where it stands.

### 1. Where `tokens.json` lives: specs now, tokens at 1.0

Decided **b**. `tokens.json` stays in sokkel-ui until 1.0. sokkel-design reads it at the commit
`sokkel-ui.json` pins, and `check.py` fails a spec that names a token that version lacks, and a
resolved file made from another commit. Done.

### 2. The resolver: in sokkel-design, in TypeScript

Decided **a**, the TypeScript kept. `scripts/resolve.ts` (with `resolve-tokens.ts` and `paints.ts`)
writes `tokens/tokens.resolved.json`, the tokens and the paints, here. `verify-colors` runs in this
repository's CI (`.github/workflows/contract.yaml`) against the pinned sokkel-ui's generated CSS,
the paints and elevations included. Done; sokkel-egui takes the resolved file from here next.

### 3. Versioning: one release train

Decided **a** before 1.0: `index.json`'s `version` is the sokkel-ui release the contract ships in
(0.28.0), and egui states the sokkel-ui version whose contract it meets. Revisit at 1.0. Done.
Revised by the owner on 2026-12-17, from 0.43.0: the contract and every renderer share the minor,
the contract tagged first and each renderer's `x.y.0` the same day; patch versions are each
repository's own; a breaking change anywhere moves the train (README, "Versions and status").

### 4. Parts: one contract version, a status, a changelog

Decided **a**: no version per part. Each part and pattern says its status, `stable` or `preview` for
a part new in its round whose looks may still move (README, "Status"), and `CHANGELOG.md` has a line
for each change. Done.

### 5. Patterns: the shell now

Decided: the shell now, other patterns when an egui app needs them. Recorded in the README and
`patterns/shell.md`. The prompt followed once sokkel-ui had one (`patterns/prompt.md`, c6).

### 6. How a new app starts the same way on each target

Decided: one app shape as data is the plan (places, route ids, settings sections, commands,
shortcuts, words, appearance keys), with starters in each renderer's `examples/`. Its schema and
fixtures come when a second app is ported, sokkel-ui's tasks example the first to read it. No web
pages inside an egui app, and no scaffolder yet. A plan, recorded in the README; nothing is built.

### 7. What egui must have before an egui app follows the shell

Decided: the listed minimum is the gate, behavior and accessibility included. `patterns/shell.md`
("Before an egui app follows the shell") lists it. egui's work.

### 8. Specimens

Decided: an egui story copies the data of the sokkel-ui story at its path, the 500-run tables
included, and the pairs are a CI artifact until the format settles. egui's work.

### 9. Words as templates

Decided: sokkel-ui keeps its words as functions, and its parts test samples them. A spec's
`samples` say what a word says at zero, one and many and with each value it interpolates, and
`check.py` fails a templated or counted word without them. Done in sokkel-ui.

### 10. Paints

Decided: every color and ring a spec paints is drawn from the resolved paints, with a check that
fails local mixing on those paths; sizes stay in `sizes`; colors an app supplies at run time stay
free. Recorded as principle 20. sokkel-ui needed nothing: its parts test reads every spec paint
from the class that draws it, mixes included. The check that fails mixing in egui is egui's work.

### 11. What a native renderer may do its own way (2026-12-17)

Decided by the owner: where a proposal asks the contract to let a native renderer do what its
platform forces, or what does not change what a reader sees or can do, the spec allows it in the
part's text and the drift goes; where it would let a renderer show or do less for a reader (what a
screen reader hears, a keyboard stop, a word or a state), it stays drift and the part stays partial.
Where a proposal asks the spec to follow sokkel-ui's shipped code, the spec follows the code unless
the code is plainly wrong. Recorded as principle 25. Applied to sokkel-egui's proposals f30 to f87
and sokkel-tui's c114 (CHANGELOG, contract 0.43.0). The other questions settled with them:

- A pasted one-time code drops its separators (spaces, the hyphen, the dashes, the minus sign)
  rather than being refused (sokkel-ui changed; sokkel-egui and sokkel-tui drop spaces alone, drift).
- Money: the contract carries no locale data. It names a currency and its minor units by ISO 4217,
  and each renderer writes a sum with its own locale library (f7, c64). Where a sum stands, its ink
  and text are as sokkel-ui draws them (f8).
- A countdown's `start`, `end` and `now` are instants, a new option type (f15).
- The schema form's issue mark beside a control with no mark of its own is a button and a keyboard
  stop, as sokkel-ui's IssueMark is.
- A schema's pattern is an ECMAScript regular expression; a renderer that cannot read one shows the
  `unchecked` banner and does not send the form (c82).
- No window width class in index.json (c77): sokkel-ui reads the window by a media query and
  sokkel-egui by the window's width, so only a cell renderer, which never sees the window, is handed
  one by its app; `breakpoint-md` already names the line. Revisit if a second renderer needs it
  handed.
- The chart's blurred state covers the marks a kind draws itself, at 25 percent (sokkel-ui changed).
- A deck's presenter notes are at `text.base` (the code's), the reason in deck's anatomy.
- A steps slide's current step reaches a screen reader (`aria-current="step"` on the web).

### 12. The second round under decision 11 (2026-12-18)

Delegated by the owner and decided by decision 11's rule: sokkel-tui's proposals c96 (item 4), c101,
c115 and c116, sokkel-egui's f28, f88 and f89, the chart's calendar in cells, and two records the
last round left open.

- **c96, item 4: accepted.** The contract ships the JSON Schema 2020-12 meta-schema as
  `vendor/json-schema-2020-12.json`, sokkel-ui's `JSON_SCHEMA_2020_12` written out by `resolve.ts`
  from the pinned commit and held by `--check`, so every renderer's code editor checks a schema
  against the same copy (`THIRD_PARTY_NOTICES.md`, BSD 3-Clause). sokkel-tui's copy is the same.
  sokkel-egui's editor checks nothing for the dialect where the app answers none, which the spec
  already asked: its code editor is partial.
- **c101: accepted.** The zoom of linked and the candlestick is in cells a slider of two thumbs under
  the last panel, each end a Tab stop, the arrows moving it a category, PageUp and PageDown the
  window whole by its width, Home and End to the axis's ends, the pointer where the terminal reports
  it; the status line says the window. The web binds no key to its zoom; in cells the keys are its
  way. The window stays the app's (`parts/chart`'s cells note).
- **The chart's calendar in cells: settled.** A heatmap of days in `shades` in `colors.value`'s token:
  one month a wall calendar (a day four columns, its date then two of its shade), more months their
  weeks across (a day two columns, one where they do not fit), the names of weekdays and months from
  the renderer's locale library, the day under the pointer said.
- **c115: accepted** as recommended. A toned zone's and cone's wash is a variant per tone (friend,
  hostile, neutral, unknown, pending, primary), resolved with its flat form over `card`, as C28
  settled picture zones'; a cone is one wash, its nearest band's, whatever `bands`; glows, the
  selected zone's halo, a link's casing and the sweep's glow are not drawn in cells and a layer
  without them is built (principle 21); widths are light and heavy box lines; the flow is comets of
  two cells on the app's clock; opacity draws the layer whole above 0 and not at 0. A color the app
  gives lays no wash. sokkel-tui's `Link`, `Zone` and `Cone` gain fields for it (the primary tone,
  `colors`, `group`, the flow's `rate`), a change that breaks code building them field by field:
  the release that carries it moves the train to the next minor (decision 3). No release now.
- **c116: the column accepted, the glyph not.** The sentence title stands in the entries' icon
  column, the caps title's column in cells too; the parenthetical is gone. The fold button's state
  said by a chevron glyph gives a reader a symbol, not a state, so the status line says what Enter
  does in words, `foldingRail.unfold` (Unfold) or `foldingRail.fold` (Fold), from the catalog; until
  sokkel-tui says them its rail is partial.
- **f28: settled, spec text only.** Without `recent`, the emoji picker keeps them where its platform
  keeps an app's state between runs: the browser's storage, or a native toolkit's persisted store
  (egui's persisted memory, saved where the app turns on eframe's persistence), never a temporary
  one; a renderer with nowhere to keep them (a terminal) leaves them to the app. sokkel-egui's drift
  (temporary data) stands.
- **f88: accepted.** The loading and failed states are where the scene stands, the engine's on the
  web or the app's where the engine is compiled in. The failed word names the view rather than the
  engine (`The 3D view could not be loaded.`, as `map.failed` names the map): in sokkel-ui's catalog
  as of b1dce7c, and the contract's from the pin there on.
- **f89: accepted.** The rotate tool's view ring (`viewRing`, `warning/25`, as the web's
  `activeTransparent`) and its free ring (`freeRing`, `muted-foreground`) are named pieces with
  paints. The web's free ring is three.js's own gray, which `setColors` does not reach: a gray
  outline a reader sees the same, said in rendererSpecific.
- **parts/section, sokkel-egui: partial.** The section is no region labelled by its heading for a
  screen reader: a reader gets less, so the drift keeps the part partial.
- **parts/steps-slide, sokkel-tui: partial.** In a deck the deck's status line says the step
  (`Step 2 of 4`), the terminal's form of the mark; a slide given its own step outside a deck offers
  no words for it.

### 13. The third round under decision 11 (2026-12-18)

Delegated by the owner and decided by decision 11's rule: sokkel-egui's proposals f90 to f93 and
sokkel-tui's c117.

- **f90: accepted.** Both are what egui's library and platform force, and a reader sees and does
  the same. A docked tab's drag is egui_dock's, which starts only on a move: the hold still gates it
  (a move sooner drags nothing) and the tab lifts with the finger's first move after it
  (`states.dragging`). A remembered layout follows the app's own windows, a native app's form of
  the browser's other tabs; two running copies of a native app share it through what the toolkit
  saves, each reading it at its next start, eframe telling no other process of a change
  (`options.id`). sokkel-egui's dock-layout is built.
- **f91: accepted.** A renderer with no diagram engine draws a mermaid fence as its source, a code
  block with its copy and no toggle or expand, as decision 11 allowed math as its source (f62):
  the reader gets the diagram's words and can copy them, and a renderer of the contract does not
  carry a diagram engine. sokkel-tui already draws it so.
- **f92: accepted.** A part whose marker stands in a sentence is drawn under that sentence's block,
  12 below it, where a renderer cannot set a widget among a line's words (an egui galley holds
  glyphs only, as with an image in a sentence, f63): the part is drawn and reached, in another
  place. sokkel-tui draws no part from a marker in a sentence, which gives a reader less: drift, its
  markdown-view partial.
- **f93: accepted in part.** Beyond markdown's own looks, HTML is the browser's layout, which a
  native renderer does not have, so an element markdown has no look for (sup, sub, ins, q, details
  open, dl, div, span) is its words, a block element's a block of their own. An element markdown
  does have a look for is drawn in it, since leaving it as words gives a reader less: besides the
  looks egui draws, `br` a line break (markdown's hard break, not a space), `blockquote` a quote,
  `pre` a code block, `table` a table, an `input` checkbox a task's box and `mark` highlighted.
  sokkel-egui's markdown-view stays partial on those. A script and a style are dropped with their
  content in every renderer: sokkel-ui's sanitizer strips a script's content only (GitHub's schema
  in rehype-sanitize), so a style's rules are drawn as words, which is plainly not text for a
  reader; sokkel-ui's markdown-view is partial until it strips style too. sokkel-tui drops every
  tag and keeps every word, a script's included: partial.
- **c117: accepted.** A terminal has no floating box, so with no foot the status line stands over
  the content's foot rows (the rule row at regular, then its row) only while it has something to
  say: a focused control's tip, a disabled control's reason, a field's issues, a key sequence's
  note while it waits, what a move said. It stands over the page and under the panel's sheet, the
  drawer and the dialogs; the page keeps its rows and its place, and the rows come back when there
  is nothing to say. Written in principle 23 and patterns/shell's cells note. sokkel-tui's shell
  stays built.

### 14. The fourth round under decision 11 (2026-12-19)

Delegated by the owner and decided by decision 11's rule: the drift entries sokkel-tui and
sokkel-egui had left that a renderer's platform may explain, each read against the part's spec and
the renderer's code on its main (sokkel-tui e996bdf, sokkel-egui cc609fb), with sokkel-tui's
proposals c13 (item 4), c25 (item 3) and c41 (item 7) behind three of them.

- **patterns/kiosk, scale (sokkel-tui, c41 item 7): accepted.** A cell's size is the reader's
  terminal's font, which the renderer cannot set, so `room` is drawn as `page`, every piece in the
  same cells; a wall's terminal takes a larger font for its distance, as the clock's cells note
  already says. The cells note said so since c41; `options.scale` now says it too, and the drift
  entry goes. sokkel-tui takes `KioskScale::Room` and draws it as `Page`.
- **patterns/shell, the sheet (sokkel-tui, c25 item 3): accepted.** Below lg the sheet the panel
  toggle raises stands in the content's rows, under the top bar and the banner and down to the
  status line, the window's width less 6 columns from its end, the top bar's row under the scrim
  with the toggle over its end. sokkel-ui's sheet runs the window's full height with the toggle
  over its head's end, which keeps 48 for it; in cells the reader sees the same panel, head and
  toggle, in the same corner, and reaches them by the same keys, the head's columns going to its
  tabs (side-panel's cells already keep 1 column at the head's end over the page), and the sheet the
  strip raises stands under the top bar on the web too. The panel's content has the top bar's rows
  fewer and scrolls through them; nothing in it is left out. Written in the shell's cells note; its
  drift entry goes.
- **parts/task-card, pending's chip (sokkel-tui, c13 item 4): drift kept, the paint to add.** A
  terminal mixes nothing (principle 20), but the resolver can: the contract resolves no chip paint
  for a status's wash outside the five tones, so pending wears the neutral chip, whose ground and
  ink differ from `status-pending/15` and `status-pending-ink` in the dark schemes. The platform
  does not force that, and a reader sees another color than the web's, so it stays drift. The
  contract should resolve a status chip's paint for every status in `index.json`'s `statuses`
  (sokkel-ui's `StatusChip` washes each at 15 percent in its ink), laid flat over `card` as the
  chip's tones are. Open then: whether those paints are chip variants per status or a status chip's
  own pieces, and their names; settled below.
- **parts/coverage-layer, the sweep (sokkel-egui): accepted.** egui's painter has no shading per
  pixel, so the glow behind the beam is worked at a mesh's vertices, every 2 degrees and 6 rings,
  and blended between them, the leading edge keeping its own vertices so it stays sharp: the glow a
  reader sees fades as the web's. Written in the sweep's anatomy and rendererSpecific.
- **parts/zone-layer, the glow (sokkel-egui): accepted.** egui has no blur, so the glow is nine
  faint lines from 18 to 2 wide along the edge moved outward, strongest along its middle, its steps
  faintly visible: a soft line round the zone in its tone, as the web's. Written in the glow's
  anatomy and rendererSpecific.
- **parts/map-compass, the map that does not turn (sokkel-egui): accepted.** walkers, the map
  engine, draws north up and has no rotation, so sokkel-egui makes no map with `rotate`; the spec
  already keeps the needle up and a press at north for such a map. The engine forces it, and the
  compass shows and does what the spec gives a map that does not turn. Written in the summary and
  rendererSpecific.
- **parts/track-card, the thumbnail (sokkel-egui): accepted.** egui clips only to rectangles, so
  the picture's corners are rounded by painting the ground beneath over them (card, the hover wash
  under the pointer, the parent's ground unframed): the same rounded picture. sokkel-ui's thumbnail
  given as an address is a picture with no words, so a screen reader hears nothing less.
- **parts/track-card, the detail (sokkel-egui): accepted.** The detail is a string drawn in the
  detail's look (`text.help`, `muted-foreground`, tabular figures): the one quiet line sokkel-ui
  draws its node as, so a reader sees and hears the same words.
- **parts/call-bar, the tray's focus (sokkel-egui): drift kept.** Opened by a press, the tray
  leaves the focus where it was rather than on its first reaction, so that no ring is drawn. egui
  does not force that: sokkel-egui's own `focus_visible` draws a ring only after a key, as the web's
  `:focus-visible` does, so the first reaction can take the focus on a press and wear no ring. A
  reader who opens the tray by a press and goes on with the arrows starts nowhere where the web's
  starts on the first reaction, which reaches it with less. Opened from the keys or by a screen
  reader's action, the focus goes to the first reaction already.
- **parts/call-stage, presses on the overlay (sokkel-egui): accepted.** An egui ui has no
  pointer-events-none, so the overlay holds only what senses no press, pictures and words, and a
  press still reaches the tile under it; what the reader sees and can do is unchanged. Written in
  the overlay's anatomy and rendererSpecific.
- **parts/departure-board, tabular figures (sokkel-egui): accepted.** Principle 3 already allows a
  renderer that cannot pick a face's tabular figures to draw its own; sokkel-egui does better, each
  digit in a slot as wide as the widest. The entry was stale; it goes, and rendererSpecific says it.
- **parts/departure-board, a row said as one (sokkel-egui): accepted.** Each row is one list item
  named by its words joined by commas, in the words and order sokkel-ui's row reads, so a screen
  reader hears the same departure. Written in the row's anatomy and rendererSpecific; there was no
  drift entry.
- **parts/track-layer, clusters gathered on the screen (sokkel-egui): drift kept.** Not in this
  round: gathering on the screen in the order given, and fitting the map to a cluster's tracks at
  once, gives other clusters and another move than the web's supercluster and its eased expansion
  zoom. A port of the web's clustering is the renderer's to do; the entry stands.

Principle 25's allowances name the accepted ones. sokkel-tui has no drift left on the kiosk and the
shell, nor sokkel-egui on coverage-layer, zone-layer, map-compass, track-card, call-stage and
departure-board; sokkel-tui's task-card entry and sokkel-egui's call-bar and track-layer entries
stand. Every renderer state stays as it was (each of these parts is built).

**Follow-up, the status chip's paints (2026-12-19).** They are chip variants, named as the hues
are: by the color they wear. A status whose color is one of the chip's tones (good, critical,
warning, info, neutral) wears that tone's variant, whose paints `StatusChip` shares already; each
run color has its own, `status-succeeded` to `status-completed-with-errors` (the `status-*` token's
name), at rest only, its wash at 15 percent behind its ink, skipped a dashed edge at 50, as
`StatusChip`'s `CHIP` draws them in both schemes. They resolve with every chip's paint, flat over
`background` and over the chip's `alsoStandsOn` (`card` among them), so a terminal reads
`chip.status-pending.rest.container`'s `flatOn.card` and mixes nothing. `index.json`'s `statuses`
names each color's variant in a new `chip` field, and `check.py` fails one that does not resolve. A
status chip is never removed, so the chip's new `variantsWithout` keeps the remove button's paints
off these variants. Chip variants rather than pieces of a part of its own: open questions'
scope table already counts `StatusChip` as specified by `parts/chip`, and both other renderers draw
a status chip with their chip. The contrast check found three of them under 4.5:1 in tray's light
scheme (`status-pending-ink` 3.68, `status-completed-with-errors-ink` 3.71, `status-waiting-ink`
4.48 on their wash); sokkel-ui moved those inks a step darker (#1157) and the contract pins it. No
new token. sokkel-tui draws them as of ebfa6e0 (its PR 129), its task card's pending chip in
`status-pending`'s own wash, so task-card's drift entry goes and c13 item 4 is answered; sokkel-egui
reads them as of 43beebd (its PR 139) in place of its own mix.

### 15. The fifth round under decision 11 (2026-12-19)

Delegated by the owner and decided by decision 11's rule: the drift entries sokkel-egui had left
that its platform or its API may explain, each read against the part's spec and sokkel-egui's code
on its main (ef28444), with sokkel-egui's proposal f2 behind one of them.

- **parts/alert-ticker, the system's reduced motion (sokkel-egui): drift kept.** egui and winit
  report no reduced-motion setting, so `Motion::System` moves as `Motion::On` does and only the
  app's `Motion::Off` holds the slide and stills the pulse. The system does have the setting, and
  the renderer can read it where egui does not; a reader who asked their system for less motion
  gets it on the web and not here unless they ask the app too, which is less. What closes it:
  sokkel-egui reads the system's setting for `Motion::System` (macOS's
  `accessibilityDisplayShouldReduceMotion`, Windows' client area animation setting, GNOME's
  `enable-animations`, the browser's `prefers-reduced-motion` on wasm) once, where `still` and the style's
  `animation_time` are set, so every part that stills under reduced motion follows it, not only the
  ticker. The entry stands on the ticker as the record for them all.
- **parts/freshness, the shared clock (sokkel-egui): accepted.** Without `now` each mark reads the
  system clock as it is drawn and asks for a pass after its own tick; egui joins the asks into one
  repaint and draws every mark in it, so the marks change on the same frame, as the web's one timer
  per period has them. The reads are microseconds apart within the pass, and the words change only
  at whole seconds and minutes, so what a reader sees is the same. Written in `options.now` and
  rendererSpecific.
- **parts/repeat-field, a value of days (sokkel-egui): accepted.** Only the Rust API's types
  differ: `RepeatRule` holds its last day and the first as days and its interval as a whole number
  (1 for every one), and `repeat_days` gives the days a rule falls on, the app putting its first
  start's time of day on them. The field, its choices and its line are the same. Written in
  `options.value` and rendererSpecific.
- **parts/task-card, times and text (sokkel-egui): accepted.** `startedAt`, `endedAt` and `now` are
  instants, the option type decision 11 gave the countdown (f15), which egui holds as milliseconds.
  The title and each end's name are text: on the web a node could hold a link, but the spec names
  no control in them (Tab reaches the actions alone), so a reader sees and hears the same words, as
  decision 14 took the track card's detail as text. Written in the options and rendererSpecific.
- **parts/tooltip, the finger hit area (sokkel-egui, f2): accepted.** The spec already made the hit
  area the trigger's own, given by the part that draws it, as f2 asked. What was left is a trigger
  the app draws itself: sokkel-ui's `TooltipTrigger` gives an element the app hands it the area,
  but an egui tooltip is laid on a `Response` after its trigger was drawn and sensed and cannot
  widen it, which immediate mode forces. Every trigger the library draws takes a finger itself, so
  the app's own control takes one as they do. Written in the trigger's anatomy; f2 is answered.
- **patterns/kiosk, figures as stats (sokkel-egui): accepted.** `figures` takes the stats
  themselves and lays them out in the anatomy's columns; the spec already asks for a row of stats,
  the tiles drawn are the same, and what is not a stat goes on the stage, the aside or the foot.
  Written in `options.figures` and rendererSpecific.
- **parts/filter-bar, a date typed as text (sokkel-egui): drift kept.** The web's editor is the
  browser's date input, which offers a calendar to pick a day from as well as typing; sokkel-egui's
  is a text input taking `YYYY-MM-DD`. The value is the same, but a reader with a pointer gets no
  calendar, which is less, and egui does not force it: the library's own `DateField`
  (parts/date-field) types the same `YYYY-MM-DD` with its calendar beside it, Alt and the down
  arrow opening it. What closes it: the editor draws a date's value, and a between's From and To,
  with `DateField`, reading the filter's text as a `Day` and writing it back as `YYYY-MM-DD`, with
  today from the system clock or an option for the bar's app.

Principle 25's allowances name the accepted ones. sokkel-egui has no drift left on freshness,
repeat-field, task-card, tooltip and the kiosk; its alert-ticker and filter-bar entries stand.
Every renderer state stays as it was (each of these parts is built).

**Follow-up, both closed (2026-12-19).** sokkel-egui did what closes each. As of 4b5ff68 (its PR
144) `install` reads the system's reduced-motion setting for `Motion::System` (macOS's
`accessibilityDisplayShouldReduceMotion`, Windows' client area animations, GNOME's
`enable-animations` as best it can, the browser's `prefers-reduced-motion` on wasm) where it sets
egui's animation time, when first installed and at most every five seconds after, so every part
that holds still with motion off holds still when the system asks for less; the records that say
how a part stills (alert-ticker, comparison-slide, coverage-layer, departure-board, freshness,
link-layer, lower-third, map-follow, markdown-view, scene-canvas, status-line, status-wall,
steps-slide, task-card, toast, track-layer) say so as of it. As of 47cc88d (its PR 145) the filter
bar's editor draws a date's value, and a between's From and To, with a bare `DateField` and its
calendar, the filter's text read as a day and written back as `YYYY-MM-DD`, today from the system
clock or `FilterBar::today`. Both drift entries are removed; neither part has drift left.

**Follow-up, f46 (2026-12-19).** sokkel-egui's proposal f46 asks the same of the dropdown menu's
trigger as f2 of the tooltip's, read against sokkel-egui's main (7ad17d7). For a trigger the app
draws itself, f2's ruling holds: `DropdownMenu` is shown for a `Response` already sensed and cannot
widen it, which immediate mode forces, and sokkel-ui's `DropdownMenuTrigger` gives one to any
element; accepted, written in the trigger's anatomy. But f46's ground, that the library's triggers
take a finger themselves, held only for `Button` and `IconButton`: the triggers its parts drew by
hand (the board card's, item card's and stat panel's menus, the table's card, list and row actions,
the tree's and the rail's actions, the reaction bar's add button, the video player's quality) were
20 to 32 across with no finger on a phone, where the web's `DropdownMenuTrigger` gives each one.
egui does not force that and a reader with a finger gets less, so it was drift; it closes when
every one of them is sensed with a finger square on a phone. Built as of 8bca380 (its PR 149):
`finger_hit` senses each with a finger square centered on it below 768, keeping its drawn size,
and is public so an app's own trigger takes one the same way; the popup stands by the trigger's
drawn rect, not a wider hit area. No drift entry is left; f46 is answered.

### 16. Checkbox and switch fields: parts of their own (2026-12-19)

Approved by the owner for this round, the scope table's question decided as recommended:
`CheckboxField` and `SwitchField` are each a part of their own, `parts/checkbox-field` and
`parts/switch-field`, and `parts/text-field`'s frame does not grow.

- **Not text-field's frame.** sokkel-ui draws neither through `Field`. Each is one row that is all
  label, the control beside the words rather than under a label row, with no help line under the
  control, no issue mark and no required mark; `CheckboxField`'s `dot` is a kind color before the
  label, not the required mark, and its `description` and `SwitchField`'s `explain` are not the
  frame's help. Growing the frame would give every renderer of text-field two layouts it does not
  draw, and specifying them as sokkel-ui draws them would not fit it.
- **Two parts, not one.** They share only the row that is all label. The box leads and the switch
  ends the row; a description under the label against a help mark beside it; `tone`, `dot`,
  `quiet`, `indeterminate` and a reason said in a tooltip with the box still a stop, against `note`
  and a reason said on a line with the switch disabled. One part would be a set of pieces each drawn
  for one of them. As every other field family is (number-field, date-field, yes-no-field), each is
  named by its component, which `renderers.py` reads, and both other renderers already name their
  switch field `SwitchField`.
- **The bare control is the part's piece.** The box (sokkel-ui's `Checkbox` and the field's
  `PlainCheckbox`, one look) and the track and thumb (`Switch`, at md and sm) are specified once,
  with their invalid state, focus and hit area, and the parts that draw one bare name it from there:
  board-item-panel's steps, component-section's box (it named yes-no-field's, which has none),
  and the table's, tree's and schema form's in time.
- **One fix in sokkel-ui.** `SwitchField`'s help mark set no focus style, so keyboard focus drew the
  browser's outline in `ring/50`, as FilterChip's did (C31). It now wears the focus outline every
  control wears (sokkel-ui #1163, eb1edd1), and the spec gives it so; nothing else differed.

Specified as sokkel-ui draws them, stable, with their stories as specimens, and sokkel-ui's parts
test holds both. sokkel-egui is partial on both: its `Checkbox` with `field()` lacks the
description, the critical tone, the kind dot, quiet unchecked and the reason, and its
`SwitchField` the note and the reason, its help mark no Tab stop, its switch said as a checkbox.
sokkel-tui draws no checkbox field (missing) and its `SwitchField` as its proposal c46 read it,
partial where it cuts the label and the reason to one row and quiets a shut field's label. Neither
renderer is building them now; the drift says what is left.

### 17. Which native renderer is built, and the web's parts without a spec (2026-12-25)

Decided by the owner as recommended:

- **sokkel-egui is frozen.** sokkel-gpui is the native renderer that is built. sokkel-egui stays as it
  is: its states in the specs keep saying what it draws, a new spec records it as it stands, and
  nothing new is built there until the owner opens it again.
- **The 24 entries of sokkel-ui without a spec wait for a use.** No example app uses them (a terminal,
  a permission table, sign-up pages, a carousel and the like). One gets its spec, and its part in
  sokkel-gpui, when an app needs it.

## Findings that need a call

These were found while writing the specs. Nothing was changed.

| Where | Finding | Question |
|---|---|---|
| sokkel-ui `DataTable` | In the table view no key sorted; the head buttons were not tab stops | **Decided:** sorting by keys. Up from the first row enters the head row, Left and Right choose a sortable head, Enter or Space turns its order (ascending, descending, as given), Down returns to the rows; the table keeps one tab stop. Done in sokkel-ui (`parts/table`) |
| sokkel-ui `Rail` | Its expanded and collapsed entries had no focus ring of their own, the home link and the strip's entries a 2px `ring/50` ring, the collapse control a 2px `ring` outline 2 off | **Decided:** one keyboard focus look for the frame's controls, the button's own: a 2px `ring` outline 2 off, on keyboard focus only. Done in sokkel-ui for the rail, the top bar, the panel toggle and the account control (`patterns/shell`) |
| sokkel-ui `Shell` top bar | The menu button had no hover ink and no focus ring of its own | **Decided:** it looks like the rail's collapse control: `hover` ground and `foreground` ink under the pointer, the frame's focus look, a finger square below 768. Done in sokkel-ui (`parts/top-bar`) |
| sokkel-ui `StatusLine` | It drew only the strip's contents; `Shell` drew the strip, and the `Patterns/Status line` story rebuilt it by hand | **Decided:** `StatusLine` owns its strip (`spacing-shell-foot` tall, `page-foot-ground`, a 1px `page-foot-line` rule over it, 12 across); `Shell` gives it the room and draws no strip of its own. Done in sokkel-ui, the story drawing the part alone (`parts/status-line`) |
| sokkel-ui `TopBar` | The palette's button stands before the screen's actions, which end the bar; egui puts the palette's button last | **Decided:** actions last: the search, the trail, the palette's button, then the screen's actions, 12 between those groups and 6 between actions. sokkel-ui already drew it so, and sokkel-egui follows as of dfb6079 (`parts/top-bar`) |
| sokkel-ui `Shell` | Its doc comment said the rail's head and the top bar share one rule, though the head draws none | **Decided:** no rule under the rail's head, in the frame or the drawer. Done in sokkel-ui: `Shell`'s doc comment is corrected (`parts/rail`) |
| sokkel-ui `PageHeader` | It drew `trail` over the title inside a `Shell` too unless `trailInTop` was set, against principle 8 | **Decided:** inside a `Shell` the page header draws no trail (`trailInTop` by default); outside one it keeps it. Done in sokkel-ui (`parts/page-header`) |
| sokkel-ui `PageState` | With `frame={false}` a warning kept its `warning/8` wash, where egui drew none | **Decided:** unframed means no ground and no edge, in every tone. Done in sokkel-ui (`parts/page-state`) |
| sokkel-ui `Section` | The boxed head's title is `text.head`, the table head's size, weight and tracking, but not its case | **Decided:** a section's boxed head keeps its title's own case, so it can hold names such as job names. sokkel-ui already drew it so (`parts/section`) |
| sokkel-ui `PageHeader`, `Section` | A count beside a title was drawn two ways: the page header's in the body face, a section's in the code face | **Decided:** one look in both heads: `text.help`, the body face, tabular figures, `muted-foreground`, 8 after the title; the code face is for codes. Done in sokkel-ui, for every pane head's `meta` (`parts/page-header`, `parts/section`) |
| sokkel-ui `Select` | A list padded its rows only inside a `SelectGroup` (4 all round), so `SelectField`'s and the theme select's rows stood flush with the list's edge, where a menu's stand 4 in; egui pads 4 | **Decided:** every select list pads its rows 4, in a group or not; a group has no pad of its own. Done in sokkel-ui (`parts/select`) |
| sokkel-ui `Select`, `DropdownMenu` | A list's and a menu's rows were 30 tall at both densities, while the select's trigger follows `density.control` | **Decided:** a one-line select or menu row is `density.control` tall (32, 28 compact), a finger tall below 768. Done in sokkel-ui, the context menu's, menu bar's, combobox's and account menu's rows too (`parts/select`, `parts/dropdown-menu`) |
| sokkel-ui `Select` | An option's icon stood 8 before its label in the list and 6 in the trigger; a theme's swatch 8 in both | **Decided:** 8 between a lead (an icon or a swatch) and its label, in the trigger and the list. Done in sokkel-ui (`parts/select`) |
| sokkel-ui `ThemePicker` | A theme's swatch was the theme picker's own lead, not an option of `Select` or `SelectField`; egui's `Select` takes `swatches` | **Decided:** a swatch is a general option lead of `SelectField` (`swatch`), drawn by the theme picker's part (`ThemeSwatch`). Done in sokkel-ui (`parts/select`) |
| sokkel-ui tooltip | Two looks: the inverted primitive, and the rail's collapsed entries and `SwitchField`'s reason on `popover` with `elevation-pop` (8 by 4, no arrow) | **Decided:** one tooltip, the inverted one: `foreground` ground, `background` ink, 12 by 6, `radius-md`, a 10 arrow, no edge or shadow. Done in sokkel-ui, the rail's and `SwitchField`'s moved to it (`parts/tooltip`, `parts/rail`) |
| sokkel-ui tooltip | A tooltip waited Base UI's 600 ms unless a `TooltipProvider` set 0; `Shell` holds no provider; egui waits 0.5 s | **Decided:** 500 ms under the pointer, the primitive's own default, with or without a provider; at once on keyboard focus. Done in sokkel-ui (`parts/tooltip`) |
| sokkel-ui tooltip | The box stood 4 from its trigger, where the 10 arrow reaches about 5 out past the box's edge; sokkel-egui moved its gap to 6 in c82bd69 so the arrow fits | **Decided** by the owner (2026-12-05): 6 between the trigger and the box (`sideOffset`, `layout.gap`). Done in sokkel-ui; sokkel-egui follows as of c82bd69, its drift entry gone (`parts/tooltip`) |
| sokkel-ui `Select`, `DropdownMenu` | The popups wore Tailwind's `shadow-md` (a submenu `shadow-lg`) and a `foreground/10` ring, while `AccountMenu`'s and `NavBar`'s menus restyled the popup with a `border-strong` edge and `elevation-pop` | **Decided:** every popup wears `popover` and `popover-foreground`, `radius-surface`, a 1px `border-strong` edge and `elevation-pop`, no Tailwind shadow and no look of its own. Done in sokkel-ui (`lib/popup`), for the select list, the menus and submenus, the account and NavBar menus, and the combobox, popover and hover card besides (`parts/select`, `parts/dropdown-menu`, `parts/text-field`) |
| sokkel-ui `DialogShell`, `SettingsDialog` | A dialog became a full-screen sheet below 640, while the frame's phone line is 768; from 640 to 767 a dialog was a box | **Decided:** one line, 768: below it a dialog is a full-screen sheet and settings a list of sections to go into; a ConfirmDialog stays a box sized to its words. Done in sokkel-ui (`parts/dialog`, `parts/settings-dialog`, `patterns/shell`) |
| sokkel-ui dialogs | The backdrop blurred what was under it (`backdrop-blur-xs`), which egui cannot draw | **Decided:** no blur; every renderer draws the same backdrop, the dim alone. Done in sokkel-ui, the `rendererSpecific` entry gone (`parts/dialog`) |
| sokkel-ui dialogs | A dialog wore no shadow, only a 1px `foreground/10` ring; egui put `elevation-pop`'s shadow under its dialogs | **Decided:** a boxed dialog, the settings dialog and the palette wear `elevation-dialog` and a 1px `border-strong` edge; a full-screen sheet has neither. Done in sokkel-ui (`parts/dialog`, `parts/settings-dialog`, `parts/command-palette`) |
| sokkel-ui `CommandPalette` | The active row was washed `muted` in `foreground`, while the menus' and the select's wear `accent` in `accent-foreground` | **Decided:** one highlight for every list of choices: `accent` ground, `accent-foreground` for its icon, label and meta. Done in sokkel-ui, the top bar's search, the async select, the filter lists and the mentions too (`parts/command-palette`) |
| sokkel-ui `CommandPalette` | The palette and a select stopped at their ends, a menu wrapped | **Decided:** every list of choices stops at its first and last row; Home and End reach them. Done in sokkel-ui: the menus no longer wrap, nor do the top bar's search and the mentions (`parts/dropdown-menu`, `parts/command-palette`) |
| sokkel-ui `CommandPalette` | cmdk's Ctrl+N, Ctrl+J, Ctrl+P and Ctrl+K moved the active row, Ctrl+K being the palette's key too | **Decided:** cmdk's vim keys are off; Mod+K toggles the palette, in a `Shell` or not, `usePaletteShortcut` included. Done in sokkel-ui (`parts/command-palette`) |
| sokkel-ui `CommandPalette` | While a command's promise was pending, Escape and a press outside closed the palette and its settling was let go | **Decided**, as the owner refined it: a palette whose command is running holds open (Escape, a press outside, its Close and Mod+K included); after `busy-release` (5000 ms, a token, and `busyRelease` on the part) a Stop waiting row appears and Escape closes again, letting the command go unheard, nothing cancelled. A busy dialog confirm releases the same way: Escape and Cancel, saying Stop waiting, come back, the confirm busy until the work settles. Done in sokkel-ui (`parts/command-palette`, `parts/dialog`) |
| sokkel-ui `CommandPalette` | A one-line row's `meta` was `muted-foreground`, a two-line row's `faint` | **Decided:** a meta is `muted-foreground` on one line or two, `accent-foreground` on the active row; a status tone stays. Done in sokkel-ui (`parts/command-palette`) |
| sokkel-ui `CallBar` | Under the pointer a muted microphone or a camera turned off keeps its `critical/25` wash but its icon turns `foreground`: the ghost button's hover ink stands over the off ink, which has no hover form | **Decided:** the critical ink holds under the pointer. Done in sokkel-ui (`parts/call-bar`, `off+hover`) |
| sokkel-ui `BoardChecklist` | The checklist's heading is built as its title, a space and done/total (`Checklist 2/4`), not as a word of its own, so an app cannot translate or reorder the count | **Decided:** the heading is a word said as a function, `title(done, total)`, "Checklist 2/4" by default, sampled. Done in sokkel-ui (`parts/board-item-panel`) |
| sokkel-ui `CheckboxField` | A disabled checkbox's row fades to a literal 60 percent (`has-disabled:opacity-60`), its box to `disabled-opacity` (0.5) | **Decided:** the row fades once at `disabled-opacity`, its box with it. Done in sokkel-ui (`parts/board-item-panel`, `readOnly`) |
| sokkel-ui `DescriptionList` | A fact with no value is drawn as a hyphen, `-`, where principle 10 and `glyphs.json` name the dash, `—` | **Decided:** the dash, `—`. Done in sokkel-ui, in `DescriptionList` and the charts that drew a hyphen (a data table's cell, the gauge, `BarGauge`, the dual and parallel tooltips, `ChartLegend`) (`parts/detail-pane`) |
| sokkel-ui `Letter`, `BoardItemPanel`, `BoardChecklist` | Their words objects were module-private, where every other part exports its `*_WORDS` | **Done** in this round, as every other part does: exported as `LETTER_WORDS`, `BOARD_ITEM_PANEL_WORDS` and `BOARD_CHECKLIST_WORDS`, so sokkel-ui's parts test reads them as it reads the others |
| sokkel-ui `CodeEditor` | Folding's keys are CodeMirror's: Ctrl+Shift+[ and ] fold and unfold, Ctrl+Alt+[ and ] all; principle 17 keeps `[` and `]` off a part's primary keys, and the fold gutter is the only other way | **Decided:** folding's primary keys need no bracket (Mod+. and Mod+Shift+., Mod+Alt+. and Mod+Alt+Shift+.), the bracket keys kept second. Done in sokkel-ui (`parts/code-editor`) |
| sokkel-ui `TimeSeriesPanel` | It takes no `marks`: a target line is a threshold step drawn as a line; category marks exist only on a chart's own spec. egui's TimeSeriesPanel draws a mark | **Decided:** `TimeSeriesPanel` takes `marks`, drawn as egui's mark: dashed across at a value, its value at its end, the axis reaching it. Done in sokkel-ui (`parts/time-series-panel`, `parts/chart`'s `targets`) |
| sokkel-ui chart legend | A hidden series' entry fades to a literal 60 percent (`opacity-60`), where a faded control uses `disabled-opacity` | **Decided:** `disabled-opacity`. Done in sokkel-ui (`parts/chart`) |
| sokkel-ui `DashboardPanel`, `StatPanel` | The panel's tools keep their focus outline `focus-ring-offset` off, the stat tile's tools none; the panel's edge is `border-strong`, the tile's `border` | **Decided:** one: the panel's `border-strong` edge and its tools' focus outline, `focus-ring-offset` off. Done in sokkel-ui (`parts/stat-panel`) |
| sokkel-ui `StatPanel` | The target meter's track and fill are `bg-current` (the reading's run-time tone) at 15 percent and in full, with no token | **Decided:** the track is `muted` (`on-fill` at 25 percent on a filled tile); the fill keeps the reading's run-time color. Done in sokkel-ui (`parts/stat-panel`, `track`) |
| sokkel-ui `FilterChip` | The chip's face and its remove button set no focus style, and the browser's outline (`ring/50`) was clipped by the chip's `overflow-hidden` (C31) | **Done** in sokkel-ui, under `:focus-visible` only: focus on the face rings the whole chip outside its edge, as a button's ring (`ring`, `focus-ring-width`, `focus-ring-offset`), drawn by the chip so its `overflow-hidden` cannot clip it; focus on the remove rings the button inside itself. Now the focus state's effect and the remove's `focus` paint (`parts/filter-chip`) |
| sokkel-ui `Composer` | `composerDictation.refused` said "Allow it for this site to dictate.": a site is a browser's, and every renderer reads this catalog (principle 24), so a terminal or desktop app said a site it has none of (C37) | **Done** in sokkel-ui: "The microphone is not allowed. Allow it to dictate.", the id unchanged (`parts/composer`). `videoPlayer.unsupported` ("in this browser") and `map.unavailable` ("This browser cannot draw the map") name a browser too, but they are browser-only wording: only the web's video player and its WebGL map say them, neither is a part of the contract, and a renderer without a browser has no such failure, so they stay |

### The design-system review of 2026-12-10

A read-only review of the contract and sokkel-ui against `REVIEW.md`, its evidence the specs, the
resolved paints and sokkel-ui's source. Two findings are done: the tags field's paste kept only the
last tag, and Enter committed a tag while an input method composed (sokkel-design #338, sokkel-ui
#1020). The owner accepted every recommendation below on 2026-12-10, with two corrections the
measurements found: tidevann light's primary already holds 4.5:1, so its hover only stops fading,
and darkroom's `muted-foreground` (4.21:1) is raised too. Each row is **Decided** as recommended and
is done as its round lands. Contrast figures are the resolved paints' text against the ground they stand on.

| Where | Finding | Question, and the decision |
|---|---|---|
| `parts/camera-control` | The zoom buttons take focus but do nothing on Enter or Space, and the diagonal moves have no key (`tabIndex={-1}`); the pad's keys cover the four straight moves | Should every move and the zoom work from the keyboard? **Decided:** yes. Enter or Space on a zoom button zooms while held, as a press does; the pad takes the diagonals on the corner keys of a held pair of arrows (Up with Left), and Home zooms out to the start |
| `parts/picture-zones` | A zone can be picked only by a click, inside an `aria-hidden` drawing, and a new zone's points are placed only by a press; the keys can only finish or cancel a drawing | How does a keyboard user pick and draw a zone? **Decided:** the zones are a list of one tab stop (arrows move between them, Enter picks one, as a list's rows), and drawing has a cursor the arrows move (Shift for a larger step) and Enter places a point at |
| `parts/clip-timeline` | Trimming a clip's start or end is drag only; its grips are `aria-hidden` and take no focus, while moving, splitting and deleting have keys (C27) | Should trimming have keys? **Decided:** yes, beside S, which splits at the playhead: I trims each chosen clip's start to the playhead and O its end, the in and out points an editor knows, held within the source and its neighbours as a drag is; Alt with the arrows already moves clips, and no bracket key is used (principle 17) |
| `parts/scene-canvas` | No object can be picked or moved from the keyboard: picking is the pointer's ray, and the handles are three.js's, pointer only | Must the viewport itself be keyboard operable, or is the inspector the keyboard's way? **Decided:** both, lightly: Tab and the arrows in the focused viewport cycle the objects (the hierarchy's order), and the picked object's transform is edited in the inspector's fields, which already take keys; the viewport's handles stay pointer only, and the spec says so |
| `parts/tour` | The page under the dim still takes presses (the dim is the spotlight's shadow, with no hit area), and the card's popover is not modal, so focus can leave it | Should a tour hold the page? **Decided:** yes. A real backdrop takes the presses outside the spotlight, focus stays in the card and returns where it was when the tour ends; the spotlit target stays pressable only when the step says so |
| `parts/detection-timeline` | A press seeks to any moment on a lane, but the keys reach only a detection's start, and a lane with no detections has no key at all | **Decided:** the position is a slider, as `parts/playback-timeline` has it: arrows step, Shift steps further, Home and End reach the ends |
| `parts/button` (`default.hover`), `parts/composer` (`send.hover`) | The primary fill fades to `primary/80` under the pointer and keeps its ink: 3.83:1 in tidevann light, 2.71:1 in darkroom dark | What contrast does text keep in every state? **Decided:** 4.5:1 for text under 18.66 px bold or 24 px, 3:1 above, in every theme, scheme and state, held by a check over the resolved paints in `check.py`; the hover gets a paired fill and ink that keep it |
| Principle 3, `parts/group-label` and the quiet text of thirteen more parts | `faint` is used for words a reader needs (heads, hints, counts, the missing dash): 2.65:1 in darkroom dark, 4.10:1 in tidevann light | **Decided:** readable quiet text takes `muted-foreground` or a new contrast-safe quiet ink; `faint` stays for decoration and inactive pieces, and principle 3 says which is which |
| `parts/call-bar` (`leave`), `parts/rail` (`cornerCount`) | `critical-foreground` on the dark themes' critical fills: 2.60:1 in tokyo dark | **Decided:** each theme resolves its critical foreground against its own critical fill and its hover, as a pair |
| `parts/chip` (`hue-1` to `hue-5`), `parts/line-badge` (`hue-*`, preview) | The numbered hues write in the chart colors over a wash of the same color (2.78:1 in paper light), and the line badge writes in `background` over a chart color (3.29:1 in tidevann light) | **Decided:** categorical inks of their own, one per chart color and theme, as the named kinds already have, for the chip's text and the badge's code |
| `parts/status-line` (`note`), `parts/stat` (`change`), `parts/stat-panel` (`delta`) | Small words and figures in a status tone use the fill colors (`warning` on the foot: 2.39:1 in steel light) where the tones' inks exist | **Decided:** words and figures take the tone's ink; the fill colors stay for dots, bars and washes |
| Sixteen parts' `focus` and `keyFocus` paints (`text-field`, `date-field`, `time-field`, `secret-field`, `issue-count`, `emoji-picker`, `reaction-bar`, `message-composer`, `notification-inbox`, `camera-control`, `camera-wall`, `color-field`, `detection-gallery`, `detection-overlay`, `picture-zones`, `rating`) | They keep the half-strength `ring/50` ring the frame's controls left behind | **Decided:** the decided focus look throughout (`ring`, `focus-ring-width`, offset), with an inset form specified where an edge would clip it, as the filter chip's remove does |
| `parts/tags-field` (suggestions), `parts/chart` (`tooltip`) | The tags field's suggestions wrap at their ends, have no Home or End, highlight in `hover` and take no row height; they and the chart's tooltip draw their own popup edge and corner, the suggestions on a layer of their own | **Decided:** both follow the decided popup and list of choices (stops at the ends, Home and End, the `accent` highlight, `density.control` rows, `radius-surface`, `border-strong`, the popup layer) |
| Principle 5; `parts/rating`, `parts/chip` (`sm`), `parts/picture-zones` (`handle`), `parts/detection-timeline` (`lane`) | Targets below the finger size on phones, with no larger hit area: stars of 14 and 20, a 20 tall interactive chip, 12 zone handles, a 20 lane | **Decided:** a finger-sized hit area below 768 for each, drawn no larger, with neighbours' areas meeting rather than overlapping |
| `index.json` | `Terminal` (the terminal add-on), sokkel-ui's `Board` and the toast are public and in neither the contract nor the scope list below | **Decided:** the terminal goes in the scope list, an engine add-on as the maps are; the toast and the board are specified next round, the toast first, since every renderer shows one. **Done** for the terminal: its row is in Scope below. The toast is specified (`parts/toast`) and the board (`parts/board`) |

### Words and their message ids, and this round's findings

**Done** (owner's standing instruction to fix them; sokkel-ui #689, #690, #691): every English
count word groups its thousands as the ICU messages do ("1,200 errors"), and a number in a plain ICU
argument is written in the locale, a year with `::group-off`; the specs' samples say "1,200". The
words that had no catalog message have one: `letter.to` (the recipients listed in the locale),
`secretField.replaceLabel` (given the label as it reads mid-sentence), `repeatedGroup.item` (the
place from 1) with `itemAction`, `first` and `last`, every schema issue (`schema.*`, `sayIssue`),
and the panel's column names (`panel.*`). `secretField.setWhen` takes the live relative time as a
node, which the message puts in its place (`Set {when}`), and `schemaForm.say` says through
`schemaIssue.*` (sokkel-ui's locale round, 2026-12-07). In the same round the agenda's `day` and the
repeat field's `weekly`, `yearly`, `weekday`, `weekdayName`, `describe` and `lastDay` gained
messages: a phrase that formatted now takes its values worked out (the weekdays listed in the locale,
the frequency and count chosen) and writes its dates as date arguments, and the English writes a date
as the messages do in en-US ("Thursday, December 3"). `filterBar.number` and `date` stay `null`: they
only write a value in the locale, with no word to translate.
SecretField wears the issue edge and the invalid ring in a field; YesNoField draws the issue's edge
on its choice and PeriodPicker on its trigger (`data-field-edge="own"`); RepeatedGroup's shut Moves
stay reachable and say why; TreeSelect drops `actions` and its Clear has the focus outline;
Problem's mark is in its tone's ink on its logical sides; SidePanel writes in `sidebar-foreground`;
JsonTree says a folded list's `items`.

## Open for the terminal

From sokkel-tui's proposal (`sokkel-tui/docs/proposals/sokkel-design-tui.md`, section c). What the
contract could hold without a new decision is in it now: each part's `renderers`, `standsOn` with the
paints' `flat` and `faded` forms, `cells` in `index.json` and in the first parts, `colorDepth` with
the `ansi-*` tokens and the 256-color rule, `glyphs.json`, and principles 17, 21, 22 and 23. Its
section c2 asked for more, now in the contract too: paints' opaque forms over each other surface a
part names (`alsoStandsOn`, `flatOn`, `fadedOn`; the button first), every combination a spec paints
resolved (`page-state`'s warning frame among them), glyphs for a critical section's heavy rule and
the graph tone's dot grid, and, from c3, cells notes for the dialog, the menus, the select, the
palette and the settings dialog. T1 to T5 are decided and written in.

### C4 to C7. The dashboard, the banner, a masked field, health states

From the proposal's sections c4 to c7, answered in this round:

- **c4, the dashboard in cells:** written as the chart family's `cells` (`parts/dashboard-panel`,
  `parts/stat-panel`, `parts/time-series-panel`, `parts/chart`), as sokkel-tui reads them: the grid
  of twelve by its own width (wide from 122 columns, tablet-wide from 76), the panel's one-row head
  and its tools 3 columns each, the spinner in the content's place while loading, the stat tile's
  rows by what it holds, the meter on `rule-heavy`, the sparkline in `spark-levels`, lines in braille
  and one area in blocks. `glyphs.json` holds `spark-levels`, `stale` and `swatch`. Done.
- **c5, a banner part:** `parts/banner`, with its four tones painted as sokkel-ui draws them (the
  tone at 12 percent over the surface, its edge at 35, its ink), so the resolver writes their opaque
  `flat` forms; its `cells` say one row, the tone's mark, the words cut short and said whole in the
  status line, the actions and the dismiss. Done.
- **c6, a masked field:** `parts/secret-field`, sokkel-ui's `SecretField` as it is: masked with a
  Show and Hide reveal, sealed with Replace and Cancel; `mask` in `glyphs.json`. The `Prompt`
  pattern: resolved. sokkel-ui has `PromptDialog` (on `DialogShell` with one field, a `TextField`
  or with `secret` a `SecretField`, Enter submitting, its busy and failed states the dialog's), and
  the contract `patterns/prompt`. Done.
- **c7, health states:** sokkel-ui #687 added `ok` (good), `warn` (warning), `fail` and `error`
  (critical) beside the run states, known to every status part without a map; `index.json`'s
  `statuses` holds the vocabulary (each state's color and ink, the run and health states, which are
  live), and `colorDepth.ansi16.paints` maps the run states' own tokens by hue. Done. The question
  whether `error` (the check could not run) takes a color of its own beside `fail`: **decided** by
  the owner (2026-12-05), as recommended: `error` keeps critical's color, told apart from `fail` by
  its words, until an app asks otherwise, since a check that cannot run needs the same attention.
  Done.

### C15. The live pulse in cells

From the proposal's section c15 (ops parts in cells): critical alerts, a down tile, a live reading
and a server being asked breathe with the live pulse, and a cell cannot breathe without a blend.

- **a.** Drawn still, as where motion is reduced.
- **b.** Stepped between two opaque inks (the dot and `faint`) on a motion token.

**Decided a** by the owner (2026-12-05): in cells the live pulse is drawn still, as where motion is
reduced, and never stepped between inks; the state it marks is said by its color, glyph and words as
at rest. A part that draws its pulse still is built in a terminal, not partial: alert-ticker,
freshness, status-wall and server-menu stand built as c15 reads them. Written into principle 21 and
`index.json`'s cell rules. Done.

### C10. The video parts in cells

From the proposal's section c10: detection-timeline, camera-control, detection-overlay,
video-follow, camera-wall and detection-gallery, stable and built in sokkel-ui, had no `cells`, and a
cell holds no picture.

**Decided a** by the owner (2026-12-05), sokkel-tui's reading as it stands: a picture (a feed, a
poster, a crop, a preview clip, the followed view) is the app's; a renderer that cannot draw it
leaves the picture's cells to the app and draws the rest around and over them, the area on terminal's
ground with no picture. A picture of a fixed shape takes its rows by the cell's shape, a row two
columns tall (`cells.pxPerRow`, 16.8 beside `pxPerColumn` 8.4): a 16:9 picture w columns wide is
round(w * 9 / 32) rows, a square round(w / 2). A control that acts while held, where the terminal
reports no key's release, acts while presses keep coming and stops 500 ms after the last; at the
release where the kitty keyboard protocol reports it. A renderer in cells may leave the overlay's
trail out. Written into principle 21, `index.json`'s cell rules, each of the six parts' `cells`, and
`glyphs.json` (arrow-left, arrow-right, house, zoom-in, zoom-out, crosshair, scan-eye, maximize-2
and minimize-2 with their Nerd Font codicons; the four diagonals and video-off, which no codicon
draws; the heavy box for a selected outline). The paints: camera-wall's chips and wake stand on
terminal, detection-gallery's confidence is painted on terminal, and detection-overlay's
`steppedBack` state fades a mark to 45 percent, so their opaque forms over terminal resolve; the
tag's, the selected wash's, the banner's and the selected tile's were already there. Done, with two
forms not yet resolved, since the resolver lays a paint over an opaque token only and a part's
paints name one color for every affiliation:

- the detection timeline's span at 85 percent over the lane's flat ground (the lane is `muted/60`,
  not a token);
- each track color's own forms (`track-<affiliation>` at 85 percent over the lane, at 15 percent and
  at 45 percent over terminal): the paints resolve them for `primary`, a detection without an
  affiliation. **Question:** a resolver key for a paint's family of colors (the five track colors
  and critical), or a variant per affiliation?

**Decided** by the owner (2026-12-05) on the second: a track color's own forms in cells, its
stepped-back form (`track-<affiliation>` at 45 percent over terminal), its selected wash (at 15) and
a lost follow's crosshair, are not resolved per affiliation, with no resolver key and no variant: a
renderer in cells draws them in `primary`'s resolved forms (detection-overlay's `faded.steppedBack`
and its selected mark's flat ground). A track color keeps its full strength where it is drawn so (a
mark at rest, its outline, a tag's dot, a followed crosshair). Written into detection-overlay's and
video-follow's `cells`.

**Decided** by the owner (2026-12-05) on the first: in cells a detection timeline's span is drawn
at its full-strength form, its hover form (critical on the alerts' lane, else its track color, or
`primary`), at rest and under the pointer alike, never at 85 percent over the lane: the lane under
it is `muted/60`, translucent, so the span's form over it cannot be resolved. Written into
detection-timeline's `cells`. C10 is done.

### C16, item 9. The mention list's Home and End

From the proposal's section c16, item 9: both composers' mention list in cells, asked for as a
`cells` note on the composer's `mentionList`, and whether Home and End belong to the open list or to
the caret (sokkel-ui leaves them to the caret).

**Decided** by the owner (2026-12-05): Home and End belong to the open mention list and reach its
first and last person, as every list of choices stops at its ends and Home and End reach them (the
menus, the palette, the top bar's search and the mentions, decided above); the caret stays where it
is. Written into the `keyboard` of `parts/composer` and `parts/message-composer`, and the list's
`cells` as sokkel-tui reads it (`parts/composer`'s `cells.pieces.mentionList`: a popup in the
dropdown menu's paints over the caret's line, 30 columns, at most 15 rows, a row each with the
name, the detail and `@handle`, the chosen row on `accent`, the empty and searching words). Done in
the contract; sokkel-ui does not give Home and End to the list yet.

### C25 and C26. The shell's panel toggle, the panel's strip and xl in cells

From the proposal's sections c25 and c26, answered as sokkel-tui reads them, sokkel-ui's shell
agreeing:

- **c25, the toggle's glyph:** `glyphs.json` names `panel-right`, the icon sokkel-ui's toggle draws
  (lucide `PanelRight` at 16): Nerd Font `nf-cod-layout_sidebar_right` (U+EBF4), `◨`, ASCII `]`, the
  same open or shut, its ink saying which. The toggle's cells (three columns, its ring in the column
  before it and the window's last) are the shell's `cells.pieces.panelToggle`. Done in the contract;
  sokkel-tui still draws its own `◨` by hand (the shell's drift).
- **c26, xl in columns:** `index.json`'s `breakpoints.xl` is 1280 px, what sokkel-ui's `Shell` asks
  (`(min-width: 80rem)`, Tailwind's xl) to stop narrowing the rail beside an open panel, and
  `cells.breakpoints.xl` 150 columns, read down from about 152 as md (91 to 90) and lg (122 to 120)
  are. The tokens have no `breakpoint-xl`, so xl is a value with no token until sokkel-ui adds one;
  `check.py` takes a breakpoint that gives its px where it has no token. Done.
- **c26, the strip's cells and paints:** the shell's `cells.pieces.panelStrip`, as sokkel-tui reads
  it. sokkel-ui's `PanelTabStrip` wears side-panel's paints (the strip `bg-sidebar` with a
  `border-strong` rule on top; a tab `muted-foreground` at rest, `hover` and `foreground` under the
  pointer, the open tab `secondary` and `foreground`, the focus ring), so the strip names them by
  reference, `side-panel.base.rest.panel` and `side-panel.base.<state>.tab`, and needs no paints of
  its own. Done.

### C27. The clip timeline in cells

From the proposal's section c27: clip-timeline, stable and built in sokkel-ui and sokkel-egui, had
no `cells`, and sokkel-tui drew it by its own reading. **Decided** (2026-12-06), on the owner's
delegation, point by point; written into clip-timeline's `cells`, its paints and `glyphs.json`:

- **The note:** clip-timeline's `cells`, sokkel-tui's reading where it holds: the box with the
  headers' column ruled at its end, a one-row ruler over a rule row, a track two rows with rule rows
  between, a clip the columns from round(start) to round(end), chosen in the heavy box, the drag's
  landing, snap line and card.
- **640:** in cells the timeline's own width, under 76 columns, not the window's. sokkel-ui and
  sokkel-egui read the window, but a part drawn in cells is not given it, and its own width is the
  room the headers take from, as the dashboard's grid reads its own (C4).
- **tickRoom:** in cells, the larger of 10 columns (88 px) and the timecode's width and two (the
  tick's column and a blank one; 13 for HH:MM:SS:FF), since 10 cannot hold a timecode of 11 and its
  tick.
- **The waveform:** spark-levels stand for it in one row, a bar rising from the row's foot for the
  wave mirrored about the middle, the loudest sample a column in eighths rounded up, a silent column
  blank. Its 60 percent has an opaque form now: the waveform's ink is `inherit` (sokkel-ui fills it
  `fill-current`), so the paints key it by color (`clip-timeline.<color>.rest.waveform`) with its
  `solid` ink over the clip's flat ground, as a chip's remove button is keyed.
- **The grip's 25 percent:** no form. It is a wash of the clip's own ink (`bg-current/25`), which
  the paints' grammar cannot key by color without a new resolver rule, for a one-column hover hint
  that nothing in cells relies on (section e, 1). The hovered grip is on the clip's flat edge,
  sokkel-tui's reading.
- **Faded:** resolved, not dropped. `states.faded` fades each color's own paint
  (`effect: {piece: container, opacity: 0.5}`), so `clip-timeline.<color>.rest.container` holds
  `faded.faded`, the wash, edge and ink at half strength over card, which is what the web's
  `opacity-50` composites to. `check.py` takes `container` as an effect's piece in a part with
  variants, as paints.ts already keys a variant's own paint. A faded clip's waveform takes the
  faded edge, the nearest form resolved.
- **Keys:** `,` and `.` nudge the chosen clips a frame in cells, in place of Alt with the arrows
  (principle 17), typed alike on a Norwegian and an American keyboard. A second's step is PageDown
  and PageUp, a slider's larger step that reaches every terminal unmodified, and Shift with an
  arrow where the terminal reports it, as most do. Ripple delete stays Shift with Delete or
  Backspace where the terminal reports the Shift, with no typed key: a single character typed by
  mistake must not close gaps across a track, and plain Delete still removes; where Shift does not
  arrive the app offers the ripple among its commands. The zoom is the app's, the wheel scrolls.
- **Glyphs:** `glyphs.json` names the icons sokkel-ui draws, `film` (nf-cod-device_camera_video,
  `▤`, `V`), `audio-lines` (nf-cod-pulse, `∿`, `~`), `type` (nf-cod-text_size, `T`), `volume-2`
  (nf-cod-unmute, `♪`, `s`), `volume-x` (nf-cod-mute, `⊘`, `x`), `lock` (nf-cod-lock, `▣`, `L`) and
  `lock-open` (nf-cod-unlock, `□`, `l`); `playhead-knob` (`▼`, `v`); `dashed-across` (`┄`, `-`) and
  `dashed-down` (`┆`, `:`); and the box's `teeTop`, `teeBottom` and `cross` in each form (`┬` `┴`
  `┼`, heavy `┳` `┻` `╋`, ASCII `+`). The Unicode and ASCII forms are sokkel-tui's own.
- **The playhead over a label:** where the playhead's column crosses a cell holding a clip's label
  letter or a waveform level, the cell keeps its glyph and takes the playhead's primary as its ink
  on the clip's ground. The label keeps its letter and the column still reads through it, as the
  web's 1 px line leaves the letter under it legible; reverse video is ruled out, since it is the
  focus fallback on a clip's label row.

sokkel-tui differs where clip-timeline's `drift` says: the faded and waveform forms, the second's
step and ripple delete (its key presses carry no Shift), glyphs drawn by hand, and the playhead
over a label. Done in the contract.

### C28. Picture zones in cells

From the proposal's section c28: picture-zones, stable and built in sokkel-ui and sokkel-egui, had
no `cells`, and sokkel-tui drew it by its own reading. **Decided** (2026-12-06), on the owner's
delegation, point by point; written into picture-zones' `cells`, its paints, `glyphs.json` and
`index.json`'s cell rules:

- **The note:** picture-zones' `cells`, sokkel-tui's reading where it holds: the zones over the
  app's picture keeping its grounds (C10), outlines stepped through cells with a row twice as tall
  as a column, picked in the heavy box, a line dashed two cells of three, the name a one-row chip
  above its first point that no line crosses, a handle one cell, drawing point by point with the
  hint and the inset ring. The diagonals are named in `glyphs.json`, `line-rising` (`╱`, `/`) and
  `line-falling` (`╲`, `\`), with no heavier form; the across and down are the box's.
- **Each tone's fill:** resolved. sokkel-ui fills a region in its tone (`primary`, `warning` or
  `critical`) at 12 percent, 25 picked, so the paints key each tone as a variant,
  `picture-zones.<tone>.rest.container` and `picture-zones.<tone>.selected.container`, with the
  tone as edge and their flat grounds over terminal; `picture-zones.base.rest.region` no longer
  holds them. Unlike a track color (C10), a tone is one of three tokens with no app override, as a
  banner's tones are (C5). The fill is laid only where no picture is drawn, since over the app's
  picture it would be a blend, and not in sixteen colors (`mapWash`'s reading), the edge carrying
  the region in both.
- **The arrow's least step:** a cell. An arrow moves a corner to the middle of the next cell, or a
  hundredth of the picture where that is farther, since below 100 columns, or in a picture a few
  rows tall, a hundredth often moves nothing a reader sees.
- **Shift's larger step:** not "never reached", as C27 decided for the clip timeline. Shift with an
  arrow takes it where the terminal reports it, as most do (sokkel-tui's key presses carry it
  now), and keys that reach every terminal unmodified take it too: a point moves both ways, so
  PageUp and PageDown up and down and Home and End left and right, none of them bound by the part.
  The step is five hundredths, or the middle of the fifth cell where that is farther. This holds
  beyond one part, so it is a cell rule in `index.json` and principle 17: one axis takes PageUp and
  PageDown, two take Home and End across as well, and a part whose spec binds those keys to
  something else keeps Shift with the arrow alone.
- **The crosshair pointer:** no cell form a renderer must draw. Where the terminal takes a pointer
  shape (OSC 22) a renderer may ask for the crosshair; otherwise the hint says the layer draws.
- **The double press:** a press on the last point's cell finishes, standing for the web's two
  presses at one point, and Enter finishes too; points in one cell are one.

sokkel-tui differs where picture-zones' `drift` says: the fill still read from the key the paints
no longer hold (so warning and critical regions have none and a picked one keeps the rest fill),
no key taking the larger step, and the line glyphs drawn by hand. Done in the contract.

### C29. The rail's strip without labels, its compact account and reordering in cells

From the proposal's section c29: the rail's strip without labels (`labels={false}`) and the
account's compact face in a strip's foot (`stripAccount`), which sokkel-tui drew by its own reading,
since the rail's `cells` said nothing of a strip, its foot or a link home; and the rail's reordering,
whose keys are Alt chords. **Decided** (2026-12-06), on the owner's delegation, point by point;
written into rail's `cells`, `index.json`'s cell rules and principle 17:

- **The strip's width:** without labels it is the collapsed width, 7 columns, drawn as the collapsed
  rail is (`layout.collapsedWidth` says the web's is as wide); with labels its 72 px are 9 columns
  by the rule, each entry two rows, its icon over its short label cut to the columns between the
  padding, no blank row between entries. The last column of either is the edge, drawn and taking no
  focus, since a strip does not resize. Its tile is the mark's three columns, 32 and 36 px being one
  tile in cells. sokkel-tui's reading.
- **The account's compact face:** sokkel-tui's reading, as rail's `cells.pieces.stripAccount`: the
  tile alone (its letter on its color, three columns) centered on the foot row, never the name;
  the name in the status line while it has focus (principle 23), with `focus-mark` in `ring` at the
  row's start as on an entry; Enter, Space or a press opens the same account menu beside the strip,
  from the column after its edge as a flyout opens, its last row level with the foot row (`align`
  end). The 8 px `sideOffset` is no column.
- **The foot's other items:** a reading, so a renderer that takes them has one: one row each,
  stacked up from the foot row in the order given, the last on it, no blank row between (4 px is
  none, the cell rule), the foot cell's rule over the topmost at regular; an icon alone centered,
  named in the status line, focused as an icon entry. sokkel-tui's foot holds the account alone
  (`RailFoot`), which its drift records.
- **The link home:** named in the note, as rail's `cells.pieces.home`: a strip's tile and the
  expanded head's mark and name, a collapsed rail's mark staying the control that expands it; the
  rail's first Tab stop, `focus-mark` in `ring` at the head row's start; in a strip its name in the
  status line while the tile has focus. sokkel-tui's reading.
- **Reordering:** `,` and `.`, as C27 chose for the clip timeline's nudge, now one cell rule for every
  move a spec gives Alt with an arrow: `,` a place earlier (up), `.` a place later (down), focus
  staying on the entry. Both are typed unshifted and side by side on a Norwegian and an American
  keyboard. Shift with an arrow is not taken: it would need a fallback anyway where the terminal
  does not report it, and on the clip timeline it is already the second's step. Ctrl with an arrow
  is often the system's (macOS moves between spaces with it). The table's row reordering
  (`Alt+ArrowUp` and `Alt+ArrowDown`) is the same pattern and falls under the rule; where a table
  also opens an editor on a typed character, `,` and `.` stay the move's and any other character,
  Enter or F2 opens it. The date and time fields' Alt with ArrowDown opens their list and is no
  move: in cells their pick button, a Tab stop, opens it, and no rule is needed.

sokkel-tui differs where rail's `drift` says: no reordering, and a foot of the account alone. Done
in the contract.

### C30. The table's row grip, its Columns button and menu in cells

From the proposal's section c30: table's `cells` named `grip-vertical` but said nothing of where a
grip stands, and nothing of the bar's Columns button or its menu, which sokkel-tui drew by its own
reading. **Decided** (2026-12-06), on the owner's delegation, point by point; written into table's
`cells`, `glyphs.json`, `index.json`'s cell rules and principle 17:

- **The grip:** two columns, the glyph and a gap, as sokkel-tui reads it and as the select column is
  read (`cells.pieces.grip`). Its place is the web's: it leads the row's first cell, after the
  select column and before a detail's chevron, and leads a card's title line before its box
  (sokkel-ui draws grip, box, chevron in a card, and the grip before the tree control in a cell);
  the head's first label stands two columns in to match. `muted-foreground` at rest, `foreground` on
  hover under the pointer and while a press holds it, as the web's held grip keeps its hover look;
  not `ring`, which in cells is keyboard focus's ink (T4), two columns from the row's own
  `focus-mark`. No stop, `,` and `.` its keys (C29). A drag moves the held row a place each time
  the pointer passes another row, so the row stands where it will land and no drop line is drawn.
- **The Columns button's glyph:** `glyphs.json` names `columns-3`, the icon sokkel-ui draws (lucide
  `Columns3` in an `icon-sm` button): Nerd Font `nf-cod-split_horizontal` (U+EB56), since no codicon
  draws three columns and the box split side by side stands for them, `▥`, ASCII `|`. The button is
  that icon alone, three columns with its glyph a column in from each end as the top bar's menu
  button, its name (`columns`) in the status line on focus (the glyphs' rule for an icon alone), as
  C25 gave the panel toggle its icon. The words would draw a button nine columns wide that the web
  does not have, on a bar that also holds the search and the count.
- **Reaching it:** a Tab stop of its own, as every control in the bar is on the web; the table stays
  one stop for its head and rows, which the keyboard list already says. Up from the head row (or
  from the first row where no head sorts) does not reach it: on the web it does nothing there, a
  path only one renderer offers is one a reader cannot learn from another, and Escape closing the
  menu onto its button wants the button to hold focus as a stop anyway. The keyboard list needs no
  line, the bar's controls being ordinary stops.
- **The menu:** sokkel-tui's reading, with one change (`cells.pieces.columnsMenu`). sokkel-ui draws
  a popover of check boxes and two move buttons a row, each a Tab stop; in cells it is read as a
  dropdown menu's popup, 30 columns (256 px), under the button and lined up with its end, its title a
  label row, a check row a column, Up, Down, Home and End moving the highlight, Space or Enter
  showing or hiding, Escape closing it onto the button. A column that does not hide keeps its tick
  in `muted-foreground`, the web's disabled box, rather than an inset row, which would read as a
  hidden column. The move chevrons stand at the row's end, the ends' missing ones blank. `,` and `.`
  move the highlighted column a place up and down in place of its two buttons: the C29 rule names a
  move a spec gives Alt with an arrow, so it now names a menu row's move buttons too, in
  `index.json`'s cell rules and principle 17. The status line names the moves with their keys.
- **Stacked cards:** no columns menu, as the web: sokkel-ui offers it in the table view only, and
  stacked cards are its grid, every column a line of the card. The web keeps the bar over stacked
  cards (the search, the count and the grid's sort menu), which sokkel-tui does not draw yet; that
  stays with the grid view in the drift.

sokkel-tui differs where table's `drift` says: the grip after a detail's chevron and after a card's
box, in `ring` while held; the Columns button drawn as its words and reached by Up rather than Tab;
a column that does not hide an inset row; and, as before, the date editor and the grid view. Done
in the contract.

### C31. The filter bar in cells

From the proposal's section c31: sokkel-ui's `FilterBar` and `FilterChip` had no part here, only
their words in the catalog (`filterBar.*`, `filterChip.*`), and sokkel-tui drew the track roster's
filter bar by its own reading. **Decided** (2026-12-06), on the owner's delegation, point by point;
written into two new parts, `parts/filter-chip` and `parts/filter-bar` (each stable, as sokkel-ui
draws it, with its `cells`), their resolved paints and `glyphs.json`:

- **Two parts, not one:** `FilterChip` is a component of its own, used outside the bar (a toolbar's
  chip with its own options and menu), with words of its own (`filterChip.*`), so it is a part, as
  the dropdown menu is a part a select and a chip open. The bar is the other, its chips
  parts/filter-chip by reference, as the track roster names parts/track-card for its rows.
  `parts/track-roster`'s bar now names parts/filter-bar.
- **1, the bar in cells:** sokkel-tui's reading, with one change (filter-bar's `cells`): one row of
  pieces a column apart (8 px), flowing onto more rows with no blank row between; the chips, then
  Add and Clear all as one piece for the flow, as the web's span keeps them together, so Clear all
  never starts a row alone. The bar draws no rule; the roster's bar has its own under it, and the
  container's padding gives the first piece's focus ring its column.
- **2, the chip's paints:** resolved, as C27 and C28 resolved theirs rather than drop them.
  `parts/filter-chip` paints its two looks as variants, `unset` (`field`, `input`, `foreground`, the
  text field's rest control as the web's classes say) and `set` (`accent`, `primary/40`,
  `foreground`), so `filter-chip.set.rest.container` holds the set edge's opaque form, primary at 40
  percent laid over accent (`#85b9d7` in tidevann light, `#345f7c` dark), over card, a popover and
  the sidebar too. The face's hover and open wash (`hover` over each look) is keyed by look
  (`filter-chip.set.open.face`), as a chip's remove is; the remove's rule, `primary/30`, has its
  flat form but no cell. No renderer draws the edge as `primary` itself.
- **3, Add and Clear all:** ghost buttons at the web's default size (in cells `sm` and `default` are
  the same cells), and the quiet ink is the bar's paint: sokkel-ui sets `text-muted-foreground` on
  both, so `filter-bar.base.<state>.add` and `.clear` are `muted-foreground` at rest and the ghost's
  `hover` ground and `foreground` on hover and, for Add, while its menu is open. `glyphs.json` names
  `list-filter` (Nerd Font `nf-cod-list_filter`, U+EB83; `▽`; ASCII `Y`): with no filter Add draws
  it, a column and `Filter`, the icon left out in ASCII as an icon beside its own word is; with
  filters Add is `plus` alone, three columns, `addMore` in the status line.
- **4, the menus:** the fields menu and an editor are each read as one dropdown menu's popup, 30
  and 38 columns (256 and 320 px), under Add or the chip and lined up with its start. An editor's
  operators are radio rows (the segmented Compare's choices) where the field offers more than one,
  a separator, then a set's values as check rows with their icons, or a text, number or date
  field's value as a text field's control row. Space or Enter picks or ticks with the menu staying
  open; Escape closes it onto the chip, Tab closes it and moves on, and one closed with nothing
  filled in takes its filter away, focus going to Add. The search is kept where a list is long: a
  list of more than eight rows (FilterChip's own threshold for its search) leads with a search row,
  what is typed narrowing it and Enter picking (Space then types); eight or fewer have none, the
  menu's typeahead reaching a row. ArrowDown on a chip's face or Add opens its menu in cells, as a
  dropdown menu's trigger, though the web's popover does not.
- **5, focus:** sokkel-tui's reading. Tab goes each chip's face, its remove, then Add and Clear all,
  the web's order; a chip's ring is `focus-ring-start` and `focus-ring-end` beside its ends (T4), a
  remove's in the column before its X and the chip's end column. Removing a filter puts focus on the
  chip now in its place, else Add; Clear all on Add. Finding for sokkel-ui: its chip's face and
  remove set no focus style, and the browser's outline (`ring/50`) is clipped by the chip's
  `overflow-hidden`. **Resolved** in sokkel-ui: under `:focus-visible` the face rings the whole chip
  outside its edge, as a button's ring, and the remove rings itself inside; `filter-chip`'s focus
  state carries the ring as its effect and the remove's `focus` paint.
- **6, the words:** sokkel-tui's reading, as sokkel-ui's `saidFilter`: one value with `is` or `is
  not`, more with `is any of` or `is none of`; one or two labels, or the first and `more` (`Friend
  +2`); a number or a date formatted in the locale (`number`, `date`, no catalog message), a range
  with `range`, an open end with `since`, `until`, `at least` or `at most`. The status line says a
  chip's facet, operator and value whole, and `remove` on its remove (`Remove Kind`): in the bar a
  chip's remove is `filterBar.remove`, not the chip's own `filterChip.clear`. The roster's fields
  are its `affiliation`, `kind` and `state` words.

sokkel-tui differs where the two parts' `drift` says: set fields only and no search row; Add and
Clear all in the ghost's own ink, Add without `list-filter`, and each wrapping alone; the set edge
`primary` itself, the unset chip read from the text field's paint, and no wash on an open chip's
face. sokkel-egui draws both (`FilterBar`, `FilterChip`), partially: no search, colors from
`color_at`, fixed English words, no focus outline on a chip. Done in the contract.

### C32. The table's grid view, the bar over cards and the date editor in cells

From the proposal's section c32: table's `cells` read the stacked card, the Columns button and its
menu, and said stacked cards are the web's grid view, but nothing of the grid view itself, the bar
over cards, its sort menu and view switch, or a date cell's editor, which sokkel-tui drew by its own
reading. **Decided** (2026-12-06), on the owner's delegation, point by point; written into table's
`cells` and `glyphs.json`:

- **1, cards under the bar:** sokkel-tui's reading (`cells.pieces.card`). Stacked or in the grid,
  cards stand in the table's frame under its bar, as sokkel-ui's do (its `gridView` is `chosenGrid ||
  stacked`): the web's `pt-4` a blank row under the bar at regular, none at compact as a card's
  blank row goes; a column in from the frame, the table's `padX`, not the 2 that `px-4` would round
  to, since the cards' own edges set them apart; the range and pager on the frame's bottom line.
  Unframed and without a bar the cards start at the box's top.
- **2, the grid view:** sokkel-tui's reading, with three things said (`cells.pieces.gridCard`). A
  card draws the row as the stacked card does, a terminal app handing the table no node; cards are
  as many a line as are at least `cardWidth` (12rem, 23 columns), sharing what is left, 2 columns
  apart (16 px) and a blank row apart at regular, none at compact. Every card is one height: the
  stacked card's lines with each value on one line, since `cardHeight`'s 16rem as 15 rows would be
  mostly blank and one height keeps a line of cards one step. A narrow card gives its names at most
  half its width. No head row, no detail, no cell editing, as the web's. Said beyond the proposal:
  where groups are given a group head is a row across the grid before its cards, as the web's; while
  loading, placeholder cards fill a line (or the view where nothing is drawn), as the web's grid draws
  them, empty and failed drawing as the table's; the active card takes `focus-mark` in `ring` at its
  title line's start, as a row does (T4).
- **3, the sort menu:** sokkel-tui's reading (`cells.pieces.sortButton`, `sortMenu`), with one
  addition: the web's sort menu also stands in the table view where rows are drawn without heads
  (`columnHeads` false), so the note says so. The button is a ghost `sm` of the order's arrow
  (`arrow-up-down`, `arrow-up`, `arrow-down`) and the sorted column's header or `sort`; the arrow
  carries the order, so it is kept in ASCII, unlike an icon beside its own word. Its menu is a
  dropdown menu's popup, 23 columns at least (`w-48`), under it and lined up with its end: `sort` a
  label row, `unsorted` and the columns that sort as radio rows, then while one sorts a separator and
  `ascending` and `descending`; Space or Enter chooses with the menu open, a new column keeping the
  order; Escape closes it onto the button, Tab moves on.
- **4, the view switch:** the two glyphs, not the words (`cells.pieces.viewSwitch`). `glyphs.json`
  names `table` (Nerd Font `nf-cod-table`, U+EBB7; `▤`; ASCII `=`) and `layout-grid`
  (`nf-cod-extensions`, U+EAE6, as no codicon draws a grid of squares; `⊞`; ASCII `#`), the icons
  sokkel-ui draws (lucide `TableIcon`, `LayoutGridIcon`). Each is an icon alone, three columns, a
  column apart so each focus ring has its cells, `tableView` and `gridView` in the status line on
  focus, as C25 and C30 gave the panel toggle and the Columns button theirs: the words would make
  the switch thirteen columns on a bar that also holds the search, the count and the sort button.
  sokkel-tui's look is kept: the view shown on `secondary`, since the web's muted group one row tall
  around a pressed button on `background` reads as neither; the other in `muted-foreground`, the
  web's quiet ink on both, rather than the ghost's own. In sixteen colors and without color the
  shown view is reverse video, which colorDepth's `reverse` rule already gives a pressed ground; no
  new rule.
- **5, the bar's stops:** sokkel-tui's reading, C30's extended (table's `cells.note`): each control
  a Tab stop in its order along the bar (the sort button, Table, Grid, the Columns button, those
  drawn) before the table's one stop, Shift+Tab from the table reaching the last; Enter or Space
  presses one, Down also opens the sort menu as a dropdown's trigger.
- **6, the date editor:** sokkel-tui's reading, with one change (`cells.pieces.dateEditor`). The
  date field's input bare in the cell, the ring's edges beside it, `critical` while what is typed
  does not read, the pick (`chevron-down`, as proposal c12 read the date field) at the cell's end, a
  content-sized date column keeping 2 columns more. Enter, F2 or a press opens it on its value,
  Backspace or Delete empty, a typed character not, as sokkel-ui's `table-editing` does for a date
  or a time (the C29 rule's any other character opens a text or number cell). Down opens the
  calendar; the change: it is the date field's popup, as the web's is a popover, under the cell and
  lined up with its start, over the rows and past the frame where it must, above the cell where the
  window has no room below, rather than held inside the frame. Its arrows move the day, Enter or a
  press picks and saves, Escape goes back to the input; in the input Enter saves and moves down, Tab
  saves and moves on, Escape drops it; a date that does not read keeps the editor open, its issue in
  the status line.

What sokkel-tui changes to follow: the view switch as the two icons alone with their names in the
status line, the other view in `muted-foreground`; the calendar placed as a popup rather than kept
inside the frame; placeholder cards while loading in the grid, the active card's `focus-mark`, a
grid's group heads where groups are given, and the sort button in a table without heads, where it
does not draw them yet. Its renderer record moves with its next record batch. Done in the contract.

### C35. An arranged grid's tools in cells

From the proposal's section c35: dashboard-panel's anatomy names an arranged grid's grip, size and
remove among the head's tools and its `cells` list `grip-vertical`, but said nothing of where they
stand, what they draw, their keys or how a narrow head holds them; sokkel-design has no part for the
arranged grid (sokkel-ui's `DashboardArrange`, `PanelToolsProvider`, words `dashboardArrange.*`).
**Decided** (2026-12-06), on the owner's delegation, point by point; written into dashboard-panel's
`cells` and `keyboard`, `glyphs.json`, `index.json`'s cell rules and principle 17. The arranged grid
stays without a part of its own: its tools stand in the panel's head, which is where the note reads
them; the palette, the end drop zone and the arranging outline wait for a renderer that draws them.

- **1, the tools:** sokkel-tui's reading, with one addition (`cells.pieces.tool`). After expand and
  the menu's button, in sokkel-ui's order, each a three-column tool a column apart: the grip
  (`grip-vertical`, `dashboardArrange.move`), then, which the proposal left out, the configure tool
  where the app gives `onConfigure` (`settings`, `dashboardArrange.configure`), the size tool
  (`stretch-horizontal`, `dashboardArrange.size`) and remove (`x`, `dashboardArrange.remove`), each
  named in the status line on focus, at rest in `muted-foreground`. Remove keeps the tool's paint at
  rest and takes button's `destructive-hover` paint under the pointer (`critical-ink` on the critical
  wash's flat form), as sokkel-ui's `IconButton destructive` does. None in the expanded dialog.
- **2, the size glyph:** `glyphs.json` names `stretch-horizontal`: Nerd Font `nf-cod-arrow_both`
  (U+EA99), as no codicon draws stretched bars and the arrow both ways stands for a width; `⇔`, as
  sokkel-tui drew it (one cell, not an emoji; `↔` is one an emoji font may draw); ASCII `=` rather
  than `-`, the two bars of lucide's `StretchHorizontal`, where `-` reads as a minus beside remove.
- **3, the grip's keys:** sokkel-tui's reading. The arrows stay the grip's
  keys, as on the web (Left and Up earlier, Right and Down later); `,` and `.` are accepted too. The
  C29 rule now says so in `index.json`'s cell rules and principle 17: a move a spec gives the plain
  arrows on a focused handle keeps the arrows, and `,` and `.` move it too, so every move a place in
  cells answers the same two keys while no key the web gives is taken away. Enter and Space do
  nothing on the grip in cells: the web's keyboard pick-up exists to carry a panel past others with a
  preview, and with none in a cell every arrow already moves a place. No larger step, as the web has
  none. The status line says `dashboardArrange.moved` until the next key, focus staying on the grip.
  The spec's `keyboard` list gains the web's keys (the arrows and Enter or Space on the grip, and the
  size tool's opening keys).
- **4, the pointer:** sokkel-tui's reading (`cells.pieces.grip`): a press holds the grip on the
  tool's hover paint, a drag carries the panel live, taking another panel's place as it passes, so no
  drop line, as the table's held row (C30); no 40 percent copy and no dashed outline, which a cell
  cannot draw.
- **5, the size menu:** sokkel-tui's reading (`cells.pieces.sizeMenu`), with the widths the grid
  offers rather than six: sokkel-ui lists the spans it is given (`dashboardArrange.spans.*`). A
  dropdown menu's popup of radio rows, the panel's own chosen, under the tool and lined up with its
  end; Enter, Space or Down on the tool opens it.
- **6, a narrow head:** sokkel-tui's reading (`cells.pieces.head`): where the head's room less its
  padding is under 15 columns (the title group's 128 px) and a column, the stale mark, the actions
  and the tools, the title and the subtitle keep the first row and the rest take a second (the stale
  mark at its start, the tools at its end), the rule under both; still too narrow, tools are left out
  from the start, the panel's own (expand, then the menu's button) before the arranged grid's, so
  moving, sizing and removing stay reachable.

What sokkel-tui changes to follow: the configure tool where the app gives one, remove's
`destructive-hover` paint under the pointer, the size menu's widths as the grid offers them, and the
ASCII `=` for the size glyph. Its renderer record moves with its next record batch. Done in the
contract.

### C33. The code editor's selection, bracket matching and find bar in cells

From the proposal's section c33: code-editor had no `cells` (c12 point 4 asked for one), and
sokkel-tui drew the selection, the matching bracket and the find and replace bar by its own reading.
**Decided** (2026-12-07), on the owner's delegation, point by point; written into code-editor's
`cells`, `keyboard`, pieces and paints, and `index.json`'s `colorDepth.ansi16.faintWash`:

- **1, the selection:** sokkel-tui's reading (`cells.pieces.selection`). Each selected cell on the
  selection's flat ground keeping its syntax ink; a selected line break is the one cell after its
  line's last character, as a terminal editor shows it. In sixteen colors and without color,
  reverse video. The toggle is now a sixteen-color rule (`faintWash`): a mark drawn in reverse video
  on a line already reversed (the focused active line, a line mark) turns the reversal back, so its
  cells are drawn plain and the mark still shows. The selection's `focus` paint is gone: sokkel-ui
  draws the selection alike with focus or without, and the ring that paint held was the bracket's.
- **2, the matching bracket:** sokkel-tui's reading, on a piece of its own. `matchingBracket` is now
  a piece with a `focus` paint, `primary/22` and a 1px `primary/50` ring, as sokkel-ui's
  `.cm-matchingBracket` draws it, so `code-editor.base.focus.matchingBracket` holds its flat ground
  and flat ring (`#c7deea` and `#80b5cf` in tidevann light). Both brackets take that ground,
  underlined in the ring's flat color, the outline's reading in a cell; in sixteen colors reverse
  video and underlined (`faintWash` names it), so a pair is told from a one-character selection. A
  bracket in a string or a comment is none, and one with no partner is not marked, as sokkel-ui's
  editor draws no `nonmatchingBracket` paint.
- **3, the keys:** sokkel-tui's reading, in `keyboard`, which listed no selection keys before: Shift
  with an arrow, Home, End, PageUp, PageDown, Mod+Home or Mod+End extends the selection (CodeMirror's
  standard keymap); Mod+A selects everything; `selectLine` is Alt+L on the web (Ctrl+L on a Mac),
  and Ctrl+L in cells, where no binding is an Alt chord (principle 17), so a terminal that loses
  Shift with Home or End still reaches a selection; Mod+C, Mod+X and Mod+V copy, cut and paste. In
  cells Ctrl+C copies rather than quits while a selection is held, and the terminal's own paste
  arrives as bracketed paste, put in as typed.
- **4, the find bar:** sokkel-tui's reading, with three changes (`cells.pieces.searchPanel`,
  `searchField`, `searchButton`). The top rows inside the box across the gutters, on `searchPanel`'s
  flat ground, its pieces a column in and a column apart and wrapping as the web's flex does, a rule
  row under it in its rule, which also parts it from the text in sixteen colors. A field is a
  one-row control, 24 columns down to a third of the bar and at least 12, its phrase as the
  placeholder; a switch `checkbox-off` or `checkbox-on` and its phrase. The changes: the bar's fields
  and buttons have their own pieces and paints, `searchField` and `searchButton`, as sokkel-ui's
  `.cm-textfield` and `.cm-button` draw them, rather than the outline button's, whose dark ground
  (`input/30`) and hover (`hover`) differ from the web's `background` and `accent`; the close is the
  `x` icon (`glyphs.json` has no `close`), in `muted-foreground` at the first row's end, its phrase
  in the status line on focus; and `regexp` stays in the bar's order, a renderer without a pattern
  engine leaving it out as drift, since that is the renderer's lack, not the grid's. `all` is left
  out where a renderer holds one selection range: so does sokkel-ui's editor, which sets no
  `allowMultipleSelections`, so its `all` and Mod+Shift+L make the one main range. Finding for
  sokkel-ui: its bar shows an `all` button that selects one match.
- **5, the matches:** resolved, as C27, C28 and C31 resolved their washes rather than drop them.
  sokkel-ui washes a match `warning/24` and the current one `warning/48`, so `searchMatch` is now a
  piece, `code-editor.base.rest.searchMatch` and `code-editor.base.selected.searchMatch`, with their
  flat grounds (`#f0e2c9` and `#e1c493` in tidevann light, `#3b2e18` and `#735525` dark). The
  current match differs from a selection: it is drawn on its own `selected` ground, as the web lays
  the mark over the selection that it is. The underline stays for sixteen colors only, where a wash
  takes the plain ground (`faintWash`): a match underlined in warning's index, the current one
  reverse video and underlined, as the selection it is.
- **6, the words:** not spec words. sokkel-ui's catalog (`messages/en.json`) has no message for the
  find bar: its words are CodeMirror's `phrases`, which the app passes keyed by their English, with
  no message id to check. `appText.phrases` now lists them all, the find bar's (Find, Replace, next,
  previous, all, match case, regexp, by word, replace, replace all, close), those said to a screen
  reader (current match, on line, replaced $ matches, replaced match on line $), go to line's and
  the fold marks', so every renderer names them alike, keyed by the phrase. They become words with
  ids when sokkel-ui's catalog carries them.
- **7, focus:** sokkel-tui's reading, with one change. With focus in the bar the box keeps its focus
  edge, while the active line, its number and the matching bracket wait for the text's focus;
  Escape closes the bar into the text, keeping its query for the next Ctrl+F; Enter and Shift+Enter
  in the query move between matches, Enter in the replace field replaces. The change: Tab does not
  go round the bar. It goes through its controls in their order, and from the close into the text,
  which follows the bar in the web's order; Shift+Tab from the query field leaves the editor
  backward. The line variant has no bar.

What sokkel-tui changes to follow: the bracket pair's ground and underline read from
`code-editor.base.focus.matchingBracket` (its `flat.ground` and `flat.ring`) in place of
`focus.selection`, which is gone; the matches on `searchMatch`'s flat grounds, the current one on
its `selected` ground rather than the selection's, the warning underline in sixteen colors only;
the bar's fields and buttons read from `searchField` and `searchButton`; the close drawn as the `x`
icon; Tab leaving the bar for the text rather than going round it; `regexp` left out as drift. Its
renderer record moves with its next record batch. Done in the contract.

### C36. The chart's other kinds in cells

From the proposal's section c36: chart lists 28 kinds, and its `cells.pieces.plot` read only lines
and areas. sokkel-tui drew six more (`ChartPanel` with `ChartKind`) and sokkel-ui's `BarGauge` by
its own reading, each on the time series' pieces (c4, c14). **Decided** (2026-12-07), on the
owner's delegation, point by point; written into chart's `cells` (its `plot`, `series`, `tooltip`
and legend notes and `cells.note`), its `hidden` state, `glyphs.json` and `index.json`'s
`colorDepth.none`:

- **1, bars up:** sokkel-tui's reading (`cells.pieces.plot`). A category a band of the plot's
  columns, a fifth left between categories, its bars centered, each at most 3 columns
  (`barMaxWidth`, 28 px); grouped series side by side a column apart where the band has the room;
  a bar in `spark-levels`' eighths up from the zero line (the axis' foot where the scale starts above
  zero) and down below it; stacked series share the bar, positives up and negatives down.
- **2, bars along:** sokkel-tui's reading. The categories at the start in `muted-foreground`,
  right-aligned, cut at a third of the width; the axis line down after them (the box's `down`); a
  row a bar, grouped series a row each, a blank row between categories where there is room, stacked
  ones sharing a row; value figures under the plot at its start, middle and end, `grid-dot` down at
  the middle and the end, targets and steps `dashed-down`, marks `dashed-across`. `glyphs.json`
  gains `bar-levels`, the eight left blocks (`▏` to `█`); their ASCII forms are what rounding to a
  whole cell gives (a blank under half, `#` from half), not sokkel-tui's `@`, so a whole bar cell in
  ASCII is `#` here and in `shades`.
- **3, a bar that starts inside a cell:** said by the contract, and kept in eighths further than
  the proposal (`cells.pieces.series`). In truecolor and 256 colors the lower part-block in the
  ground below (the panel's, or the lower segment's color) as ink over the bar's color as ground,
  as stacked time series draw. The change: in sixteen colors the panel's ground is the terminal's
  own, which no index names as an ink, but reverse video draws it: the cell is reversed with the
  bar's index as its ink, so the block shows in the terminal's ground and the eighths stay. In
  ASCII, and without color where one cell would hold two shades, ends round to whole cells, a stack
  rounding each boundary from the bar's start so its whole stays true.
- **4, without color:** sokkel-tui's reading, with one change, and the rule asked for:
  `colorDepth.none` now says a chart's series take a shade each by their order from the darkest
  (`glyphs.json` `shades`, `█▓▒░`, ASCII `#+:.`, a fifth taking `█` again), their legend swatches
  drawn in it. The change: the first series, `█`, keeps its eighths at a free end, since a
  part-block in the default ink on the default ground needs no color; the others end on whole
  cells. Grouped bars keep their column apart.
- **5, a waterfall:** sokkel-tui's reading, with sokkel-ui's numbers. Bars up from where the last
  ended to its running total, 5 columns at most (the web's `min(40, 62% of the band)`, not
  `barMaxWidth`); rises `good`, falls `critical`, the total `chart-2` (`tones` in
  `legend-waterfall.ts`; not the spec's palette's first), `colors` naming others for the words
  Rise, Fall and Total; each step joined to the next bar by `dashed-across` in `muted-foreground`
  on the row that holds its end. The legend Rise, Fall and Total; said `10  Change -18, Total 18`,
  a rise with its `+`, as the web's tooltip writes it.
- **6, a gauge:** sokkel-tui's reading, for every dial shape (`arc`, `ring`, `half`, `bands`,
  `needle`): the figure in the statistic role in its step's color with its unit, the name under it
  in `muted-foreground`, a blank row, the stat tile's meter (c4) with the steps' colors as a row of
  `rule` under it and the scale's ends under that; rows drop in that order where the body is short.
  No figure is the missing glyph over an empty track.
- **7, a bar gauge:** the reading is sokkel-tui's, recorded in chart's `cells.note` with one
  number set (the name cut at 11 columns, the web's 6rem; the figure 5 columns at least, its
  `min-w-10`); `gradient` and `basic` both flat. **No `bar-gauge` part now.** sokkel-ui's `BarGauge`
  is a dashboard panel of its own (`ChartFrame` round a list of meters, not an ECharts kind), and
  the chart family's staging puts it in stage 2 with `GaugePanel`, one spec each where a kind adds
  pieces of its own (Scope, the chart family, staged). That stage is not specified yet, so a part
  written for one renderer's cells reading tonight would run ahead of the web's spec; the reading
  waits in chart's cells and moves into the stage-2 spec (likely its own part, as stat-panel and
  time-series-panel are) when that stage lands. **Landed (2026-12-19):** stage 2 made it
  `parts/bar-gauge`, which holds the reading now; the gauge's (6) and the heatmap's (8) moved into
  `parts/gauge-panel` and `parts/heatmap-panel`.
- **8, a heatmap:** sokkel-tui's reading, with the several-token scale refined. A row a series, a
  band of columns a category, a column apart where the band is 3 or wider; a one-token scale (the
  web's ramp from the card in seven steps) in `shades`' four glyphs in that token, yes: the glyph's
  coverage stands for the mix, which a cell cannot draw. A scale of several tokens is, on the web,
  the first token at 10 and 45 percent into the card, then each token (`scaleColors` in
  `kinds/categories.ts`): in cells the first two levels are the first token's `░` and `▒` and each
  token after a whole block, rather than every level a whole block. Without color, the four shades.
  `showScale` a row under the axis; a missing cell the missing glyph; said `08, Mon  12`.
  `glyphs.json` gains `shades` (`░▒▓█`, ASCII `.:+#`), lightest first.
- **9, a donut:** sokkel-tui's reading: a bar of its slices in `bar-levels`, two rows where there is
  room, the total over it in the statistic role with the `total` word, the legend with each slice's
  figure under it; a hidden slice leaves the bar, the others sharing it, as the web's ring does. The
  change: the pie is read too, as the same bar without the total, which sokkel-ui leaves to the ring
  (`pie = slices(false)`), rather than left out.
- **10, a funnel:** sokkel-tui's reading. Every stage in `chart-2` (or its own from `colors`): the
  web's fade per stage (`chart-2` from 80 down to 35 percent into the card, `stageColor`) is a mix
  with no resolved paint, so a cell cannot draw it (principle 20). Said with `chart.ofFirst`.
- **11, heights:** sokkel-tui's reading, in chart's `cells.note`; lines and areas take the same
  eight-row plot as bars up.
- **12, left out:** sokkel-tui's reasons kept, with the pie taken in (9) and step read as the time
  series' stepped line (c14). Scatter, histogram, boxplot, bullet, range, fan, stream, dual, linked
  and the candlestick wait for a later round; radar, rose, rings, sunburst, treemap, sankey and
  parallel are not read at a panel's size; calendar follows the heatmap.
- **The hidden legend entry:** the web fades the whole entry (`opacity-disabled` on the list
  legend's button), so chart's `hidden` state now carries that fade as an effect on `legendItem`
  and the resolver gives `chart.base.hidden.legendItem` a `faded.hidden` form (`#acafb3` in
  tidevann light, `#595f67` in dark), as other parts' faded states have one; sokkel-tui's `faint`
  stand-in goes. The hidden swatch is hollow as on the web: `glyphs.json` gains `swatch-hollow`
  (`□`, ASCII `o`), in the faded ink, which carries the state without color and in ASCII where a
  struck name cannot. The state's `means` said 60 percent; it is `disabled-opacity`, 0.5.

What sokkel-tui changes to follow: `bar_levels` and `shades` read from `glyphs.json` (`bar-levels`,
`shades`), the ASCII bar cell `#` with ends rounded, not `@`; a hidden legend entry in
`chart.base.hidden.legendItem`'s `faded.hidden` ink with the `swatch-hollow` glyph; the reverse-video
part-cell in sixteen colors rather than rounding there; without color, the first series' eighths
kept at a free end; a waterfall's bars at most 5 columns and its total in `chart-2`; a heatmap of
several tokens with the first token's two shades; the pie as the donut's bar without the total. Its
renderer record moves with its next record batch. Done in the contract.

### C37. The composer's drop, dictation and video dialog in cells

From the proposal's section c37: composer's `cells` held the mention list alone, and sokkel-tui's
record said "Not yet: dictation, the drop overlay and the video dialog". A terminal has no drag over
it, no microphone and no video of its own. **Decided** (2026-12-07), on the owner's delegation,
point by point; written into composer's `cells` (its note and the `attach`, `dictate`,
`dictationStrip`, `failure`, `fileChip`, `videoChip` and `audioChip` pieces), its words and
`glyphs.json`:

- **1, the drop is a paste of paths:** sokkel-tui's reading, as message-composer's cells already
  say (c21). With `onAttach`, a paste of nothing but paths to files that exist is the drop, wherever
  focus is in the composer, and is never typed; any word that is not such a path leaves the paste
  text. `accept` is read by the name, since a terminal hands over a path and no type; the taken
  files go to `onAttach` and the rest to `onRefuse`, from the same paste.
- **2, no over state and no overlay:** sokkel-tui's reading. A terminal reports no drag over it, so
  the `over` state and `dropOverlay` are not drawn, and `drop` belongs in attach's tip: the status
  line says attach's name and then `drop` while attach has focus (`Attach files  Drop files to
  attach them`). Not nowhere: a drop a reader cannot learn of is a feature lost, and attach is where
  files come in.
- **3, dictation is the app's:** sokkel-tui's reading, with one change. The app records, turns
  speech into text and gives the state; the composer draws it, takes its keys and puts the text in
  at the caret as `insertTranscript` does. The microphone, its check while it hears, its faded
  stop while it transcribes (a Tab stop still, principle 13), the cancel in attach's place, the
  strip, the failure rows and the Escape after the mention list's, as proposed. The change: the
  level is in `primary`, the web's bars while listening (`BarVisualizer`), not `foreground`, and the
  words heard in `muted-foreground`, as the web's. **`dictation.refused`:** the word is sokkel-ui's
  (`composerDictation.refused` in its catalog, "Allow it for this site to dictate."), and every
  renderer reads that catalog (principle 24), so the contract does not change it and allows no
  renderer phrase of its own. It was a finding for sokkel-ui (Findings that need a call): word it
  for any renderer. **Resolved** in sokkel-ui: "The microphone is not allowed. Allow it to
  dictate.", which the contract carries from its pin.
- **4, the video:** sokkel-tui's reading. A file's row with `play` before its name, one stop as
  every file: Enter and Space play it, Delete and Backspace remove it; played, parts/dialog at `lg`
  titled by the file, closed by `close`, its 16:9 body (C10) on `terminal` handed to the app for
  the video and its controls (principle 21). **The word:** no media player is a part of the
  contract (Scope), but the composer already names its chip with the video player's own message,
  `videoPlayer.play` (sokkel-ui's chip says `${play} ${name}`), so composer's words gain
  `player.play`, Play, keyed by that id as a word a part takes from another keeps that part's id
  (principle 24). No `video-player` part now: sokkel-ui's `VideoPlayer` and `AudioPlayer` and
  sokkel-egui's `VideoPlayer` are a family of their own, noted in Scope. **The glyphs:**
  `glyphs.json` gains `play` (nf-cod-play, `►`, ASCII `>`; not `▶`, which an emoji font may draw)
  and `mic` (nf-cod-mic, sokkel-tui's own `⌽`, ASCII `m`, c16 item 8), which the microphone draws.
  The struck microphone and the other call glyphs of c16 item 8 stay open.
- **5, audio:** a plain file's row, its duration (m:ss) as its detail where it has none; no
  waveform. The web's waveform is not a picture of the recording but the player's scrubber, filled
  to where the sound has reached and pressed to seek it; the sound is the app's, so a renderer in
  cells has nothing to fill or seek, and a waveform drawn there would be a control that does
  nothing. clip-timeline's `spark-levels` waveform is a clip's content on a track, which a cell
  can show; this one is a player's.

What sokkel-tui changes to follow: the level drawn in `primary`, the words heard in
`muted-foreground`; `mic` and `play` read from `glyphs.json` rather than drawn by hand; the
refused failure says the catalog's `composerDictation.refused` (or the app's own), with no phrase
of sokkel-tui's; a recording's row a file's with its duration and no waveform. Its renderer record
and drift move with its next record batch. Done in the contract.

### C38. The camera wall's asleep wake and facts in cells

From the proposal's section c38: camera-wall's `cells` ended "the asleep state, its wake and the
facts are not yet read for cells", though the resolved file holds their paints (`wake` at rest,
hover and focus, and `fact`, each with a flat form over `terminal`), and sokkel-tui drew both by
its own reading. **Decided** (2026-12-07), on the owner's delegation, point by point; written into
camera-wall's `cells` (its pieces `wake`, `fact`, `enlarge` and `picture`) and `keyboard`, and
`glyphs.json`. No paint changes: every form named is resolved already.

- **1, the asleep picture:** sokkel-tui's reading (`cells.pieces.picture`). The poster or last frame
  is the app's like any other picture and handed back with the rest, its dimming to 60 percent the
  app's too: a renderer in cells lays no opacity over cells another draws and mixes nothing
  (principle 20). The state chip's dot is `terminal-faint`, as offline's.
- **2, the wake:** sokkel-tui's reading for its place and look (`cells.pieces.wake`): one row in the
  middle of the picture cells, clear of the chips' row and the name's row, a pad column, `moon`, a
  column, the words cut with an ellipsis, a pad column, at most nine tenths of the tile, on `wake`'s
  flat ground. It does not read as mere text where it matters: over the app's picture the row is a
  band of `terminal` across it, the button's ground; with no picture drawn the web's own button
  sinks into the tile too (`terminal/75` over `terminal`), so the cells read as the web does. Not
  left as it resolves under the pointer: `wake`'s hover (`terminal/90`) and rest both flatten to
  `terminal`, and the tile has no ground darker than that, so a cell cannot show the web's
  darkening. The wake under the pointer takes the tile's own hover flat ground instead
  (`camera-wall.base.hover.tile`'s flat form, `terminal-foreground` at 5 percent over `terminal`),
  the one lift toward the ink a cell can show and the one the tile's button already takes; in
  sixteen colors and without color reverse video, as the tile's hover by `faintWash`. This is a
  cells reading of a paint that exists, as C10 drew the span at its hover form, rather than a new
  key: unlike C27, C28 and C31, whose washes had no opaque form at all, the wake's forms are
  resolved and only coincide. Over a poster on the web the darker hover is still the spec.
- **3, the moon alone:** `terminal-faint`, as proposed, not a resolved form. `terminal-foreground`
  at 60 percent has none, offline's `video-off` at 50 is read as `terminal-faint` already, and
  `terminal-faint` is the asleep dot's own ink, so the asleep tile is quiet in one ink. A new piece
  for one cell of a lone mark is not worth the key.
- **4, enlarge after the wake:** yes, its own Tab stop after the wake, as the web's is
  (`cells.pieces.enlarge`). sokkel-ui leaves the tile's own button out under a wake but keeps the
  `IconButton` on a tile drawing the app's picture, and its DOM puts it after the wake. One stop a
  tile cannot hold both: Enter on the wake wakes, so enlarge would be reachable only by the pointer.
  Its focus is the ring beside its three columns in the button's flat ring (T4), reverse video
  without color, `enlarge`'s words in the status line. A tile without the app's picture keeps the
  wake as its one stop. The wake itself is sokkel-tui's reading: a stop whether or not the wall has
  `onFocusChange`, the tile's ring left off; the spec's `keyboard` now says so, with Enter on the
  wake.
- **5, the moon:** `glyphs.json` names `moon` among the glyphs, not the icons: `☾` (U+263E, one
  cell, no emoji form) and ASCII `z`, sokkel-tui's own. No Nerd Font form: the icons are codicons
  (`vendor/nerd-fonts.json`), no codicon draws a moon, and the closed eye (`nf-cod-eye_closed`)
  reads as hidden, not asleep. The same reason left `video-off` without one.
- **6, the facts:** sokkel-tui's reading as the note's `fact` piece: chips after the name on the
  foot row, the name keeping its width, the facts right-aligned in what is left, whole chips only,
  the last going first; told apart by their spacing, since `fact` flattens to the name row's own
  `terminal`.
- **7, a fact's icon:** not named from `glyphs.json`. The web's is a node the app gives, and the
  facts are the app's own and open-ended (battery, signal, how far behind live, whatever else a
  camera reports); naming three would read as a closed set the part does not have. The icon stays
  the app's glyph, measured, one cell, left out where none is given; an app wanting the contract's
  forms names any `glyphs.json` icon (`clock` is there) and has its renderer draw it in the
  reader's set. The label is said in the status line under the pointer, as the web's title shows on
  hover.

What sokkel-tui changes to follow: the wake under the pointer on the tile's hover flat ground
(reverse video in sixteen colors) rather than drawn alike; enlarge a Tab stop of its own after the
wake on a tile drawing the app's picture; `moon` read from `glyphs.json` rather than its own. Its
renderer record moves with its next record batch. sokkel-egui draws in pixels and the wake and
facts already; this cells reading asks nothing of it. Done in the contract.

### C39. The kiosk in cells

From the proposal's section c39: patterns/kiosk (preview) had no `cells` note, and sokkel-tui drew
the frame by its own reading and asked for it as the note. **Decided** (2026-12-07), on the owner's
delegation, point by point; written into kiosk's `cells` (its pieces `frame`, `head`, `actions`,
`clock`, `figures`, `stage`, `aside` and `foot`) and `keyboard`. No paint changes and no new glyphs.
The schema's `cells.sizes` is keyed by the spec's `sizes`, so the wide and stacked paddings are the
frame piece's (2 columns from md) with the stacked column said in its note, as the shell's page
carries its two insets.

- **1, the breakpoint:** sokkel-tui's reading. The room's 768 is md's 90 columns, measured on the
  frame's own width, not the window's, as the web's container query is: from 90 columns the aside
  stands beside the stage and the side padding is 2 columns (16); below, everything stacks and it is
  1 column (12). Down, the padding and the gaps are a blank row at regular and none at compact,
  wide or not, since 12 and 16 are both one row by the cell rules.
- **2, the head:** sokkel-tui's reading, one detail settled. One row: the mark at the columns the app
  gives it, a column, the title in the page-title role cut with the ellipsis and taking the room
  left, then the actions and the clock, each a column after what stands before it; the actions' 4
  rounds up to the column a focus ring stands in. Where the ends do not fit with the title given no
  room, they go onto a second row with no blank row before it (4 is under 12). The order they go in
  is the web's flex wrap: the last item first, so the clock alone, then the actions with it, both
  from the second row's start a column apart (sokkel-egui's parked frame does the same).
- **3, the clock's size:** it stays one row. Block figures over several rows are not taken up, for
  four reasons. A cell has one size (`cells.rules`): the reader's terminal sets how large text is,
  and a terminal on a wall is given a larger font for its distance, which enlarges every piece
  together, as the web's statistic role is large beside a page title that is large too; three- or
  five-row figures would enlarge the clock alone, out of the frame's proportion. Rows are what a
  terminal lacks: point 6 leaves the stage 8 rows in an 80 by 24 window, and a five-row clock would
  take the head's row and four of them, or force the head to wrap. Neither `glyphs.json` nor the
  cell rules have block figures, and a set of them (ten figures, a colon and a space, in Unicode
  and ASCII, at a stated height) would be a typeface of the contract's own for one piece. And the
  clock is app text the reader may select or a reader may say; figures drawn from blocks are
  neither. So from md the clock is the statistic role (bold) and below it text.page at 500 is the
  page role (plain), as proposal c11 reads a plain stat's number: its weight and its place at the
  head's end carry it. A renderer may not draw it larger.
- **4, counters per row:** sokkel-tui's reading. 144 is 17 columns and 12 one: as many equal
  columns as fit, at most as many as there are, one column where the room is narrower; each row
  filled to its ends, its tiles as tall as the row's tallest; rows a blank row apart at regular.
  Four in a row at 80 columns, six from 111, ten at 200.
- **5, the aside's width:** sokkel-tui's reading: 30, 38 and 46 columns, 2 columns after the stage
  and as tall as it, scrolling by itself with the scroller in its last column; stacked, under the
  stage at the rows it asks for. What a status wall shows in it is the status wall's own layout.
- **6, the stage's least rows:** 8, as sokkel-tui keeps. 288 is 17 rows, more than an 80 by 24
  terminal has with a head, counters and a strip; 8 is a third of 24, enough for a map's outline or
  a short list, and the frame scrolls down under it rather than shrinking it further.
- **7, scrolling:** the keys go into the pattern's `keyboard` for every renderer, not only cells.
  Nobody points at a wall, and the web already has them: the frame is a scroll container
  (`overflow-y-auto`) and the browser moves the scroller nearest the focus with PageUp, PageDown,
  Home and End wherever the focused element does not take them, the aside while focus is inside it.
  The keyboard list now says so, where the focused stop does not take the key: the aside while the
  focus is in it beside the stage, otherwise the frame, and the aside beside the stage while the
  frame fits its room (sokkel-tui's reading for that case, where the web's keys would reach the
  document instead). Never sideways. In cells the scroller is in the room's last column, the
  content a column narrower, as a scroll view's.
- **8, the rest:** sokkel-tui's reading, as the pattern says: the frame on `background` in
  `foreground`; the actions the app's buttons, icon buttons as a rule, quiet in `muted-foreground`
  until hovered, their names in the status line while focused; Tab through them, then the stage,
  the aside and the foot in the order the app names its stops; the foot the rows the app asks for,
  never shrinking; the label not said, a terminal having no reader to say it to. The shell's full
  screen, with the page flush to the content's edges since the frame pads itself, is the frame's
  place on a wall.

What sokkel-tui changes to follow: PageUp, PageDown, Home and End scroll the aside beside the
stage while the focus is in it (its `Kiosk::handle` gives them to the frame first and to the aside
only while the frame fits), so the app tells it where the focus is. Its head already wraps in the
web's order, and the rest it draws as the note now stands. What sokkel-egui changes to follow: its parked frame takes PageUp,
PageDown, Home and End where the focused widget does not (egui's `ScrollArea` has no paging keys of
its own), scrolling the aside while the focus is in it beside the stage and the frame otherwise. Its
clock, breakpoint and stage height are in pixels and unchanged. sokkel-ui scrolls by the browser's
own keys while the focus is in the frame; with nothing focused, or with the frame fitting and the
aside taller, the browser sends them to the document, a gap for its next round. No renderer record
moves here; each moves with its next record batch. Done in the contract.

### T1. The sixteen-color paints

The `ansi-*` tokens say what each of the sixteen indices looks like in a sokkel terminal. They do not
say which index a part's paint takes when a renderer has only sixteen colors: the terminal's own
theme decides what the indices look like there, so the nearest by color is meaningless.

- **a.** A role map: grounds and inks take the terminal's defaults; `critical` and `destructive` red,
  `warning` yellow, `good` and succeeded green, `primary`, `ring` and the accent blue,
  `muted-foreground` and `faint` bright black; hover, selection and the active row reverse video.
- **b.** The nearest of the sixteen `ansi-*` colors of the current theme, by OKLab, for each paint.
- **c.** No sixteen-color mode: below 256 colors, draw as with no color.

**Recommendation: a**, written as a `colorDepth.ansi16.paints` map from token to index, so a part's
meaning survives any terminal theme and matches what principle 22 asks without color. b looks right
only in a terminal whose palette is sokkel's.

**Decided a** by the owner (2026-11-17): `index.json`'s `colorDepth.ansi16.paints` maps each color
token a paint names to `default` (the terminal's own), `reverse` (hover, the accent, a selection,
the active row) or an `ansi-*` index (critical and destructive red, warning yellow, good green,
info, primary and the ring blue, the quiet inks and edges bright black, the kind colors by hue);
a token it leaves out takes `default`. Written into principle 22; `check.py` holds the map to
colors and indices. Done.

### T2. The scrim in cells

What is under a dialog, a drawer or the palette, in cells. The scrim (`scrim`, `shade/10` under a
dialog) covers cells of any color, which may be the app's own run-time colors, so it cannot be
resolved ahead of time.

- **a.** Each cell's colors flattened under the scrim at run time, sRGB source-over as a browser
  composites: the one blend a renderer is allowed, an exception written into principle 20.
- **b.** The faint attribute on every cell under the layer.
- **c.** Every cell under the layer drawn in two resolved colors, the scrim flattened over
  `background` and `faint` over that, keeping the glyphs.

**Recommendation: a** in truecolor and 256 colors, since the blend is a single known operation the
resolver already performs (the paints' `flat`) and the web draws exactly that; **c** in sixteen
colors and with no color, where there is nothing to blend. b is ruled out: faint varies by terminal,
the reason disabled inks became `faded`.

**Decided** by the owner (2026-11-17), as recommended: in truecolor and 256 colors each cell under
the layer is flattened under the scrim at run time, sRGB source-over, the one blend principle 20
allows; in sixteen colors and with no color every cell under it is drawn in two fixed colors
(`ansi-bright-black` ink on the default ground, plain without color). Written into principles 20
and 22 and `index.json`'s `colorDepth.underLayer`; the overlays' cells notes no longer wait on it.
Done.

### T3. An edge on a one-row control

A button or a field's control is one row in cells (principle 21), which leaves no room for an edge
above and below. An outline button then reads as a ghost one, and a field is set apart only by its
ground.

- **a.** Brackets in the edge's flat color at the ends, `[` and `]`, inside the padding.
- **b.** One-eighth blocks (`▏`, `▕`) at the ends in the edge color, brackets in ASCII.
- **c.** No edge in cells; the ground alone.

**Decided b** by the owner (2026-11-17): the one-eighth blocks at the ends in the edge's flat color,
inside the padding, the ground keeping its width; `[` and `]` in ASCII. Written into principle 21,
`index.json`'s cell rules, and `glyphs.json` as `edge-start` and `edge-end`; the one-row parts'
cells name them. Done.

### T4. Keyboard focus in cells

There is no room outside a cell for the focus outline. The spike marks a focused row with a lead bar.

- **a.** The `focus-mark` glyph in `ring` at the piece's start column, the piece's paints unchanged;
  reverse video where a piece has no start column of its own (a button in a row).
- **b.** Reverse video always.

**Decided** by the owner (2026-11-17), refining a: a focused one-row control (a button, a field's
control, a select's trigger) draws a bar (`┃`; `>` and `<` in ASCII) in `ring` in the cell beside
each end, outside its width, in the one-column gap the parts' cells keep between controls, as
`focus-ring-offset` keeps the outline off the box; it stays visible where the ring and the ground are
one color (tidevann dark's default button). Without color, the control in reverse video. A row of a
table or a list takes `focus-mark` in `ring` at its start, so a focused row and a selected one stay
apart. Written into principle 21, `index.json`'s cell rules, and `glyphs.json` as `focus-ring-start`
and `focus-ring-end`. Done.

### T5. One name for the egui renderer

**Done** (owner, 2026-11-17): the egui renderer is `sokkel-egui` everywhere, its repository
`github.com/winterop-com/sokkel-egui`. `sources`, `rendererSpecific` and `drift` take `sokkel-egui`
as `renderers` does, the schema with them, and `index.json` no longer notes a second name. A
renderer that reads those keys takes the new name with its next contract pin.

## Scope: what the contract does not cover yet

sokkel-ui changed or added these on 2026-11-17, and none of them is a part the contract specifies.
Each is noted here rather than specified in passing; the owner decides when each family enters the
contract.

| What landed | Where it would go | Question |
|---|---|---|
| `CountryLayer` (maps): countries filled by a value per ISO 3166-1 alpha-3 code; `MapView`'s `export` control, `fallbackBasemap` and `handle`; `Basemap`'s `geometry` | No map part is specified; the README's order puts add-ons (charts, maps) at step 7, "to come" | Should the maps add-on enter the contract (a `map-view` part with its controls, words and basemap fallback first, the layers after), and when? |
| `NetworkGraph`'s `layout="force"`, `GraphCanvas`'s `onNodeDrag` | No graph part is specified | Same question for the graph add-on |
| A chart spec's `statuses` | **Decided:** charts enter the contract (owner, 2026-11-17). `parts/chart` covers `statuses` | Done; the rest of the family is staged below |
| `CheckboxField`'s `dot` and `quiet` | **Decided** (decision 16): parts of their own, `parts/checkbox-field` (with `CheckboxList` and the bare box) and `parts/switch-field` (with the bare switch); `text-field`'s frame does not grow, and `board-item-panel`'s steps name `parts/checkbox-field` | Done |
| `TimeRangePicker`'s `times` and `clock`; its `min`, `max` and `maxDays` (2026-12-19: the calendar offers no day outside them or further from a first day than `maxDays` reach, a preset reaching back further is turned off, the longest span said as `timeRange.longest`), with `RangePreset`'s `days` | **Specified:** `parts/time-range-picker`, with the dashboard's time range (charts, stage 3 below); `parts/date-field` holds the calendar it opens | Done |
| `CodeEditor`'s `onFollowLink`, `activeLine: 'always'` and required-key snippets | `parts/code-editor` (stable) | Done |
| `Chip` (its tones, hues, sizes, toggles, removal and menu), with `StatusChip`, `FilterChip` and `TagChips` | **Specified:** `parts/chip`; `FilterChip` and `FilterBar` are `parts/filter-chip` and `parts/filter-bar` (C31) | Done |
| `Tree`'s `openOnChoose`; `TrackList`'s `href` and windowing | None of these is specified | Leave them out until an egui or terminal app needs one? |
| `Markdown`'s `live` and `highlight` | **Decided:** specified in `parts/markdown-view` with the rest of the markdown view | Done |
| The media players: sokkel-ui's `VideoPlayer` and `AudioPlayer` (`components/media`), sokkel-egui's `VideoPlayer` | No part is specified; composer names a video's chip with `videoPlayer.play` (C37) and passes the rest through `words.player` | Should the media players enter the contract as parts of their own (their controls, words and captions), and when? |
| The terminal add-on (`packages/terminal`): `TerminalView`, a full xterm.js terminal that sends keys and paste through `onData` and takes output through its handle's `write` (`readOnly` for a view), the connection the app's; and `Terminal`, commands and what they wrote after a prompt, streamed, with copy and clear in a title bar (`terminal.*` words, `exited` a message). Both paint from the theme's tokens, the terminal face and the sixteen `ansi-*` colors (`colorDepth.ansi16`) | No part is specified; an engine add-on on xterm.js, as the maps are on MapLibre. Its words are in the catalog (principle 24) and its colors are tokens, so a renderer reads those already | Should it enter the contract as a part of its own (its frame, toolbar, words and states), and when? A terminal renderer is a terminal already and draws none of it |

### Parts sokkel-ui has, specified

The parts sokkel-egui built before they had a spec are all specified now, as they are in sokkel-ui
11f3a2b: `group-label`, `unfoldable`, `choice-list`, `badge` (with `kind`), `stat` (with size
`lg`), `description-list` (with `columns`), `api-link`, `issue-count`, `server-menu`, `item-card`
and `sortable-grid`, each with egui's state in its `renderers` and `drift`. `Badge`, `Stat` and
`DescriptionList` had no spec of their own to extend, so each is a part. `EntryGrid` is no part:
sokkel-ui draws it as `parts/table` grouped, banded and editable, and the table spec now names
`editing` and `cellFocus`.

### The chart family, staged

The owner decided on 2026-11-17 that charts enter the contract, specified as they are in sokkel-ui
(`packages/charts`, `docs/charts.md`). The first stage is in: what egui builds first and what every
later stage stands on.

| Stage | Parts | State |
|---|---|---|
| 1 | `chart` (the look every kind shares: axes, grid, the series palette and `statuses`, the tooltip, the legend, the missing dash), `dashboard-panel` (the frame: head, tools and menu, states), `stat-panel` (with thresholds and the target meter), `time-series-panel` (series, fills, threshold lines and `ThresholdLegend`) | Specified, stable |
| 2 | The kinds egui needs next, one spec each where a kind adds pieces of its own: `gauge-panel` (`GaugePanel` and the gauge kind's five dials), `bar-gauge` (`BarGauge`), `heatmap-panel` (`HeatmapPanel` and the heatmap kind's cells and scale); bar, line and area add no pieces, so their options (`stack`, `stacks`, `horizontal`, `gap`, `quiet`, `baseline`, `fill`, `smooth`, `fit`, `dashed`) are in `chart` | Specified, stable |
| 3 | The dashboard around the panels: `dashboard-grid` (`DashboardGrid`), `dashboard-row` (`DashboardRow`), `dashboard-arrange` (`DashboardArrange` and its edit mode, `useDashboardEdit` and `DashboardEditActions`), `variables-bar` (`VariablesBar`), `time-range-picker` (`TimeRangePicker` with its presets and limits), `refresh-control` (`RefreshControl`, `useRefresh`) | Specified, stable |
| 4 | The other kinds and panels: donut, pie, scatter, histogram, boxplot, waterfall, funnel, bullet, radar (`RadarPanel`), rose, rings, dual (`ComboPanel`), treemap, sunburst, sankey, calendar, parallel, stream, step, range, fan, linked; `ChartPanel`'s data view and export, `ChartGrid`, `ScoreTable`, `BarPanel` | To come |

Each stage is specified as sokkel-ui draws it, with its stories as specimens, and egui and the
terminal record their states as they build.

Stage 3 is in (2026-12-19), as sokkel-ui 9f4ff04 draws it, its stories in `specimens.json`. The
grid has a part of its own, so its widths are said once: a span reads the grid's own width wide
from 896 px and tablet-wide from 672 (Tailwind's `@4xl` and `@2xl` containers), which in cells are
107 and 80 columns. dashboard-panel's cells note had read them as 1024 px (122 columns) and 640 px
(76); it now points to the grid's, and sokkel-tui's reading is drift on `parts/dashboard-grid`.
sokkel-egui has built the grid and draws the rest in part (its drift says what is left) but the
row; sokkel-tui has the grid and the arranged tools, and none of the rest. Neither is building them
now. The new parts have no cells reading but the grid's and the arranged tools' (C35): the row, the
palette and the end, the variables bar, the range picker and the refresh control wait for
sokkel-tui's proposal. A message id may now hold a hyphen after its first dot
(`dashboardArrange.spans.two-thirds`), as the catalogs key the spans by their names.

The terminal read the kinds of stages 2 and 4 that a cell can hold ahead of their specs (C36):
stage 2's readings are in the gauge, bar gauge and heatmap panels' `cells` now, and stage 4's stay
in chart's `cells`.

## Tokens the specs ask for

**Landed in sokkel-ui 0.25.0:** the control heights per size, `density.control-xs`,
`density.control-sm`, `density.control`, `density.control-lg`, 24/28/32/36 at regular and one step
smaller at compact. Every control reads them, and they resolve in `tokens.resolved.json`.

**Decided and adopted in sokkel-ui 0.28.0** (2026-11-14). Each is defined in sokkel-ui's
`tokens.json`, used there in place of the literal, and named by the specs:

| Token | Value |
|---|---|
| Focus ring | `focus-ring-width` 2 and `focus-ring-offset` 2; the invalid ring `invalid-ring` (`critical` at 20 percent in light, 40 in dark) and `invalid-ring-width` 3 |
| Disabled | `disabled-opacity` 0.5 |
| Motion | `motion-fast` 100 ms, `motion-base` 200 ms, `motion-ease` ease-out (Tailwind's curve, 0, 0, 0.2, 1); all stilled when motion is reduced |
| Busy release | `busy-release` 5000 ms: how long a busy palette or dialog holds before it offers Stop waiting (F23, as refined); not motion, so never stilled |
| Layers | `layer-drawer` 40, `layer-dialog` 50, `layer-popover` 60, `layer-toast` 70, so a popup opened in a dialog shows over it |
| Elevation | Structured: each `elevation-*` is layers of x, y, blur, spread and color (`elevations` in the resolved file); `elevation-dialog` added, `elevation-pop` until a theme sets its own |
| Inks | `page-title-ink` and `section-head-ink` fall back to `foreground`, so the `a\|b` fallback is gone from the grammar |
| Breakpoints | `breakpoint-md` 768 and `breakpoint-lg` 1024, the values Tailwind's `md` and `lg` use |
| Scroll bar | `scrollbar-width` 10, on a solid track whose room is kept |

**Asked by sokkel-tui, landed in sokkel-ui #659:** `ansi-black` to `ansi-bright-white`, the sixteen
ANSI colors `TerminalView` gives xterm, defined in `tokens.json` and read by the terminal add-on in
place of its own map (`colorDepth.ansi16`).

**Later:** a named spacing scale (the specs keep exact part spacings meanwhile), and the state
mixes (`secondary-hover`, `row-critical`, `row-warning`), resolved as paints until a theme needs
them.

**CSS-only, by design:** `density.page-inset` (a `cqi` clamp; egui takes its wide and narrow ends by
the content's width) and `scrollbar` (the colors of the browser's own scroll bars).

## What does not fit egui's immediate mode

| Web | egui | In the specs |
|---|---|---|
| Styling from context (`:has()`, `in-data-[slot=...]`, `aria-expanded`) | Every one must be passed | Rule 2: explicit options (`iconPlace`, `inGroup`, `opensMenu`, `inRow`, `inSection`) |
| A part sized by its content in a wrapping row | Wraps only before a child of known size | Rule 3: fixed heights and width rules |
| `:focus-visible` | Focus is focus. Keyboard-only focus requires the renderer to track the last input kind, a key or a pointer, and draw the ring only after a key | Rule 4: `on: keyboard` or `any` per focus state; specimens reach focus by Tab |
| A disabled button that is still focusable, its reason on focus | Disabled widgets are not focusable, and tooltips show on hover | `Sense::focusable_noninteractive` (sokkel-egui does this now), and the tooltip shown on focus |
| A scroller whose bar keeps its room | Bars float over the content unless the scroll style is solid | The shell gives the content's bar `scrollbar-width` (10) and a solid track |
| How long a new page's heading is waited for before focus moves (3 s) | Its own frame timing | Renderer-specific (`Shell`'s `routeKey`); not in the contract |
| Transitions, `animate-pulse`, spinners | Explicit animation, and a repaint each frame | Durations are `motion-fast` and `motion-base` on `motion-ease`; specimens run with motion stopped |
| Media queries and container queries | Only the available rect | Breakpoints as px (rule 5). The table stacks by its own width, which egui knows; the page inset takes its two ends |
| A route (`#/settings`), Back, deep links | No URL | A route is app state with a back stack; settings-open keeps the page under it |
| An inert page under a dialog, focus returned on close | `Modal` blocks input; focus return is the widget's job | The shell spec lists Escape order and focus return |
| Hover known at once | Hover comes from last frame's rects, one frame behind | Specimen runners run frames until the board settles |
| Fonts | Applied a frame after they are set | Handled in egui; runners skip the first frame |
| A 16px text input on a phone (zoom guard) | No such zoom | Web-only, listed as renderer-specific |
| Accessible names from the DOM | AccessKit from `WidgetInfo` | Specimen targets are role and name, so custom-painted parts (table rows) must report theirs |
