# Changelog

The contract's minor is the release train's (open questions, D3): sokkel-ui, sokkel-tui and
sokkel-egui release `x.y.0` against the contract's `x.y` the same day, and a breaking change in any
of them moves the minor. Patch versions are each repository's own. Parts have no version of their
own (D4); a change to a part is a line here under its name.

## Unreleased

- street-map (preview, new): a quiet ground of streets in the theme's own colors, light and dark, with the
  names of places upright and those of streets along them, from vector tiles or from streets the app has
  itself, its credits always written. sokkel-gpui builds it in two rounds.
- kiosk: a renderer that takes the counters themselves may take a row of anything else beside them.
- settings-page, key-caps, command-palette, page-state and text-field: sokkel-ui builds the settings page,
  the caps of a sequence and of a shortcut, the launcher, `line` and a text area's `onSubmit`. The specs
  name its options where they differ, and `onActive` tells a result of the app's own search by its id.
- hotkey-field stays native only: a browser cannot hear keys pressed in other programs.
- map-middle (preview, new): a cross in the map's middle and a button that takes the place it stands
  on, so a place can be set without a pointer. sokkel-gpui builds it this round.
- kiosk: how each renderer keeps the screen awake while the wall is shown (`rendererSpecific`). No
  option of the pattern: on the web the app asks with `useWakeLock`.
- settings-page, hotkey-field and key-caps (preview, new): an app's settings filling a window of their
  own, with dense rows that follow the density in a quiet card and an error on a setting; a field that
  records keys and leaves it to the app which may be had; and the key caps by themselves. sokkel-gpui
  builds them this round; sokkel-ui has the caps (`Kbd`), without a sequence's then.
- hotkey-field: `recordAtStart`, which records as the field is first drawn, for a hotkey just added.
- A preview part may start in a native renderer: `check.py` fails a `missing` sokkel-ui record on a
  stable part only.
- command-palette: `inPage`, the palette as the whole of a launcher's window, with `onQuery`,
  `onHeight`, `folded` and `mark`; and, there and over the page, a row's second action on Tab (`tab`),
  the active row told (`onActive`, `startAt`), what was chosen before over the list (`trail`,
  `onBack`), and the app's own order (`filter` `given`). sokkel-gpui draws it; the others are partial.
- shell: what sokkel-gpui adds for an app: a held panel that keeps its column past the sheet, a window
  that is no phone, and whether something hangs open.
- page-state: `line`, one quiet line with no box and no padding where a section's rows would be.
  text-field: `onSubmit` on a text area, with `submitKey` `enter` or `modEnter`. table: an icon
  before a cell's text (`layout.cellIcon`). sokkel-gpui draws all three; the others are partial in
  the first two.
- rail: the mark, the icons and the labels stand still while the rail collapses and expands, its edge
  passing over them (`layout.widthEase`). With `trafficLights` a rail that collapses is toggled
  by its mark in both states, with a tooltip, and is 81 wide collapsed: the mark and the icons stand
  centered under the window's buttons (`layout.underLights`), and nothing stands beside those.
- renderers: sokkel-gpui (gpui, winterop-com/sokkel-gpui) is the fourth, in `index.json`, in every
  part's and pattern's `renderers` and `sources`, and in the schema, which now requires its record.
  Read at e224d77, it has 156 of the 157 built (the shell with them) and one partial, with what is
  left in `drift`: diagrams in markdown-view. No part changes, so the version stays.
- `scripts/renderers.py` also fails when a path in a part's `sources` is no file in that renderer's
  checkout. date-field's for sokkel-egui and markdown-view's for sokkel-ui are corrected.
- chart and time-series-panel: a lone point, a figure on a line with none before or after it, is a
  dot 5 across, always shown, in every kind that draws a line (`lonePoint`), so a series with one
  figure no longer looks empty. sokkel-ui draws it as of ea2e535 (its PR 1206) and sokkel-egui as
  of ed5558c (its PR 164); sokkel-tui plots it, save on some dashed lines, in drift.
- gauge-panel, heatmap-panel, sub-nav, dashboard-arrange, checkbox-field, switch-field, line-items
  and markdown-view: sokkel-egui built as of ed5558c (its PR 164), and dashboard-row and
  variables-bar as of 4f501a1 (its PR 163). rail: its `ribbon` built, `scrollFade` stays in drift.
  time-range-picker: partial, the calendar's arrow keys and loading in drift.
- progress-cell, refresh-control and bar-gauge: sokkel-egui built as of c65728c (its PR 162): the
  progress cell in a data table's cell, the refresh arrow turning while a refresh runs with the
  interval in the catalog's words, and the bar gauge's frame options, basic mode and format. Their
  sokkel-egui drift entries are removed.
- dashboard-arrange: sokkel-tui partial as of 86b0984 (its PR 142): edit mode, the widget palette,
  the end drop zone, each place's outline and the keyboard pick-up, read in cells as sokkel-tui's
  proposals c124 and c125 say. Edit and Reset stay words only, as glyphs.json has no pencil and no
  rotate-ccw, and a pointer drag still moves the panel live with no preview; both are in drift.
- dashboard-row and variables-bar: sokkel-tui built as of 61a05d1 (its PR 137), read in cells as
  sokkel-tui's proposals c122 and c123 say.
- sub-nav: sokkel-tui built as of ce4d82d (its PR 139), read in cells as sokkel-tui's proposal
  c126 says, the spec having no `cells` note yet. switch-field and markdown-view: sokkel-tui built
  as of b0432de (its PR 141), the switch field's long label and reason wrapping and a shut label
  keeping its ink, and markdown links' `links.label`. rail: sokkel-tui's `ribbon` built as of
  b0432de; `scrollFade` stays in drift.
- time-range-picker: sokkel-tui built as of a68d7cd (its PR 140), read in cells as sokkel-tui's
  proposals c130 to c133 say: no lead icon, as glyphs.json has no `calendar-range`; Tab keeps to
  the popover as the tui's other layers do; a single picked day applies as a one-day span, as
  react-day-picker's range does in sokkel-ui.
- rail: a narrow column, collapsed or a strip (with or without labels), whose places are taller
  than it scrolls with no scroll bar taking its width and never sideways, its entries keeping their
  width, and fades its top and bottom edges where more waits (anatomy `scrollFade`; layout
  `scrollFade` 40, `scrollFadeReveal` 96, `scrollPadding` 40). The expanded rail keeps its scroll
  bar. sokkel-ui built as of 85750d2; sokkel-egui and sokkel-tui drift on it. The pin moves to
  sokkel-ui 85750d2.
- freshness, playback-timeline and run-timeline: a date and a time written together are joined by
  the mark the locale's short date and time use, each written apart in the locale's words and
  order: Nov 17, 11:00:00 in English and 17. nov., 11:00:00 in Norwegian in every browser, where
  Intl alone joins them as Nov 17 at 11:00:00 in Safari (the system's locale data on macOS). A long
  or full date keeps its locale's own joining. The freshness tooltip's form is stated (Nov 17, 2026,
  11:00:00 AM). sokkel-ui built as of e152d5d (dateTimeWriter in lib/dates). The pin moves to
  sokkel-ui e152d5d, whose tokens are those of main, so only the commit moves in the resolved file.
- bar-gauge, gauge-panel, heatmap-panel and dashboard-grid: sokkel-tui built as of 23c7545 (its PR
  138): a gauge panel and a heatmap panel of their own, `formatValue`'s places where `decimals` is
  left out, `format`, the missing figure in the first step's color, the bar gauge's figure 5 wide at
  least, the heatmap's first row at the bottom and its scale from 0, and the grid's widths at 107
  and 80 columns. Their sokkel-tui drift is closed.
- progress-cell, checkbox-field and refresh-control: sokkel-tui built as of 4ecc77c (its PR 136).
  The progress cell's quiet pieces with no `faded.quiet` form (good, done, zero, failed) keep their
  color, dimmed (sokkel-tui's proposal c118); the refresh control is read in cells as sokkel-tui's
  proposal c119 says, its spec having no `cells` note yet.
- no-access (preview, new): the full-window screen for an account that is signed in but cannot use
  the app, drawn outside the shell: the app's bar (`parts/top-bar` as AppBar draws it, the mark and
  the name, no palette), and centered under it in a column at most 448 wide, 24 apart, a 48 icon
  tile on `muted`, the title (`noAccess.title`) in `text.page-title` over the reason (the app's, or
  `noAccess.reason`) at `text.sm` in `muted-foreground`, the account card (`card`, a `border` edge,
  `radius-surface`, padded 16 by 12) with a 36 round avatar on `primary`, `noAccess.signedInAs`,
  the name at weight 450 and the detail, then the row of ways on: the app's `action`, then Sign out
  (`noAccess.signOut`, `parts/button` outline at md, busy with `busy`). The row is the card's width,
  so an action that takes the full width (a form) is as wide as the card, with Sign out wrapping
  under it, as sokkel-ui draws it from ae0a646 (its row was as narrow as its content before).
  sokkel-ui built as of ae0a646; sokkel-egui and sokkel-tui missing. The pin moves to sokkel-ui
  ae0a646, whose tokens are those of main, so only the commit moves in the resolved file.

## 0.46.1

A patch of the contract: progress-cell is new, in preview, a bar and its count for a table's
progress column, and markdown-view gains `links.label`, the words a link with no label of its own
shows. Both add to what the contract says and change nothing an app already uses. The pin moves to
sokkel-ui aabcbdf, whose tokens are those of 3a3557a, so only the commit moves in the resolved file.

- progress-cell: sokkel-ui built as of 5208266 (its PR 1186), the commit its main holds, where the
  record named the branch commit 5c66397. sokkel-egui and sokkel-tui stay missing.
- progress-cell (preview, new): how far a thing with counted steps has come, small enough for a
  table's cell: a track 4 tall on `muted` and the count after it (`2/3`) in the code face at
  `text.xs`, 8 apart. Partial in `primary` (`tone` `good` paints it good), `good` once every step is
  done, `critical` with `failed`; the count in `muted-foreground`, `faint` with nothing done and
  `critical-ink` when failed; `quiet` fades the whole cell to `disabled-opacity`. `countChars` gives
  a column's cells one room for the count so the bars line up; nothing changes at compact density. A
  column sorts by the share done, a thing with no steps as 0. A progressbar named by
  `progressRing.label` and valued by `downloadButton.progress` ("2 of 3"), so it adds no message.
  A part of its own rather than a meter option or a table cell kind: it reads a count, not a share
  against bounds, and stands in a table's `cell` as the chip does. sokkel-ui built as of 5c66397;
  sokkel-egui and sokkel-tui missing.
- markdown-view: sokkel-ui built as of 6cc9f2e (its PR 1189): `MarkdownLinks.label` gives the
  words a `[[link]]` with no label of its own, and a note embed drawn as its framed link, shows, as
  a text node. Its record goes back to built; sokkel-egui's and sokkel-tui's stay partial, a drift
  entry each.
- markdown-view: `links.label(target, heading)`, the words a `[[link]]` with no label of its own
  shows, such as a note's title for its path, so `[[runbooks/sync-inventory]]` reads "Syncing the
  inventory". A link's own label (`[[target|words]]`) wins and the function is not asked; none or
  empty words keep the link's own. `target` is what stands before the link's first `#`, trimmed and
  as written, a vault's prefix included (`harbor:runbooks/sync-inventory`), and `heading` what
  stands after it, or none, as the tree's `wikiLink` and `embed` hold them. The words are drawn as
  text, never read as markdown or HTML, and a note embed drawn as its framed link takes them too.
  `onOpen`, `href`, `exists` and `embed` still get the target. sokkel-ui is partial until its round
  lands; sokkel-egui (as of 4b5ff68) and sokkel-tui (as of 42ad68a) are partial, a drift entry
  each.
- call-bar, emoji-picker, issue-count, reaction-bar, time-range-picker, tour and tree-select: their
  sokkel-ui sources add `ui/popover-engine.ts`, where Base UI's popover now comes from since
  sokkel-ui d57a6e5 (its PR 1181) fetches it after the page is drawn. dropdown-menu's add
  `ui/deferred.tsx` and `ui/deferred.shared.ts`, which now hold the fetching and the stand-in's
  handover that moved out of `ui/deferred-menu.tsx`, and `ui/deferred-menu.shared.ts`, whose
  `standInOpens` decides which keys open the menu from its stand-in. Nothing the specs say changes.

## 0.46.0

The contract for the 0.46 release train: sokkel-ui, sokkel-tui and sokkel-egui each release 0.46.0
against it. The chart family's second and third stages are specified (the gauge, bar gauge and
heatmap panels, then the dashboard around them: its grid, rows, arranging, variables bar, time range
picker and refresh control), checkbox-field and switch-field are parts of their own (decision 16),
sub-nav is new and the rail gains `ribbon`, and the 39 parts and patterns that were preview are
stable, so none is left in preview. Decisions 15 and 16 are written into the parts with their
follow-ups, and `check.py` recounts the specimens and holds `specimens.md` to the list. The pin
moves to sokkel-ui 3a3557a, whose tokens are those of 707f354, so only the commit moves in the
resolved file; messages/en.json carries the sub-nav's three new words (`subNav.show`,
`subNav.folded`, `subNav.unfolded`).

- specimens: `Patterns/Dashboard panels/Targets` is no longer `new`, since sokkel-ui has the story, so
  three stay new, as `specimens.md` says. `check.py` holds the entries marked `new` to the rows
  marked (new) in `specimens.md` and to the number of new ones its prose gives.
- specimens: recounted, 169 stories across the full matrix (2028 captures) and 135 pair captures
  (270), 2298 per side; the count had stood at 1916 since b83d0ba. `specimens.md` lists the six
  paths it lacked (the board's cards, columns and swimlanes, and three toasts), and `check.py`
  recounts the list and fails when the count in either file, or the Markdown list, falls behind.
- rail and sub-nav: sokkel-ui built as of 19a5a2b (its PR 1173): Rail's `ribbon`, and SubNav's
  `open`, `defaultOpen` and `onOpenChange` with the fold from its edge (a drag below half of
  `minSize`, ArrowLeft at the narrowest), its closed edge and its live region. Its drift entries are
  removed and its records go back to built; sokkel-egui's and sokkel-tui's stay. The pin moves to
  that commit, bringing `subNav.show`, `subNav.folded` and `subNav.unfolded` into messages/en.json,
  and sub-nav's `messages` names them.
- rail: `ribbon`, for an editor's ribbon, a strip whose presses switch a sidebar beside it. The
  presses carry the selection: a press while active wears its piece's active paints (an icon
  entry's or a strip tile's wash, an expanded row's wash and bar) in place of the pressed ones, with
  `aria-pressed`, and no place, parent or flyout row is marked as shown, so with the sidebar folded
  nothing is. The place shown keeps `aria-current`, which a reader hears apart from a press. Off by
  default. sokkel-ui (as of ff3cd6f), sokkel-egui (as of ec8e76b) and sokkel-tui (as of f668d06)
  have no ribbon: a drift entry each, and the three records go partial.
- sub-nav: new, stable, specified as sokkel-ui draws `SubNav` (the second column beside the rail),
  with `open`, `defaultOpen` and `onOpenChange`, opt-in through `onOpenChange`: a drag of its edge
  below `foldBelow` (half of `minSize`, 96) previews the fold, fading the column to 0.4, and a
  release folds it; ArrowLeft at the narrowest folds it from the keyboard, focus staying on the
  closed edge, whose Enter, Space or ArrowRight open it again; each fold and opening through the
  edge said in a live region (`show`, `folded` and `unfolded` are new words, their message ids named
  once sokkel-ui's catalog holds them); the width kept and eased as far as motion allows. sokkel-ui
  (as of ff3cd6f) is partial until the fold lands, a drift entry; sokkel-egui (as of ec8e76b) is
  partial, with no fold, no line, keys or reset on its edge, and no title, actions or `from`;
  sokkel-tui is missing.
- The editor parts leave preview: shell-panel, pane-tabs, dock-layout, tree, asset-grid,
  component-section, scene-canvas, viewport-overlay, axis-gizmo, transform-tools, transform-space
  and the kiosk pattern are stable, their sizes, paints, effects and layout checked against
  sokkel-ui (its `parts.test`, which skipped them while they were preview). Every renderer had
  built each of them with no drift left, and no open question names them.
- The editor parts' paints are what sokkel-ui draws where the specs read it otherwise, as the
  checks found. component-section: the title at 450 (the `font-weight-medium` token, sokkel-ui's
  `font-medium`), where it said 500. transform-space: the button at 450, where it said 500, in the
  ink of the bar it stands in (`inherit`, popover-foreground in a viewport-overlay's bar), where it
  said foreground. transform-tools: a tool at rest in the bar's ink (`inherit`), where it said
  foreground. asset-grid: a tile at rest in its surface's ink (`inherit`), where it said
  foreground. axis-gizmo: an end's letter at 500 (`font-weight-semibold`), where it said 600, and
  its focus ring against the end, with no offset. sokkel-egui draws each of these already (the
  medium and semibold weight tokens, foreground where its surface's ink is foreground, the gizmo's
  ring flush on the end), and a cell draws the weights as before, so nothing changes on screen
  there.
- scene-canvas: the viewport's focus ring is inside it, `focus-ring-offset` in (`inset` all), as
  its anatomy said and sokkel-egui and sokkel-tui draw it; the paint gave it outside. sokkel-ui drew
  it outside, where the canvas over the box and any container that clips the viewport hid it, and
  as of d33af32 (its PR 1167) draws it on a layer over the canvas, inside the box.
- checkbox-field and switch-field: new, stable, specified as sokkel-ui draws `CheckboxField` (with
  `CheckboxList` and the bare box, `Checkbox` and `PlainCheckbox`) and `SwitchField` (with the bare
  `Switch` at md and sm), each the whole row its label, with their stories as specimens (open
  questions, decision 16: parts of their own, text-field's frame unchanged). sokkel-ui built, its
  help mark wearing the controls' focus outline as of eb1edd1 (its PR 1163); sokkel-egui
  partial on both; sokkel-tui missing the checkbox field and partial on the switch field, its
  cells from proposal c46. renderer-symbols names sokkel-egui's `Checkbox` for the checkbox field.
- board-item-panel: a step is parts/checkbox-field's row with quiet checked, its box and label that
  part's. component-section: its box is parts/checkbox-field's box, bare, where it named
  yes-no-field's, which has none.
- gauge-panel, bar-gauge, heatmap-panel: new, stable. The chart family's second stage (open
  questions, the chart family, staged), specified as sokkel-ui draws `GaugePanel` with the gauge
  kind's five dials, `BarGauge`, and `HeatmapPanel` with the heatmap kind's cells and scale, their
  stories as specimens. The terminal's readings of the gauge, the bar gauge and the heatmap (C36, 6
  to 8) moved out of chart's `cells` into theirs. sokkel-ui built (its parts.test adapters, and
  `BarGauge` now taking `error`, `technical`, `onRetry` and `stale`); sokkel-egui and sokkel-tui
  partial, with their drift.
- chart: bar, line and area add no pieces of their own, so their options are here: `stack`
  (`stacked`, `percent`), `stacks`, `horizontal`, `gap`, `quiet`, `baseline`, `fill`, `smooth`,
  `fit` and `dashed`, with the stacked bars' edge, the tight and stacked gaps and the baseline's
  height in `layout`. sokkel-egui partial as of ec8e76b8, with drift on the options it lacks.
- dashboard-grid, dashboard-row, dashboard-arrange, variables-bar, time-range-picker,
  refresh-control (new, stable): charts stage 3, the dashboard around the panels, as sokkel-ui
  9f4ff04 draws it. The grid's twelve columns and its widths by its own width (wide from 896,
  tablet-wide from 672) and its dense gap; a collapsible row of panels with its count; arranging
  (the outline, the tools, the drag and its landing line, the palette and the end) and edit mode
  (Edit, Reset, Cancel, Done over a draft); the variables as labeled chips with the range and the
  refresh at the bar's end; the range picker's presets, custom span, `times`, `clock`, `min`,
  `max`, `maxDays`, a preset's `days`, `from` and `to`, `presetSpan` and `presetFits`, and words
  `timeRange.*` with `longest`; the refresh control's group, pause, intervals and `useRefresh`.
  sokkel-egui and sokkel-tui recorded as they stand: built, partial with drift, or missing.
- dashboard-panel: its cells width points to parts/dashboard-grid, which reads the spans wide from
  107 columns (896 px) and tablet-wide from 80 (672 px), the widths sokkel-ui's container queries
  use; the note had said 122 (1024 px) and 76 (640 px). sokkel-tui's reading is drift on the grid.
- schema: a message id may hold a hyphen after its first dot (`dashboardArrange.spans.two-thirds`).
- open-questions: stage 3 of the chart family is specified, and the scope row for the range picker
  is answered.
- one-time-code-field, phone-number, code-readout, countdown, swatch-picker, reference-field and
  schema-form leave preview: they are stable, their sizes, paints, effects and layout checked
  against sokkel-ui's components (its `parts.test`). Every renderer had built each of them with no
  drift left.
- code-readout, countdown and swatch-picker: their medium weight is the one sokkel-ui draws. Its
  `font-medium` is the `font-weight-medium` token, 450, where the specs read it as 500.
  code-readout: the expired word 450. countdown: the time 450. swatch-picker: the chosen name 450.
  Nothing changes on screen: sokkel-egui draws the token already (`Weight::Medium`), and a cell
  draws neither 450 nor 500 bold.
- reference-field: the clear and pick buttons gain the `hover` state sokkel-ui and sokkel-egui
  draw: washed in `hover`, the glyph in `foreground`. The buttons stand on `field`. A disabled field
  is on `input/50` at `disabled-opacity` with the cursor `not-allowed`, as sokkel-ui and
  sokkel-egui draw it. The field's ink stays `foreground`, as the other fields' and sokkel-egui's:
  sokkel-ui's field set none of its own and took the ink of what held it, which on a popover in some
  themes is not foreground; its field now sets it.
- swatch-picker: `disabled` states its effect, as sokkel-ui draws it: `disabled-opacity` and the
  cursor `not-allowed` on each tile.
- The field and money parts leave preview: number-field, money-field, money-choice-field, money,
  line-items, slider-field, vector-field, property-row and segmented are stable, their sizes,
  paints, effects and layout checked against sokkel-ui (its `parts.test`). Every renderer had built
  each of them with no drift left; the one difference the checks found is below.
