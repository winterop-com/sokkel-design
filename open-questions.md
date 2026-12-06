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

### 3. Versioning: in lockstep with sokkel-ui

Decided **a** before 1.0: `index.json`'s `version` is the sokkel-ui release the contract ships in
(0.28.0), and egui states the sokkel-ui version whose contract it meets. Revisit at 1.0. Done.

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

### Words and their message ids, and this round's findings

**Done** (owner's standing instruction to fix them; sokkel-ui #689, #690, #691): every English
count word groups its thousands as the ICU messages do ("1,200 errors"), and a number in a plain ICU
argument is written in the locale, a year with `::group-off`; the specs' samples say "1,200". The
words that had no catalog message have one: `letter.to` (the recipients listed in the locale),
`secretField.replaceLabel` (given the label as it reads mid-sentence), `repeatedGroup.item` (the
place from 1) with `itemAction`, `first` and `last`, every schema issue (`schema.*`, `sayIssue`),
and the panel's column names (`panel.*`). `secretField.setWhen` takes the live relative time (a
node) and `schemaForm.say` an issue and a schema, so they still format, `null` in their specs.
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
  `overflow-hidden`; the spec records it (`filter-chip`'s focus state) and asks sokkel-ui for the
  button's focus outline, which would then be a paint here.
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
| `CheckboxField`'s `dot` and `quiet` | No checkbox or field-family part beyond `text-field` | Should `text-field`'s frame grow a checkbox and switch field (their label, help, `dot` and `quiet`), or should they be a part of their own? `board-item-panel` names `quiet` through its checklist meanwhile |
| `TimeRangePicker`'s `times` and `clock` | No range part yet; `parts/date-field` (stable) now holds the date field it opens | Specify the range picker with the dashboard's time range (charts, stage 3 below)? |
| `CodeEditor`'s `onFollowLink`, `activeLine: 'always'` and required-key snippets | `parts/code-editor` (stable) | Done |
| `Chip` (its tones, hues, sizes, toggles, removal and menu), with `StatusChip`, `FilterChip` and `TagChips` | **Specified:** `parts/chip`; `FilterChip` and `FilterBar` are `parts/filter-chip` and `parts/filter-bar` (C31) | Done |
| `Tree`'s `openOnChoose`; `TrackList`'s `href` and windowing | None of these is specified | Leave them out until an egui or terminal app needs one? |
| `Markdown`'s `live` and `highlight` | **Decided:** specified in `parts/markdown-view` with the rest of the markdown view | Done |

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
| 2 | The kinds egui needs next, one spec each where a kind adds pieces of its own: bar, line, area, gauge (`GaugePanel`, `BarGauge`), heatmap (`HeatmapPanel`) | To come |
| 3 | The dashboard around the panels: `DashboardGrid`, `DashboardRow`, arranging and editing, `VariablesBar`, the time range (`TimeRange`, `TimeRangePicker`), refreshing | To come |
| 4 | The other kinds and panels: donut, pie, scatter, histogram, boxplot, waterfall, funnel, bullet, radar (`RadarPanel`), rose, rings, dual (`ComboPanel`), treemap, sunburst, sankey, calendar, parallel, stream, step, range, fan, linked; `ChartPanel`'s data view and export, `ChartGrid`, `ScoreTable`, `BarPanel` | To come |

Each stage is specified as sokkel-ui draws it, with its stories as specimens, and egui and the
terminal record their states as they build.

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