- line-items: the labels, the sums and the total are in the ink of what holds them (`inherit`, as
  money's sum is), where the spec gave `foreground`, and the total is at 500, the
  `font-weight-semibold` token sokkel-ui's `font-semibold` draws, where the spec read it as 600.
  sokkel-ui is unchanged. sokkel-egui already draws the total at `Weight::Semibold`, and a cell
  draws it bold as before. The lines' flat ink is the page's foreground on the background and a
  card, but not on a popover in every theme (darkroom's dark), and sokkel-egui draws them in
  `foreground` whatever ink holds them: a drift entry, so its record is partial.
- The map, transit, calendar and call parts leave preview: map-area, map-layer-toggle, map-note,
  map-search, line-badge, departure-board, service-notice, agenda, repeat-field,
  series-scope-dialog and call-stage are stable, their sizes, paints and layout checked against
  sokkel-ui (its `parts.test`, which skipped them while they were preview; the map area's area
  read from its style layers, the call stage's least column width from its grid). Every renderer
  had built each of them with no drift left, and the renderers' proposals they cite (sokkel-egui's
  f10 to f12, sokkel-tui's c41 and c73 to c76) are already written into them.
- agenda: the day's head takes the ink around it (`inherit`), as sokkel-ui draws it, where the spec
  gave `foreground`. Its flat form is the page's foreground, so nothing changes on screen, and
  sokkel-egui and sokkel-tui, which draw the page's ink, stay built.
- dropdown-menu: sokkel-egui's proposal f46 settled under decision 11's rule (open questions,
  decision 15's follow-up). A trigger the app draws itself takes its finger hit area as the
  library's own do, as f2 has it for the tooltip, which immediate mode forces; the triggers
  sokkel-egui's parts drew by hand took none, which it did not, and as of 8bca380 (its PR 149) each
  is sensed with a finger square on a phone (`finger_hit`), the menu standing by the trigger as
  drawn. Written in the trigger's anatomy and rendererSpecific; no drift entry is left.

## 0.45.0

The contract for the 0.45 release train: sokkel-ui, sokkel-tui and sokkel-egui each release 0.45.0
against it. A minor because sokkel-tui and sokkel-egui each carry breaking changes, marked in their
changelogs (sokkel-tui's `StatusTile::detail_lines` and `TaskState::chip` giving a status's color;
new struct fields in sokkel-egui, `ChartSpec` and `ChartAxis`'s `min_step` among them). A status
chip has a paint for every status, a chart's value axis has a least step that a time series panel's
`decimals` sets, and the drift sokkel-egui and sokkel-tui had left is built, or settled by decision
11's rule (decisions 14 and 15). The pin moves to sokkel-ui 1409dc3, whose tokens are those of
707f354, so only the commit moves in the resolved file; its catalog gains `timeRange.longest`
(the time range's longest span), which messages/en.json now carries.

- alert-ticker: sokkel-egui as of 4b5ff68 (its PR 144): `Motion::System` reads the system's
  reduced-motion setting (macOS, Windows, GNOME, the browser's on wasm) where `install` sets egui's
  animation time, so the slide and the pulse hold still when the system asks for less. Its drift
  entry reduced motion is removed; the part has none left. The sokkel-egui records that say how a
  part stills say the system's reduced motion too, as of 4b5ff68: comparison-slide, coverage-layer,
  departure-board, freshness, link-layer, lower-third, map-follow, markdown-view, scene-canvas,
  status-line, status-wall, steps-slide, task-card, toast and track-layer (open questions, decision
  15's follow-up).
- filter-bar: sokkel-egui as of 47cc88d (its PR 145): a date's value, and a between's From and To,
  are a bare DateField with its calendar, the filter's text read as a day and written back as
  YYYY-MM-DD, today from the system clock or `FilterBar::today`. Its drift entry a date is typed as
  text is removed; sokkel-egui has none left on the part.
- chart and time-series-panel: sokkel-egui built as of d355ad9 (its PR 142) and sokkel-tui as of
  e0a6987 (its PR 130). sokkel-egui: `ChartSpec::min_step` on every value axis a spec draws, linked
  panels sharing one scale too, `ChartAxis::min_step` for each axis of a two-axis chart, and
  `TimeSeriesPanel::decimals` setting it to one step of the last place written. sokkel-tui:
  `ChartPanel::min_step` and `right_min_step`, the least step one step of the last place `decimals`
  writes where neither is set, `TimeSeriesPanel` alike. Their drift entries minStep and decimals'
  least step are removed; neither part has drift left.

- Settles the drift sokkel-egui had left that its platform or its API may explain, with its
  proposal f2, by decision 11's rule (open questions, decision 15).
  - freshness: a renderer that draws every mark in one pass may have each read the clock as it is
    drawn, for the shared clock. repeat-field: the rule may be held in the platform's own types,
    its repeat module giving days. task-card: `startedAt`, `endedAt` and `now` are instants, and
    the title and each end's name may be text. tooltip: a trigger the app draws itself takes its
    finger hit area where the tooltip comes after the trigger is sensed (f2). kiosk: `figures` may
    take the stats themselves. sokkel-egui's drift entries for each (the shared clock, value holds
    days, times, finger hit area, figures are stats) are removed; none of these parts has drift
    left, and each has its rendererSpecific or its trigger's anatomy.
  - alert-ticker: sokkel-egui's reduced motion stays drift (it can read the system's setting where
    egui does not). filter-bar: sokkel-egui's date typed as text stays drift (its own DateField has
    the calendar the web's date input offers).

- command-palette: sokkel-egui built as of ef28444 (its PR 141): See all, a failed search's words over
  Retry, the debounce with the stale results' wait, and a result's words marked. Its drift entry not
  built yet is removed; the part has none left.
- text-field: sokkel-egui compared side by side with sokkel-ui's stories in light and dark as of
  ef28444 (its PR 141): nothing differs. Its drift entry not compared yet is removed; the part has
  none left.
- task-card: sokkel-tui as of ebfa6e0 (its PR 129) draws the state's chip from the status chip
  paints, pending in `chip.status-pending` and executing in `chip.status-running`; its drift entry
  pending's chip is removed (proposal c13, item 4). chip: sokkel-tui as of ebfa6e0 and sokkel-egui
  as of 43beebd (its PR 139) draw a status chip from those variants.
- chart and time-series-panel: sokkel-ui built as of 5cfbc94 (its PR 1158): `minStep` as ECharts'
  `minInterval` on every value axis a spec draws and as the least step of shared scales, and the
  dashboard panels' `decimals` setting it to one step of the last place written. Its drift entries
  minStep and decimals' least step are removed; sokkel-egui's and sokkel-tui's stay.

- filter-bar: sokkel-egui as of 82ee4f5 (its PR 140): the fields menu and a set's values always
  hold their search, and a chip removed by its keys gives the focus to the next chip, or to Add
  after the last. Its drift entries search past eight rows only and focus after a keyboard remove are
  removed, with the part's prose's three older sokkel-egui differences (all built since).
- filter-chip: sokkel-egui built as of 82ee4f5 (its PR 140): order picked and an option's row drawn
  by the app. Its drift entry no order picked, no option row is removed; the part has none left.
- rail: sokkel-egui built as of 82ee4f5 (its PR 140): markHref as a link home on the head's mark and
  name and a strip's tile, and expanded with onExpandedChange held by the app. Its drift entry link
  home and expanded is removed; the part has none left.
- alert-ticker: sokkel-egui moves on every interval with motion off, as the spec asks (as of a917ce2).
  Its drift entry reduced motion (holds still) is removed; the one on the system's setting stays.
- board-item-panel: sokkel-egui built as of 8aa9603 (its PR 138): the description wraps as
  text-pretty does, and the bar shows no tooltip of its percent. Its drift entries description wraps
  greedily and bar's percent in a tooltip are removed; the part has none left.
- freshness: sokkel-egui as of 8aa9603 (its PR 138): the tooltip's time in the app's locale or the
  mark's, on its zone's wall clock (Freshness::locale, Freshness::zone). Its drift entry the
  tooltip's time is removed.
- kiosk: sokkel-egui as of 8aa9603 (its PR 138): without a label the frame is no named region. Its
  drift entry region named by the title is removed.
- message-composer: sokkel-egui built as of 8aa9603 (its PR 138): the empty Send and its chevron in
  muted-foreground. Its drift entries not built yet (built as of 52bb81b) and an empty send and
  chevron are removed; the part has none left.
- page-header: sokkel-egui built as of 8aa9603 (its PR 138): the chips and the meta 6 under, wrapping
  4 apart; the back button control-sm square, a finger square on a phone. Its drift entries meta line
  and back size are removed; the part has none left.
- repeat-field: sokkel-egui as of 8aa9603 (its PR 138): the weekday toggles a group named by On, and
  a disabled field's number and date fields on the disabled ground. Its drift entries weekdays not a
  named group and disabled fields keep their ground are removed.
- segmented: sokkel-egui built as of 8aa9603 (its PR 138): optionWidth content. Its drift entries
  optionWidth and the chosen segment's ground in dark (input/50 already) are removed; the part has
  none left.
- stat: sokkel-egui built as of a917ce2: the change's direction. Its drift entry is removed; the part
  has none left.
- status-wall: sokkel-egui built as of 8aa9603 (its PR 138): a tile's detailLines. Its drift entries
  detailLines and fill and columns (built as of a917ce2) are removed; the part has none left.
- task-card: sokkel-egui as of 8aa9603 (its PR 138): the facts said as a description list. Its drift
  entry facts said is removed.
- call-bar: sokkel-egui as of e97984e (its PR 137): the tray gives its first reaction the focus as it
  opens, however it was opened, a press too, the ring shown only under keyboard focus. Its drift
  entry tray focus, kept by decision 14, is removed; the part has none left.

- chip: a status chip's paint for every status in `index.json`'s `statuses`, closing decision 14's
  open item (open questions, decision 14's follow-up). Variants `status-succeeded`,
  `status-failed`, `status-running`, `status-queued`, `status-pending`, `status-waiting`,
  `status-cancelled`, `status-skipped` (a dashed edge at 50) and `status-completed-with-errors`,
  each at rest as sokkel-ui's `StatusChip` draws it, its wash at 15 percent behind its ink, resolved
  flat over `background` and the chip's other surfaces; good, critical, warning, info and neutral
  keep their tone's variant. `statuses.colors` names each color's variant in `chip`, which
  `check.py` holds to a resolved paint. A part's new `variantsWithout` names the variants that never
  draw a piece: the status variants have no remove button and no remove paints. The pin moves to
  sokkel-ui at its #1157, tray's light `status-pending-ink`, `status-skipped-ink`,
  `status-waiting-ink` and `status-completed-with-errors-ink` a step darker so the new chips hold
  4.5:1.
- chart: `minStep`, the least step between the value axis' ticks and grid lines, kept where charts
  share one scale, and a two-axis chart's `axes.left` and `axes.right` each take their own. With 1, a
  value axis over counts from 0 to 1 ticks at 0 and 1, never at 0.2, 0.4 and on. sokkel-ui (as of
  8306db3), sokkel-egui (as of 250cd26) and sokkel-tui (as of f841942) tick at their round steps
  however fine: each has a drift entry, and the three records go partial.
- time-series-panel: `decimals` also sets the value axis' least step, one step of the last place
  written (1 for 0 places, 0.1 for 1), with or without `format`, so a panel of counts ticks at whole
  figures. Every renderer writes the figures to `decimals` but ticks at its round steps: a drift
  entry each, and the three records go partial.
- open questions: `TimeRangePicker`'s `min`, `max` and `maxDays` and `RangePreset`'s `days` noted
  beside `times` and `clock`, for when the dashboard's time range enters the contract (stage 3).

- Settles the drift sokkel-tui and sokkel-egui had left that a renderer's platform may explain,
  with sokkel-tui's proposals c13 (item 4), c25 (item 3) and c41 (item 7), by decision 11's rule
  (open questions, decision 14).
  - patterns/kiosk: `scale` in cells is the terminal's font, `room` drawn as `page` (c41). Its
    sokkel-tui drift entry scale is removed.
  - patterns/shell: in cells the sheet the panel toggle raises below lg stands under the top bar and
    the banner, down to the status line, the toggle over the bar's end and the sheet's head keeping
    1 column (c25). Its sokkel-tui drift entry the sheet is removed; the shell has none left.
  - task-card: sokkel-tui's pending chip stays drift; the contract is to resolve a status chip's
    paint for every status, an open item (c13).
  - coverage-layer: a renderer with no shading per pixel may work the sweep's glow at a mesh's
    vertices. zone-layer: one with no blur may draw the glow as stacked lines. map-compass: a map
    engine that cannot turn makes no map with rotate, the needle staying up. track-card: the
    thumbnail's corners may be rounded by painting over them, and the detail taken as text in its
    look. call-stage: where presses cannot pass through it, the overlay holds only what senses no
    press. departure-board: a row may be said as one node, its words in the web's order. sokkel-egui's
    drift entries for each (the sweep's glow, the glow as stacked lines, the map does not turn,
    thumbnail is painted, detail is text, overlay presses, tabular figures) are removed, and each
    part has its rendererSpecific.
  - call-bar: sokkel-egui's tray focus stays drift (its own focus_visible lets a press focus the
    first reaction without a ring). track-layer: sokkel-egui's clusters gathered on the screen stay
    drift, a port of the web's clustering.
  - Principle 25's allowances name the new ones.

- segmented, status-wall, text-field, section: sokkel-tui built as of e996bdf (its PR 127).
  segmented's `optionWidth` content (`Segmented::option_width`); status-wall's `detailLines`
  (`StatusTile::detail_lines`); text-field and section compared side by side with sokkel-ui's
  stories, text-field gaining `issuePlacement` below and `reason`, section's head wrapping as the
  web's pane header does (the meta under a title left less than 12 columns, the actions under it
  where it would keep less than 20). Their drift entries optionWidth, detailLines and not compared
  yet are removed.
- sokkel-tui's stale drift entries removed, each already built and drawn on sokkel-tui's main (as of
  e996bdf): alert-ticker's reduced motion (it moves on every interval, the next alert swapped in
  whole), dashboard-panel's head figure, departure-board's tone, statusWord, fit and more, stat's
  and stat-panel's direction and flat change, status-wall's fill and columns, and the "not built
  yet" entries of component-section, repeated-group (its drag grip, `RepeatedDrag`),
  swatch-picker, task-card (its state as a status chip), transform-space, transform-tools and
  viewport-overlay. sokkel-tui's entries left: task-card's pending chip, kiosk's scale and the
  shell's sheet.
- axis-gizmo: sokkel-egui built as of cc609fb (its PR 136): the ends' letters in on-fill. Its drift
  entry the ends' letters is removed; the part has none left.
- call-bar: sokkel-egui as of cc609fb (its PR 136): the controls wrap into centered rows only where
  the narrow room cannot hold them; bound keys are listed in the shortcuts dialog under
  words.shortcutGroup and said as aria-keyshortcuts; the moved device lists' submenus and the
  reactions' full list are cornered as the open bar. Its drift entries no shortcuts dialog, no wrap,
  and submenus and full list corners are removed.
- call-stage: sokkel-egui as of cc609fb (its PR 136): the room under the last row follows the bar's
  height in the same frame. Its drift entry bar room one frame late is removed.
- camera-wall: sokkel-egui built as of cc609fb (its PR 136): an asleep camera shows its poster at 60
  percent under the wake. Its drift entry asleep picture is removed; the part has none left.
- departure-board: sokkel-egui as of cc609fb (its PR 136): a row reads as the web's (a late one's
  planned time then its new one, the track's number alone), the badge shows its line's name on
  hover, the mark on warning-ink. Its drift entries what a row says, line badge in a row, the mark,
  and tone, statusWord, fit and more (built as of a917ce2) are removed.
- line-badge: sokkel-egui built as of cc609fb (its PR 136): its hues on kind-<hue>-ink and
  chart-N-badge. Its drift entries not built yet (built as of 44257e1) and the kind hues' ground are
  removed; the part has none left.
- link-layer: sokkel-egui built as of cc609fb (its PR 136): a link's chip yields to track and zone
  labels through the map's label registry by rank. Its drift entry is removed; the part has none
  left.
- playback-timeline: sokkel-egui built as of cc609fb (its PR 136): the ticks and the readout read a
  zone's clock, following a change of its offset inside the axis, the day in the app's words and
  order. Its drift entry zone as an offset is removed; the part has none left.
- track-card: sokkel-egui as of cc609fb (its PR 136): washed while the pointer is anywhere over the
  card, its affiliation chip included. Its drift entry hover wash only over the card itself is
  removed.
- track-layer: sokkel-egui as of cc609fb (its PR 136): the cluster on foreground mixed 86 percent
  into card, no ripple while the window is minimized or covered. Its drift entries ripple while
  hidden and a cluster's ground are removed.
- track-roster: sokkel-egui built as of cc609fb (its PR 136): the sort menu is the table's
  SortChoices, names sort without case and figures by their value, the count is the filtered tracks'
  before the search while a filter is set, rows settle in the same frame. Its four drift entries are
  removed; the part has none left.

- description-list: sokkel-ui built as of ebd3130 (its PR 1155): side by side and in a row, a term
  beside its value stands on the xs line (16) inside the value's 20, their baselines lined up, so
  every such row, a code value's included, is 20 tall, the list's line. The anatomy's term says so.
  Its drift entry a code value's row is removed.
- table: sokkel-tui built as of a33431a (its PR 126): `Table::plain_bar`, the bar without a search,
  and an empty table, its rows neither loading nor failed, whose bar would hold only the Columns
  button draws no bar, `Table::keep_bar(true)` keeping it, as the web's `bar: true`. Its drift
  entry an empty table's bar is removed; the table has none left.
- table: sokkel-egui built as of 7e9a022 (its PR 134): an empty table (no rows, neither loading nor
  failed) whose bar would hold only the Columns button draws no bar, `DataTable::keep_bar` keeping
  it, as the web's `bar: true`. Its drift entry an empty table's bar is removed (sokkel-tui's
  stays).
- description-list: sokkel-ui built to partial as of 060a176, with a drift entry: side by side a
  row holding a code value is 21 tall, not the list's 20 line, its term and code value standing on
  one baseline. sokkel-egui, built as of 7e9a022, draws it 20 tall, as the spec sets it (found
  comparing sections in sokkel-egui's PR 133).

## 0.44.0

The contract for the 0.44 release train: sokkel-ui, sokkel-tui and sokkel-egui each release 0.44.0
against it. A minor because sokkel-tui and sokkel-egui each carry breaking changes, marked in their
changelogs (sokkel-tui's map layers' new fields, its optional foot and `Column::stack`; new enum
arms and struct fields in sokkel-egui). The presentation parts leave preview, the rail gains an
app's own list, a frame may have no foot, a stacked table card reads as a title's line with its
names and values aligned, the kiosk's foot stays in sight, and allowed HTML in markdown is drawn
in markdown's own looks. The pin moves to sokkel-ui 060a176, whose tokens and catalogs are those
of b1dce7c, so only the commit moves in the resolved file. Two small sokkel-egui fixes, an empty
table's bar and the description list's code row, may land after this tag; they change no part of
the contract, and go out with sokkel-egui's 0.44.0 if they land before it.

- Records sokkel-egui's markdown-view built as of 74ca5f6 (its PR 132): allowed HTML is drawn in
  markdown's own looks as decision 13 settles f93, `br` a line break (markdown's own hard break now
  one too), `blockquote` a quote, `pre` a code block, `table` a table, an `input` checkbox a task's
  box and `mark` highlighted, a block element's words a block of their own wherever its tags
  stand; its last drift entry is gone. sokkel-egui's dock-layout stays built, as #466 set it.

- Records sokkel-egui's round 12, each read from its code. table built as of b1b10b5 (its PR 130):
  a free title (`Column::stack_title` with `StackTitle::Free`, the web's `stackTitle: 'free'`)
  wraps and grows, its end values and menu at the top of its line, and the app's own `Cell::Slot`
  is drawn in stacked rows and cards, as a cover lead at the size it draws, as the title and as an
  end value; the drift entries a free title and a cover lead are closed (an empty table's bar
  stays). deck built as of 9f7f80e (PR 131): `Deck::presenter_window` opens the presenter view in
  a native window of its own beside the app's (an egui viewport drawn from the same deck, its keys
  working in either window, F there that window's full screen, closing it going back to the
  audience view), the presenter view staying in the deck where egui opens no second window; the
  presenter's own window is closed as drift. section built as of e1a3559 (PR 133): compared side by
  side with sokkel-ui's Patterns/Sections/Critical in light and dark, it matches, and its entry
  not compared yet is closed.

- Records sokkel-tui's markdown-view built as of 42ad68a (its PR 124), decision 13 drawn: a part
  whose marker stands in a sentence is drawn under that sentence's block, a blank row below it
  (f92); allowed HTML is drawn in markdown's own looks, a script and a style dropped with their
  content, `br` a line break, `blockquote` a quote, `pre` a code block, `table` a table, an `input`
  checkbox a task's box and `mark` highlighted, any other element its words (f93); a mermaid fence
  stays its source with its copy (f91). Its two drift entries are removed.

- markdown-view: sokkel-ui partial to built as of 060a176 (its PR 1152): with `allowHtml` its
  sanitizer drops a style with its content, as it drops a script, so a style's rules are no longer
  drawn as words. Its drift entry is gone.

- Settles sokkel-egui's proposals f90 to f93 and sokkel-tui's c117 by decision 11's rule (open
  questions, decision 13).
  - dock-layout: where the drag engine starts a drag only on a move, a held tab lifts with the
    finger's first move after the hold (`states.dragging`); a native renderer remembers the layout
    where its toolkit keeps an app's state, the app's other windows following it, and two running
    copies of a native app read each other's at their next start (`options.id`, f90).
  - markdown-view: a renderer with no diagram engine draws a mermaid fence as its source, a code
    block with its copy (f91); one that cannot set a part among a line's words draws a part in a
    sentence under that sentence's block (f92); `allowHtml` drops a script and a style with their
    content, and a renderer with no HTML layout draws what the sanitizer keeps in markdown's own
    looks (`br` a line break, `blockquote`, `pre`, `table`, an `input` checkbox and `mark` among
    them) and an element markdown has no look for as its words (f93, in part).
  - patterns/shell and principle 23: with no foot, a terminal says what the status line would say
    (a tip, a reason, a field's issues, a key sequence's note, what a move said) in a status line
    over the content's foot rows while there is something to say, under the sheets, the drawer and
    the dialogs, the page kept in place (c117). Principle 25's allowances name the new ones.
  - Renderer states: sokkel-egui dock-layout partial to built; sokkel-egui markdown-view stays
    partial, its drift now allowed HTML alone; sokkel-ui markdown-view built to partial (a style's
    rules drawn as words); sokkel-tui markdown-view built to partial as of 614ade1 (a part in a
    sentence not drawn, allowed HTML as its words with every tag dropped). sokkel-tui's shell stays
    built.

- Records sokkel-egui's round 11, data parts, each read from its code. code-editor and schema-form
  built as of 2668f52 (its PR 118): a 2020-12 document the app answers none for is checked against
  the contract's vendor/json-schema-2020-12.json, and a pattern the checker cannot read leaves the
  value unchecked, the form's banner saying so and blocking holds. board built as of 4f29bf3 (PR
  119, its tasks screens re-recorded in PR 125, 6f42cfa): a column's zone scrolls on its own, the
  due date says `due` and `dueTitle`, and each step of a carry is said with dragDrop's words; its
  proposal f69 is closed. chart and time-series-panel built as of 250cd26 (PRs 120, a95b390, and
  124): the chart's `label` as its own screen-reader node, sunburst names on slices of 18 degrees
  or more, a calendar's cells stretched to the room as the web's `cellSize` `['auto', 'auto']`
  does; the panel's figure, failed state with Retry and stale mark, and a table legend whose rows
  hide their series. markdown-view stays partial as of 304b7c7 (PRs 122, ab2548e, and 126):
  linkSchemes, resolveUrl, headingOffset, inlineCode, parts, streaming with its caret, allowHtml,
  the tree and frontmatter as markdown are built; three new drift entries carry what is proposed as
  allowances: a diagram as its source with a copy (f91), a part inside a sentence drawn under its
  block (f92), and allowed HTML in markdown's own looks (f93).

- Records sokkel-egui's frame parts as of its PRs 117, 121, 123 and 127. patterns/shell is built
  as of 0d60e20: a frame with no foot (`Shell::foot(false)`, the rail's foot cell at the rail's own
  foot and the page keeping its place), railMode as `Shell::rail_mode` (`RailMode::Hidden`, the
  drawer from the menu button at every width, and `Collapsed`), and phoneNav tabs
  (`Shell::phone_nav(PhoneNav::Tabs)`, the rail's first places as a tab bar along a phone's foot);
  its drift entries "rail modes and phone tabs" and "a frame with no foot" are removed. rail: its
  places scroll under the head, a strip's too (53abe43). section: a region labelled by its heading,
  with `Section::heading_id` (e209f1d); its drift entry "labelled by its heading" is removed, and
  it stays partial for "not compared yet". dialog: `initial_focus` names one of the app's own
  controls; dropdown-menu: a label inset on its own; both are built as of e209f1d, their drift
  entries removed. table: a stacked card's lead at its own height, `StackPlace::End` and the values
  12 after the names (a7d7635); its three stacked-card drift entries are removed, and two are added,
  "a free title" and "a cover lead". kiosk: the foot held in sight (53abe43), built again; its
  drift entries "the foot in sight" and "scale" (stale, `KioskScale::Room` drawn since a917ce2) are
  removed.

- Records sokkel-ui's deck built as of 3c8e2c0 (its PR 1151): `presenterWindow` opens the
  presenter's view in a window of its own beside the audience's, drawn from the one deck, the keys
  heard in either window, a blocked popup leaving the view in the deck. sokkel-ui's `parts.test`
  pins f083b15 and checks the presentation parts' sizes, paints and layout.

- The presentation parts leave preview: lower-third, chapter-badge, kicker, title-slide,
  statement-slide, quote-slide, slide, steps-slide, comparison-slide, picture-slide, deck and
  deck-player are stable, their sizes, paints, effects and layout checked against sokkel-ui's
  presentation package (its `parts.test`). Every renderer had built each of them with no drift
  left, and sokkel-egui's proposals f30 to f37 and sokkel-tui's c109 to c114 are settled; the
  deck's new option below is recorded apart.
- The presentation parts' weights are the weights sokkel-ui draws: its `font-bold` is the
  `font-weight-bold` token, 600, and its `font-semibold` the `font-weight-semibold` token, 500,
  where the specs read them as 700 and 600. lower-third: the kicker 500, the headline 600.
  chapter-badge: the count's number 600, the title 500. kicker 500. title-slide, slide, steps-slide
  and comparison-slide's headline 600. statement-slide: the figure and the statement alone 600, the
  statement under a figure 500. quote-slide: the mark 600, the quote 500, the name 600. steps-slide:
  the tile's number 600, the step's words 500. comparison-slide: the panel's words 500. Nothing
  changes on screen: sokkel-ui and sokkel-egui draw the weight tokens already, and a cell draws
  them bold as before.
- deck: `presenterWindow`, the presenter view in a window of its own beside the audience's. The
  presenter view (P, the button, or view presenter) opens it and the deck in the page shows the
  slide alone; it is the same deck, so both windows show the same slide, step, captions and time;
  the keys work in either window, F in it putting that window in full screen; closing it goes back
  to the audience view, and where no window opens (a blocked popup) the presenter view shows in the
  deck. sokkel-ui opens it with `window.open` and draws into it from the one deck (its
  rendererSpecific); its record is partial until it lands there. sokkel-egui, which can open a
  second viewport, is partial with a drift entry. A terminal has one screen: sokkel-tui draws the
  presenter view in the deck's room, as the option allows, and stays built.

- Records sokkel-tui's table and kiosk built as of 614ade1 (its PR 122). table: a card's columns
  by place (`Column::stack`, `StackPlace` `Line`, `Lead`, `End`, `None`), the title the first
  column that is neither a lead nor an end value, end values at the end of the title's line before
  the menu at most half the line, the values of the lines two columns after the names
  (`cardLabelGap`'s 12 px read as the table's own gap between cells); its drift entry "a stacked
  card's end values" is removed. kiosk: the foot held in sight at the room's bottom while the
  frame scrolls; its drift entry is removed and its record goes back to built. sokkel-tui's pin
  moves to e1cad0b. `Column` gained a public field, a breaking change marked in its changelog.

- kiosk: the foot stays in sight. In a room too short for the frame, the strip along the bottom is
  held at the frame's bottom on the frame's ground, over the gap before it and the padding under
  it, while the rest scrolls behind it; where everything fits nothing moves. On a wall nobody
  scrolls, so a strip below the room's bottom was never read. sokkel-ui draws it as of f0af875 (its
  PR 1144). sokkel-egui (as of dbd4a4b) and sokkel-tui (as of b241950) scroll the foot with the
  rest: each has a drift entry in patterns/kiosk, and both records there go partial.

- description-list: an InlineValue, a read-only value beside editable ones, reaches into the gap as
  an InlineEdit's value does, so its text starts where a plain value's does. sokkel-ui renamed its
  slot from `inline-value` to `inline-edit-value` in f0af875 so the one rule matches both.

- Records sokkel-tui's shell built as of b241950 (its PR 121): a frame with no foot draws no strip
  and no foot row, the content reaching the window's bottom edge and the rail's foot cell at the
  rail's own foot, the page kept in place as the foot comes and goes; its drift entry is removed. A
  focused control's tip is then said in a status line over the content's foot rows while it lasts,
  asked as sokkel-tui's proposal c117. sokkel-tui's `Chrome::foot` became an `Option`, a breaking
  change marked in its changelog.

- Records sokkel-egui's round 10, each read from its code: the dock layout's places, icons, holds
  and windows (its PR 110, d2c60e2), the one-time code's paste and required word (PR 112, 0b26f25),
  the field's note as a part (PR 113, 21583d9), the repeated group's lifted copy, finger hold and
  keyboard pick-up (PR 114, d3f6de8), and the emoji picker's recent emoji kept between runs as f28
  settled, with one Tab stop in its grid and its tabs (PR 115, af13ff0). Built: one-time-code-field,
  text-field, repeated-group and emoji-picker. dock-layout stays partial: a docked tab held still
  under a finger lifts with its first move after the hold, and two running copies of the app share
  the remembered layout only through what eframe saves (sokkel-egui's proposal f90, new).

- table: a stacked card reads as a title's line, then aligned names and values. A column stacked at
  the `end` (a state, an amount) stands at the end of the title's line before the menu, up to half
  the line, the title giving way; the title is the first column that is neither a lead nor an end
  value, so a row's name is the title and never a lead (a lead is a mark, a box or a cover: a name
  in a lead left the next column floating beside it as the title). A labeled line's value stands
  12 after the column of names (`layout.cardLabelGap`, was 8), so the names read as a column.
  sokkel-ui draws it in the change that pins this. sokkel-egui (no `End` place, the value 8 after
  the names, as of af13ff0) and sokkel-tui (no stack places, as of b241950) have drift entries in
  parts/table.

- scene-canvas: the failed word names the view, as `map.failed` names the map: "The 3D view could
  not be loaded." (`sceneCanvas.failed`), where it said "The 3D engine could not be loaded.", as f88
  settled. The pin moves to sokkel-ui b1dce7c, whose catalogs say it (nb and fil translated); every
  renderer says the catalog's word by its id.

- Records sokkel-tui with its pin at dc8852e (its PRs 118 to 120). Built: chart as of f841942 (the
  zoom's slider of two thumbs under the last panel, its keys and the pointer, the window said and
  held by the app, and the calendar: one month a wall calendar, more their weeks across, the day
  under the pointer said; the weekdays' and months' names its own words, English unless the app
  gives its locale's), zone-layer, coverage-layer and link-layer as of bf73cac (toned washes from
  the variants, the primary tone, colors, group, opacity whole above 0, the flow as comets by each
  link's rate; glows, halos and casings not drawn), rail and steps-slide as of c92d0cf (the fold
  button's state said as Unfold or Fold, and a slide's own step outside a deck said by stepOf).
  Their drift entries are removed. code-editor stays built, its meta-schema now the contract's
  `vendor/json-schema-2020-12.json` fetched at the pin. sokkel-tui's `Zone`, `Link`, `Cone`,
  `RailWords` and `ChartWords` gained fields and `ChartKind` a kind, a breaking change marked in
  its changelog: its next release is a new minor.

- shell, status-line, rail: a frame with no foot draws no strip. sokkel-ui stood an empty status
  line beside the rail's foot cell when a shell had a bottom strip and no foot; now there is no foot
  row at all: the rail keeps its foot cell at its own foot (the rail's `docked` is a shell with a
  foot, not one with a bottom strip), and the content, or a bottom strip such as a player, reaches
  the window's bottom edge. Showing or hiding the foot keeps the page as it is. sokkel-egui (as of
  f8d12ea) and sokkel-tui (as of 7f5db81) always keep the foot row: each has a drift entry in
  patterns/shell, and sokkel-tui's record there goes partial.

- table: a stacked card's lead stands at its own height, at least the title's line, the title
  centered on it, and a card with leads is as tall as its values take, so a lead taller than the
  line (a cover, a name over its code) never runs over the lines under it. sokkel-egui draws the
  leads on a fixed 24 line (as of f8d12ea): a drift entry in parts/table.

- Settles the open renderer proposals by decision 11's rule (open questions, decision 12).
  - code-editor: the contract ships the JSON Schema 2020-12 meta-schema as
    `vendor/json-schema-2020-12.json`, sokkel-ui's `JSON_SCHEMA_2020_12` written by `resolve.ts`
    from the pin and held by `--check` (sokkel-tui's c96, item 4; `THIRD_PARTY_NOTICES.md`).
    `resolveSchema` checks a 2020-12 document against it where the app answers none.
  - chart: the zoom of linked and the candlestick in cells, a slider of two thumbs under the last
    panel with its keys (c101), and the calendar in cells, a heatmap of days: one month a wall
    calendar, more months their weeks across.
  - zone-layer, coverage-layer: a variant per tone (friend, hostile, neutral, unknown, pending,
    primary) painting a zone's fill and edge and a cone's nearest band and edge, so each toned wash
    has a flat form (`zone-layer.<tone>.<state>.container`, `coverage-layer.<tone>.rest.container`);
    the plain tone stays in `pieces`. zone-layer, coverage-layer and link-layer gain cells notes: a
    cone one wash, glows, halos, casings and the sweep's glow not drawn, widths as light and heavy
    lines, the flow as comets on the app's clock, opacity whole above 0 (c115). sokkel-tui's `Link`,
    `Zone` and `Cone` gain fields for them, a breaking change: the release carrying it moves the
    train to the next minor.
  - rail: in cells the sentence title stands in the entries' icon column, as a caps title does, and
    the fold button's state is said in words, `foldingRail.unfold` or `foldingRail.fold`, not by a
    chevron glyph (c116).
  - emoji-picker: without `recent`, where a native renderer keeps recent emoji: the toolkit's store
    saved between runs (egui's persisted memory), never a temporary one; a terminal leaves them to
    the app (sokkel-egui's f28).
  - scene-canvas: the loading and failed states are the app's where the engine is compiled in
    (f88); the rotate tool's view ring and free ring are named pieces, `viewRing` in `warning/25`
    and `freeRing` in `muted-foreground` (f89), the web's free ring in three.js's own gray said in
    rendererSpecific. The failed word naming the view waits on sokkel-ui's catalog.
  - Renderer states: sokkel-egui section (not a region labelled by its heading for a screen reader)
    and code-editor (a 2020-12 document unchecked without the app's answer; its stale "not built
    yet" drift replaced) built to partial; sokkel-tui steps-slide (a slide's own step outside a deck
    not said) and rail (the fold button's state said by a glyph) built to partial. sokkel-tui's
    chart, zone-layer, coverage-layer and link-layer stay partial, their drift now what is left to
    build.

- Records sokkel-egui's rail as built as of f8d12ea (its PR 108, the tokens at 1b8d8e7 by its PR
  106): the app's own list's four options (a sentence title, a parent's open icon with its fold
  button, an entry's menu from its more button and a secondary click, named by `rail.actions`, and
  the wash alone), with a parent without a page of its own folding on its row, an entry with no
  mark, and ArrowRight and ArrowLeft folding a parent; its drift entry removed.

- Records sokkel-egui's slides read aloud (its PR 105, 62cce70), the media parts' keys and the scene
  canvas's arrows, states and rotate rings (PR 107, 6bfea0d), and the steps slide's list centered
  (PR 109, 24bf3bd), each read from its code. Built: slide, title-slide, statement-slide,
  quote-slide, steps-slide, comparison-slide and deck (their words given to AccessKit, the current
  step marked, the deck's moves said in a live region), camera-control, detection-timeline and
  picture-zones (their keys), scene-canvas (the arrows and Enter, the loading and failed states as
  the app says them, sokkel-egui's proposal f88, the rotate tool's view ring and free turn, the
  specular light) and transform-tools (one Tab stop). Proposal f89 asks for paints for the rotate
  tool's view ring and outline.

- status-line, shell: guidance on when an app draws a status line. The shell's foot is optional,
  and parts/status-line gains a "When to use" section: only for live state the reader needs (an
  editor's saving, a stream, a connection or a sync, a run in progress, a wall's freshness);
  never only "All changes saved" where nothing waits to be saved, counts the rail or the page
  already shows, or a note that never changes; otherwise the frame has no foot. No option, size or
  paint changes. As sokkel-ui's examples follow it from winterop-com/sokkel-ui#1146.

- Records sokkel-tui's rail as built as of 7f5db81 (its PR 116, the pin at 1b8d8e7): the app's own
  list's four options as the cells note reads them (a sentence title, a parent's open icon with its
  fold button, an entry's menu from its more button with no right-click, and the wash alone), with
  ArrowRight and ArrowLeft folding a parent; its drift entry removed. sokkel-tui's proposal c116
  asks two readings: the sentence title's column, and the fold button's state in words.

- Records sokkel-tui as of f6995f7 (its PRs 111 to 115). Built: one-time-code-field (a paste's
  separators left out as the input row says), scene-canvas (its frame, states and keys as its cells
  note reads them, the unavailable word the spec's) and code-editor (a document naming the 2020-12
  dialect checked against the meta-schema where the app answers none, sokkel-tui carrying
  sokkel-ui's flattened copy until the contract ships one, c96). Still partial: chart (the zoom's
  window drawn as the app gives it; its slider and keys wait for c101's reading, calendar for a
  month's), zone-layer, coverage-layer and link-layer (toned washes, fades, glows, casings, the
  flow and opacity have no reading in cells, asked in sokkel-tui's new proposal c115; the primary
  tone, colors and group not drawn yet).

- rail: an app's own list of things (a chat or notes app's sidebar), four options whose defaults keep
  today's look: a group's `titleStyle` (`caps`, the default, or `sentence`, the title as written at
  the label's size, 20 from the rail's start); an entry's `openIcon`, a parent's icon while unfolded,
  drawn in place of its chevron, the icon being the fold button on a parent with a page of its own
  (`foldButton`); `actions`, an entry's menu from a more button at the row's end (on hover or
  keyboard focus, a Tab stop after the entry, named by the new word `actions`, "Actions for {item}")
  and on a right-click, as parts/tree's row menu; and `activeStyle` (`bar`, the default, or `wash`,
  the active entry on its wash alone, every corner `radius-md`). Cells say what a terminal draws for
  each, the entry's menu reached by its more button since a terminal has no right-click menu.
  As sokkel-ui 8702731 (winterop-com/sokkel-ui#1145) draws them, `rail.actions` in its catalog; the
  pin moves there. sokkel-egui and sokkel-tui partial, their drift naming the four.

## 0.43.0

- date-field, time-field, number-field, money-field and color-field: text that does not read makes
  the value null (none) rather than keep the last value that read, so a form never sends a value the
  field shows as wrong (sokkel-ui #1127). An app that keeps its last value rather than take null leaves the
  text as typed.

- segmented: `optionWidth`, `equal` (the default, every labelled option as wide as the widest label)
  or `content` (each as wide as its own label, every label with the same padding, for labels of very
  different lengths; with `fill` or on a wrapped line every option grows by the same amount).
  Records sokkel-egui and sokkel-tui drift.
- status-wall: a tile's `detailLines`, how many lines its detail may take before it is cut, 1 by
  default. Records sokkel-egui and sokkel-tui drift.
- table: an empty table (no rows, neither loading nor failed) whose bar would hold only the columns
  button draws no bar, unless `bar` is true. Records sokkel-egui and sokkel-tui drift.
- Records sokkel-egui as of d501ba6, its rounds 5 to 8 (its PRs 83 to 99), each read from its code.
  Built: kicker, picture-slide, lower-third, chapter-badge, deck-player, status-line, shell-panel,
  side-panel, button, tooltip, settings-dialog, toast, table, json-tree, run-timeline, tree,
  composer, map-follow and stat-panel. Still partial: the shell (railMode hidden and the phone
  tabs), dropdown-menu (a label's own inset), dialog (initialFocus naming an app's control),
  markdown-view (diagrams, raw HTML, streaming and several options), board (a column's zone does not
  scroll; the due date's words; the steps of a drag unsaid), chart (`label`; a sunburst's names
  left out where they do not fit; a calendar's cells stretched) and time-series-panel (the frame's
  figure, failed and stale states; the table legend hides nothing, f76).
- Settles sokkel-egui's proposals f30 to f37, f45 to f50, f53 to f55, f60 to f65, f68 to f78 and f80
  to f87, and sokkel-tui's c114, by principle 25 (new): a native renderer may reach what the spec
  means its own way where its platform forces it or a reader sees and can do the same, never by
  showing or doing less for a reader. Allowed in the parts' text: a slide's sizes scaled rather than
  the drawn slide (deck, f30, f33); a title over a picture handed the picture, position and held
  room by the app, the backdrop blur the web's alone (lower-third, chapter-badge, f31); a picture
  handed as a texture or the app's drawing (picture-slide, f34); the slides drawn by the app from
  what the deck must know (deck, f35); full screen and the caption settings asked of the app where
  they are the app's (deck, f36, c113); the narration's sound the app's, the part keeping its clock
  (deck-player, f37, c114); the trigger's finger hit area its own (dropdown-menu, f46); the nested
  shade from the frame after (dialog, f48); settings as open state without a route (settings-dialog,
  f49); a renderer's own story paths beside a specimen's id (specimens, f50); the shell's keys as
  data answered by ids, the panel strip's tabs from the panel's tab data, a panel's sizing read a
  pass late (shell, side-panel, f53 to f55); a tree's one stop as its only focusable node (tree,
  f61); math as its source and an image among words as its alt text (markdown-view, f62, f63); a
  kind icon at an icon font's stroke (asset-grid, f64); emoji sequences left out where text is not
  shaped (emoji-picker, reaction-bar, f65); a card's drag at once, the keyboard carry stepping by
  places (board, f68, f70); dictation, a recording and a video's frames the app's, a drop over the
  window, a paste of files the web's, touch learned from the first touch (composer, f71 to f74); a
  legend's hidden and hovered held with the spec (chart, f75); export and full screen the web's
  (time-series-panel, dashboard-panel, f77); the zoom's drag the chart's (chart, f78); a tile's
  events answered through the app's values (principle 25, f80); a follow easing back to what fit
  frames (map-follow, f81); a half dial kept within its box, a sankey's bands overlapping by half a
  point, a time axis' dates placed by time, `smooth` as either curve (chart, f82, f83, f85, f86); a
  word the app gives over the catalog's, one at its English default read from it (principle 24,
  f87). The spec follows sokkel-ui's code: lower-third's kicker at 600 and headline at 700,
  chapter-badge's count at 700 and title at 600, quote-slide's name at 700 (f33); json-tree's folded
  list count `words.items` (f60); deck's presenter notes at `text.base`, as the aside is a third of
  the deck and read close up. The spec stands and sokkel-ui follows it: steps-slide's list centered
  under the header (sokkel-ui #1139).
- Kept as drift, so the part stays partial for sokkel-egui: deck (a move not said to a screen
  reader, f35), steps-slide (the current step not marked for a screen reader), slide, title-slide,
  statement-slide, comparison-slide and quote-slide (the slide's words not given to a screen
  reader), board (the steps of a drag unsaid, f69), time-series-panel (the table legend hides
  nothing, f76), chart (a sunburst's names left out, a calendar's cells stretched, f83).
- steps-slide: the current step is marked for a screen reader (`aria-current="step"` on the web, the
  platform's own mark elsewhere).
- deck-player: `K` plays and pauses the narration while the deck has the keys, a field keeping it
  (c114; sokkel-ui #1139).
- chart: the blurred state covers the marks a kind draws itself (a waterfall's bars, a bullet's
  target tick, OHLC bars), at a bar's 25 percent rather than ECharts' 10 (sokkel-ui #1139).
- one-time-code-field: a paste drops its separators (spaces, the hyphen, the dashes U+2010 to
  U+2015, the minus sign) and is taken whole when every character left is one the places take
  (sokkel-ui #1139). Records sokkel-egui and sokkel-tui drift: they drop spaces alone.
- money: the contract carries no locale data; it names a currency and its minor units by ISO 4217,
  and each renderer writes a sum with its own locale library (f7, c64). Where a sum stands (running
  text and a table's cell, a choice-list row's aside, line items, a money-choice-field's choices, a
  money-field) with the ink and text each gives it, as sokkel-ui draws them (f8).
- countdown: `start`, `end` and `now` are instants, the schema's new option type `instant` (f15).
- schema-form: the issue mark beside a control with no mark of its own is a button and a keyboard
  stop of its own, as sokkel-ui's IssueMark is; a pattern is an ECMAScript regular expression, and a
  renderer that cannot read one shows the `unchecked` banner and does not send the form (c82).
  Records sokkel-egui drift: an unreadable pattern passes the value.
- segmented: no window width class in index.json (c77); why, in its cells note and the open
  questions (decision 11).
- Renderer states: sokkel-egui built to partial for deck, steps-slide, slide, title-slide,
  statement-slide, comparison-slide, quote-slide and schema-form; partial to built for asset-grid
  and reaction-bar. sokkel-tui built to partial for one-time-code-field.

## 0.42.1

- text-field, select, date-field, time-field, period-picker and tree-select, from sokkel-egui's
  proposals f16 to f25: a field in a row of parts takes the width the row's layout gives it (f16); a
  select's trigger may keep the focus while the select holds the highlight, the row named to
  assistive technology where the toolkit can (f17); an issue's action is its words, called on the
  web or reported back by its place where a renderer's parts hold no callbacks (f19); a typed
  field's own issue may be given out each frame it holds rather than told (f20); a renderer without
  a zone database may be given the zone's rules by the app (f21); an open calendar's or time list's
  place may be held by the field while the focus stays where it was (f22); a tree select may ask for
  its levels and its search through state (f25). secret-field's `autoComplete` is asked where the
  platform lets a renderer ask, as the one-time code field's. Recorded in `rendererSpecific`: what a
  screen reader hears said through the parts (f18), the calendar with no loading state (f23), the
  repeated group's title focused only when asked (f27), the repeated group's grip on the sortable
  row's engine (f26) and the emoji picker's recent emoji kept for the run (f28). Open: which words
  each renderer must say (f18); moving the date field's spinner to sokkel-ui's own (f23); whether a
  renderer may show where a row lands instead of lifting it (f26); where a native renderer keeps
  what the web keeps in storage (f28). Records sokkel-egui as of ff63c38: text-field, secret-field,
  select, yes-no-field, number-field, money-field, phone-number, computed-field, repeated-group,
  tree-select, emoji-picker, date-field, time-field and period-picker.
- cells, from sokkel-tui's proposals c109 to c114: notes for the presentation parts. slide (the
  stage the largest 16:9 a room holds, in the dark scheme; a slide's lengths read on the 1024 by 576
  px canvas laid over its cells; a headline bold and balanced), kicker, title-slide, statement-slide
  (the figure in a block-figure font), quote-slide (the mark in half blocks), steps-slide (a tile a
  row of number cells; steps to come in their faded forms or hidden in place), comparison-slide (the
  arrow a rule ending in `arrow-right`, the bar a half block), picture-slide (the app's picture, or
  its alt text in a frame), lower-third and chapter-badge (their lengths the player's; the segments in
  left eighth blocks), deck (the progress line in `rule-heavy`, the controls under the stage, keys by
  the typed character, captions and the presenter view in cells) and deck-player (the narration
  played by the app, its clock kept by the part, `k` playing and pausing). glyphs.json: the block
  figures as `figure-glyphs` (each character five rows of three dots), and `captions` and
  `presenter`. Open: whether the contract says DeckPlayer's audio element is the renderer's, so a
  cell renderer that hands the sound to its app follows the same cues; whether `k` is the play key;
  whether full screen is a request to the app. Records sokkel-tui as of 6c966a1: the twelve
  presentation parts built; picture-zones built (a new `draw` sets the cursor back to the middle);
  code-editor still partial (the 2020-12 meta-schema), its search's `\d`, `\w` and `\b` now read
  in ASCII.

- stat: the value stays on one line and never breaks inside a figure; it steps down the type scale
  (to text.page, text.base, text.sm, text.xs and text.2xs) by its own width against the room its row
  gives it, not by the tile's width alone, so a long figure in a narrow tile steps down where a short
  one beside it keeps its size. Only a value too wide at the last step wraps, at its spaces alone.
- deck, deck-player, kicker and the slide layouts (title-slide, steps-slide, statement-slide,
  comparison-slide, quote-slide, picture-slide and slide), new and `preview`, as they land in
  sokkel-ui's presentation package: one slide set for a talk someone drives and an explainer that
  plays to a narration. The deck lays a slide out on a 16:9 canvas of 64 by 36 rem and scales it to
  its box, dark in either scheme as a theme scope of its own; it goes on with the arrows, Space, the
  page keys, Home and End, F for full screen, P for the presenter view (the next stop, the notes, the
  app's elapsed time) and C for captions, and played timed, the cue in force at a position sets the
  slide and step and the keys ask for a seek. Captions are drawn in the viewer's caption settings and
  the stage holds two caption lines at its foot, which a lower-third keeps above. The layouts read
  the slide's step: steps-slide's number tiles (the current one in the accent, those to come dimmed
  or hidden), comparison-slide's after side and picture-slide's lower third come in at a step. New
  words: `deck.*`, `comparisonSlide.before` and `.after`, `deckPlayer.narration`. The pin moves to
  sokkel-ui e38dfac.
- choice-list: `readOnly`, the choice held as it is, such as while its form is sent: a press, the
  arrows and Space choose nothing while focus still moves through the rows, the radio group says
  `aria-readonly`, and a row draws no hover fill and no pointer.

- cells, from sokkel-tui's proposals c107 and c108: notes for detection-timeline (a focused
  playhead's column in reverse video, at the start where no time is given, where sokkel-ui's slider
  stands; the status line saying `position` and the time; a press on a lane focusing the playhead),
  picture-zones (the names one stop as sokkel-ui's stands, Space picking too, the focused name the
  ring's glyphs beside its chip; `cursor` and `placed` in the status line where the web's live
  region says them) and code-editor (`reveal` as a call in a cell grid, read as sokkel-ui's `range`
  and `pathRange` read it and brought to the middle; jq's words as sokkel-ui's `offer` merges them;
  a pattern matched across lines as CodeMirror's `RegExpCursor` matches it, and the query's escapes).
  Open: how a focused zone name looks and whether it is placed first so it is never left out; where
  the contract stands a focused playhead with no time given; whether `offsets` names its unit, UTF-16
  code units on the web and bytes in a Rust renderer. Records sokkel-tui as of 6e84d0f:
  camera-control and detection-timeline built; picture-zones still partial (the drawing cursor is
  not set back to the middle for a new drawing); code-editor still partial (the 2020-12 meta-schema,
  and a pattern's `\d`, `\w` and `\b` reading Unicode).

- cells, from sokkel-tui's proposals c95, c96, c98 to c101, c104 and c105: notes for code-editor
  (bracket colors by depth counted from the document's start and indent guides in the box's down, as
  new pieces; wrap and its moves by drawn rows; Ctrl+, and Ctrl+Shift+, for every block, as
  Mod+Alt+. is an Alt chord; the app's keys over the editor's own, a name with Alt or Cmd unmatched;
  the large document's limit; a failed choice narrowed as sokkel-ui narrows ajv's; onDocument and
  resolveSchema after the web's 300 and 500 ms on the app's clock; Ctrl+D as the web's one-range
  editor has it), chart (scatter, histogram, box plot, bullet, range, fan, stream, dual, linked and
  the candlestick, with their axes, legends and status-line words; the zoom left without a reading),
  track-layer (motion between reports on the app's clock, a cell a step, the trail through the
  report; the effects as c17 reads them) and problem (the technical row under the pointer in
  foreground). Open: a word for a oneOf more than one branch passes, the pauses as named values, the
  2020-12 meta-schema as a pinnable file, the zoom's keys in cells, how a terminal app learns that
  motion is reduced, and a flatOn for the problem's box under the unfoldable's hover. Records
  sokkel-tui as of fe1be36: track-layer, map-area and problem built, code-editor and chart still
  partial.

- lower-third and chapter-badge, new and `preview`, as they land in sokkel-ui's media package:
  a documentary's title over a video at the picture's lower left (an accent bar down its start
  edge, a kicker letter-spaced in capitals in the tone's ink, a large headline, on terminal/80;
  shown while open or while the playhead is in a span, sliding in from its start edge, kept above
  what the player holds at its bottom, the controls and two lines of captions, so captions keep their
  line under it), and where a video stands among its chapters at the upper right (3 / 10, the title,
  a segment per chapter; `chapterBadge.chapterOf` for a screen reader). Both take `tone` (`primary`,
  `neutral`, `warning`, `critical`, each ink at 4.5:1 on the terminal ground) and `size` (`sm`,
  `md`, `lg`, stepping up the type scale as the player grows).
- lower-third and chapter-badge move to sokkel-ui's new presentation package
  (`@winterop-com/sokkel-ui-presentation`) before any release shipped them in media, and the chapter
  helpers chapter-badge reads to the core's `lib/chapters`: their sources follow, and chapter-badge's
  note no longer names `chapterStarts`. The pin moves to sokkel-ui da76a72, the main commit that
  moves them.

## 0.42.0

- cells, from sokkel-tui's proposals c89 to c94: a keyboard carry rule in index.json's cells rules
  (a thing a grip picks up carried by the arrows to the nearest place that takes it, as the web's
  DragDrop's carriedTo, a row counted as two columns tall; the places gathered and the thing handed
  over by the app). Notes for code-editor (the fold gutter's two columns and marks, the blocks each
  language folds as sokkel-ui's CodeMirror does, the folded row's placeholder, moving over a fold,
  the fold keys where the terminal reports them; wiki links held by the pointer's Ctrl; the
  completion list's place, paints, order and keys, its docs in the status line; hover by the app's
  clock after 300 ms, at most 56 columns, its words for the word at the caret in the status line;
  where a schema's problem falls, its tones and the shapes a schema's completion puts in, as
  sokkel-ui's), schema-form (the issue mark beside a control with none of its own a stop that opens
  its issue popover), sortable-grid (a cells note: the grid, the held card, the grip a column in
  from a card's first row's end, a card dragged out by kind) and asset-grid (the grip in the
  current tile's top corner, carried by the keyboard). Records sokkel-tui as of 0b8d41c.

- cells, from sokkel-tui's proposals c84 to c88: a pointer rule in index.json's cells rules (a
  double click by the renderer's clock, a press on the same cell within 500 ms; Mod and Shift with
  a press where the terminal sends them, a key kept for the same act; the right button the part's
  while the mouse is captured; a drag once the pointer leaves the pressed cell, a press let go on
  it a click; a drag between parts meeting in the app). Notes for dock-layout (a tab dragged by
  the pointer, a double click on a tab maximizing and on an edge resetting the size, the layout
  kept under dock-layout.<id> where the app keeps its look), tree (a drag's place in one row: inside
  a branch, after a leaf, before a row over its indent and toggle, the top level's end below the
  rows; the row above's underline for a drop before a row; the faint dragged row; the hold timed by
  the app's clock; a double click renaming, the right button opening the row menu, modifiers with a
  press), asset-grid (a double click opening, modifiers with a press, a tile or row dragged out as
  kind asset), board (the column's foot row, a card carried into another lane by Up and Down, a
  card opening on a press let go on it, the pointer's drag) and axis-gizmo (an end looking down its
  axis on a press let go on it). Records sokkel-tui as of 9a69666.

- cells, from sokkel-tui's proposals c77 to c83: notes for segmented (md below breakpoint-md the
  grid two options wide, an odd last option spanning both, the app giving the part the window's
  width class), reference-field (loadOptions: the field asks the app between frames and lists what
  it last answered, the next page asked for at the last thing, and a note row ending the list with
  the spinner, Nothing matches. or the failure with rotate-cw and Try again), pane-tabs (a middle
  click closes a closable tab where the terminal reports the middle button; renderTab hands out each
  tab's cells and a drag that starts on a tab, the drag being the wrapper's to make, as
  dock-layout's on the web) and schema-form (lists, records, sets of choices, maps and choices of
  scalar types as their own blocks; pattern checked, and a pattern the renderer's engine cannot read
  leaving the value unchecked in the banner, the form not sent, as sokkel-ui's fails closed; field,
  the app's own control in the form's cells, one stop; loadReferences as the reference field's
  loadOptions). button's cells: a link reads the main button alone.
- reference-field: the async select's words (asyncSelect.loading, loadingMore, empty, failed,
  retry), which sokkel-ui's ReferenceField shows through its AsyncSelect. Records sokkel-tui as of
  e4527df.

- money, from sokkel-egui's proposal f8: a renderer that hands a widget no ink or text from what
  holds it takes them as options, and each part that holds a sum gives it its own.
- money-field, from sokkel-egui's proposal f9: the decimal keyboard on a phone where the platform
  lets a renderer ask for one.
- map-area, from sokkel-egui's proposal f10: Enter while drawing is heard while the map has the
  focus, or while nothing has it where the map takes none.
- map-search, from sokkel-egui's proposal f12: a renderer whose parts own no tasks may hand the query
  out and take the places, or the failure, back through state.
- one-time-code-field, from sokkel-egui's proposal f13: `autocomplete` one-time-code and the
  `inputmode` where the platform lets a renderer ask; a paste goes in at the caret, cut to the
  places, taken whole when every character is one the places take and refused whole otherwise, as
  input-otp's pattern takes it in sokkel-ui (whether spaces in a paste are left out, as sokkel-egui
  and sokkel-tui do, is open).
- countdown, from sokkel-egui's proposal f15: a renderer reads `start`, `end` and `now` as its
  platform holds a moment.
- money, money-field, money-choice-field, line-items, map-area and shell-panel: sokkel-egui's
  proposals f7 (sums from CLDR data the renderer carries; whether the contract carries locale data
  stays open, as sokkel-tui's c64 left it), f11 and f14 recorded in `rendererSpecific`. Records
  sokkel-egui as of 586f905.

- table: a column's `stackLabel` may be a function of the cell's value and the row that says a
  stacked card's whole fact, value and name, so the name follows the value ("1 run", "3 runs",
  "No runs"); an empty value goes to it too, a secondary fact it says nothing for is left out, and a
  line it says takes the whole line unnamed. `true` and a word are as before.
- top-bar and patterns/shell, from sokkel-egui's proposal f4: a screen's trail may come from the
  route as well as from the screen that states it, so a renderer can draw the top bar before the
  page; one that hears a screen's trail only after drawing the bar draws the frame again, so no
  frame shows the old trail.
- dialog, from sokkel-egui's proposal f5: a renderer may give the body's first field the focus the
  frame after the dialog opens, its keys heard from then.
- settings-dialog, from sokkel-egui's proposal f6: a setting's words are data beside its control
  (`groups`), so a renderer may take them as data and find the rows a search keeps without drawing
  them.

- cells, from sokkel-tui's proposals c64 to c76: notes for money (one row, the former struck
  through and left out first, the sum cut at its end, the ASCII forms, and a renderer's own locale
  data where it has no Intl), money-field (parts/number-field's control, the currency's mark as its
  prefix or suffix, what is typed read in the locale's marks), money-choice-field (the segmented
  choices at md with fill, Other's field a blank row under them at regular), line-items (two
  columns, the sums against their end and never wrapped, the total after a rule row, bold, whatever
  role carries its 600), one-time-code-field (a place three columns, a group 4n + 1 with shared
  edges, the active place's edges, a paste whole or refused, autoFocus the app's), phone-number (one
  row never cut, the underline in the ink's color, the app handed the tel: address), code-readout
  (the label row with its copy button, the code in the statistic role at both sizes, groups a
  column apart), countdown (the bar on two rows, the ring one cell by the share left, the app's
  now), shell-panel (mounted read as handed each frame, a panel named by its id, a new id starting
  over as a new claim does), map-note, map-layer-toggle (pressed in reverse video without color,
  focus then the ring's typed glyphs), map-search (the go-to card's shape, the places a row each,
  the app's search) and map-area (the heavy edge, no casing, the handles one cell, a cell a step).
- glyphs.json: `copy` (`⧉`, `c`), a copy button's icon; `circle-dashed` (`◌`, `o`), the area
  tool's circle; `ring-levels` (`○ ◔ ◑ ◕ ●`, `o . : + @`), a small ring's share in one cell
  (sokkel-tui's proposals c70, c71 and c76).
- colorDepth.ansi16.reverse: `drawing`, so map-area's button while it draws reads in sixteen colors
  as the ruler's `on` does, the same pressed control button in sokkel-ui (sokkel-tui's proposal
  c76). Records sokkel-tui drift.

- shell: `phoneNav` (`drawer`, the default, or `tabs`) and `phoneTabs` (4): below 768 the rail's
  first places also stand as a tab bar along the window's foot, above the safe-area inset, fed from
  the rail's own groups; the word `places` (`shell.places`).

## 0.41.7

- map-area (preview), new: an area drawn on a map and adjusted by hand in the selection's ink, a box
  corner to corner or a circle from its center, by pointer, touch and keyboard, handed to the app as
  its outline's positions and its bounding box.
- map-search (preview), new: a place search over a map beside map-go-to, asking the app's own
  search and flying to the place chosen, framing its bounds or going to its position.
- zone-layer and link-layer: group, the thing a zone or a link is a part of; features of any layer
  naming the same thing are selected as one and all take the selection's look. Records sokkel-egui
  and sokkel-tui drift.

- one-time-code-field, phone-number, code-readout, countdown and shell-panel, new and `preview`, as
  they landed in sokkel-ui (#1090, #1092, #1093, #1094 and #1100): a short code typed into its
  places (digits by default, `groups`, `onComplete`, issues under the places); a phone number as a
  value with its `tel:` link (`phoneNumber.call`); a short code shown large to be read out, with its
  copy button and `expired` (`codeReadout.expired`); the time left before a deadline as a bar or a
  ring, critical near the end (`countdown.left`, `countdown.ended`); and a screen's side panel handed
  to the shell, held by the screen (`shellPanel.show`, `shellPanel.hide`). The shell pattern's panel
  names it.

- cells, from sokkel-tui's proposals c57 to c63: notes for table (row actions: the inline ones
  before the menu button in the end column, an icon action three columns and a labeled one an xs
  ghost button, shown on hover or always and on a card's title line, a shut action faded with its
  reason in the status line and under its label in the menu, a destructive one in critical-ink,
  Shift+F10 for the active row's menu), dropdown-menu (a disabled row's reason on a row under its
  label), status-line (the server: `status-dot`, the name, and the state's words while it is wrong,
  in the help role), top-bar (the center: centered from md, the start giving way and never the
  middle, a row of its own below md), side-panel (closable tabs, add and more, kept over the page
  below lg, and a left panel's edge), chip (its menu under it, at least 16 columns), filter-chip
  (the value's comma and +{count}, the menu, the search and the editor), color-field (alpha's
  percent after the hex, the swatch drawn whole, the picker's alpha row, one row at every size) and
  composer (the note under the controls, the context chips).

- scene-canvas: `unavailable` says "This view cannot draw the scene.", naming no browser or engine, so
  every renderer can say it (sokkel-tui's proposal c56).

- text-field, number-field, date-field, time-field, select, secret-field, tags-field, yes-no-field
  and color-field: `reason`, why the field cannot be used now, shut yet kept in the tab order as one
  group named by its label, the reason in a tooltip on hover, focus and a tap, as parts/button's;
  the fields with issues take `issuePlacement` too, `below` saying each issue as a line under the
  control (text-field's new issue line piece) in place of the mark, for a narrow place.
- date-field: `zone` and `valueAs` `instant`, the value, min and max an ISO instant read as its day
  in the zone and given back as that day's first moment there.
- stat: the value is never cut and never spills out of a narrow tile: it steps down by the tile's
  own width and then wraps, the unit and the change on a line of their own.

- cells, from sokkel-tui's proposals c52 to c56: notes for asset-grid (a row of bar with the view
  switch's two icons, tiles a column apart at tileSize's 10 columns, the chosen edge as edge-start
  and edge-end down a tile's padding, the thumb square by the cell's shape with a picture's cells
  handed to the app or the kind's icon in its kind's ink, the list as parts/table's list variant, a
  press choosing alone), dock-layout (panes in columns and rows on sidebar, the rule as the resize
  edge, the bottom's step a row, folded strips with titles a letter a row, a tab carried from the
  keyboard in faint with focus-mark as the insert line, the drop edge, the phone's pane over the
  documents, remembering by id left to the app without browser storage), viewport-overlay (a column
  in and no row, the bar a box in the box glyphs on popover, the label not drawn), axis-gizmo (a
  disc of 9 by 5 or 7 by 4 cells, an end a cell, a negative end hollow, the axes in rule and the
  slant lines, the label's one-row edge) and scene-canvas (the frame, its states and its keys, the
  scene's cells and pointer handed to the app, which draws the scene, the grid, the outline, the
  handles and the camera).
- axis-gizmo, from sokkel-tui's proposal c55: orientation gives each view's direction, the turn a
  renderer with no camera draws: persp (0.6, 0.45, 0.66), right and left along X, top and bottom
  along Y leaning 0.001 toward the front, front and back along Z, as sokkel-ui's VIEW_DIRECTIONS and
  lookOrientation (packages/scene/src/AxisGizmo.shared.ts).
- Glyphs: the glyph `status-dot-hollow` (an axis gizmo's negative end, c55); the icons `list`
  (nf-cod-list_unordered), the asset kinds' `folder`, `file-image`, `file-spreadsheet`,
  `file-braces`, `file-text`, `file-code`, `file-archive`, `blend`, `file-music`, `file-terminal`,
  `boxes`, `package`, `cloud-sun` and `file` (c52), and `panel-right-close`, `panel-right-open`,
  `panel-bottom-close` and `panel-bottom-open` (c53); `edge-start` and `edge-end` down a tile are a
  chosen asset's edge, and `layout-grid` is the asset grid's grid view too.

- map-note (preview), new: a short instruction or state over a map, in a corner, on the card's
  ground with the controls' shadow, announced as a status.
- map-layer-toggle (preview), new: one layer's switch among a map's controls, pressed while the
  layer is shown, held by the app through visible.
- map-follow: the first move waits for the map to have a size, and when the follow ends the map
  eases back to its bounds or its layers unless the reader moved it meanwhile. Records sokkel-egui
  drift.
- zone-layer, coverage-layer and link-layer: the tone primary, for what belongs to the app itself
  such as the area it serves, drawn in primary.
- track-layer: a track's mark (circle, square or diamond), a small shape at the symbol's upper right
  in the track's color, for what the track is beyond its kind.

- money, money-field, money-choice-field and line-items (preview), as sokkel-ui draws them: a sum
  held in whole minor units of its currency and written in the locale with the currency's decimals,
  its symbol or code and the minus sign U+2212; money's `was`, the sum it replaces struck through
  and said as one phrase (`money.was`); the money field as number-field in minor units; a few sums
  offered with Other opening a money field; lines of money with their total, a credit in good-ink.
- number-field: `places`, the most decimals a number takes, said with `numberField.places`.
- choice-list: a choice's `aside`, a value at the row's end in tabular figures and muted-foreground.
- table: a column's `stackLabel` names a secondary fact on a stacked card when `true` or a word,
  after the value as a unit; a word is said in the name's place, on a line too.

- banner, from sokkel-egui's proposal f1: the dismiss goes with the actions at the row's end, and
  to a wrapped line's end with no actions too, where sokkel-ui's lone dismiss starts the next line.
  Records sokkel-ui drift.
- tooltip, from sokkel-egui's proposal f2: the finger hit area below 768 is the trigger's own, given
  by the part that draws it (parts/button and the other parts that draw a trigger), not something
  the tooltip adds.

- cells, from sokkel-tui's proposals c46 to c51: notes for schema-form (the grid, a nested object's
  box with its legend, the inline rows drawn bare, issues and the marks' strip, fold, scrolling, and
  the switch and the switch field: the track in columns, the thumb `status-dot`), tree (the row's
  pieces in columns, the four-character head, the match underlined, the actions button as a tab
  stop, rename by F2, the drop line and ring), pane-tabs (two rows, the line in `rule-heavy`, close
  by the button and the keys only, a menu at least 23 columns), swatch-picker (the heavy box as the
  chosen ring, bold without color, the picture's cells handed to the app), transform-tools and
  transform-space (three-column tools, bold when pressed without color, the tool held by the app).
  text-field and color-field: their bare form, the control's row alone. The cell rules: > and <
  move a tree's row into the branch above and out beside its parent, for Alt with Right and Left.
- Glyphs: the icons `mouse-pointer-2` (nf-cod-cursor), `move` (nf-cod-move), `rotate-3d`
  (nf-cod-sync), `scaling` (nf-cod-screen_full), `square-dashed` (nf-cod-primitive_square), `globe`
  (nf-cod-globe) and `box` (nf-cod-package) for the transform tools and space; `status-dot` is also
  a switch's thumb, `rule-heavy` a pane tab's line, and the heavy box a swatch picker's chosen ring.

- cells, from sokkel-tui's proposals c43 to c45: notes for segmented (its frame's cells by variant,
  the chosen option on its ground, the wrap as the cells form of md's phone grid), number-field (the
  stepper as `minus` and `plus`, scrub a step a column with the label underlined), slider-field (the
  filled track in `rule-heavy`, the thumb `status-dot`), vector-field (a 3-column tag, wrapping below
  10 columns an axis), reference-field (`dashed-down` as the drop edge, the select's list),
  property-row (11 label columns for 96 px, a plain underline for scrub) and component-section
  (the off body in `faint`). text-field's issue popover: an issue's action is Enter on the mark
  while the popover is open, Space opening and closing it.
- Glyphs: the `minus` icon (nf-cod-remove); `status-dot` is also a slider's thumb, `rule-heavy` its
  filled track, and `dashed-down` a field's drop edge.

- button: cells for `href`, from sokkel-tui's proposal c42: drawn as the button, Enter alone hands
  the address to the app, no OSC 8, middle click or new tab, and the status line says the address.

## 0.41.6

- cells, from sokkel-tui's proposal c41: stat-panel's head takes a second row for the change where
  the title and the change do not fit one row whole; dashboard-panel's head writes the figure and
  where it drops; departure-board writes its tones and the more row; kiosk's scale is the
  terminal's font, room drawn as page.

- button: `href`, a link drawn as a button (a real anchor, named a link, Enter follows it, Space
  does not); with `reason` or `busy` it is drawn as the shut button. Records sokkel-egui and
  sokkel-tui drift.

## 0.41.5

- departure-board: a departure's `tone` (`warning`, `critical`) draws its time, mark, word and note
  in that ink, the critical mark pulsing, and gives an on-time departure the mark too; its
  `statusWord` takes the board's word's place. `fit` draws only the rows that fit the board's
  height, then a line saying how many more, counting `more`, the rows the app did not send (new
  word `departureBoard.more`). Records sokkel-egui and sokkel-tui drift.
- alert-ticker: where motion is reduced it still moves on every interval, the new alert swapped in
  place without the slide; it holds still only while paused, hovered, focused or with fewer than
  two alerts. Records sokkel-egui and sokkel-tui drift.
- status-wall: `fill`, the tiles given sharing the row, and `columns`, at most that many to a row.
  Records sokkel-egui and sokkel-tui drift.
- kiosk: `scale`, `room` sizing the page's root type to the screen (20 at 1920 by 1080, 40 at 3840
  by 2160, never under the browser's own size). Records sokkel-egui and sokkel-tui drift.
- time-series-panel: the frame's options passed through name `figure`, `error`, `technical`,
  `onRetry` and `stale`, as sokkel-ui's panel takes them.

## 0.41.4

- stat-panel: `direction` (`up`, `down`, `flat`) for the change's arrow, `flat` an arrow across
  (cells: `arrow-right`); without it the arrow is down for a leading minus, `-` or the minus sign
  U+2212 a locale writes. The head sets the title and the change on one line only while both fit
  whole, else the change with what it is against under the title. Records sokkel-egui and
  sokkel-tui drift.
- dashboard-panel: `figure`, a headline figure in the head beside the title (value, unit, change
  with its arrow, compared); it drops under the title when the two do not fit. Records sokkel-egui
  and sokkel-tui drift.
- stat: `direction` (`up`, `down`, `flat`) for the change's arrow, as stat-panel's; without it the
  arrow is down for a leading `-` or U+2212. Records sokkel-egui and sokkel-tui drift.
- rating: `rating.star` plurals on the total, not the star: `1 of 5 stars` (was `1 of 5 star`). Its
  word is written as one template, the plural in its message and its samples (`1 of 1 star`).

## 0.41.3

- No change to the contract: sokkel-ui 0.41.3 ships its words in Norwegian Bokmål and Filipino
  beside the English, by the same message ids.

## 0.41.2

- No change to the contract: sokkel-ui 0.41.2 adds `useHashRoute`, a hook that draws nothing.

## 0.41.1

- status-line: a server among the facts (`StatusServer`): its state's dot and its name, and the
  state's words after it while the server is neither well nor being asked, in parts/server-menu's
  states, colors and words (`serverMenu.up`, `serverMenu.down`, `serverMenu.checking`). New pieces
  `server`, `serverDot`, `serverState`, sizes `server` and `serverDot`, states `serverUp`,
  `serverDown` and `serverChecking`. Records sokkel-egui and sokkel-tui drift.
- table: row actions drawn with their label (`inline: 'label'`), the end column as wide as the
  widest row's; `inlineActions`, `hover` (the default) or `always`; and an action's `reason`, which
  shuts it and is said under its label in the menu and in its row button's tooltip. With
  `inlineActions` always, a stacked row draws them too, before its menu. Records sokkel-egui and
  sokkel-tui drift.

## 0.41.0

- Contrast: every text pair reads at 4.5:1 in every theme and scheme, and
  `tokens/contrast-baseline.json` is empty (214 pairs). stat-panel: a filled tile stands on its
  tone's ink (in dark, the tone 45 then 34 percent into background), faded text at on-fill/90.
  line-badge: the kind hues on their ink. departure-board: the mark on warning-ink. button: link in
  primary-ink. axis-gizmo: letters in on-fill. dock-layout: the drop edge's words, and
  message-composer: an empty send and chevron, in muted-foreground. segmented and yes-no-field: the
  chosen ground in dark at input/50. track-layer: clusters at 86 percent foreground. Each records
  sokkel-egui drift.
- board: a `cells` section, as sokkel-tui draws it: columns of 34 a column apart, the cards' rows,
  the empty zone's dashed box, lanes under a heads row, and carrying a card by the keyboard.
- toast and board: sokkel-tui records them (the toast built, the board partial).
- board: option `align`: `stretch` (the default) or `start`, a column only as tall as its cards.
- board: the board lays out its columns, side by side 12 apart and as tall as it is, where the app
  set them in a row; `lanes` stacks the new heads row (`BoardHeads`) and the lanes 4 apart. New
  piece `heads`, option `lanes`, layout `laneGap`.
- board (new, stable): the board as sokkel-ui draws it: columns with their head, count and limit,
  zones, an empty zone's words (now in `muted-foreground`), the foot; cards with their code, title,
  labels, due date, counts, assignee, grip and menu; lanes; dragging cards and columns by pointer and
  keyboard, locks and `canDrop`; words from `boardCard`, `boardColumn`, `boardGrip` and `boardLane`.
- toast (new, stable): the library's one toast, as sokkel-ui draws it on Base UI: its type's mark in
  the type's ink (good, info, warning and critical inks, as the banner's tones), title, description,
  one action and the close; its cell form for terminals; the timeout held while the reader is on the toasts;
  the stack and its open column; F6, Tab and Escape; words `close` and the new `region`, the name
  of the region a screen reader says on reaching it. Its motion stills when motion is reduced.
- open-questions: the terminal add-on (`TerminalView`, `Terminal`) is in the scope list, an engine
  add-on as the maps are; the toast and the board are specified next round.
- rating: a choice wider than its room below md wraps, its rows a finger apart as its stars are.
- Focus (the design-system review of 2026-12-10): the sixteen parts that kept a half-strength
  `ring/50` ring take the decided focus look, the outline in `ring`, `focus-ring-width` wide and
  `focus-ring-offset` off: outside on camera-control's pad, camera-wall's wake, color-field's area,
  detection-gallery's tile, detection-overlay's mark, issue-count's face, picture-zones' handle and
  rating's star; inside (`inset: all`), where an edge or a scroll would clip it, on text-field's
  issue mark, the date, time and secret fields' frame buttons, emoji-picker's tone button, tone
  choices, cells and tabs, reaction-bar's chips and add, message-composer's actions, add, Send and
  chevron, notification-inbox's notices and camera-wall's tile.
- tags-field: the suggestions wear every popup's look (`radius-surface`, a 1px `border-strong`
  edge, `elevation-pop`) on layer-popover; their rows are `density.control` tall (a finger below
  768) and marked in `accent` and `accent-foreground` by the arrows or the pointer; the arrows stop
  at the ends and Home and End reach them.
- chart: the tooltip wears every popup's look, `radius-surface` and a `border-strong` edge, on
  layer-popover.
- Principle 5: a target drawn smaller takes a finger-sized hit area without growing, and
  neighbours' areas meet rather than overlap. New size key `phoneHitHeight`: a hit area a finger
  tall across the part's width. rating's stars take a finger square and stand a finger apart below
  768 (`layout.phonePitch`); chip's sm face and remove a finger tall (`phoneHitHeight`);
  picture-zones' handles a finger square; detection-timeline's lanes a finger tall, a finger apart.
- camera-control: every move and the zoom work from the keyboard. Two arrows held together on the
  pad turn the camera on the diagonal between them, Home on the pad sends it home (zoomed out to the
  start, as the home button does), and Enter or Space held on a zoom button zooms, as a press does.
- picture-zones: with onSelect the zones' names are a list of one tab stop (the arrows move between
  them, Home and End to the ends, Enter or Space picks, as a list's rows); drawing has a cursor the
  arrows move (Shift five times as far) and Enter places a point at, finishing on the last point;
  Escape still gives up. New words `cursor` and `placed`; `drawing` now says the keys.
- detection-timeline: with onSeek the playhead is a slider, as playback-timeline's: the arrows step
  (`step`, a second by default), Shift a tick, PageUp and PageDown ten steps, Home and End to the
  ends. New word `position`.
- Pin: sokkel-ui at c37e4b8 (feat/keys-camera-zones-detection), where the three parts do so.
- clip-timeline: I trims the chosen clips' start to the playhead and O their end, held within the
  source and the neighbors as a drag is and skipping locked tracks; no bracket key (principle 17).
- scene-canvas: in the focused viewport the arrows pick the objects in turn, in the objects' order,
  each name said politely, and Enter hands the selected object to the new `onInspect`; the handles
  stay pointer only, and the spec says so.
- tour: a backdrop takes the presses outside the spotlight, focus is trapped in the card and goes
  back where it was when the tour ends, and a step's new `interactive` lets its target take presses.
- Text contrast (the design review of 2026-12-10): `check.py` holds every text pair to 4.5:1 over
  the resolved paints, in every theme and scheme, with the pairs that failed when it came in listed
  in `tokens/contrast-baseline.json`, which only shrinks (1,345 then, 214 now). New tokens
  `primary-hover`, `critical-hover`, `chart-<n>-ink` and `chart-<n>-badge`; the inks
  `primary-foreground`, `muted-foreground`, `critical-foreground`, `destructive`, `primary-ink`,
  `editor-gutter-ink`, the tone and kind inks and the new ones move per theme until they hold.
  Principle 3 says which text is quiet (`muted-foreground`) and which is not read (`faint`).
- button, composer, message-composer: the primary hover is `primary-hover`, not a fade of the fill.
- call-bar: leave's hover is `critical-hover`.
- chip: the numbered hues write in `chart-<n>-ink`, their chosen wash and edge from it.
- line-badge: a numbered hue's block is `chart-<n>-badge`, the chart color deepened only where the page's ground needs it to read as the code's ink, so one row keeps one ink (preview).
- stat, stat-panel, status-line: a change, a delta and a note in a tone take the tone's ink; the
  status line's error tone is `critical-ink`.
- alert-ticker, board-item-panel, command-palette, computed-field, description-list, detail-pane,
  freshness, group-label, json-tree, rail, side-panel, stat, status-line, text-field: their quiet
  words take `muted-foreground`, not `faint`.
- tags-field: Enter and the comma do nothing while an input method composes, as the composer's
  send does; text pasted with commas adds every part before the last comma in one change, where
  only the last was kept.
- sokkel-egui at 2cd5396 (#57): button now takes inGroup (Button::grouped), the control's full
  corner at every size with only the group's outer corners rounded and one shared edge between
  neighbours.
- sokkel-egui at 146be08 (#48): select now draws its groups named over their options and an
  option listed as a name in the code face with a muted detail; chart draws the treemap as ECharts'.
- sokkel-egui at f53d164 (#34): property-row still built, now centering a one-line control on its
  label's line below md, a taller one keeping the label by its first line.

## 0.40.1

- property-row: below breakpoint-md a sm row's control column is at least a finger tall, its
  control centered in it, so a control one line tall (a switch, a check box, a small number field,
  a select) is centered on its label's line instead of standing above it; a taller control (a
  vector field's stacked axes, a text area) keeps its label beside its first line. Desktop is
  unchanged.
- Pin: sokkel-ui at a59d647 (merged, #1013), where PropertyRow does so.

- sokkel-egui at 9bd58c9 (#29): property-row built (a sm row's label a finger tall by its
  control's first line below md, a press on the label focusing the control); vector-field built (the
  axes wrapping below md behind 28 wide tags); component-section built (the chevron turns); number-field
  still partial, now with prefix and the issue mark's action that puts in the bound; onIssueChange is
  not drawn yet.

- sokkel-egui at 72342c8 (#32): tree still partial, now with lazy levels and the app's search,
  trails, unavailable rows, openOnChoose, cut, keyboard moves, onDrop, the right-click menu and one
  tab stop; it does not yet open down to a choice made outside, window its rows, or let a screen
  reader focus a row outside its stop. asset-grid still partial, now with the grip's keyboard
  pick-up, the list's 16 picture and list rows dragged out; the thumb's icon cannot be drawn thin
  from egui's icon font.

- sokkel-egui at d7f1c5d (#28, #30): segmented built (md, icons and icon-only, hints, disabled on
  the whole control, the group's name); its egui drift entry is gone.

## 0.40.0

- sokkel-egui at e40bf48 (#27): pane-tabs and dock-layout partial (were missing); DockLayout is in
  the add-on crate sokkel-egui-dock, on egui_dock. The egui drift entries of component-section,
  asset-grid and tree now say what #25 and #26 built.

- sokkel-egui at abf4a88 (#26): asset-grid partial (was missing); tree partial with several
  choices, rename and its refusal, and row toggles.

- sokkel-egui at 7532ea1 (#25): property-row, vector-field and component-section partial (were
  missing); number-field partial with scrub, sizes and PageUp and PageDown; slider-field built
  (editable, sizes, inline filling its row); color-field built (alpha, sizes).

- dock-layout: `bottomSpan` (`documents`, the default, or `full`): with `full` the bottom pane
  spans the whole workspace under the side panes too, as a video or 3D editor's timeline or
  console, and the side panes stand beside the documents alone; on a phone an opened side pane
  stands over the row above the bottom pane.
- Pin: sokkel-ui at e53881b (merged, #1005; first at be89031, its branch).

- segmented (new, preview): a choice from a small fixed set with every option in view (sokkel-ui's
  Segmented), specified as it stands: the `track`, `tint`, `outline` and `solid` looks, `sm` and
  `md` (a grid two wide below breakpoint-md), `fill` and wrapping, and options with a dot, an icon,
  a count, a hint, `iconOnly` (a finger wide below breakpoint-md, its label in a tooltip) or off on
  their own. sokkel-egui partial, sokkel-tui missing.
- reference-field: its text is 16 below breakpoint-md at every size, as the other inputs'.
- Pin: sokkel-ui at 5ecf79c (merged, #1004; first at 4889d8e, its branch).

- reference-field: `size` (`xs`, `sm`, `md`), its height, insets, gap, text and icon as the other
  fields of a row; the sizes are now given per size.
- vector-field: below breakpoint-md the axes wrap (two side by side, three stacked, four two by
  two) and each tag is 28 wide, so the field is usable on a phone; desktop is unchanged.
- property-row: below breakpoint-md a sm row's label stands by the control's first line (a finger
  tall), so it stays beside a wrapped vector's first axis.
- asset-grid: the view switch's icon-only options are a finger wide below breakpoint-md, so their
  hit area stays inside the pane; the grid scrolls up and down only.
- pane-tabs: a tab takes `actions`, buttons at the strip's end before the add and more buttons while
  it is shown; the panel lays its content out as a column.
- dock-layout: a panel takes `actions`, drawn in its pane's header while it is shown.
- axis-gizmo: the view off the axes is named Perspective (`axisGizmo.persp`), where it said Persp.
- Pin: sokkel-ui at 3add504 (merged, #1003; first at c3fc5a0, its branch).

- tree (new, preview): a hierarchy opened a level at a time (sokkel-ui's Tree), specified in full as
  it stands: `nodes` with `icon`, `openIcon`, `meta`, `children` or `hasChildren` and `renamable`;
  `selectionMode` (`single`, `multiple`, `none`) with `selected` and `onSelectedChange`, and
  `selectionBehavior` (`toggle` with checkboxes, or `replace` as an editor's hierarchy chooses);
  `query`, `defaultExpanded`, `openOnChoose` and `cut` (`end` or `middle`); `loadChildren`,
  `childrenVersion`, `search`, `trails` and `unavailable`; `actions` with a row control whose
  `rename` opens the rename field; `rowToggles`; `onMove`, `canMove`, `order`, `onDrop`, `accepts`
  and `nodeOf`. `onRename` renames in place from a double-click, F2 or the row menu, and may refuse a
  name with a reason (at once, from a promise, or as a rejection's message): the field stays open in
  the critical edge with the reason under it. Alt with the arrows moves a row, and `tree.moved` says
  where. Its words are `tree.*`. sokkel-egui is partial (one choice, query, row menu, drag moves);
  sokkel-tui has none yet (its TreeSelect draws a tree in a popup).
- Pin: sokkel-ui at 90b1e89 (merged, #1000; first at 4f38338, its branch).

- scene-canvas (new, preview): a 3D viewport drawn by three.js, the one engine for every 3D scene
  (sokkel-ui's SceneCanvas, in the new scene add-on): `objects` kept in step by id, `selected`,
  `defaultSelected` and `onSelectedChange` (a click picks, a click on nothing clears), `tool`,
  `space` and `view` each with its default and its handler, `snap` and `snapSteps`,
  `onTransformChange` on every frame of a handle drag and `onTransformCommit` once at its end,
  `defaultCamera`, `playing` with `onFrame`, `grid`, and `frame()` on its ref. With focus Q, W, E and
  R pick the tool, F frames the selection and Esc drops it. Grid, ground, selection and handles in
  the theme's tokens. Without WebGL it says so in place of the scene. Its words are `sceneCanvas.*`.
- viewport-overlay (new, preview): pieces pinned to a corner or an edge's middle of a viewport,
  `placement`, drawn as a floating bar with `bar`, a toolbar with `label`, `orientation`.
- axis-gizmo (new, preview): the axes turned as the camera is; pressing an end looks down it, the
  view's name under it: `view`, `defaultView`, `onViewChange`, `orientation`, `hideLabel`, `size`.
  Its words are `axisGizmo.*`.
- transform-tools (new, preview): select, move, rotate, scale and rect as icon toggles, `value`,
  `defaultValue`, `onValueChange`, `tools`, `orientation`, `size`. Its words are `transformTools.*`.
- transform-space (new, preview): world or local for the handles, `value`, `defaultValue`,
  `onValueChange`, `size`. Its words are `transformSpace.*`.
- The bars follow a scene-canvas around them when given no value of their own. sokkel-egui and
  sokkel-tui have none of the five yet.
- Pin: sokkel-ui at 38cca37 (merged, #998; first at 588f974, its branch), which also carries #1001
  (studio's bottom pane on PaneTabs, no change to the contract).

- pane-tabs: a tab takes `count`, drawn after its label in figures as segmented's count is ("Problems
  3"), and `disabled` with a `hint`: it shows in the faint ink but cannot be shown, still taking
  focus so the hint says why in a tooltip ("Not run yet").
- Pin: sokkel-ui at 2554ec7 (merged, #999; first at 9478109, its branch).

- dock-layout (new, preview): an editor's workspace of left, right and bottom panes around the
  documents, each a pane-tabs strip of panels (sokkel-ui's DockLayout): `panels`, the layout as the
  value trio or remembered by `id`, `children`. Panes fold to a strip at their edge, tabs drag
  between panes (from the keyboard too), a double click maximizes a pane until Escape, panes resize
  on resize-handle, closed panels come back through the add menu, and the pane menu does every move;
  on a phone the side panes fold and open over the documents. Its words are `dockLayout.*`.
  sokkel-egui (to wrap egui_dock) and sokkel-tui carry it as drift until they build it.
- pane-tabs: `addMenu`, a menu behind the add button, and `renderTab`, a wrapper for each tab.
- Pin: sokkel-ui at aebf7df (merged, #997; first at 09c63d0, its branch).

- schema-form (new, preview): a form drawn from a JSON Schema (sokkel-ui's SchemaForm), specified as
  it stands with what this round adds: `layout` (`grid`, the default, or `inline`, an inspector's
  property rows with each nested object a component section) and the built-in widgets the schema
  picks: a vector for a list of two to four numbers of one length, a color (with its alpha by
  `x-alpha` or an eight-digit `pattern`) for `format: "color"`, an editable slider for a bounded
  number with `x-widget: "slider"`, and a reference for `x-widget: "reference"` with `x-accept`, fed
  by `references`, `loadReferences` and `renderReferenceIcon`. `x-widget` picks a widget, and the
  `field` renderer comes before all of them. Its words are `schemaForm.*`. sokkel-egui is partial
  (the grid layout, no widgets); sokkel-tui has none yet.
- Pin: sokkel-ui at f1c18e6 (merged, #996; first at e16439e, its branch).

- pane-tabs (new, preview): a pane's own tab strip in small capitals for any side of a workspace
  (sokkel-ui's PaneTabs): `tabs` with `closable` and `content`, the value trio, `onAdd`, `onRemove`,
  `menu`, `end`, `side` (`left`, `right`, `bottom`) and `size` (`xs`, `sm`, `md`); Delete or
  Backspace closes a closable tab. Its words are `paneTabs.*`. sokkel-egui and sokkel-tui carry it
  as drift until they build it.
- side-panel: its tabs are drawn as pane-tabs (small capitals over a primary line, in place of pills
  on secondary), with `onAdd`, `onRemove` and `menu`, and `closable` tabs; `side` (`right`, the
  default, or `left`); the head keeps room for the shell's toggle only in the shell's panel. sokkel-tui
  moves to partial, and both renderers carry the new head as drift.
- top-bar: `center`, controls centered on the bar from 768, a row of their own under the rest below
  it. sokkel-tui moves to partial.
- shell: `railMode` `none`, no rail, no drawer and no menu button at any width. sokkel-tui moves to
  partial.
- component-section (new, preview): one component of the thing an inspector shows (sokkel-ui's
  ComponentSection): a header with the fold chevron, the enable box (`enabled`, `defaultEnabled`,
  `onEnabledChange`; off mutes the title and dims the body), the icon, the title and the more menu
  (`menu`, a tree row's actions), over the rows; `open`, `defaultOpen`, `onOpenChange`. Its words are
  `componentSection.menu` and `componentSection.enabled`.
- swatch-picker (new, preview): one of a few pictures to choose, a radio group of image tiles with the
  chosen one ringed (sokkel-ui's SwatchPicker): `value`, `defaultValue`, `onValueChange`, `options`
  (`{ value, label, image }`), `size` (`sm`, `md`, `lg`: tiles at least 64, 88 or 128 wide), `label`,
  `disabled`. The maps add-on's basemap gallery is one, three to a row.
- reference-field (new, preview): points at one object or asset (sokkel-ui's ReferenceField): its
  icon and name, a clear button, a pick button that opens the async select's search list, and a
  dropped thing of a kind it `accept`s; `value`, `defaultValue`, `onValueChange`, `options` or
  `loadOptions`, `renderIcon`, `label`, `disabled`, `invalid`. Its words are `referenceField.*`.
- composer: `context` (chips over the text for what the message is about) with `onRemoveContext`,
  and `note`, a short line under the controls; either opens the inline pill into the box.
  sokkel-egui and sokkel-tui carry them as drift (sokkel-tui now partial), as they do the three new
  parts until they build them.
- Pin: sokkel-ui at e68560f, the frame branch on main with the inspector parts (first at 1137c91, their branch), with the catalogs' new words for both.

- asset-grid (new, preview): a project's assets as tiles or a list (sokkel-ui's AssetGrid and
  AssetTile). Its items, the selection (`selected`, `defaultSelected`, `onSelectedChange`: a press
  chooses a tile alone, Cmd (Ctrl) adds one, Shift the run from the anchor in the order shown, and the
  arrows, Shift with them, Space, Enter and Mod+A from the keyboard), the view (`grid` or `list`, the
  list parts/table's list variant), `tileSize`, `onOpen`, `draggable` (kind `asset`, the asset as its
  row) and the bar's `toolbar`. Its words are `assetGrid.*`, the kinds' names among them.
  sokkel-egui and sokkel-tui carry it as drift until they build it.
- tree-select: in multiple choice, Shift with a press or with ArrowDown and ArrowUp ticks the run
  from the last row pressed, in the order shown (sokkel-ui's Tree now chooses runs); a plain press
  still ticks or unticks one row.
- Pin: sokkel-ui at 7a3da58 (merged; first at 703effb, its branch), with the catalogs' new words for the asset
  grid, the tree's rename and the log view's bar.
- property-row (new, preview): an inspector's compact row (sokkel-ui's PropertyRow, in a
  PropertyGroup), a property's name in a label column the group sets to one width (`labelWidth`, a
  step of the spacing scale, 24 by default) and its control filling the rest, at `size` `xs` or `sm`.
  A bare number field with `scrub` in it makes the label its scrub handle.
- vector-field (new, preview): two, three or four numbers in one row (`axes` `xy`, `xyz`, `xyzw`),
  each behind a tag in its axis color that a drag sideways scrubs, a `step` a pixel and a tenth with
  Shift; `value`, `defaultValue`, `onValueChange`, `step`, `precision` and `size`. Its words are
  `vectorField.x` to `vectorField.w`.
- color-field: `alpha`, the color kept as `#rrggbbaa`, the hex with an alpha percent beside it, the
  swatch over a checkerboard and an alpha strip in the picker (word `colorPicker.alpha`), and `size`
  (`xs`, `sm`, `md`). sokkel-egui and sokkel-tui are partial until they draw both.
- Tokens: `axis-x`, `axis-y`, `axis-z` and `axis-w`, the axis colors, in sixteen colors red, green,
  blue and magenta.
- number-field (new, preview): the number field as it stands, with `scrub` (a drag sideways on the
  label changes the number, a `step` a pixel and a tenth with Shift, kept within `min` and `max`)
  and `size` (`xs`, `sm`, `md`).
- slider-field (new, preview): the slider field as it stands, with `editable` (the value a number
  box that can be typed in) and `size` for that box; inline, the row fills its container's width.
- Pin: sokkel-ui at bb74b32 (merged; first at b15cf83, its branch, over 117d688, main after #995),
  with the axis tokens and the catalogs' words for the vector field and the color picker's
  alpha.

## 0.39.0

- sokkel-egui follows the one naming and the locale round as of 237b5f8 (its #21): button
  (`ButtonSize::Md`, `Button::square` at every size, so square at lg too) and chip (`ChipSize::Sm`
  and `Md`) on the one size scale; agenda's day and repeat-field's phrases in the catalog's en-US
  words; responses named for the contract's callbacks (`value_change`, `select`, `open_change`,
  `zones_change`, `SeriesScopeAnswer::Select`). Their size-name and old-English drift is gone; chip
  is built again, button stays partial (its other gaps).
- sokkel-tui follows the one naming and the locale round as of 248f24e (its #60 and #63): button
  (`ButtonSize::Md`, `Button::square`), chip (`ChipSize::Sm` and `Md`) and description-list
  (`ListSize::Md`) on the one size scale; agenda's day, repeat-field's phrases and secret-field's
  `setWhen` in the catalog's en-US words; text-field's busy spinner in its own paint; event variants
  named for the contract's callbacks. Their drift is gone; button and description-list are built
  again, chip stays partial (its menu is the app's).
- filter-chip: sokkel-egui draws the focus paints as of 97bfeb9 (its #17): the ring outside the chip,
  the focus, focus+hover and focus+open faces and the remove's inset ring (c31).
- Pin: sokkel-ui at 9cb709f, its main after #986 (the locale round), which also carries #984 and #985.
- agenda, repeat-field, secret-field: the phrases that formatted have catalog messages (sokkel-ui's
  locale round): `agenda.day`, `repeatField.weekly`, `yearly`, `weekday`, `weekdayName`, `describe`
  and `lastDay`, and `secretField.setWhen`, its relative time a node the message puts in its place.
  A date in their English is written as the messages write it in en-US: "Thursday, December 3",
  "Every year on December 3", "March 3, 2027". `describe` takes the rule worked out (its frequency,
  every so many, the weekdays listed in the locale, the first day and its day of the month), sampled
  for each frequency. sokkel-egui and sokkel-tui carry it as drift until they read the messages.
- Pin: sokkel-ui at 15667af, the branch carrying it.
- One naming (sokkel-ui's 1.0 rule; breaking): every part names a held state `x`, `defaultX` and
  `onXChange`, a pick `onSelect(item)`, a selection the part keeps `selected` and
  `onSelectedChange`, and a close `onOpenChange(false)`; sizes run on one scale, `2xs` to `2xl`,
  `md` the ordinary size.
  - button: size `xs`, `sm`, `md` (the default, was `default`), `lg`; the icon sizes `icon-xs`,
    `icon-sm`, `icon` and `icon-lg` become the new `square` option at `xs`, `sm`, `md` and `lg`
    (sizes `square-xs` to `square-lg`). Every part that named a button's size says it so.
  - chip: size `sm` (the default, was `default`) and `md` (was `control`).
  - select and description-list: size `md` (the default, was `default`) and `sm`.
  - banner: `onDismiss` becomes `onOpenChange`, called with false, and a new `open` (true by
    default; false draws nothing).
  - emoji-picker: `onPick` becomes `onSelect`, `onClose` becomes `onOpenChange`.
  - series-scope-dialog: `onChoose` becomes `onSelect`.
  - picture-zones: `onChange` becomes `onZonesChange`.
  - composer, message-composer, secret-field, code-editor, select: `onChange` becomes
    `onValueChange`; the composer's mentions `onMentionedChange`. Both composers name
    `composer-core.tsx`, the text, sending, mentions and files they now share.
  - dashboard-panel: its overlay comes from `Loading.tsx`, `Loaders.tsx` being merged into it.
  - Drift: sokkel-egui (as of c1d312d) and sokkel-tui (as of 0288491) still name the old sizes:
    button's and chip's `Default` (and chip's `Control`), and sokkel-tui's description list's
    `Default`; button and description-list in sokkel-tui and chip in sokkel-egui are partial until
    they follow.
- Pin: sokkel-ui at 1dcc070, the branch carrying it.

- text-field: busy is no longer proposed: sokkel-ui's TextField takes `busy`, the value held read
  only with a spinner at the control's end, before the issue mark, and Enter and Escape calling
  nothing until it is done. The spec gains the `busy` option, the spinner piece (muted-foreground,
  standing on the field), its layout and the end padding while both show (64); sokkel-ui built.
- table: counts in sokkel-ui's English words follow the app's locale where the catalog does not say
  the word; its drift is gone and sokkel-ui is built.
- Pin: sokkel-ui at ce337be, the branch carrying both.
sokkel-tui follows the contract's answer for the camera-wall.
sokkel-tui follows the contract's answer for the composer.
sokkel-tui follows the contract's answer for the chart.
sokkel-tui follows the contract's answer for the code-editor.
sokkel-tui follows the contract's answer for the dashboard-panel.
sokkel-tui follows the contract's answer for the table.
Pinned sokkel-ui at a70f093, its main after #982 (the filter chip's focus ring, the dictation word
  and the pin catch-up), in place of that PR's branch commit.
sokkel-tui's follow-ups to C32, C33, C35 to C38 recorded as drift on table, dashboard panel, code editor,
  chart, composer and camera wall; stale "not built yet" drift dropped from chip and problem.
sokkel-tui's composer takes a drop, dictation and a video's dialog.
sokkel-tui's code editor selects, matches brackets and finds.
sokkel-tui draws the kiosk pattern.
sokkel-tui draws the camera wall's wake and facts.
sokkel-tui draws bars, gauges, a heatmap, a donut and a funnel.
sokkel-tui's filter bar follows C31.
sokkel-tui's filter chips follow C31.
sokkel-tui draws an arranged grid's tools.
sokkel-tui draws the table's date editor and grid view.
sokkel-egui draws the kiosk pattern.
sokkel-egui's filter bar follows its spec.
sokkel-egui's filter chip follows its spec.
sokkel-egui draws the map ruler.
sokkel-egui draws map coordinates.
sokkel-egui draws the map compass.
sokkel-egui draws the zone layer.
sokkel-egui draws the track layer.
sokkel-egui draws the link layer.
sokkel-egui draws the coverage layer.
sokkel-egui draws map go-to.
sokkel-egui draws map follow.
sokkel-egui draws the call bar.
sokkel-egui draws the call stage.
sokkel-egui draws the call tile.
- composer: `dictation.refused` reads "The microphone is not allowed. Allow it to dictate.", as
  sokkel-ui now words it for any renderer (open questions, C37); the id is unchanged.
- filter-chip: sokkel-ui rings keyboard focus (open questions, C31): on the face the whole chip
  outside its edge, as a button's ring, now the focus state's effect; on the remove the same ring
  inside the button, its `focus` paint.
- Pin: sokkel-ui at 4cc91c3, which carries both.
- kiosk: its cells note and keyboard list, as sokkel-tui's proposal c39 asks (open questions,
  C39): md's 90 columns of the frame's own width as its breakpoint, the padding 2 columns from it
  and 1 below with a blank row down at regular, the head's ends wrapping onto a second row (the
  clock first), the clock one row in the statistic role (bold) from md and the page role below,
  with no block figures, counters at least 17 columns, the aside 30, 38 or 46 columns, the stage
  at least 8 rows, and the scroller in the last column. PageUp, PageDown, Home and End scroll the
  frame, or the aside, for every renderer. No paint changes.
- camera-wall: its cells note and keyboard list, as sokkel-tui's proposal c38 asks (open
  questions, C38): the asleep picture and its dimming the app's, the wake one row in the middle of
  the picture (under the pointer on the tile's hover flat ground, since its own hover flattens to
  its rest), its Tab stop whether or not the wall has onFocusChange with enlarge a stop of its own
  after it, the moon alone in terminal-faint without onWake, and the facts as chips after the name,
  their icons the app's. No paint changes.
- Glyphs: moon (c38), with no Nerd Font form, as no codicon draws one.
- kiosk: the clock's 500 below 768 is said to be sokkel-ui's font-semibold (font-weight-semibold is
  500 since the weights stepped lighter), and text.statistic's own weight from 768, so it is not
  read as 600. No change to what is drawn.
- composer: its cells note, as sokkel-tui's proposal c37 asks (open questions, C37): the drop as a
  paste of paths with accept read by the name, no over state or drop overlay and drop said in
  attach's tip, dictation as the app's (the microphone, the strip with its level in primary, the
  failure rows, Escape after the mention list's), a file one Tab stop with Delete and Backspace, a
  video's row with play opening the dialog whose 16:9 body is the app's, and a recording's row a
  file's with no waveform. New word player.play, keyed by the video player's own videoPlayer.play.
- Glyphs: mic and play (c37).
- table: its cells note, as sokkel-tui's proposal c32 asks (open questions, C32): cards stacked or
  in the grid under the bar in the frame, the grid's cards (at least 23 columns, one height), the
  sort button and its menu over cards and in a table without heads, the view switch as the table
  and layout-grid icons alone, the bar's controls Tab stops in their order, and the date editor
  with its calendar as the date field's popup.
- dashboard-panel: its cells note and keyboard list, as sokkel-tui's proposal c35 asks (open
  questions, C35): an arranged grid's grip, configure, size and remove tools, the grip's arrows with
  , and . too, the size menu, and the head's second row when narrow.
- code-editor: its cells note and keyboard list, as sokkel-tui's proposal c33 asks (open
  questions, C33): the selection, the matching bracket and the find bar in cells, the selection and
  clipboard keys, and the find bar's Enter and Tab. New pieces with resolved paints: matchingBracket
  (its focus wash and ring, no longer the selection's focus paint), searchField and searchButton (as
  sokkel-ui's find bar draws them), and searchMatch (warning/24, the current match warning/48), so a
  cell renderer has their opaque forms. appText.phrases lists CodeMirror's phrases.
- chart: its cells note, as sokkel-tui's proposal c36 asks (open questions, C36): bars up and
  along, a bar starting inside a cell (reverse video in sixteen colors), a series' shade without
  color, the waterfall, the gauge, the heatmap, the donut and the pie as a bar, the funnel, each
  kind's height and the kinds left out; sokkel-ui's BarGauge read there until its stage-2 spec. The
  hidden state now fades legendItem at disabled-opacity, so a cell renderer has its resolved
  faded.hidden form.
- Color depth: in sixteen colors the matching bracket is underlined as well as reversed, a search
  match underlined in warning on the plain ground, and a reversed mark on a reversed line drawn
  plain; without color a chart's series take a shade each by their order.
- Glyphs: table, layout-grid (c32), stretch-horizontal (c35), bar-levels, shades and swatch-hollow
  (c36). Cell rules and principle 17: a move a spec gives the plain arrows on a focused handle keeps
  them, with , and . too.
- filter-chip, filter-bar: new parts, stable, as sokkel-ui's FilterChip and FilterBar draw them,
  each with its cells note, as sokkel-tui's proposal c31 asks (open questions, C31): the chip's
  unset and set looks as variants, so the set edge (primary/40 over accent) and the face's wash have
  opaque forms; Add and Clear all in muted-foreground as the bar's own paints; the fields menu and a
  filter's editor read as dropdown menus in cells, with a search row past eight rows. sokkel-ui
  built; sokkel-egui and sokkel-tui partial, their drift recorded.
- Glyphs: list-filter (c31).
- track-roster: its bar names parts/filter-bar; sokkel-tui's filter-menu drift moves there.
- track-roster: sokkel-tui draws its filter bar (08d710e, proposal c31); the menus have no search
  yet.
- board-item-panel: sokkel-egui draws it (e774c88); two drift entries record where it differs.
- table: sokkel-tui follows C30 (b410be2): the grip's place and inks, the Columns button as columns-3 and
  a Tab stop of its own, a column that cannot be hidden ticked in muted-foreground.
- table: its cells note, as sokkel-tui's proposal c30 asks (open questions, C30): the row grip two
  columns leading the first cell and a card's title line, the Columns button the columns-3 icon
  alone and a Tab stop of its own, its menu read as a dropdown menu's with , and . moving a column,
  and no columns menu over stacked cards. Its sokkel-tui drift is the grip's place and held ink,
  the button's face and how it is reached, and a column that does not hide.
- Glyphs: columns-3 (c30). Cell rules and principle 17: a menu row's move buttons are , and . too.
- letter: sokkel-egui draws it (8cfcd03), with no drift.
- table: sokkel-tui reorders rows on , and . (C29), opens a cell on F2 and draws the columns menu
  (9d7f886, proposal c30); the date editor and the grid view remain.
- rail: sokkel-tui follows C29 (5341188): reordering on , and . and its foot items; no drift left.
- agenda: sokkel-egui draws it (7f715f8), with no drift.
- rail: its cells note, as sokkel-tui's proposal c29 asks (open questions, C29): a strip without
  labels at the collapsed width (7 columns), a labeled strip 9, the account's compact face, the
  foot's items stacked up from the foot row, and the link home as the first stop. Its sokkel-tui
  drift is reordering and a foot of more than the account.
- Cell rules and principle 17: a move a spec gives Alt with an arrow is `,` and `.` in a terminal
  (c29), as the clip timeline's nudge (C27); the rail's and the table's reordering take them.
- rail: sokkel-tui draws the strip without labels, the account's compact face and the link home
  (60ed0dc, proposal c29); reordering is its one gap.
- run-timeline: sokkel-tui draws it whole (1b687af): the legend wraps and timeZone is read by name.
- series-scope-dialog: sokkel-egui draws it (eb82f0a), with no drift.
- picture-zones, playback-timeline, run-timeline: sokkel-tui follows C28 (8de9263): each tone's fill
  and edge, the larger step, the line glyphs; picture-zones and playback-timeline have no drift left.
- repeat-field: sokkel-egui draws it (e5f7b5b); three drift entries record where it differs.
- picture-zones: its cells note, as sokkel-tui's proposal c28 asks (open questions, C28): outlines
  stepped through cells, a cell as the arrow's least step, the larger step on Shift with an arrow
  where reported and on PageUp, PageDown, Home and End, and a press on the last point's cell
  finishing. Each tone (primary, warning, critical) is a variant whose paints resolve its fill at
  rest and picked (`picture-zones.<tone>.rest.container`, `.selected.container`), in place of
  `picture-zones.base.rest.region`. Its sokkel-tui drift says where sokkel-tui differs from the note.
- Glyphs: line-rising and line-falling (c28). Cell rules and principle 17: a larger step on Shift
  with an arrow is also PageUp and PageDown, with Home and End across for a point moving both ways.
- clip-timeline: sokkel-tui follows its cells note (ad6784e); its four drift entries are gone.
- picture-zones: sokkel-tui draws it (ba9edff) as its proposal c28 reads it in cells; three drift
  entries record the region fill, the arrow's step and the crosshair pointer.
- clip-timeline: its cells note, as sokkel-tui's proposal c27 asks (open questions, C27): narrow by
  the timeline's own width (76 columns), tickRoom as the timecode's width and two, the waveform in
  spark-levels, `,` and `.` for the nudge, PageDown and PageUp for a second, ripple only with Shift,
  and the playhead keeping a label's letter in primary. Its paints resolve each color's waveform
  (`clip-timeline.<color>.rest.waveform`, its solid ink) and faded forms (`states.faded` fades each
  color's own paint); `check.py` takes `container` as an effect's piece in a part with variants. Its
  sokkel-tui drift says where sokkel-tui differs from the note.
- Glyphs: film, audio-lines, type, volume-2, volume-x, lock and lock-open icons with their codicons;
  playhead-knob, dashed-across and dashed-down; the box's teeTop, teeBottom and cross (c27).
- clip-timeline: sokkel-tui draws it (cda703e) as its proposal c27 reads it in cells; four drift
  entries record what a terminal cannot carry yet.
- playback-timeline: sokkel-egui draws it (2a1cd53); its drift is the time zone read as an offset.
- track-roster: sokkel-egui draws it (27a4934); four drift entries record where it differs.
- shell: sokkel-tui draws the panel toggle from glyphs.json's panel-right and reads
  cells.breakpoints.xl as of 9c46e67; its panel toggle glyph drift is gone.
- Glyphs: panel-right, the shell's panel toggle (lucide PanelRight; nf-cod-layout_sidebar_right,
  ◨, ASCII ]), as sokkel-tui's proposal c25 asks (open questions, C25 and C26).
- Breakpoints: xl, 1280 px (sokkel-ui's Shell asks (min-width: 80rem)), from which the rail keeps
  its width beside an open side panel; a value with no token until the tokens have breakpoint-xl.
  `cells.breakpoints.xl` is 150 columns, read down as md and lg are (c26). `check.py` takes a
  breakpoint that gives its px where it has no token, and holds the columns rising with the px.
- shell: its cells note says xl, the panel toggle (`cells.pieces.panelToggle`, three columns drawing
  panel-right) and the panel's strip below md (`cells.pieces.panelStrip`, a rule row and the tabs
  under the status line), the strip in side-panel's paints by reference
  (`side-panel.base.rest.panel`, `side-panel.base.<state>.tab`), as sokkel-ui's PanelTabStrip wears
  them (c26). The panel toggle glyph drift stays until sokkel-tui reads panel-right.
- track-card: sokkel-egui built as of 9ef4ec4 (`TrackCard`), with its drift recorded: a painted
  thumbnail, the detail as text, and the hover wash only over the card's cover.
- shell: sokkel-tui built as of 2236436: the panel's strip below md and the rail narrowed to its
  icons from lg up to xl while the panel is open (sokkel-tui's proposal c26 asks for
  cells.breakpoints.xl and the strip's cells and paints).
- shell, side-panel: sokkel-tui draws the panel toggle and the side panel's head level with the top
  bar as of e8bdfc9; side-panel is built, the shell stays partial (the panel's strip and the
  narrowed rail), with the toggle's glyph and the sheet recorded as drift.
- track-glyph, task-card: sokkel-egui built TrackGlyph as of 137b0f5, and the task card's line ends
  take one, so its line glyphs drift is gone.
- task-card, repeated-group: sokkel-tui built as of 876c158 (the state as a status chip, with
  pending's chip recorded as drift) and 10fea67 (the drag grip).
- task-card: sokkel-egui built as of 7b1be9c (`TaskCard`), with its drift recorded: Lucide icons in
  place of track glyphs, times as milliseconds, and the facts not yet reached by a screen reader.
- departure-board: sokkel-egui built as of f03adfa (`DepartureBoard`), with its drift recorded:
  digits in tabular slots, one name per row, and the line badge without a node of its own.
- status-wall, service-notice: sokkel-egui built as of fbe73ef (`StatusWall`, `StatusTile`,
  `ServiceNotice`).
- freshness, alert-ticker: sokkel-egui built as of e5bcd38 (`Freshness`, `AlertTicker`), with its
  drift recorded: no shared clock and a UTC en-US tooltip time; reduced motion only from the app's
  Motion setting.
- camera-wall, detection-gallery, detection-timeline: sokkel-tui as of d7948e8, which draws both
  hover washes (the wall's over terminal, as #245 put it); detection-gallery is now built.
- camera-wall: the tile stands on terminal (`standsOn.tile`), its own ground, as sokkel-ui draws the
  hover wash and the inset focus ring on the tile's press button over the tile's `bg-terminal`. Its
  hover's flat form (`base.hover.tile`, terminal-foreground at 5 percent) is now laid over terminal,
  a step lighter than the tile in light and dark, where it was laid over background and came out
  near-white on a dark tile in light; the focus ring's flat form moves over terminal with it. The
  tile's cells note draws the hover wash on that flat ground. detection-gallery's hover wash stands
  right: its tile has no ground and sits on the page.
- detection-timeline: in cells a span is drawn at its full-strength form, its hover form, at rest
  and under the pointer alike, never at 85 percent over the lane, which is translucent and cannot be
  resolved, as the owner decided on C10's first point (open questions, C10). C10 is done.
- composer, message-composer: Home and End reach the first and last person in the open mention
  list, as every list of choices does, as the owner decided on sokkel-tui's proposal c16, item 9
  (open questions, C16 item 9). The mention list's `cells` (`parts/composer`,
  `cells.pieces.mentionList`) as sokkel-tui reads it: a popup in the dropdown menu's paints over the
  caret's line, 30 columns, at most 15 rows, a row each with the name, the detail and `@handle`, the
  chosen row on accent, the empty and searching words; message-composer's points to it. sokkel-ui
  leaves Home and End to the caret for now.
- Health states: `error` keeps critical's color, told apart from `fail` by its words, until an app
  asks otherwise, as the owner decided (open questions, C4 to C7).
- detail-pane: sokkel-egui built as of 89cbb0d (`DetailPane`, `DetailSection`). side-panel: its
  panel section's heading row is 28 tall with actions; only the rule under the last section is left.
- message-composer: sokkel-tui built as of 50f5be4, with the markdown preview; what it does not
  draw (the over state, a held file's mark) is as the cells note says.
- rail: `labels` (default true) on the strip; `false` draws the strip at the collapsed rail's size
  (57 wide, a 32 tile, each entry an icon entry with its label in the tooltip, the collapsed rail's
  flyout and group rules), keeping its foot and its tile's link home. sokkel-ui builds it; sokkel-egui
  and sokkel-tui not yet.
- rail: `stripAccount`, the account's compact face in a strip's foot, with or without labels: the
  avatar alone on a `density.control-lg` tile (`density.control` without labels), its name in the
  tooltip, its menu beside the strip; hover and open on `hover`. sokkel-ui builds it; sokkel-egui and
  sokkel-tui not yet.
- detection-overlay, video-follow: sokkel-tui as of 31a6c59 draws a track color's stepped-back
  form, selected wash and lost crosshair in primary's forms, as C10 decides; the C10 gap is gone
  from both records.
- detection-overlay, video-follow: in cells a track color's stepped-back form and selected wash
  are primary's, as the owner decided on C10's second point (open questions, C10): a mark of any
  affiliation steps back to primary's faded steppedBack form, a selected one's inner cells take
  primary's selected flat ground, and a lost follow's crosshair takes primary's stepped-back form.
  The span's 85 percent over the lane stays open.
- composer, message-composer: sokkel-tui as of 2f7ea4b draws the mention list (its proposal c16,
  item 9, which asks for a `cells` note on `mentionList` and settles Home and End on it).
- emoji-picker: sokkel-egui as of 5c4599d: the group heads stick as the grid scrolls and the
  popover form is built (`EmojiPickerPopover`); left are the emoji sequences and its height.
- Video parts: sokkel-tui as of ec843a9 draws all six as C10 reads them. detection-timeline,
  camera-control, detection-overlay and video-follow built (the forms C10 left unresolved drawn at
  full strength); camera-wall partial (the asleep wake, the facts, the hover wash) and
  detection-gallery partial (the hover wash). Finding: camera-wall's `base.hover.tile` flat form is
  resolved over background, not terminal.
- renderers.py, run by `.github/workflows/renderers.yaml` each day, on main and on a pull request:
  a part or pattern recorded missing for a renderer whose code has its symbol (the id in
  PascalCase, or the name `scripts/renderer-symbols.json` gives) fails, and one recorded built or
  partial with no symbol is a warning. A pull request fails only on the parts it changes.
- Cells: proposal c10 decided by the owner (open questions, C10). A picture is the app's: a renderer
  that cannot draw it leaves the picture's cells to the app and draws the rest. `cells.pxPerRow`
  (16.8) beside `pxPerColumn`: a 16:9 picture w columns wide is round(w * 9 / 32) rows, a square
  round(w / 2). A control held where the terminal reports no key's release stops 500 ms after the
  last press. Principle 21 and `index.json`'s cell rules; `check.py` holds both lengths.
- detection-timeline, camera-control, detection-overlay, video-follow, camera-wall and
  detection-gallery: each says how it is drawn in cells, from sokkel-tui's reading (c10). sokkel-tui
  has not drawn them yet. A renderer in cells may leave detection-overlay's trail out.
- detection-overlay: the `steppedBack` state, the rest while one is selected, its mark at 45
  percent, so the mark's faded form over terminal resolves.
- camera-wall: the state and fact chips and the wake stand on terminal, their opaque forms laid over
  it. detection-gallery: the confidence painted (terminal/75, terminal-foreground, text.2xs 450,
  radius-mini) on terminal; sokkel-ui's parts test finds the piece once it moves its pin.
- Glyphs: arrow-left, arrow-right, house, zoom-in, zoom-out, crosshair, scan-eye, maximize-2 and
  minimize-2, with their Nerd Font codicons; the camera pad's four diagonals and video-off, which no
  codicon draws; the heavy box for a chosen outline.
- Not resolved yet (open questions, C10): the span's 85 percent over the lane, and each track
  color's forms (the paints carry them for primary).

- shell: sokkel-tui as of ab44f08: its account menu keeps principle 9 (no Light and Dark of its own;
  9d2862c), and below md the drawer opens by keys and keeps Tab inside it, the account a stop
  (7d37124, ab44f08). Only the panel toggle is left.
- top-bar: sokkel-egui as of 7313257: the palette's button wears the frame's keyboard focus look
  (d888007) and below 768 the search field gives way to it (7313257); both drift entries are gone.
- Patterns: sokkel-tui as of f137bfe. shell partial: on its runtime with words by message id and the
  status vocabulary, not yet principle 9 (its account menu offers Light and Dark) or the panel
  toggle. prompt partial: a secret has no reveal, being a masked text field. kiosk missing: full
  screen and the status wall, not this frame.
- message-composer: sokkel-tui partial as of f137bfe, not built: its plan lists the mention list and
  the markdown preview as not yet drawn.
- tooltip: the box stands 6 from its trigger (`sideOffset`, `layout.gap`), up from 4, so the 10
  arrow clears the trigger, as the owner decided (open questions). sokkel-egui has drawn 6 since
  c82bd69 and follows; its drift entry for the gap is gone. sokkel-tui says a tooltip in the status
  line and has no gap in cells.
  sokkel-ui draws it so as of de9aaf0, which the contract now pins.
- Cells: a pulse is drawn still, as where motion is reduced, never stepped between inks, and a part
  drawn so is built, as the owner decided on proposal c15's reading (open questions, C15): principle
  21 and `index.json`'s cell rules. alert-ticker, freshness, status-wall and server-menu stay built
  in sokkel-tui, their notes citing the rule.
- Renderers: sokkel-egui's state as of ebf2a56, read from its code, plan and parity docs, for
  every part and pattern whose record was older (rail and top-bar aside). clip-timeline is built
  (4686236, c9d6add) and status-line built (its drift fixed by dfb6079); chart, composer,
  dashboard-panel and secret-field are drawn, partial; the 27 partial parts keep partial with
  their drift re-read: fixed entries dropped (button's secondary hover, page-header's lines and
  count, page-state's code chip and retry icon, section's insets, the dialogs' widths, edges,
  shadows and footers, the menus' rows and popups, yes-no-field's issues, text-field's mono, the
  shell's panel toggle), the rest re-dated and new gaps recorded. 28 parts and kiosk stay missing,
  as of ebf2a56.
- verify-colors draws a part that wears `scheme: dark` (call-stage) under the dark class in both
  schemes, as the resolver resolves it, so its light-scheme paints are compared with what they are.
- Renderers: sokkel-tui's state as of f137bfe (v0.15.0), read from its plan and proposals c11 to
  c17. Of the parts that said missing, 35 are built (alert-ticker, api-link, badge,
  board-item-panel, call-bar, choice-list, color-field, computed-field, date-field,
  description-list, emoji-picker, freshness, group-label, issue-count, item-card, json-tree, letter,
  the five map controls, period-picker, playback-timeline, reaction-bar, server-menu, stat,
  status-wall, time-field, tour, track-card, track-glyph, tree-select, unfoldable, yes-no-field) and
  12 partial (chip, composer, coverage-layer, link-layer, problem, repeated-group, run-timeline,
  sortable-grid, task-card, track-layer, track-roster, zone-layer); the six video parts,
  clip-timeline and picture-zones stay missing. banner, command-palette, detail-pane, dropdown-menu
  and secret-field are built (c14); chart, dashboard-panel, side-panel and table stay partial, each
  note naming what is not drawn. Stale sokkel-tui drift entries are gone from the parts it builds.
- top-bar: sokkel-egui as of ebf2a56 draws the end in the contract's order since dfb6079 (the
  actions last, 6 apart, the palette's button 12 before them), chevrons 14 and crumbs 4 apart,
  linked and code crumbs and the phone layout (1f7fa7f); those drift entries are gone. Still drift:
  `trailEnds: ancestor` and the back chevron, the palette's button ringed on any focus, and the
  search field drawn below 768. Open questions: egui follows the decided order.
- Renderers: sokkel-tui v0.15.0 (f137bfe) builds contract 0.38.12 with the legibility wording of
  #222: sixteen colors by each paint's source token, faintWash, reverse, dim faint block fills, and
  words in a hue on the plain ground falling back to the terminal's foreground, quiet words and
  marks keeping their index.
- Renderers: sokkel-egui (ebf2a56) builds contract 0.38.12: command-palette, message-composer and
  line-badge built; code-editor built, with keys, languageWords, yamlVersion and resolveSchema (no
  meta-schema for the 2020-12 dialect); rail's pressed look, strip, flyout, resizing and reordering;
  markdown-view `line`.
- colorDepth.ansi16.legibility: words in ansi-bright-black (muted-foreground, faint) keep their
  index on the terminal's own ground; only words in a hue fall back to the terminal's foreground, so
  quiet text stays quiet in a light terminal.
## 0.38.12

- colorDepth.ansi16 (c24): `paints` names every color token, the charts, the code colors,
  `invalid-ring`, the map and track colors and the sidebar, table-head and page-foot tokens
  among them, and check.py fails one left out. `faintWash`: a ground under half its token takes
  `default` at rest and reverse video where it tells a state, and a mark on a run of text draws in
  reverse video. `reverse`: a reverse ground draws in reverse video only where it differs from the
  piece's rest ground, so a resting secondary button or chip stays plain.
- colorDepth.ansi16, c24 settled with sokkel-tui: a toned state (toneCritical, warning, down)
  is the piece at rest in its tone and stays plain; `reverse` lists the states a reader acts in; an
  ink or an edge on a `reverse` token takes `default`; code-editor's lineMark draws in reverse video
  with the text marks; a faint block fill takes ansi-bright-black.
- colorDepth.ansi16.legibility: words on the terminal's own ground are read against the theme's
  background and take the terminal's foreground under 3:1; marks (glyphs, edges, block fills) keep
  their index, so a tone at rest stays shown (c24, light schemes).
- Renderers: sokkel-tui v0.14.2 (87a5672) builds contract 0.38.11: a selected table row in
  sixteen colors goes by its paint's source and draws in reverse video.
- Renderers: sokkel-tui v0.14.1 (2e82af6) builds contract 0.38.11: a route change leaves the focus
  where the new page put it, and otherwise moves it to the page's first stop.

## 0.38.11

- shell: a route change leaves the focus where a part of the new page put it, as markdown-view
  opened at a `line` does, rather than moving it to the page's heading.
- Renderers: sokkel-tui v0.14.0 (0b43cef) builds contract 0.38.10: markdown-view `line`, and the
  run timeline and map layers cite `stateWash` and `mapWash` (c23 settled).

## 0.38.10

- colorDepth.ansi16: `stateWash`, a reverse wash is left out under marks that carry a state, an edge
  carrying the choice; `mapWash`, a map layer lays no ground over the map. run-timeline, zone-layer,
  coverage-layer and track-layer say so in their cells notes (c23).
- markdown-view: `line` opens the text at a line of its source, the block written there scrolled
  into view, marked on `warning/10` (the `reached` piece) and focused; a tree carries the lines in
  its nodes' `position`.
- Renderers: sokkel-tui v0.13.1 builds contract 0.38.9 (262e8cf).
- Renderers: sokkel-tui v0.13.2 (93baacb), still on contract 0.38.9: the map's middle dot from
  glyphs.json, and four parts' own sixteen-color answers dropped for `colorDepth.ansi16.legibility`.
- Renderers: sokkel-egui's command palette rows carry code and meta (098a4d1), and its code editor
  is listed (00f78b4), Escape then Tab leaving it; two-line palette rows are not built.

## 0.38.9

- Renderers: sokkel-tui v0.13.0 builds contract 0.38.8 (e960423): rail's entryIcon, and the code
  editor's leave word in the status line.
- code-editor: in variant line, Tab and Shift+Tab move focus as from a field, and no leave hint is
  said; the other variants indent (the terminal's reading).

## 0.38.8

- code-editor: words.leave (codeEditor.leave), read to a screen reader on an editable editor's
  text: Tab indents, and Escape then Tab moves on.
- Renderers: sokkel-egui's command palette rows and group titles sized from the tokens, the rule
  between groups only while nothing is typed.

## 0.38.7

- Renderers: sokkel-tui v0.12.0 builds contract 0.38.6 (44e535d): the rail's pressed state.
- rail: entryIcon, an expanded entry's icon, a piece of its own: the row's ink, and sidebar-primary
  while pressed (a field where a note said it; the terminal's c22).
- Renderers: sokkel-tui v0.11.0 builds contract 0.38.5 (c927669): the sixteen-color legibility rule
  and app colors, and the line badge, departure board and service notice in cells.

## 0.38.6

- rail: a pressed press entry (onSelect, active) is its own state, pressed: the accent on its icon
  alone and no wash, so it never reads as a second place shown; active is the place alone.
- Renderers: sokkel-egui meets contract 0.38.4; its settings dialog's section list sized from the
  text roles (425190c).

## 0.38.5

- Sixteen colors (c18): after a frame is drawn, an ink under 3:1 on its ground takes whichever of
  the terminal's own two colors reads farther from it, block glyphs and inks on ansi-black kept; an
  app's own color (a line's) has no index and draws a ground in reverse video.
- line-badge: least widths 28, 36 and 56 (minWidth, new in a size), semibold at every size, and its
  cells.
- departure-board, service-notice: cells, as the terminal reads them (c19).
- Glyphs: middle-dot, replacement-bus and arrow-up-right.

## 0.38.4

- Sixteen colors: inside a dark-scheme part a `default` paint takes terminal's index for a ground
  and terminal-foreground's for an ink, so the call bar stays dark in a light terminal; an ink on
  ansi-black keeps its index, whatever a legibility pass measures against the theme's gray.
- call-tile: in sixteen colors a variant's ground takes no index; the tile stands on the stage's
  ground and the initials alone carry the color.
- command-palette: under fuzzy matching the groups go by their best command too, as under terms
  and an app's score; each group lists its best first.
- Renderers: sokkel-egui meets 0.38.2 for every part it draws (88cc214): the status line's facts
  drop out whole, the rail unfolds a parent the active entry reaches, the camera wall's asleep state,
  facts and controls (with no poster: an asleep tile dims the app's picture), and the markdown
  view's mentions.
- Renderers: sokkel-egui's rail and command palette (5a45415) close every drift but what is not
  built yet: the rail's inset, corners, collapsed groups, focus and tooltip; the palette's ends,
  rows, search icon, empty, edge, list and matching.

## 0.38.3

- Sixteen colors: terminal takes ansi-black and terminal-foreground ansi-white, so the call stage
  stays dark in a light terminal.
- Cells: an inset focus ring is a box in the ring's color round the piece's outermost cells, as a
  region that scrolls and takes focus draws it.
- Call tile: its grounds are variants, resolved per color (plain without one; the plain tile's key
  is now call-tile.plain.rest.container, no longer base); the speaking ring in cells.
- Markdown view: the mention naming the reader is a piece of its own, mentionMe, on warning/20 in
  foreground.
- Message composer, agenda, repeat field and series scope dialog: how each lays out in cells; a
  terminal's drop is a paste of paths; the agenda's All day is the calendar's word.
- Repeat field: the rule's end in catalog words of its own (endsCount, endsUntil over lastDay,
  withEnd), describe saying the rule without its end.
- Series scope dialog: Enter on the choices confirms a change; a delete takes a press on Delete.
- Renderers: sokkel-egui (f75a8a6) has built the meter, rating, tags field, color field,
  notification inbox, tour, detection overlay, video follow, camera wall, detection timeline,
  detection gallery, picture zones and camera control; the emoji picker and reaction bar without
  emoji sequences (no skin tones or flags); and the markdown view's tables.

## 0.38.2

- Call stage: it wears the dark scheme in either scheme as a field the resolver reads (scheme dark),
  so its paints resolve in dark under both and a renderer draws its tiles and bar with dark's paints;
  a column's least width is a size (160); the bar keeps its own height and 12 under the last row
  rather than 80; its corners are square in cells, which round only an edge; a filled stage takes
  focus and the keys scroll it (words.label, callStage.label).
- Schema: a part may wear a scheme (scheme), which its paints resolve in under both schemes.
- Message composer: attach, with files and onFilesChange: add opens the file picker, and the files
  picked, pasted or dropped on the composer are held as an attachment list between the text and the
  row until Send hands them to onSend, which now hears them; Send is open with files alone, and files
  dragged over the box ring its edge.
- Call tile: color, the tile's ground in the person's kind color at 25 percent, and speaking, a ring
  3 wide in good inside its edge (words.speaking, callTile.speaking).
- Markdown view: mentions, each @handle of the people given drawn as a chip on primary/12, the
  reader's own on warning/20, a button with onOpen.
- Rail: a parent the active entry moves to or into after the rail is drawn unfolds, and a parent
  that is itself the active entry starts unfolded.
- Agenda, repeat field and series scope dialog, new in preview: several days' events as one list under
  heads that stay at the top; how an event repeats, as a ready rule named from its first day or a
  custom one, with its end and the rule said under it; and the question a change to a repeating
  event asks, this event, this and the following ones, or all of them.

## 0.38.1

- Call stage, new in preview: a call's tiles in two, three or four columns by how many are on the
  call, on its dark ground wearing the dark scheme in either, the call bar floating over its foot.
- Status line: a fact with no room left drops out of sight whole, from the end, rather than the last
  being cut at the strip's edge.

## 0.38.0

- Breaking: the camera wall's states gain asleep, so a renderer or app that names every state names
  it too.
- Line badge, departure board and service notice, new in preview: a transit line's code in its color
  (a theme's hue, or the line's own color and ink);
  a station's departures with their times, lines, statuses, tracks and stops under a head with the
  clock; and a notice of an incident, work under way or planned work, unfolding into the lines and
  stations it may touch.
- Camera wall: each camera's facts (its battery, signal, how far behind live) as chips at its tile's
  foot, and the asleep state: a camera resting its battery shows its last picture under a button that
  wakes it (onWake, words.asleep and words.wake).
- Camera wall: a player in a tile's picture leaves out its own controls, since the tile names and
  states the feed itself.

## 0.37.7

- No change to the contract: sokkel-ui's tour draws a step without a target in the middle of the page,
  as the tour's spec already says, and its examples gain the camera watch.

## 0.37.6

- Meter, rating, tags field and notification inbox: sokkel-tui builds them (as of e14b359), and each
  says how it is drawn in cells, from sokkel-tui's reading of them.
- Glyphs: the star, bell and bell-off icons, with their Nerd Font codicons, and the star-empty glyph.
- Tags field: the frame's refused (critical/80 edge) and disabled (disabled-opacity) paints, and the
  option piece: a suggestion on the hover ground while marked or under the pointer, with the hover and
  marked states. The suggestions and their options stand on popover. `full` is a plural: Up to 1 tag.
  A warning issue paints nothing on the frame; the issue mark says it.
- Chip: also stands on field, as in a tags field.
- Notification inbox: a notice stands on popover; pressing a notice leaves the inbox open.
- Chip: the remove button is drawn in the chip's ink (`inherit`). Paints: a piece whose ink is
  `inherit` in a part with variants is also keyed by each variant (`chip.good.rest.remove`), laid over
  that variant at rest and in each state it paints (`chip.good.selected+hover.remove`), with `solid` (and `solidOn`) for its own opacity folded in, so a renderer that
  cannot blend draws the remove button in each tone. No paint already resolved changes but the
  remove's base keys, which gain the ink.

## 0.37.5

- Every part in preview is now stable, its sizes and paints checked against sokkel-ui: the map
  compass, coordinates, follow, go-to and ruler; the track, coverage, link and zone layers, the
  freshness dot, track glyph, card and roster; the playback timeline, task card, message composer,
  status wall and alert ticker; the detection overlay, video follow, camera wall, detection timeline,
  detection gallery, picture zones and camera control; the color field, tags field, meter, rating,
  tour and notification inbox.
- Medium text is 450, as sokkel-ui draws it: the detection overlay's tag, the video follow's name,
  the camera wall's state and name, the picture zones' name, the detection timeline's Alerts lane,
  the detection gallery's confidence, the meter's critical value and the notification inbox's unread
  title. The detection gallery's name is text.badge and the meter's label text.action.
- Focus: the color field, rating, notification inbox, detection overlay, camera wall, detection
  gallery, picture zones and camera control ring a focused control in ring/50 at the focus ring's
  width.
- Tour: the spotlight is ringed 2 in primary (it was an edge). Detection timeline: the container's
  gap is 12 across, between a lane's name and its track, the lanes 4 apart down. Video follow: the
  banner pads 8 at its start and 2 at its end.

## 0.37.4

- Markdown view: measureAlign (start, center): centered, the prose stands in a reading column in the
  middle of the pane and a table grows past it to the pane's width; code in a table cell stays on one
  line.

## 0.37.3

- No change to the contract: sokkel-ui's shell focuses a new page's heading without scrolling to
  it, which no part spec covers.

## 0.37.2

- Detection overlay: new, in preview. What a finder sees in a video, drawn over the picture: each
  detection's box, corner brackets or marker with its tag, in its affiliation's track color, moving
  with the video, with an optional trail and a selection the rest step back from.
- Video follow: new, in preview. Keeps a video's view on one detection, coming in on the part of
  the picture around it, with a banner that says what is followed, or that it is lost, and lets it go.
- Camera wall: new, in preview. Cameras side by side, each with its name, state, detection count
  and an alert ring, the focused one first and two tiles across.
- Detection timeline: new, in preview. Where things were seen over a video: alerts on a lane of
  their own, a lane per label, a playhead, and presses that seek.
- Detection gallery: new, in preview. Each sighting as a tile cropped from its frame around what
  was found, with its confidence, label, place and time, a preview on hover and an alert ring.
- Picture zones: new, in preview. Regions and tripwire lines over a picture, picked with a press,
  reshaped by their corners and drawn anew point by point.
- Camera control: new, in preview. A pan, tilt and zoom pad that acts while held, a home button, and
  the camera's presets.
- Color field: new, in preview. A color typed as hex or rgb() or picked from an area of saturation
  and brightness, a hue strip and swatches, kept as #rrggbb.
- Tags field: new, in preview. Several short values as chips in one field, added with Enter or a
  comma, with suggestions, a max, and duplicates refused.
- Meter: new, in preview. How much of something there is on a scale, its bar good, warning or
  critical against its bounds.
- Rating: new, in preview. A rating in stars, chosen as a radio group or shown filled to a fraction.
- Tour: new, in preview. A guided tour of a page, a step at a time beside the part each is about,
  cut out of a dimmed page.
- Notification inbox: new, in preview. A bell that counts the unread and opens the list of
  notices, with Mark all as read.
- Rail: an entry with onSelect in place of href is a press: a button with the entry's face,
  pressed while active, changing no address.
- Shell: paletteWidth (sm, md, lg) passes a width to its command palette, sm by default.

## 0.37.1

- No change to the contract: sokkel-ui's Tree fades a row's words under its actions button with
  one mask rule, and its size budgets hold 0.37.0's parts, which no part spec covers.

## 0.37.0

- Markdown tree: `\[...\]` is display math only on lines of its own; inside a sentence `\[` and `\]`
  are escaped brackets and read as words, where they read as inline math before (fixture
  `math-brackets`). `\(...\)` stays inline math.
- Chip: a menu item may have `href`, which makes it a link in the menu (an anchor, so a modified or
  middle click opens it in a new tab) in place of `onSelect`.

## 0.36.0

- Rail: with `trafficLights`, the expanded head holds only its end control beside the window's
  buttons, and the mark and the name stand in a row just below it at the rail's full width, where
  the collapsed rail's mark already stood; a long name is no longer cut short there.

## 0.35.0

- No change to the contract: sokkel-ui's `styles.css` leaves out the primitives no part draws, and
  its EditPreview pane variant shows one pane at a time on a phone; no part spec covers either.

## 0.34.9

- No change to the contract: sokkel-ui's GraphCanvas keeps a dragged box where it was let go until
  the app moves it, which no part spec covers.

## 0.34.8

- Markdown tree: `\[...\]` on lines of their own inside a quote or callout is display math, and
  inline math over several lines of a quote leaves the quote's markers out (fixture `math-quotes`).
  A `$` inside an autolink or a raw HTML tag is never math and is left as written. A tag, and a
  frontmatter key, reads letters with their combining marks, so `#हिंदी` is one tag (fixture
  `tags-marks`).

## 0.34.7

- No change to the contract: sokkel-ui's Tree puts the ellipsis of a middle cut right before
  the tail, with no gap, which no part spec covers.

## 0.34.6

- No change to the contract: sokkel-ui's Tree cuts a long label at its end in a row too narrow to
  keep its whole tail beside its head, which no part spec covers.

## 0.34.5

- No change to the contract: sokkel-ui's Tree cuts a long label in the middle of a narrow row
  without losing its head, which no part spec covers.

## 0.34.4

- Renderers: sokkel-egui on contract 0.34.3 as of cac5a03. `tree-select` as of 2959f94: a label cut
  short gives its whole text on hover. `rail` as of 0bec480: `collapseWith` mark, with no link home
  since it has no markHref. Its code face draws 450 at 500, as specified.

## 0.34.3

- Renderers: sokkel-egui as of 435c0f2 draws the lighter weights, every weight above a role's
  read from `font-weight-medium`, `-semibold` and `-bold`; `rail`'s count weight drift is closed.
- tree-select: a row's label cut short gives its whole text, and a search result's trail, as its
  title on hover; one that fits gives none.

## 0.34.2

- rail: `collapseWith`, `button` (the default, as before) or `mark`. With `mark` the mark's tile is
  the one toggle: it collapses an expanded rail, showing the collapse icon under the pointer, and the
  control at the head's end is gone; the name alone leads home with markHref. In the drawer, and with
  no mark, the head keeps its control.

## 0.34.1

- foundations: text is one weight step lighter. The medium, semibold and bold weights are 450, 500
  and 600, and every text role and `table-head-weight` moved with them (500 to 450, 600 to 500, 700
  to 600), as `text` and `textSizes` give them. Every part's paints
  and words that name a weight say the new one. The code face, which is not variable, draws 450 at
  500.
- foundations: each theme's and scheme's `numbers` in `tokens.resolved.json` names the weight scale,
  `font-weight-medium`, `font-weight-semibold` and `font-weight-bold` (450, 500 and 600), so a renderer
  that writes a weight outside a text role reads it by name and follows a later step.

- Renderers: sokkel-egui as of ebeb584: `status-line`'s last fact alone gives way and `side-panel`'s
  tabs stand as icons when the labels do not fit, both still partial. It also draws the default text
  size from 768 up (as of 3eedf2d) and a map's dark scheme over a dark basemap (as of ec59998), which
  have no renderer field of their own.

## 0.34.0

- foundations (breaking): the text sizes are `small`, `normal`, `large` and `larger` (body text 13,
  14, 15 and 16 px), and `normal` is the default; they were `smaller`, `small`, `regular` and
  `large`. `large` is the theme's own sizes, which `text` and a part's sizes give. The messages
  `appearanceCommand.smaller` and `themePicker.smaller` are gone; `.normal` and `.larger` are new.
- foundations: `tokens.resolved.json` gives each theme and scheme its text roles at every text size,
  as `textSizes.<level>.<role>` beside `text` (which stays the theme's own sizes): size, line height,
  weight and tracking, so a renderer draws the default level, or any other, without working out which
  step a role names.

## 0.33.6

- foundations: the default text size is small (14px body text) from the md breakpoint up, under
  `default.textSize` in `tokens.resolved.json`; phones keep the theme's own sizes, and a part's sizes
  are still given at the theme's own scale.

- Maps: over a dark basemap in the light scheme a map wears the dark scheme, in the page's theme, so
  its layers, labels, chips, legend and controls take the dark set's paints (README, A map's scheme).

- side-panel: when the tabs' labels do not fit the head beside the toggle and every tab has an icon,
  each tab stands as its icon, named by its label in a tooltip; tabs without icons scroll. A tab never
  runs under the toggle.
- status-line: each fact keeps its whole width but the last, which alone gives way.
- status-wall, alert-ticker and kiosk say what they already did: the series is inset by 1 from the
  tile's foot and top, the ticker also holds still with an interval of 0 or less, and the kiosk's
  padding sits on an inner column that grows to the frame's height.

- foundations: a text size beside the density. `index.json` lists `textSizes` (smaller, small,
  regular, large), and `tokens.resolved.json` gives each level's steps of the text scale as `textSize`
  (size over line height in px; body text 13, 14, 15 or 16) with its default under `default.textSize`.
  Regular is the theme's own sizes. A role takes the step it names at whichever level; a level answers
  from the md breakpoint up, and a phone keeps regular. Spacing and control heights stay with the
  density.
- shell: Settings › Appearance offers the text size beside the theme and the density.
- markdown tree: a `%% comment %%` is dropped as an HTML comment is, inline or over several lines;
  one inside code, written escaped (`\%%`) or left open stays words. `percent-comments` holds it.
- markdown-view: a diagram's pie slices and xychart bars and lines take `chart-1` to `chart-5`, in
  order.
- shell: the heading a route change focuses shows no focus ring when the reader last pressed the
  pointer rather than a key.
- tree-select: a branch is a node given a list of children, even an empty one, or marked as having
  some to load; a leaf has neither. An open branch with nothing in it shows `emptyRow`, saying
  `words.emptyBranch` (`treeSelect.emptyBranch`, Empty).

## 0.33.5

- A part or pattern's `status` is `stable` or `preview`. A preview part is new in its round and
  specified in full, as it landed, but its sizes, paints and layout may still move: sokkel-ui checks
  its words, messages, options, keys and routes only, and the other renderers may wait before porting
  it. Preview now: `track-layer`, `track-glyph`, `track-card`, `track-roster`, `task-card`,
  `freshness`, `playback-timeline`, `zone-layer`, `coverage-layer`, `link-layer`, `map-ruler`,
  `map-coordinates`, `map-go-to`, `map-follow`, `map-compass`, `status-wall`, `alert-ticker` and the
  pattern `kiosk`.
- Map layers are specified by meaning, not by their drawing constants. Out of `layout`:
  `coverage-layer`'s `coneFill`, `coneFade` and `sweepEdge`; `link-layer`'s `greatCircleStep`,
  `arcHeight`, `arcSteps`, `flowWidth` and `flowLine`; `zone-layer`'s `glowWidth` and `glowBlur`;
  `track-layer`'s `rippleWidth` and `step`. The anatomy of the cone, sweep, line, arc, flow, glow,
  halo, ripple, pulse and trail says what each shows, its periods and trails kept, without the shader's
  fractions and exponents.
- markdown tree: an escaped `\[[`, `\![[` and `\#` read as the words they are, never a `wikiLink`,
  an `embed` or a `tag`, as an escaped `\=` already never opened a `highlight`; `escapes` holds them
  at a paragraph's start, in a quote and in a list.

## 0.33.4

- markdown-view: `links` takes `href(target, heading)`, the address a `[[link]]` and an embed's framed
  link carry; a plain press still follows it through `onOpen`, and a press with a modifier key or the
  middle button is the browser's. Without it, or when it returns nothing, a link carries `#`.
- markdown-view: a diagram is drawn whole, shrunk to fit its frame's width at any width, where it
  shrank only until its labels reached `text.2xs` and then scrolled. In the window it keeps that
  floor and pans where the window is narrower.

## 0.33.3

- `status-wall` (a wall of data sources for a screen across a room, each tile a status with its
  figure, detail, freshness and readings over time), `alert-ticker` (the latest alerts in one strip,
  one at a time) and the pattern `kiosk` (a wall or kiosk view's frame with no rail and no top bar),
  as sokkel-ui draws them at f0e8943.
- `track-layer` moves a track with a speed and a heading on between reports (`motion`, settling onto
  each report and never moving back), draws it over a glow, breathes a halo round the selected track,
  ripples a new one, pulses a hostile one, fades its trail along its length with a head that runs on,
  and scales it with the zoom; each holds still under reduced motion. `satellite` is a kind of track
  in `track-layer`, `track-glyph` (with its outline) and `track-card`, as sokkel-ui draws it at 67997fe.
- `coverage-layer` takes `sweep` (a turning beam with a phosphor trail), `link-layer` takes `arc` (links
  lifted into arcs) and `flow` with a per-link `rate` (light running along each link, faster and
  brighter the busier), and `zone-layer` takes `glow`. Each holds still under reduced motion.
- `map-coordinates` takes `formatPosition` and `map-go-to` takes `parse`, so an app writes and reads
  positions in a reference system the map does not know (MGRS). `track-layer` takes `bands`, colors by
  band name, painted in place of the affiliation's.
- Corrections from sokkel-ui's checks: `track-card`'s name and `task-card`'s title are `text.sm` at 500;
  `track-roster`'s arrows move the active row and Enter picks it, as the table's do; a zone's label
  yields to a track's label, and a link's chip to both.
- Tracking, as sokkel-ui draws it at b05ad7e: the map overlays `zone-layer`, `coverage-layer` and
  `link-layer`; the core parts `track-glyph`, `freshness`, `track-card`, `track-roster`, `task-card` and
  `playback-timeline`; the theme `darkroom` (red ink on near-black for red-lit rooms). `map-ruler`,
  `map-compass` and `map-follow` corrected: radiusMax 12, the outline button's dark edge, and
  `text.badge` for their chips and banner. The pin on sokkel-ui moves to b05ad7e.
- Maps for tracking, specified as sokkel-ui-maps draws them (982188f): `track-layer` (heading-turned
  symbols per kind, affiliation colors `track-friend`, `track-hostile`, `track-neutral`,
  `track-unknown`, `track-pending`, fading trails, labels, the selection ring, clustering), `map-ruler`,
  `map-coordinates`, `map-go-to`, `map-follow` and `map-compass`. The pin on sokkel-ui moves to
  982188f for the tokens and words.
## 0.33.2

- call-tile: nothing in a tile is selectable, so a press, a double press or a drag on it never
  highlights the name.
- call-tile: a part of its own, as sokkel-ui's CallTile draws it: a 16:9 tile on terminal-foreground at
  10 percent, video filling it or the picture centered at 16 percent of its width (64 to 160), the
  name at its foot on terminal at 70 percent with the muted and raised-hand marks. Words `muted` and
  `handRaised` (`callTile.muted`, `callTile.handRaised`). Four specimens. The pin on sokkel-ui moves
  to b615777.
- call-bar: the reactions open in the bar's own surface, a tray over its controls, rather than a
  popover over the call: the floating bar grows upward, its corners half a control and its pad while
  open. Its menus and the reactions' full list stand 12 above the bar (`menuOffset`, in place of
  `popoverEdge`), cornered as the open bar is, the menus padded 8. `reactionsPopover` is gone; `tray`
  holds the gap.
- chip: a chosen hue chip's paints, as sokkel-ui draws them: its ink's wash at 20 percent, edged in
  its ink.
- Renderers: sokkel-egui as of abba973: `chip` built, a chosen hue from its resolved paints. As of
  5532f68: `table` built, with the chosen look on labeled cards, the labeled list and the card grid,
  and a range taken in the order drawn when grouped (group by group, folded groups left out), as
  sokkel-ui's is.

## 0.33.1

- Renderers: sokkel-egui as of 84556df: `table`'s trees and its own loading and failed states built;
  the table partial for Shift and Cmd/Ctrl selection and a tree's indent in the stacked and card views.
- chip: a part of its own, specified as sokkel-ui draws it: tones (neutral, good, critical, warning,
  info, outline, absent), hues (the chart palette's five and the kind colors), sizes default and
  control, mono, an icon, a button (`onSelect`, a toggle with `selected`), a link (`href`, `external`),
  a menu's trigger (`menu`, `menuAlign`) and a remove button (`onRemove`); no press reaches a row or
  card around it. Words `remove` and `newTab` (`chip.remove`, `chip.newTab`). Six specimens.
- Renderers: sokkel-egui as of 3ffb400: `description-list` built (`numeric` through tabular figures);
  `table`'s editing, band heads and aggregates built and EntryGrid gone, the table partial for trees
  and its own loading and failed states; every code-face use through its code font.
- The markdown tree: a reader asked to keep positions places the nodes notes add (links, embeds,
  tags, highlights) on what was written for each, and each text cut from another on its own words.
- Renderers: sokkel-egui as of cb26531: `group-label`, `badge`, `stat`, `api-link`, `unfoldable`,
  `choice-list`, `issue-count`, `server-menu`, `item-card` and `sortable-grid` built, and the prompt
  pattern; `description-list` partial for `numeric` alone; `table` partial for EntryGrid and a band's
  text gap.
- stat: the trend sits 8 under the number in all, the column's gap of 4 and 4 more, as sokkel-ui draws it.

## 0.33.0

- The markdown tree: an escaped `=` (`\=\=`) neither opens nor closes a highlight, and a
  marker that is a word every object has (`[!constructor]`) leaves a quote (fixture `escapes`).
- The markdown tree: a renderer draws no node's `data` from a tree it is given; frontmatter keys may
  be in any script and up to four words (`created at`), a key written twice keeps its last value
  (fixture `frontmatter-keys`).
- The markdown tree: a highlight's words may run through inline nodes (`==a **b** c==`); the
  frontmatter's `value` has `\n` line ends; five more fixtures (highlights across inline nodes, empty,
  `...`-closed and unreadable frontmatter, and nesting: a callout in a list item, links and embeds in
  table cells and headings, a callout title with a link and a highlight).
- code-editor: the markdown language colors vault syntax with the colors it has: the frontmatter's
  `---` lines as punctuation and its keys as properties, callout markers as keywords, `![[embeds]]`
  as links, `==highlights==` as inserted, and HTML comments (over lines too) as comments.
- Specimens for the parts specified since 2026-11-17 and for the markdown view: badge, stat,
  description-list, unfoldable, choice-list, api-link, issue-count, server-menu, item-card,
  sortable-grid, group-label (from its new stories), the prompt, the candlestick chart, and eight
  markdown stories (140 full, 118 pair).
- The markdown tree: a text is read once into a tree every renderer draws. `markdown/README.md`
  says what it holds (mdast with `yaml` and its properties, `callout`, `calloutTitle`, `wikiLink`,
  `embed`, `tag`, `highlight` and `part`; syntax only, the app's policy held as it is drawn),
  `schema/markdown-tree.schema.json` its shape, and `markdown/fixtures/` nine texts and the trees
  they read into, which `check.py` holds to the schema and every reader must match. markdown-view:
  the option `tree`.
- markdown-view: a new part, specified as it is in sokkel-ui a2afcc0: what is drawn for each kind of
  node, the heading roles at the `message` and `document` scales (no new prose roles: headings take
  the page's own), the five callout kinds' paints and the further markers drawn as each, titled and
  folded callouts, the diagram frame, frontmatter (`hide`, `show`, `markdown`), comments never
  drawn, `==highlights==`, `![[...]]` embeds, `resolveUrl`, and `live` and `highlight`, which
  open-questions listed as unspecified. Its words are the callouts' titles (`markdown.*`).

## 0.32.2

- chart: the candlestick kind, specified as it landed in sokkel-ui: the options `ohlc` (open, high, low, close, volume, style candles or bars), `averages` and `zoom`; the pieces candleRise (`good`), candleFall (`critical`), volumeRise and volumeFall (each 45 percent into `card`); the anatomy candle, OHLC bar, volume bar and average; layout candleWidth (14) and averageWidth (1.25); words `open`, `close` and `average` (`chart.open`, `chart.close`, `chart.average`).
- Renderers: sokkel-egui as of fc9d27e, compared with the staged parts' specs: `group-label` built;
  `unfoldable`, `choice-list`, `api-link`, `issue-count`, `server-menu`, `badge`, `stat`,
  `description-list`, `item-card` and `sortable-grid` partial, each gap in its drift; the table's
  editing without `cellFocus`, a number editor, band heads or aggregates (`EntryGrid` still its own
  widget); the prompt missing. egui-wide: no message ids yet, and the code face at a plain 13 regular
  in places rather than `mono_font` at `mono_size`.
- table: each `cellFocus` value's paints, from sokkel-ui's `CELL_FOCUS`, and a refused cell's; the
  active row's 2px start bar is a literal 2, not `focus-ring-width`, as sokkel-ui draws it.
- unfoldable: its focus ring is drawn inside the row's edge, flush (`inset: all`, no offset), as
  `ring-inset` draws it.
- stat: `emphasis` is the dot's color at 55 percent alpha, `<dot>/55`; not a token, since the app
  gives the dot.
- group-label's `as` and choice-list's `labelledBy` move to `rendererSpecific` (sokkel-ui's
  elements and ids); principle 3: a renderer that cannot select OpenType features is not held to
  tabular figures.
- issue-count: `layout.listWidth`, min(352, window - 32).
- badge: kind shares `KIND_CHIP` with sokkel-ui's `Chip`, which is a part of its own and not yet in
  the contract (open-questions).
- code-editor: the option `yamlVersion` (`1.2`, `1.1`), the YAML version a document's plain values are read by; 1.1 reads yes/no/on/off as booleans and 010 as octal, as a YAML 1.1 server does.
- prompt: sokkel-tui draws it (ff8ae76), partial: no reveal on a secret yet.
- New parts, specified as they are in sokkel-ui 11f3a2b, where sokkel-egui built them before a spec: `group-label`, `unfoldable` (with `forced`), `choice-list`, `badge` (its variants and `kind`), `stat` (`plain` and `tile`, size `lg`), `description-list` (`side`, `stacked` and `row`, `columns`, size `sm`), `api-link`, `issue-count`, `server-menu`, `item-card` and `sortable-grid`; open-questions' staged list is done.
- table: the options `editing` and `cellFocus`; an entry grid is this table grouped, banded and editable, not a part of its own.
- detail-pane: its facts are `description-list` in the side layout.
- Renderers: sokkel-tui as of b99664f (contract 0.31.0): banner on its own paints (`banner.{tone}.rest.container`), the side panel and the detail pane on `side-panel.base.rest.panel`, the secret field's mask and the chart family's stale, swatch and spark-levels glyphs from `glyphs.json`; not yet message ids, the status vocabulary, the shell's rule of 0.31.0, the secret field's reveal, the side panel's tabs and head, problem, json-tree and the new fields. The table as of 555b9ae: heads wrap to two rows (`layout.headLines`). Banner's paints drift is gone.
- prompt: a new pattern, a dialog that asks for one value (sokkel-ui's `PromptDialog`): parts/dialog
  at sm with one text field or secret field, Cancel and Submit, Enter submitting, the app's check as
  the field's issue, busy while the value is taken and the failure said in the status slot. Words
  `promptDialog.*`. The pin moves to sokkel-ui 7f043d4 (tokens unchanged). Resolves the Prompt
  question in open-questions (c6).

## 0.32.1

- table (cells): a head wraps to two rows where it must (layout.headLines); a content column starts at its whole head and gives way to its head's longest word as the table runs short, as sokkel-tui draws it.
- table: a sortable content column keeps room for its sort arrow (18) while unsorted, so sorting it never wraps its head and grows the head row.

## 0.32.0

- shell: sokkel-ui's appearance rows are `useThemeSettings`, a hook (was `themeSettings`).
- table: a head wider than its column wraps between its words onto a second line, the head row
  growing to hold it, and is cut only past two lines (`layout.headLines`), its whole name on hover; it
  was cut on one line. A `content` column is never narrower than its head's longest word.

## 0.31.2

- No contract changes: the release fixes a graph's first fit, which the contract does not cover.

## 0.31.1

- tokens: `leading-*` tokens (`leading-code`, 24 px at the default) are resolved into the lengths; they were left out.
- code-editor: markdown #tags are `code-attribute` and jq's $ names stay in the text's ink, as sokkel-ui draws them (the spec said code-link and code-variable).

## 0.31.0

- Status: nothing in the contract is a draft. `section` and `text-field` are stable, their drift
  saying what egui and the terminal have not compared yet; the schema and `check.py` take `stable`
  alone, and the README says what status means.
- Words: counts group their thousands in every sample ("1,200 errors"), as sokkel-ui's English and
  ICU now both do; ids for the words that had none (`letter.to`, `secretField.replaceLabel`,
  `repeatedGroup.item`, `schema.*` for code-editor's issues, `panel.*` for time-series-panel's
  column names); json-tree `items`; repeated-group `itemAction`, `first`, `last`; tree-select loses
  `actions`; period-picker's year messages write it without groups.
- Parts follow sokkel-ui's fixes: secret-field's issue edge and invalid ring in a field;
  yes-no-field's edge on its choice; period-picker's `fieldInvalid` on its trigger; repeated-group's
  shut Moves reachable with a reason; problem's mark in its tone's ink; side-panel in
  `sidebar-foreground`; tree-select's Clear with the focus outline.
- glyphs: every icon's Nerd Font name and codepoint checked against Nerd Fonts v3.5.1's
  `glyphnames.json`, vendored as `vendor/nerd-fonts.json` (`scripts/nerd-fonts.py`); all were right.
- The pin moves to sokkel-ui f9b9c45.

- themes: terminal, phosphor and phosphor-bright set their capital table heads at `text-sm`, the cells' size; capitals with tracking already stand a step above the rows.
- Message ids: every spec's words carry their id in sokkel-ui's catalogs, `messages` (`{ id, en,
  with? }` by word, `null` where the catalog holds none), the English an ICU MessageFormat string
  as the catalog holds it. The resolver writes sokkel-ui's catalogs at the pin as one,
  `messages/en.json`, and `resolve --check` holds it; `check.py` fails a word without an entry, an
  id the catalog lacks, and English that is not the catalog's. Principle 24: renderers key their
  strings by these ids and read the same catalogs, so one translation serves all three. The site
  shows each word's id and ICU English. The words with no catalog message are findings in
  open-questions.md.
- shell, principle 9: light and dark are chosen only in Settings › Appearance and the command
  palette; the account menu's Appearance entry opens Settings there; never a scheme toggle in the
  top bar or the account menu (owner's decision; sokkel-ui #685).
- Status vocabulary: `index.json`'s `statuses`, the run states and the health states (`ok` good,
  `warn` warning, `fail` and `error` critical, sokkel-ui #687) every status part knows, each
  color's dot and ink tokens, the live state; `colorDepth.ansi16.paints` maps the run states'
  tokens by hue. `check.py` holds them.
- New parts, specified as they are in sokkel-ui b1cf984: `banner` (four tones painted so their
  opaque forms resolve, with cells), `side-panel` (with its panel section), `problem`,
  `json-tree`, `secret-field` (masked, the Show and Hide reveal, sealed with Replace), and the
  fields `yes-no-field`, `time-field`, `computed-field`, `repeated-group`, `period-picker` and
  `tree-select`; the rest of what egui built before a spec is staged in open-questions.md.
- Cells for the chart family (sokkel-tui c4): `dashboard-panel`, `stat-panel`,
  `time-series-panel` and `chart`; glyphs `spark-levels`, `stale`, `swatch` and `mask`, icons
  `circle-check`, `eye`, `eye-off`, `key-round` and `maximize`.
- Renderers: sokkel-egui as of 1a87987 (run-timeline built from its spec but for the handle's keys
  and touch hold; table grouping, details, row heights and the column-head role; section flat;
  the field frame with the issue mark, inputs 32 tall, the 33 drift gone; select codes and a
  placeholder; the shell's panel and banner); sokkel-tui as of 64f4b19 (button, text-field,
  page-header, section, dialog, select, stat-panel and time-series-panel built; table, rail,
  dropdown-menu, command-palette, dashboard-panel, chart, detail-pane and the shell partial).
- The pin moves to sokkel-ui b1cf984 (tokens unchanged; the catalogs and the health states).

## 0.30.1

- principle 3: corrected. A column head stands one text step above the cell text it heads, at
  medium weight in the foreground or the head ink a theme names, never weaker than its rows; 0.30.0
  had it backwards ("never louder than what it heads").
- table: the head and the group heads are `text.column-head` (16 / 24 at 500, one step above the
  rows' `text.body`) in `table-head-ink`, which is `foreground` in the base theme; the group heads'
  quieter `text.head` from 0.30.0 is reverted. A stacked card's labels stay `text.xs` in
  `muted-foreground`: they label one value, they are not column heads.
- tokens: the text role `column-head`; `table-head-size` is `text-base` and `table-head-weight` 500;
  `text.head` keeps 13 / 20 at 600 on its own (section's boxed head unchanged); cells lists
  `column-head`.

## 0.30.0

- themes: `phosphor` (green CRT text on near-black, and a derived light), `phosphor-bright` (high-contrast green on black, and a derived light) and `tray` (a grey tray with white cards and green accents; its dark keeps a deep blue strip), resolved from sokkel-ui 1a34d88.
- code-editor: folding's keys need no bracket: Mod+. and Mod+Shift+. for the block, Mod+Alt+. and
  Mod+Alt+Shift+. for every block; CodeMirror's bracket keys stay second (principle 17).
- time-series-panel: `marks`, lines across at values (a target, a limit), dashed with the label
  and value at the end, the axis reaching each, as sokkel-egui's mark draws them; chart: `targets`.
- chart: a hidden legend entry at `disabled-opacity`.
- stat-panel: the dashboard panel's `border-strong` edge and its tools' focus outline; the meter's
  `track`, `muted` (`on-fill/25` filled); no value foot under a target meter.
- table: a group's head is `text.head` in `table-head-ink`, never louder than its rows; principle 3
  says a head is never louder than what it heads.
- rail: the widths are sokkel-ui's `RAIL_SIZE`.
- open-questions: the five findings of the chart round decided and done.
- The pin moves to sokkel-ui 25edcde (tokens unchanged).
- code-editor, date-field: two new parts, specified as they are in sokkel-ui 8567f05 (`CodeEditor`:
  its variants and sizes, languages and their `code-*` token colors, marks and problems, completions
  with schema snippets, folding, search, the caret line and `[[link]]` following, the schema's words
  with samples; `DateField`: the typed date in three formats, bounds, the calendar it opens and its
  keys). Specimens for their stories.
- The chart family begins (owner's decision): `chart` (the look every kind shares: axes, grid, the
  series palette and `statuses`, the tooltip, the legend, the missing dash), `dashboard-panel` (the
  frame every panel stands in: head, tools and menu, loading, empty, failed and stale),
  `stat-panel` (thresholds, the change, the target meter) and `time-series-panel` (fills,
  threshold lines, the threshold legend); the rest of the family staged in open-questions.md.
  Specimens for their stories, one for a new Targets story.
- T1 decided: sixteen colors by role, `colorDepth.ansi16.paints` (red, yellow, green and blue by
  tone, bright black for the quiet inks, the terminal's defaults for grounds and inks, reverse
  video for hover, the accent and a selection); `check.py` holds the map.
- T2 decided: under a layer with a scrim, truecolor and 256 colors flatten each cell at run time,
  the one blend principle 20 allows; sixteen colors and no color draw it in two fixed colors
  (`colorDepth.underLayer`). The overlays' cells say so.
- Renderers: sokkel-egui as of b7e1763 on the new parts (date-field and stat-panel and
  time-series-panel partial: the date-only form, the target meter and the mark built) and on
  text-field (a text input 33 tall at regular since egui 0.37, drift); sokkel-tui as of 933b2da,
  missing on the new parts.
- The pin moves to sokkel-ui 8567f05 (tokens unchanged).
- open-questions: findings from the new parts (folding's bracket keys, the time series' marks, a
  hidden legend entry's opacity, the panels' two focus looks and edges, the target meter's
  run-time track).

- Three renderers: sokkel-ui, sokkel-egui and sokkel-tui (ratatui, in a terminal), listed in
  `index.json`'s `renderers`. Every part and pattern carries `renderers`, each renderer's state
  (`missing`, `partial` or `built`) as of a commit of its own repository: sokkel-ui built (partial on
  table and text-field, by their drift), sokkel-egui partial on fifteen and missing on the six newest,
  sokkel-tui missing on all, its spike drawing the frame and a table by hand. Status is the
  contract's; the schema requires `renderers` and `check.py` fails a stable part sokkel-ui has not
  built. `sources`, `rendererSpecific` and `drift` take `sokkel-tui`.
- Opaque paints: every part says what its pieces stand on (`standsOn`, an opaque surface in every
  theme, which `check.py` holds), and the resolved paints carry `flat`, each field that is not opaque
  (or is `inherit`) laid over that surface in sRGB as a browser composites, and `faded`, the paint
  drawn at a fading state's opacity (`disabled` at `disabled-opacity`); `paintSources` names each
  paint's `standsOn`. verify-colors draws both in Chromium: 32253 comparisons, all within 2/255.
- Cells: `index.json`'s `cells` holds the grid (8.4 px a column; md 90 and lg 120 columns; check
  sizes 60x20, 80x24, 120x40, 200x50; the rules for rows, blank rows, density, corners and shadows)
  and text roles in cells (bold from weight 500, no italics, the piece's ink). A part's optional
  `cells` gives its rows, padding, gaps, width and glyphs: written for button, text-field,
  page-state, page-header, section, table, rail, top-bar, status-line, tooltip and the shell.
- Color depth: `index.json`'s `colorDepth`: truecolor from the paints' opaque forms; 256 colors as
  the nearest of xterm's indices 16 to 255 in OKLab; sixteen as the new `ansi-*` tokens, which
  sokkel-ui's `TerminalView` now reads too; no color carried by words and glyphs.
- `glyphs.json`: each glyph a part draws in cells (sort arrows, chevrons, the spinner's frames, the
  status dot, the missing dash, check boxes, box corners and sides) with Unicode and ASCII forms, and
  the icons with their Nerd Font codepoints.
- Principles: 17 says what Mod is in a terminal, no Alt chords and no `[` or `]` as a part's primary
  key; new 21 (in cells, a row is a line), 22 (color at the terminal's depth, meaning without it)
  and 23 (a tip a renderer cannot float is said in the status line).
- open-questions: five calls for the terminal, each with a recommendation (T1 the sixteen-color
  paints, T2 the scrim in cells, T3 an edge on a one-row control, T4 keyboard focus in cells, T5 one
  name for the egui renderer).
- Site: the parts index shows each renderer's state; a part's page shows its renderers, surfaces,
  cells and the paints' opaque forms; a Cells page shows the grid, color depths, text roles and
  glyphs.
- The pin moves to sokkel-ui with the `ansi-*` tokens.
- call-bar, letter, detail-pane, board-item-panel: four new parts, specified as they landed in
  sokkel-ui 97f92d8 (`CallBar`, floating or docked, its device lists, reactions, more, Leave, the
  room it measures and Mod+D and Mod+E; `Letter`, a letter in a thread folding over its body;
  `DetailPane`, one thing's sections, facts and verbs in a side panel; `BoardItemPanel` with
  `BoardChecklist`, a work item and its checklist, `CheckboxField`'s `quiet` drawing its done
  steps): words with samples, options, sizes, paints and keys. Stable from the start, sokkel-egui
  and sokkel-tui missing; fifteen specimens for their stories.
- table: `searchBy` and `searchField`, a search of the table's own; a press on a stacked card's lead
  opens the row unless it lands on a control; a card whose primary value may take more lines is as
  tall as its values; stacked cards drawn only in view; the pager's select, the row menus and the
  own search load on first use (sokkel-ui). Specimens for Stacked cards and Bands.
- rail: a body's `places`, `behind` (the default) or `above`, the places over the body with no row
  back. A specimen for Places above.
- command-palette: sokkel-ui draws its own list (`ui/cmdk`, taken from cmdk 1.1.1 without its
  dialog); the keys, matching and rows the spec states hold unchanged.
- T3 and T4, decided by the owner: a one-row control's edge is `edge-start` and `edge-end` (`▏`
  and `▕`, `[` and `]` in ASCII) at its ends in the edge's flat color, inside its padding; keyboard
  focus on one is `focus-ring-start` and `focus-ring-end` (`┃`, `>` and `<` in ASCII) in `ring`
  beside each end, in the gap between controls, reverse video without color, and on a table's or a
  list's row `focus-mark` in `ring` at its start. In principle 21, `index.json`'s cell rules,
  `glyphs.json` and the cells of button, text-field, select and table.
- T5: the egui renderer is `sokkel-egui` everywhere: `sources`, `rendererSpecific` and `drift` and
  the schema take the name `renderers` has, and `index.json` notes no second name.
- Opaque paints over other surfaces: a part names the surfaces it may also stand on
  (`alsoStandsOn`), and each paint carries `flatOn` and `fadedOn` for each of them; `check.py`
  holds them opaque and verify-colors draws them. The button names card, popover,
  section-head-ground and sidebar; the call bar's controls the background they stand on docked.
- The resolver writes every combination a spec paints, listed in `states` or not: the page state's
  warning frame and mark (`failed+warning`), and eight more in the dropdown menu, rail, run timeline
  and table.
- `glyphs.json`: `rule-heavy` (`━`, `=`), a critical section's top line; `grid-dot` (`·`, `.`), the
  graph tone's dot grid; and the edge and focus glyphs above.
- cells for dialog, dropdown-menu, select, command-palette and settings-dialog, from sokkel-tui's
  proposal (c3); what lies under an overlay waits on T2.
- Renderers: sokkel-tui as of 7bf2ece (page-state, top-bar, status-line, settings-dialog and
  tooltip built; button, text-field, page-header, section, table, rail, dialog, dropdown-menu,
  select, command-palette and the shell partial, each saying what is left; the rest missing);
  sokkel-egui as of 9038006, its drift for table, section, page-header, rail, top-bar,
  status-line and the shell brought up to what it has built; sokkel-ui as of 97f92d8.
- open-questions: a scope section for what sokkel-ui changed today that no part covers (maps,
  graphs, charts, the checkbox field, the time range picker, the code editor, the tree, markdown,
  the track list), and findings from the new parts (the call bar's off ink under the pointer, the
  checklist's count, a disabled checkbox row's opacity, a missing fact's hyphen).
- The pin moves to sokkel-ui 97f92d8 (tokens unchanged).
- call-bar: a control that is off keeps `critical-ink` under the pointer (`off+hover`).
- board-item-panel: the checklist's heading is the word `checklist.title`, `Checklist {done}/{total}`,
  sampled; a read-only step fades once at `disabled-opacity`, its box with it.
- detail-pane: a missing fact is the dash, `—`, as principle 10 says.
- CI: every workflow reads only at the top and writes only in the job that deploys; actions are
  pinned by commit; the contract job, which runs the pinned sokkel-ui's install and scripts, holds a
  read-only token, keeps no credentials and restores no cache.
- site: tags are stripped from a table's labels and a heading's anchor until none is left.

## 0.29.3

- run-timeline, clip-timeline, emoji-picker, reaction-bar: four new parts, specified as they landed
  in sokkel-ui (`RunTimeline`; `ClipTimeline` with its drop target, its readable fit in a narrow
  room and its pinned ruler, headers and corner; `EmojiPicker` and `EmojiPickerPopover`;
  `ReactionBar`, `ReactionPopover` and `ReactionChips`): words with samples, options, sizes, paints,
  keys, and how they drag, snap, scroll and load. Stable from the start, egui's not-built drift on
  each; nineteen specimens for their stories.
- The pin moves to sokkel-ui 93fd42f (tokens unchanged); the resolved paints add the new parts'.
- schema: a text role may hold digits (`text.2xs`), as the plain sizes became roles in 0.29.0.
- README: a part that lands in sokkel-ui is specified in the same round and is stable from the start.
- verify-colors: a partly transparent paint's channels are compared within what a canvas reads back
  through premultiplied bytes (255 / alpha), so `kind-green/25` and `kind-teal/25` in dark no longer
  fail on the readback's rounding.
- composer, message-composer: two new parts, specified as they landed in sokkel-ui: both boxes
  round by the new `radius-composer` token (twice the control radius) and their send, attach and
  add buttons are round; `Composer` takes `layout` (`stacked`, or `inline`: a
  pill that opens into the box once the text needs a line of its own or files, dictation or a
  failure show, its corners easing over `motion-base`). Words, options, sizes, paints, keys (Enter
  sends, Shift+Enter breaks the line, and on a touch screen Enter breaks the line and only Send
  sends; the suggestions' keys) and the inline switch. Nine specimens.
- emoji-picker: the group tabs stop at the first and the last under the arrow keys.
- reaction-bar: the arrow keys stop at the bar's first and last button; a reaction and the more
  button with keyboard focus wear the focus outline in `ring`, drawn inside the circle, so a given
  reaction shows it beside its pressed ring.
- The pin moves to sokkel-ui 6220600, with `radius-composer`.

## 0.29.2

- tokens: `typeface-emoji`, the color emoji faces in order, and `text-emoji`, the size an emoji is drawn
  at in a picker or a reaction (1.5rem on a line as tall), a text role in `tokens.resolved.json`.

## 0.29.0

- tokens: the switch's sizes (`spacing-switch-width`, `-height` and their `-sm` pair) are tokens; eight
  colors no part used are gone (`brand-foreground`, `critical-wash`, `panel-line`, `binding-ink` and
  the four `terminal-node` and `terminal-graph` inks). No spec named them.
- tokens: every text size is a text role in `tokens.resolved.json`, the plain sizes (`2xs` to
  `display`, and `graph-title` and `graph-small`, the graph node's title and small lines) at weight
  400 where the token names none; the roles that were there are unchanged.

## 0.28.2

- Inks named where a part always stands on one surface, so a renderer without inheritance reads a
  color: select's field trigger and text-field's label `foreground`; select's rows, dropdown-menu's
  items, check items and submenu triggers, and settings-dialog's phone list entries
  `popover-foreground`; page-state's failed heading `foreground`. `inherit` stays only where a part
  follows its surroundings (outline and ghost buttons, the quiet select, status-line's live dot),
  each saying so in its note, and the README says what it resolves to.
- table: a stacked card's edit field, and its open editor, stand at least a finger tall below 768,
  and the line that holds them a finger and 4 (`layout.cardEditLine`, 36 from md); the cards are
  placed at the height the line is drawn at.

## 0.28.1

- top-bar: below 768 the menu button and the palette's button draw their focus outline its offset
  inside the square (`phone+focus`, ring `inset` all), so the window's top edge does not cut it.
- tooltip: `tap`, a tap by touch or pen on the trigger shows the box, held `tip-hold` (4000 ms, a
  new duration token) or until the next press anywhere or a second tap on the trigger
  (`layout.tapHold`); a mouse press, hover and focus are as before.
- button: a `reason` shows on a tap by touch or pen too, as a touch screen has no hover; an icon
  button's as well.
- command-palette: the app's search shows its wait only once it has run `wait-shown` (300 ms, a new
  duration token, `layout.searchingAfter`): then Searching where nothing is listed, or the earlier
  results dimmed and passed over (the new `searching` state). A sooner answer draws neither, the
  earlier results only out of reach, and the empty line stands through it; `debounce` 0 asks each
  change at once.

## 0.28.0

The first version, carrying out the open questions the owner decided on 2026-11-14.

### The contract

- `index.json` has a `version` (0.28.0, sokkel-ui's) in place of `contract`, a `status` for every
  part and pattern, `tokens.pin`, and `changelog`. Stable: button, table, rail, top bar, status
  line, page header, page state, select, dropdown menu, tooltip, dialog, settings dialog, command
  palette, and the shell. Draft: section and text field, which egui has not built from their specs
  yet (README, "Versions and status").
- `sokkel-ui.json` pins the sokkel-ui commit whose `tokens.json` the contract reads (D1).
- The resolver moved here from sokkel-ui-egui, in TypeScript (D2): `scripts/resolve.ts` writes
  `tokens/tokens.resolved.json` from the pinned commit, or from a checkout with `--from`. It now
  resolves durations (`durations`, in ms), easing curves (`easings`), structured elevations
  (`elevations`), the breakpoints, and every paint the specs name (`paints`, with their expressions
  in `paintSources`). The resolved file says the sokkel-ui commit it was made from.
- `verify-colors` moved here too, and checks the paints and elevations besides every color token
  (18044 comparisons), against the CSS the pinned sokkel-ui generates.
- `.github/workflows/contract.yaml` runs the resolver's check, `check.py`, `fmt.py` and
  `verify-colors` against the pinned sokkel-ui.
- `check.py` reads `tokens/tokens.resolved.json`, and also fails a resolved file made from another
  commit than the pin, a part whose status differs from the index's, a word that interpolates or
  counts without samples, and resolved paints that break `schema/paints.schema.json`.
- A paint's ring with an offset is resolved as an `outline`, which stacks with a `ring`, so a
  button's invalid ring and its focus outline both show (`schema/paints.schema.json`).
- Principle 20: every color and ring a spec paints is drawn from the resolved paints; colors an app
  supplies at run time stay free (D10).
- Plans recorded: patterns as egui apps need them (D5), one app shape as data (D6), the shell's gate
  for egui (D7, `patterns/shell.md`), specimens copying the web story's data (D8).

### Tokens

Adopted in sokkel-ui's `tokens.json`, and named by the specs where they gave the values:
`focus-ring-width` and `focus-ring-offset` (2 and 2), `invalid-ring` (`critical` at 20 percent, 40
in dark) and `invalid-ring-width` (3), `disabled-opacity` (0.5), `motion-fast` (100 ms),
`motion-base` (200 ms) and `motion-ease` (ease-out), `busy-release` (5000 ms, how long a busy
palette or dialog holds before it offers Stop waiting), `layer-drawer`, `layer-dialog`,
`layer-popover` and `layer-toast` (40, 50, 60, 70), `elevation-dialog` (`elevation-pop` for now),
`breakpoint-md` and `breakpoint-lg` (768 and 1024), and `scrollbar-width` (10). Every elevation is
now layers of x, y, blur, spread and color. `page-title-ink` and `section-head-ink` fall back to
`foreground` in the tokens.

### Schema

- A color no longer takes the `a|b` fallback form; the inks it served fall back in the tokens.
- A ring's `width` and `offset` take a length token as well as px; an `opacity` takes a number token
  (`disabled-opacity`); a `layout` value takes a duration token (`motion-fast`); a breakpoint's
  `width` takes a breakpoint token (`below breakpoint-md`).
- `samples`: what a word said as a function says at zero, one and many and with each value it
  interpolates (D9).

### Parts

- button: focus `focus-ring-width` and `focus-ring-offset`; disabled `disabled-opacity`; the invalid
  ring `invalid-ring` and `invalid-ring-width`; `phoneBelow` `breakpoint-md`; a `reason` is also the
  button's description, from a visually hidden copy always in the page. Stable.
- command-palette: a disabled row at `disabled-opacity`; samples for `searchFailed` and `seeAll`;
  the box's `border-strong` edge on `elevation-dialog`; the active row on `accent`, its icon, hint,
  code, meta and kind in `accent-foreground` (F20); a meta `muted-foreground` on a two-line row too,
  a tone kept (F24, state `twoLine`); the arrows stop at the ends and Home and End reach them
  (F21); cmdk's Ctrl keys gone and Mod+K closing the open palette, in a Shell or not (F22); a
  running command holding it open against Escape, a press outside, its Close and Mod+K until it has
  run `busy-release` (`layout.busyRelease`, option `busyRelease`), when a Stop waiting row
  (`stopWaiting`, state `released`), Escape and the Close let it go and its answer goes unheard,
  the command's signal aborted so it can stop and the app say how it ended (F23); its width from 768 (`widthFrom` `breakpoint-md`). Stable.
- dialog: a shut confirm at `disabled-opacity`; it opens over `motion-fast` on `layer-dialog`; one
  line at 768 (`phoneBelow` `breakpoint-md`): below it a sheet, with no edge or shadow, and a fit
  dialog a box at its width (F17); no blur under the backdrop, its `rendererSpecific` entry gone
  (F18); the box's `border-strong` edge on `elevation-dialog` (F19); a busy confirm releases the
  dialog after `busy-release` (`layout.busyRelease`, option `busyRelease`, state `released`):
  Escape closes and Cancel says Stop waiting (`stopWaiting`), the confirm busy until the work
  settles, and letting it go calls the confirm's `onStopWaiting` (F23). Stable.
- dropdown-menu: disabled rows at `disabled-opacity`; it opens over `motion-fast` on
  `layer-popover`; rows `density.control` tall, a finger below 768 (F11); every popup's look, a
  `border-strong` edge on `elevation-pop`, the submenu's too (F16); the arrows stop at the ends
  (F21). Stable.
- page-header: the title in `page-title-ink`; the back button's focus by the focus ring tokens.
  Stable.
- page-state: stable.
- rail: the home, collapse and strip entries' focus by the focus ring tokens; the width eases over
  `motion-base`; a collapsed entry's tooltip is the library's one, inverted, 12 by 6 (F14). Stable.
- section: the heads in `section-head-ink`. Draft.
- select: disabled at `disabled-opacity`; the invalid ring by its tokens; the list opens over
  `motion-fast` on `layer-popover`; the list pads every row 4, a group none of its own (F10); rows
  `density.control` tall (F11); 8 between a lead and its label in the trigger too (F12); `swatch` a
  general option of the field, the theme picker's part (F13); every popup's look (F16). Stable.
- settings-dialog: an entry's focus by `focus-ring-width`; samples for `resetSection` and
  `resetSectionDetail`; a sheet and a list of sections below 768 (`phoneBelow` `breakpoint-md`,
  F17); no blur (F18); the box's `border-strong` edge on `elevation-dialog` (F19). Stable.
- status-line: stable.
- table: a card's keyboard focus by `focus-ring-width`; samples for its counted and interpolated
  words. Stable.
- text-field: disabled at `disabled-opacity`; the invalid ring by its tokens; the issue mark's focus
  by `focus-ring-width`; `phoneBelow` `breakpoint-md`; samples for `errors` and `warnings`; the
  issue popover in every popup's look, a `border-strong` edge on `elevation-pop` (F16). Draft.
- tooltip: on `layer-popover`; the library's one tooltip, the rail's and the switch field's moved
  to it (F14); it waits 500 ms under the pointer, the primitive's own default with or without a
  provider, and shows at once on keyboard focus (F15). Stable.
- top-bar: `phoneBelow` `breakpoint-md`. Stable.
- shell: the panel toggle's focus by the focus ring tokens; the content's bar `scrollbar-width` on a
  solid track; its breakpoints by `breakpoint-md` and `breakpoint-lg`; the drawer slides over
  `motion-base`; the gate an egui app passes before it follows the shell; below 768 dialogs are
  sheets and a ConfirmDialog a box (F17); Mod+K's second press held while a command runs (F23).
  Stable.
