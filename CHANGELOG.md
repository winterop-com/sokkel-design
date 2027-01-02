# Changelog

The minor of the contract is the minor of the release train (open questions, D3). sokkel-ui,
sokkel-tui and sokkel-egui release `x.y.0` against the contract's `x.y` on the same day. A breaking
change in any of them moves the minor. Patch versions are each repository's own. Parts have no
version of their own (D4). A change to a part is a line here, under the name of the part.

## Unreleased

- rail: new option `value` on an entry, a short reading at the end of its row, such as `75%`. It is in
  `muted-foreground` with tabular figures. A collapsed rail and a strip leave it out.
- chart: new option `onPress`, the category that the user presses. Enter and Space press the category that the arrow
  keys went to. The linked kind and the candlestick draw `marks` through every panel. sokkel-gpui has both, and
  sokkel-ui does not have them yet (`drift`).
- markdown-view: 20 more languages are built in, among them C, Go, Java, Ruby, Swift and TOML. Each one loads when it
  is first used.
- progress-cell, no-access, settings-page, key-caps, map-middle and qr-code are no longer in preview. They are stable.
  sokkel-ui and sokkel-gpui build each one, and sokkel-ui checks their sizes, paints and layout now (its `parts.test`).
- street-map is stable. It is an option of a map, and not the default of sokkel-ui. sokkel-ui checks its colors, widths and
  names now. One difference stays in `drift`: the label of a point or a track can cover a part of a name.
- hotkey-field is stable, and nothing is left in preview. The new key `nativeOnly` says why a browser cannot have a
  part. Such a part can be stable when a native renderer has built it (README, "Versions and status").
- map-middle: the corner of its button is at most 12, as the other buttons of the map.

## 0.49.1

- rail: the default width is 264 in a desktop window with the window's buttons, also in full screen. In a browser it
  is 240, as before. New layout value `desktopWidth`.

## 0.49.0

This is the contract for the 0.49 release train. sokkel-ui and sokkel-gpui each release 0.49.0 against it. sokkel-tui is
paused and has no release in this train. sokkel-egui is archived.

The minor version moves because the option `collapseWith` of the rail is gone. An app removes it, and removes the mark
from each rail that is not a strip.

- rail: the sidebar button is first in the head, always in view, and at the same place in both states. The
  name is after it. A `nav` rail draws no mark, in a browser or in a desktop window, and the option
  `collapseWith` is gone. Mod+B presses the button. A strip is the same as before.
- top-bar: new option `sidebar`, the same button for a frame without a rail. Its words are
  `topBar.hideSidebar` and `topBar.showSidebar`.
- dock-layout: new option `toggleOutside`, for a side whose button is in the top bar.
- shell: one rule for the start of the window, for apps and editors.
- rail: a count over an icon is gray. Before, each count was in the critical color, also a plain total. With the new
  `countTone: critical` on an entry, it is in the critical color, for something wrong that a person must look at.

## 0.48.0

This is the contract for the 0.48 release train. sokkel-ui and sokkel-gpui each release 0.48.0 against it. sokkel-tui is
paused and has no release in this train. sokkel-egui is archived.

The minor version moves because sokkel-gpui takes a new version of its toolkit, gpui-base 1.2.0. An app that uses
gpui-base itself changes both versions in one step. No option, color or word of the contract changes.

- principles: a new rule, "The keyboard keeps its place". When the control with the keyboard focus goes away, another
  control near it gets the focus. A held key acts one time. sokkel-gpui does this in each window.

## 0.47.2

This is a patch on the 0.47 train. No option or color changes. Two words are new.

- messages: `videoPlayer.previous` and `videoPlayer.next`, the names of the buttons that step a video player
  through a list.
- pane-tabs: when a key closes a tab, the tab shown next gets the focus. If the app asks a question first,
  the focus stays in the question. A tab tells a screen reader the key that closes it.

## 0.47.1

This is a patch on the 0.47 train. No option, word or color changes.

- top-bar: the last crumb always shows. In a very narrow room, the crumbs before it are not shown, the first
  ones first (`leastCrumb`, `leastLast`). Before, they kept a smallest width, and the last one could go out
  of view.

## 0.47.0

This is the contract for the 0.47 release train. sokkel-ui and sokkel-gpui each release 0.47.0 against it.
sokkel-tui is paused and has no release in this train. sokkel-egui is archived.

The minor version moves because some roles and names for a screen reader changed. The looks, the options and the
keys of these parts are the same. A test that finds a control by its role or its name can need a change. The
notes of sokkel-ui 0.47.0 list each one.

New in preview since 0.46: progress-cell (in 0.46.1), no-access, settings-page, hotkey-field, key-caps,
map-middle, street-map and qr-code. sokkel-gpui is the new native renderer.

- toast: `place` puts the toasts at the bottom or the top edge, at the end or in the middle. The default stays
  `bottom-end`. At the top, the stack grows down, and a swipe up closes a toast. sokkel-ui builds this.
- Words: `combobox.open`, `combobox.clear` and `combobox.remove` are the names of the icon buttons of a combobox.
- Words: `videoPlayer.soundTrack` is the name of the menu of sound tracks in a video player.
- top-bar: in a narrow room, the crumbs before the last one lose their text first. A short crumb stays whole.
- table: a part that loads late does not take the text of a person who types in a row.
- table, sortable-grid, rail, sub-nav, slider-field, refresh-control and top-bar: the roles and names for a screen reader.
- text-field, tree, emoji-picker and filter-bar: the Enter that ends a word that an input method composes does
  nothing in the part.
- time-field: a period word can be in any script. Its first letter counts only when the two words start with
  different letters.
- agenda: an event that takes no time is on the day in which it starts, also at midnight.
- composer: a dictation that fails at once shows its failure, and the microphone goes off.
- toast: a dialog that the action of a toast opens keeps the focus.
- code-editor: in sokkel-gpui, the pointer is a hand over a `[[link]]` while Mod is held. The links are also
  underlined when the editor does not have the focus.
- map-area, map-compass, map-layer-toggle and map-ruler: the hover ground of the button is on top of card, so the
  map does not show through. map-middle already had this rule. sokkel-ui now follows it.
- map-middle: sokkel-ui builds this. `takenMessage` gives the words that a screen reader says after each
  press. A person who does not see the new point did not know that the place is set.
- street-map: sokkel-ui draws the look made of tokens, from tiles or from the streets of the app. It stays
  partial: the label of a point or a track can cover a part of a name.
- rail: when the place shown changes, the places scroll until its entry is in view. After that, they stay
  where a person scrolls them.
- qr-code (preview, new): a text as a QR code, for the camera of a phone. The renderer makes the code on
  the device. The code is dark on light in each theme.
- settings-dialog and settings-page: a section can have `parts`, each with a title of its own over its
  settings. On the page, each part has a card of its own. The search drops a part without a match.
- Keys by name: each rule in `keyboard` has an `id` that stays, one of its kind in the part. The tests of a
  renderer name the rule by it, so new words in `when` do not break them.
- Translations: messages/nb.json and messages/fil.json have the Norwegian and Filipino texts of sokkel-ui at
  the pin, by the ids of messages/en.json. Before, a renderer had to read them from sokkel-ui.
- CI runs the test of sokkel-ui on the specs of each change (`.github/workflows/sokkel-ui.yaml`).
- table: Shift+F10 or the menu key opens the active row's menu, with `rowActions`. Escape or a choice
  closes the menu, and the table gets the focus again. `label` tells a screen reader what the table is,
  and a screen reader reads the active row each time that it moves. sokkel-gpui builds this.
  sokkel-egui has no key for the menu.
- Renderer records: a record is `built` only with nothing in `drift`, and a `partial` record has an
  entry in `drift`. markdown-view: sokkel-gpui is built. The spec permits a renderer with no diagram
  engine to draw a diagram as its source, so that entry is gone from `drift`. chart: sokkel-tui is
  partial as of 86b0984, because its entry on a lone point on a dashed line stands. track-layer:
  sokkel-egui is partial, because its entry on clusters stands. street-map: `drift` now has the two
  things that sokkel-ui does not draw.
- dashboard-panel: a figure is 16 after a subtitle, not 8, so that the two do not read as one phrase.
  sokkel-ui and sokkel-gpui build this. sokkel-egui is partial, with an entry in `drift`.
- prompt: `destructive` gives Submit the destructive look, for a removal. sokkel-ui and sokkel-gpui
  build this.
- table: a number's editor writes and reads the marks of the locale. sokkel-ui and sokkel-gpui build
  this.
- chart and time-series-panel: no axis label passes an end of the chart, also with `labelEvery`. A
  renderer moves the label in, or makes the plot smaller.
- text-field: a hint or a note with no room on the label's line goes under the label and wraps there.
- date-field and time-field: the condition of Alt+ArrowDown is one text in both specs: "the input
  has focus and the user can change the field". A renderer that uses this text as a name takes the
  new text when it takes this version.
- Pages: `check.py` fails when a part or a pattern has no `.md` page. It also fails when a page does
  not name an option of its JSON in a code span. dock-layout has a page now, and 22 pages name the
  46 options that they left out. The output counts the words and the states that their page does not
  name, and that count is not a failure.
- `contract.yaml` refuses a pin that is not a full commit id on main of sokkel-ui, before it runs
  code from the pinned checkout.
- Words: `periodIssue.otherType` and `pictureZones.drawing` are now two sentences each, and so are
  `calendar.changeKeys`, `dragDrop.cancelled`, `filePreview.unreadable` and `mermaidDiagram.failed`.
  The meaning and the ids are the same.
- street-map (preview, new): a quiet ground of streets in the colors of the theme, light and dark.
  The names of places are upright, and the names of streets are along the streets. The streets come
  from vector tiles, or from streets that the app has itself. The map always shows its credits.
  sokkel-gpui builds it.
- kiosk: a renderer that takes the counters themselves may also take a row of anything else beside
  them.
- settings-page, key-caps, command-palette, page-state and text-field: sokkel-ui builds the settings
  page, the caps of a sequence and of a shortcut, the launcher, `line`, and the `onSubmit` of a text
  area. The specs name its options where they differ. `onActive` identifies a result of the app's
  own search by its id.
- hotkey-field stays native only. A browser does not get the keys that are pressed in other
  programs.
- map-middle (preview, new): a cross in the middle of the map, and a button that takes the place
  under the cross. Thus the reader can set a place without a pointer. sokkel-gpui builds it this
  round.
- kiosk: `rendererSpecific` now says how each renderer keeps the screen awake while the wall is
  shown. This is not an option of the pattern. On the web, the app asks with `useWakeLock`.
- settings-page, hotkey-field and key-caps (preview, new). settings-page: the settings of an app
  fill a window of their own. Its dense rows follow the density in a quiet card, and a setting can
  show an error. hotkey-field: a field that records keys. The app decides which keys are permitted.
  key-caps: the key caps by themselves.

  sokkel-gpui builds them this round. sokkel-ui has the caps (`Kbd`), without the then of a
  sequence.
- hotkey-field: `recordAtStart` starts to record when the field is first drawn. It is for a hotkey
  that was just added.
- A preview part may start in a native renderer. `check.py` fails a `missing` sokkel-ui record on a
  stable part only.
- command-palette: `inPage` makes the palette the whole of a launcher's window, with `onQuery`,
  `onHeight`, `folded` and `mark`. These are new both there and over the page:

  Tab runs the second action of a row (`tab`). The palette tells the app the active row (`onActive`,
  `startAt`). It shows what was selected before above the list (`trail`, `onBack`). The app can give
  its own order (`filter` `given`). sokkel-gpui draws it. The others are partial.
- shell: the spec now says what sokkel-gpui adds for an app. It adds a held panel that keeps its
  column past the sheet, a window that is not a phone, and whether something hangs open.
- page-state: `line` is one quiet line, with no box and no padding, in the place of the rows of a
  section. text-field: a text area has `onSubmit`, with `submitKey` `enter` or `modEnter`. table: an
  icon can stand before the text of a cell (`layout.cellIcon`). sokkel-gpui draws all three. The
  others are partial in the first two.
- rail: the mark, the icons and the labels do not move while the rail collapses and expands. The
  edge of the rail passes over them (`layout.widthEase`). With `trafficLights`, the mark of a rail
  that collapses toggles the rail in both states, and has a tooltip. Such a rail is 81 wide when it
  is collapsed. The mark and the icons are centered under the window's buttons
  (`layout.underLights`), and nothing is beside those buttons.
- renderers: sokkel-gpui (gpui, winterop-com/sokkel-gpui) is the fourth renderer. It is in
  `index.json`, in `renderers` and `sources` of every part and pattern, and in the schema, which now
  requires its record. Read at e224d77, it has 156 of the 157 built (the shell with them) and one
  partial. `drift` holds what is left: diagrams in markdown-view. No part changes, so the version
  stays the same.
- `scripts/renderers.py` also fails when a path in the `sources` of a part is not a file in the
  checkout of that renderer. The path of date-field for sokkel-egui and the path of markdown-view
  for sokkel-ui were corrected.
- chart and time-series-panel: a lone point is a figure on a line with no figure before or after it.
  It is a dot 5 across, always shown, in every kind that draws a line (`lonePoint`). Thus a series
  with one figure no longer looks empty. sokkel-ui draws it as of ea2e535 (its PR 1206), and
  sokkel-egui as of ed5558c (its PR 164). sokkel-tui plots it, except on some dashed lines. That
  exception is in drift.
- gauge-panel, heatmap-panel, sub-nav, dashboard-arrange, checkbox-field, switch-field, line-items
  and markdown-view: sokkel-egui built them as of ed5558c (its PR 164). It built dashboard-row and
  variables-bar as of 4f501a1 (its PR 163). rail: sokkel-egui built `ribbon`, and `scrollFade` stays
  in drift. time-range-picker: sokkel-egui is partial, with the arrow keys and the loading of the
  calendar in drift.
- progress-cell, refresh-control and bar-gauge: sokkel-egui built them as of c65728c (its PR 162).
  It built the progress cell in the cell of a data table. The refresh arrow turns while a refresh
  runs, and the interval is in the words of the catalog. The bar gauge has its frame options, basic
  mode and format. The sokkel-egui drift entries for these were removed.
- dashboard-arrange: sokkel-tui is partial as of 86b0984 (its PR 142). It built edit mode, the
  widget palette, the end drop zone, the outline of each place, and the keyboard pick-up. The
  reading in cells follows sokkel-tui's proposals c124 and c125. Edit and Reset stay words only,
  because glyphs.json has no pencil and no rotate-ccw. A pointer drag still moves the panel live,
  with no preview. Both are in drift.
- dashboard-row and variables-bar: sokkel-tui built them as of 61a05d1 (its PR 137). The reading in
  cells follows sokkel-tui's proposals c122 and c123.
- sub-nav: sokkel-tui built it as of ce4d82d (its PR 139). The reading in cells follows sokkel-tui's
  proposal c126, because the spec has no `cells` note yet. switch-field and markdown-view:
  sokkel-tui built them as of b0432de (its PR 141). The long label and the reason of the switch
  field wrap, and a shut label keeps its ink. Markdown links have `links.label`. rail: sokkel-tui
  built `ribbon` as of b0432de, and `scrollFade` stays in drift.
- time-range-picker: sokkel-tui built it as of a68d7cd (its PR 140). The reading in cells follows
  sokkel-tui's proposals c130 to c133. There is no lead icon, because glyphs.json has no
  `calendar-range`. Tab stays in the popover, as in the other layers of the tui. One picked day
  applies as a one-day span, as the range of react-day-picker does in sokkel-ui.
- rail: the places can be taller than a narrow column (collapsed, or a strip with or without
  labels). The column then scrolls with no scroll bar that takes its width, and never sideways. Its
  entries keep their width. Its top and bottom edges fade where there is more to see (anatomy
  `scrollFade`; layout `scrollFade` 40, `scrollFadeReveal` 96, `scrollPadding` 40). The expanded
  rail keeps its scroll bar.

  sokkel-ui built this as of 85750d2. sokkel-egui and sokkel-tui have drift on it. The pin moved to
  sokkel-ui 85750d2.
- freshness, playback-timeline and run-timeline: a date and a time that are written together are
  joined by the mark that the locale's short date and time use. Each of the two is written by
  itself, in the words and the order of the locale. The result is Nov 17, 11:00:00 in English and 17.
  nov., 11:00:00 in Norwegian, in every browser. Intl alone joins them as Nov 17 at 11:00:00 in
  Safari (from the system's locale data on macOS). A long or full date keeps the joining of its
  locale.

  The spec now gives the form of the freshness tooltip (Nov 17, 2026, 11:00:00 AM). sokkel-ui built
  this as of e152d5d (dateTimeWriter in lib/dates). The pin moved to sokkel-ui e152d5d. Its tokens
  are those of main, so only the commit changed in the resolved file.
- bar-gauge, gauge-panel, heatmap-panel and dashboard-grid: sokkel-tui built them as of 23c7545 (its
  PR 138). It has a gauge panel and a heatmap panel of their own, the places of `formatValue` where
  `decimals` is left out, and `format`. The missing figure is in the color of the first step. The
  figure of the bar gauge is at least 5 wide. The first row of the heatmap is at the bottom, and its
  scale starts from 0. The widths of the grid are at 107 and 80 columns.

  The sokkel-tui drift of these parts was closed.
- progress-cell, checkbox-field and refresh-control: sokkel-tui built them as of 4ecc77c (its PR
  136). Some quiet pieces of the progress cell have no `faded.quiet` form (good, done, zero,
  failed). They keep their color, dimmed (sokkel-tui's proposal c118). The reading of the refresh
  control in cells follows sokkel-tui's proposal c119, because its spec has no `cells` note yet.
- no-access (preview, new): the full-window screen for an account that is signed in but cannot use
  the app. It is drawn outside the shell. At the top is the bar of the app (`parts/top-bar` as
  AppBar draws it, with the mark and the name, and no palette). Under the bar is a centered column,
  at most 448 wide, with its pieces 24 apart.

  The column starts with a 48 icon tile on `muted`. Then come the title (`noAccess.title`) in
  `text.page-title` and, under it, the reason at `text.sm` in `muted-foreground`. The reason is the
  app's, or `noAccess.reason`.

  Next is the account card (`card`, a `border` edge, `radius-surface`, padded 16 by 12). It has a 36
  round avatar on `primary`, `noAccess.signedInAs`, the name at weight 450, and the detail.

  Last is the row of ways to continue: the app's `action`, then Sign out (`noAccess.signOut`,
  `parts/button` outline at md, busy with `busy`). The row is as wide as the card. Thus an action
  that takes the full width (a form) is as wide as the card, and Sign out wraps under it. sokkel-ui
  draws this from ae0a646. Before, its row was as narrow as its content.

  sokkel-ui built the part as of ae0a646. sokkel-egui and sokkel-tui are missing. The pin moved to
  sokkel-ui ae0a646. Its tokens are those of main, so only the commit changed in the resolved file.

## 0.46.1

This is a patch of the contract. progress-cell is new, in preview: a bar and its count, for the
progress column of a table. markdown-view gained `links.label`, the words that a link with no label
of its own shows. Both add to what the contract says, and change nothing that an app already uses.
The pin moved to sokkel-ui aabcbdf. Its tokens are those of 3a3557a, so only the commit changed in
the resolved file.

- progress-cell: sokkel-ui built it as of 5208266 (its PR 1186), the commit that its main holds.
  Before, the record named the branch commit 5c66397. sokkel-egui and sokkel-tui stay missing.
- progress-cell (preview, new): shows how far a thing with counted steps has come, small enough for
  the cell of a table. It is a track 4 tall on `muted`, with the count after it (`2/3`) in the code
  face at `text.xs`, 8 apart. The bar is `primary` when partial (`tone` `good` makes it good),
  `good` when every step is done, and `critical` with `failed`. The count is in `muted-foreground`,
  in `faint` with nothing done, and in `critical-ink` when failed. `quiet` fades the whole cell to
  `disabled-opacity`.

  `countChars` gives the cells of a column the same room for the count, so the bars line up. Nothing
  changes at compact density. A column sorts by the share that is done, and a thing with no steps
  sorts as 0. It is a progressbar named by `progressRing.label` and valued by
  `downloadButton.progress` ("2 of 3"), so it adds no message.

  It is a part of its own, not a meter option or a kind of table cell. It reads a count, not a share
  against bounds, and it stands in the `cell` of a table as the chip does. sokkel-ui built it as of
  5c66397. sokkel-egui and sokkel-tui are missing.
- markdown-view: sokkel-ui built it as of 6cc9f2e (its PR 1189). `MarkdownLinks.label` gives the
  words that a `[[link]]` with no label of its own shows, as a text node. It does the same for a
  note embed that is drawn as its framed link. The sokkel-ui record changed back to built. The
  records of sokkel-egui and sokkel-tui stay partial, with a drift entry each.
- markdown-view: `links.label(target, heading)` gives the words that a `[[link]]` with no label of
  its own shows, such as the title of a note for its path. Thus `[[runbooks/sync-inventory]]` reads
  "Syncing the inventory". If a link has its own label (`[[target|words]]`), that label is used and
  the function is not called. If the function gives no words or empty words, the link keeps its own.

  `target` is what stands before the first `#` of the link, trimmed and as written, with the prefix
  of a vault (`harbor:runbooks/sync-inventory`). `heading` is what stands after it, or none. The
  `wikiLink` and `embed` of the tree hold them in the same way.

  The words are drawn as text, and are never read as markdown or HTML. A note embed that is drawn as
  its framed link takes them too. `onOpen`, `href`, `exists` and `embed` still get the target.

  sokkel-ui is partial until its round lands. sokkel-egui (as of 4b5ff68) and sokkel-tui (as of
  42ad68a) are partial, with a drift entry each.
- call-bar, emoji-picker, issue-count, reaction-bar, time-range-picker, tour and tree-select: their
  sokkel-ui sources now include `ui/popover-engine.ts`. Base UI's popover comes from there since
  sokkel-ui d57a6e5 (its PR 1181), which fetches it after the page is drawn.

  The sources of dropdown-menu now include `ui/deferred.tsx` and `ui/deferred.shared.ts`. These hold
  the fetching and the handover of the stand-in, which moved out of `ui/deferred-menu.tsx`. They
  also include `ui/deferred-menu.shared.ts`, whose `standInOpens` decides which keys open the menu
  from its stand-in. Nothing that the specs say changed.

## 0.46.0

This is the contract for the 0.46 release train. sokkel-ui, sokkel-tui and sokkel-egui each release
0.46.0 against it. The second and third stages of the chart family are specified. The second stage
is the gauge, bar gauge and heatmap panels. The third stage is the dashboard around them: its grid,
rows, arranging, variables bar, time range picker and refresh control. checkbox-field and
switch-field are parts of their own (decision 16), sub-nav is new, and the rail gained `ribbon`.

The 39 parts and patterns that were in preview are now stable, so none is left in preview. Decisions
15 and 16 are written into the parts, with their follow-ups. `check.py` counts the specimens again,
and compares `specimens.md` with the list.

The pin moved to sokkel-ui 3a3557a. Its tokens are those of 707f354, so only the commit changed in
the resolved file. messages/en.json has the three new words of sub-nav (`subNav.show`,
`subNav.folded`, `subNav.unfolded`).

- specimens: `Patterns/Dashboard panels/Targets` is no longer `new`, because sokkel-ui has the
  story. Thus three stay new, as `specimens.md` says. `check.py` compares the entries marked `new`
  with the rows marked (new) in `specimens.md`, and with the number of new ones that its prose
  gives.
- specimens: the count was made again. There are 169 stories across the full matrix (2028 captures)
  and 135 pair captures (270), which is 2298 per side. Before, the count was 1916, since b83d0ba.
  `specimens.md` now lists the six paths that it did not have (the board's cards, columns and
  swimlanes, and three toasts). `check.py` counts the list again. It fails when the count in either
  file, or the Markdown list, is out of date.
- rail and sub-nav: sokkel-ui built them as of 19a5a2b (its PR 1173). Rail has `ribbon`. SubNav has
  `open`, `defaultOpen` and `onOpenChange`, and it folds from its edge (a drag below half of
  `minSize`, or ArrowLeft at the narrowest). SubNav also has its closed edge and its live region.

  The sokkel-ui drift entries were removed, and its records changed back to built. The entries of
  sokkel-egui and sokkel-tui stay. The pin moved to that commit, which brought `subNav.show`,
  `subNav.folded` and `subNav.unfolded` into messages/en.json. The `messages` of sub-nav names them.
- rail: `ribbon` is for the ribbon of an editor, a strip whose presses switch a sidebar beside it.
  The presses show the selection. A press that is active takes the active paints of its piece in
  place of the pressed ones, with `aria-pressed`. These paints are the wash of an icon entry or a
  strip tile, or the wash and bar of an expanded row. No place, parent or flyout row is marked as
  shown, so nothing is marked when the sidebar is folded.

  The place that is shown keeps `aria-current`, which a screen reader reads differently from a
  press. `ribbon` is off by default. sokkel-ui (as of ff3cd6f), sokkel-egui (as of ec8e76b) and
  sokkel-tui (as of f668d06) have no ribbon. Each has a drift entry, and the three records changed
  to partial.
- sub-nav: new, stable, specified as sokkel-ui draws `SubNav` (the second column beside the rail).
  It has `open`, `defaultOpen` and `onOpenChange`, and the fold is opt-in through `onOpenChange`. A
  drag of its edge below `foldBelow` (half of `minSize`, 96) previews the fold and fades the column
  to 0.4. A release folds it. ArrowLeft at the narrowest folds it from the keyboard. The focus then
  stays on the closed edge, where Enter, Space or ArrowRight opens the column again.

  A live region tells each fold and each opening through the edge. `show`, `folded` and `unfolded`
  are new words, and their message ids are named when sokkel-ui's catalog holds them. The width is
  kept, and it eases as far as motion allows.

  sokkel-ui (as of ff3cd6f) is partial until the fold lands, with a drift entry. sokkel-egui (as of
  ec8e76b) is partial. It has no fold, no line, keys or reset on its edge, and no title, actions or
  `from`. sokkel-tui is missing.
- The editor parts are no longer in preview. shell-panel, pane-tabs, dock-layout, tree, asset-grid,
  component-section, scene-canvas, viewport-overlay, axis-gizmo, transform-tools, transform-space
  and the kiosk pattern are stable. Their sizes, paints, effects and layout were checked against
  sokkel-ui (its `parts.test`, which skipped them while they were in preview). Every renderer had
  built each of them with no drift left, and no open question names them.
- The paints of the editor parts are now what sokkel-ui draws. The checks found that the specs read
  them differently in these places:

  component-section: the title is at 450 (the `font-weight-medium` token, sokkel-ui's
  `font-medium`), where the spec said 500. transform-space: the button is at 450, where the spec
  said 500. Its ink is the ink of the bar that it stands in (`inherit`, popover-foreground in a
  viewport-overlay's bar), where the spec said foreground.

  transform-tools: a tool at rest is in the ink of the bar (`inherit`), where the spec said
  foreground. asset-grid: a tile at rest is in the ink of its surface (`inherit`), where the spec
  said foreground. axis-gizmo: the letter of an end is at 500 (`font-weight-semibold`), where the
  spec said 600. Its focus ring is against the end, with no offset.

  sokkel-egui draws each of these already. It uses the medium and semibold weight tokens, and
  foreground where the ink of its surface is foreground. The ring of the gizmo is flush on the end.
  A cell draws the weights as before. Thus nothing changes on screen there.
- scene-canvas: the focus ring of the viewport is inside it, `focus-ring-offset` in (`inset` all).
  Its anatomy said this, and sokkel-egui and sokkel-tui draw it so, but the paint gave the ring
  outside. sokkel-ui drew it outside, where the canvas over the box hid it, and any container that
  clips the viewport hid it too. As of d33af32 (its PR 1167), sokkel-ui draws it on a layer over the
  canvas, inside the box.
- checkbox-field and switch-field: new, stable. They are specified as sokkel-ui draws them.
  `CheckboxField` has `CheckboxList` and the bare box, `Checkbox` and `PlainCheckbox`. `SwitchField`
  has the bare `Switch` at md and sm. In each, the whole row is its label. Their stories are the
  specimens (open questions, decision 16: parts of their own, text-field's frame unchanged).

  sokkel-ui built them, and its help mark shows the focus outline of the controls as of eb1edd1 (its
  PR 1163). sokkel-egui is partial on both. sokkel-tui is missing the checkbox field and is partial
  on the switch field, whose cells come from proposal c46. renderer-symbols names sokkel-egui's
  `Checkbox` for the checkbox field.
- board-item-panel: a step is the row of parts/checkbox-field with quiet checked, and its box and
  label are those of that part. component-section: its box is the bare box of parts/checkbox-field.
  Before, the spec named the box of yes-no-field, which has none.
- gauge-panel, bar-gauge, heatmap-panel: new, stable. They are the second stage of the chart family
  (open questions, the chart family, staged). They are specified as sokkel-ui draws them:
  `GaugePanel` with the five dials of the gauge kind, `BarGauge`, and `HeatmapPanel` with the cells
  and scale of the heatmap kind. Their stories are the specimens. The terminal's readings of the
  gauge, the bar gauge and the heatmap (C36, 6 to 8) moved out of `cells` of chart into theirs.

  sokkel-ui built them (with adapters in its parts.test, and `BarGauge` now takes `error`,
  `technical`, `onRetry` and `stale`). sokkel-egui and sokkel-tui are partial, with their drift.
- chart: bar, line and area add no pieces of their own, so their options are here. The options are
  `stack` (`stacked`, `percent`), `stacks`, `horizontal`, `gap`, `quiet`, `baseline`, `fill`,
  `smooth`, `fit` and `dashed`. `layout` has the edge of the stacked bars, the tight and stacked
  gaps, and the height of the baseline. sokkel-egui is partial as of ec8e76b8, with drift on the
  options that it does not have.
- dashboard-grid, dashboard-row, dashboard-arrange, variables-bar, time-range-picker,
  refresh-control (new, stable): stage 3 of the charts, the dashboard around the panels, as
  sokkel-ui 9f4ff04 draws it.

  The grid has twelve columns, a dense gap, and widths that follow its own width (wide from 896,
  tablet-wide from 672). A row of panels collapses and shows its count. Arranging has the outline,
  the tools, the drag and its landing line, the palette and the end. Edit mode has Edit, Reset,
  Cancel and Done over a draft. The variables are labeled chips, with the range and the refresh at
  the end of the bar.

  The range picker has presets, a custom span, `times`, `clock`, `min`, `max`, `maxDays`, a preset's
  `days`, `from` and `to`, `presetSpan` and `presetFits`. Its words are `timeRange.*`, with
  `longest`. The refresh control has its group, pause, intervals and `useRefresh`.

  sokkel-egui and sokkel-tui are recorded as they are: built, partial with drift, or missing.
- dashboard-panel: its width in cells now points to parts/dashboard-grid. That part reads the spans
  wide from 107 columns (896 px) and tablet-wide from 80 (672 px), the widths that sokkel-ui's
  container queries use. Before, the note said 122 (1024 px) and 76 (640 px). sokkel-tui's reading
  is drift on the grid.
- schema: a message id may have a hyphen after its first dot (`dashboardArrange.spans.two-thirds`).
- open-questions: stage 3 of the chart family is specified, and the scope row for the range picker
  has its answer.
- one-time-code-field, phone-number, code-readout, countdown, swatch-picker, reference-field and
  schema-form are no longer in preview. They are stable. Their sizes, paints, effects and layout
  were checked against the components of sokkel-ui (its `parts.test`). Every renderer had built each
  of them with no drift left.
- code-readout, countdown and swatch-picker: their medium weight is now the one that sokkel-ui
  draws. Its `font-medium` is the `font-weight-medium` token, 450, but the specs read it as 500.
  code-readout: the expired word is 450. countdown: the time is 450. swatch-picker: the name of the
  selected swatch is 450.

  Nothing changes on screen. sokkel-egui draws the token already (`Weight::Medium`), and a cell
  draws neither 450 nor 500 as bold.
- reference-field: the clear and pick buttons gained the `hover` state that sokkel-ui and
  sokkel-egui draw. The button has a wash in `hover`, and the glyph is in `foreground`. The buttons
  stand on `field`. A disabled field is on `input/50` at `disabled-opacity` with the cursor
  `not-allowed`, as sokkel-ui and sokkel-egui draw it.

  The ink of the field stays `foreground`, as in the other fields and in sokkel-egui. sokkel-ui's
  field set no ink of its own, and took the ink of what held it. On a popover in some themes, that
  ink is not foreground. Its field now sets the ink.
- swatch-picker: `disabled` now gives its effect, as sokkel-ui draws it: `disabled-opacity` and the
  cursor `not-allowed` on each tile.
- The field and money parts are no longer in preview. number-field, money-field, money-choice-field,
  money, line-items, slider-field, vector-field, property-row and segmented are stable. Their sizes,
  paints, effects and layout were checked against sokkel-ui (its `parts.test`). Every renderer had
  built each of them with no drift left. The checks found one difference, which is below.
- line-items: the labels, the sums and the total are now in the ink of what holds them (`inherit`,
  as the sum of money is). Before, the spec gave `foreground`. The total is at 500, the
  `font-weight-semibold` token that sokkel-ui's `font-semibold` draws, where the spec read it as 600.
  sokkel-ui did not change. sokkel-egui already draws the total at `Weight::Semibold`, and a cell
  draws it bold as before.

  The flat ink of the lines is the foreground of the page on the background and on a card. On a
  popover, it is not so in every theme (darkroom's dark). sokkel-egui draws the lines in
  `foreground` whatever ink holds them. This is a drift entry, so its record is partial.
- The map, transit, calendar and call parts are no longer in preview. map-area, map-layer-toggle,
  map-note, map-search, line-badge, departure-board, service-notice, agenda, repeat-field,
  series-scope-dialog and call-stage are stable.

  Their sizes, paints and layout were checked against sokkel-ui (its `parts.test`, which skipped
  them while they were in preview). The check read the area of the map area from its style layers,
  and the least column width of the call stage from its grid. Every renderer had built each of them
  with no drift left. The proposals of the renderers that they cite (sokkel-egui's f10 to f12,
  sokkel-tui's c41 and c73 to c76) are already written into them.
- agenda: the head of the day now takes the ink around it (`inherit`), as sokkel-ui draws it, where
  the spec gave `foreground`. Its flat form is the foreground of the page, so nothing changes on
  screen. sokkel-egui and sokkel-tui draw the ink of the page, and they stay built.
- dropdown-menu: sokkel-egui's proposal f46 was settled under decision 11's rule (open questions,
  decision 15's follow-up). A trigger that the app draws itself takes its finger hit area as the
  library's own triggers do. Proposal f2 says the same for the tooltip, and immediate mode makes it
  necessary.

  The triggers that sokkel-egui's parts drew by hand took no such area. Immediate mode did not make
  that necessary. As of 8bca380 (its PR 149), each is sensed with a finger square on a phone
  (`finger_hit`). The menu stands by the trigger as drawn. This is written in the anatomy of the
  trigger and in rendererSpecific. No drift entry is left.

## 0.45.0

This is the contract for the 0.45 release train. sokkel-ui, sokkel-tui and sokkel-egui each release
0.45.0 against it. It is a minor because sokkel-tui and sokkel-egui each have breaking changes,
marked in their changelogs. In sokkel-tui, these are `StatusTile::detail_lines`, and
`TaskState::chip` that gives a status's color. In sokkel-egui, these are new struct fields,
`ChartSpec` and `ChartAxis`'s `min_step` among them.

A status chip has a paint for every status. The value axis of a chart has a least step, which the
`decimals` of a time series panel sets. The drift that sokkel-egui and sokkel-tui had left is built,
or was settled by decision 11's rule (decisions 14 and 15).

The pin moved to sokkel-ui 1409dc3. Its tokens are those of 707f354, so only the commit changed in
the resolved file. Its catalog gained `timeRange.longest` (the longest span of the time range),
which messages/en.json now has.

- alert-ticker: sokkel-egui as of 4b5ff68 (its PR 144): `Motion::System` reads the system's
  reduced-motion setting (macOS, Windows, GNOME, and the browser's on wasm) where `install` sets the
  animation time of egui. Thus the slide and the pulse do not move when the system asks for less
  motion. Its drift entry "reduced motion" was removed. The part had no drift left.

  Other sokkel-egui records say how a part stops its motion. As of 4b5ff68, they name the system's
  reduced motion too: comparison-slide, coverage-layer, departure-board, freshness, link-layer,
  lower-third, map-follow, markdown-view, scene-canvas, status-line, status-wall, steps-slide,
  task-card, toast and track-layer (open questions, decision 15's follow-up).
- filter-bar: sokkel-egui as of 47cc88d (its PR 145): the value of a date, and the From and To of a
  between, are a bare DateField with its calendar. It reads the text of the filter as a day and
  writes it back as YYYY-MM-DD. Today comes from the system clock or `FilterBar::today`. Its drift
  entry "a date is typed as text" was removed. sokkel-egui had no drift left on the part.
- chart and time-series-panel: sokkel-egui built them as of d355ad9 (its PR 142), and sokkel-tui as
  of e0a6987 (its PR 130).

  sokkel-egui has `ChartSpec::min_step` on every value axis that a spec draws, also where linked
  panels share one scale. It has `ChartAxis::min_step` for each axis of a two-axis chart.
  `TimeSeriesPanel::decimals` sets the step to one step of the last place written.

  sokkel-tui has `ChartPanel::min_step` and `right_min_step`. Where neither is set, the least step
  is one step of the last place that `decimals` writes. `TimeSeriesPanel` does the same. Their drift
  entries "minStep" and "decimals' least step" were removed. Neither part had drift left.

- The drift that sokkel-egui had left, and that its platform or its API may explain, was settled.
  Its proposal f2 was settled with it. Both follow decision 11's rule (open questions, decision 15).
  - freshness: for the shared clock, a renderer that draws every mark in one pass may let each mark
    read the clock as it is drawn. repeat-field: the rule may be held in the platform's own types,
    where its repeat module gives days. task-card: `startedAt`, `endedAt` and `now` are instants,
    and the title and the name of each end may be text. tooltip: a trigger that the app draws itself
    takes its finger hit area where the tooltip comes after the trigger is sensed (f2). kiosk:
    `figures` may take the stats themselves.

    These sokkel-egui drift entries were removed: "the shared clock", "value holds days", "times",
    "finger hit area" and "figures are stats". None of these parts had drift left, and each has its
    rendererSpecific or the anatomy of its trigger.
  - alert-ticker: sokkel-egui's reduced motion stays drift (it can read the system's setting where
    egui does not). filter-bar: sokkel-egui's date typed as text stays drift (its own DateField has
    the calendar that the web's date input offers).

- command-palette: sokkel-egui built it as of ef28444 (its PR 141). It has See all, and the words of
  a failed search over Retry. It has the debounce with the wait for the stale results, and marks on
  the words of a result. Its drift entry "not built yet" was removed. The part had no drift left.
- text-field: sokkel-egui was compared side by side with sokkel-ui's stories, in light and dark, as
  of ef28444 (its PR 141). Nothing differs. Its drift entry "not compared yet" was removed. The part
  had no drift left.
- task-card: sokkel-tui as of ebfa6e0 (its PR 129) draws the chip of the state from the status chip
  paints. Pending is in `chip.status-pending`, and executing is in `chip.status-running`. Its drift
  entry "pending's chip" was removed (proposal c13, item 4). chip: sokkel-tui as of ebfa6e0 and
  sokkel-egui as of 43beebd (its PR 139) draw a status chip from those variants.
- chart and time-series-panel: sokkel-ui built them as of 5cfbc94 (its PR 1158). `minStep` is
  ECharts' `minInterval` on every value axis that a spec draws, and is the least step of shared
  scales. The `decimals` of the dashboard panels sets it to one step of the last place written. Its
  drift entries "minStep" and "decimals' least step" were removed. Those of sokkel-egui and
  sokkel-tui stay.

- filter-bar: sokkel-egui as of 82ee4f5 (its PR 140): the fields menu and the values of a set always
  have their search. When the reader removes a chip by its keys, the next chip gets the focus, or
  Add after the last chip. Its drift entries "search past eight rows only" and "focus after a
  keyboard remove" were removed. Three older sokkel-egui differences in the prose of the part were
  also removed (all built since).
- filter-chip: sokkel-egui built it as of 82ee4f5 (its PR 140): the order picked, and the row of an
  option drawn by the app. Its drift entry "no order picked, no option row" was removed. The part
  had no drift left.
- rail: sokkel-egui built it as of 82ee4f5 (its PR 140). markHref is a link home on the mark and
  name of the head, and on the tile of a strip. The app keeps expanded, with onExpandedChange. Its
  drift entry "link home and expanded" was removed. The part had no drift left.
- alert-ticker: with motion off, sokkel-egui moves to the next alert on every interval, as the spec
  asks (as of a917ce2). Its drift entry "reduced motion (holds still)" was removed. The entry on the
  system's setting stays.
- board-item-panel: sokkel-egui built it as of 8aa9603 (its PR 138). The description wraps as
  text-pretty does, and the bar shows no tooltip of its percent. Its drift entries "description
  wraps greedily" and "bar's percent in a tooltip" were removed. The part had no drift left.
- freshness: sokkel-egui as of 8aa9603 (its PR 138): the time in the tooltip is in the locale of the
  app or of the mark (Freshness::locale). It is on the wall clock of its zone (Freshness::zone). Its
  drift entry "the tooltip's time" was removed.
- kiosk: sokkel-egui as of 8aa9603 (its PR 138): without a label, the frame is not a named region.
  Its drift entry "region named by the title" was removed.
- message-composer: sokkel-egui built it as of 8aa9603 (its PR 138): the empty Send and its chevron
  are in muted-foreground. Its drift entries "not built yet" (built as of 52bb81b) and "an empty
  send and chevron" were removed. The part had no drift left.
- page-header: sokkel-egui built it as of 8aa9603 (its PR 138). The chips and the meta are 6 under,
  and wrap 4 apart. The back button is a control-sm square, and a finger square on a phone. Its
  drift entries "meta line" and "back size" were removed. The part had no drift left.
- repeat-field: sokkel-egui as of 8aa9603 (its PR 138): the weekday toggles are a group named by On.
  The number and date fields of a disabled field are on the disabled ground. Its drift entries
  "weekdays not a named group" and "disabled fields keep their ground" were removed.
- segmented: sokkel-egui built it as of 8aa9603 (its PR 138): optionWidth content. Its drift entries
  "optionWidth" and "the chosen segment's ground in dark" (input/50 already) were removed. The part
  had no drift left.
- stat: sokkel-egui built it as of a917ce2: the direction of the change. Its drift entry was
  removed. The part had no drift left.
- status-wall: sokkel-egui built it as of 8aa9603 (its PR 138): the detailLines of a tile. Its drift
  entries "detailLines" and "fill and columns" (built as of a917ce2) were removed. The part had no
  drift left.
- task-card: sokkel-egui as of 8aa9603 (its PR 138): a screen reader reads the facts as a
  description list. Its drift entry "facts said" was removed.
- call-bar: sokkel-egui as of e97984e (its PR 137): when the tray opens, it gives its first reaction
  the focus. This is so however it was opened, also by a press. The ring is shown only under
  keyboard focus. Its drift entry "tray focus", kept by decision 14, was removed. The part had no
  drift left.

- chip: there is now a paint of the status chip for every status in `index.json`'s `statuses`. This
  closed decision 14's open item (open questions, decision 14's follow-up). The variants are
  `status-succeeded`, `status-failed`, `status-running`, `status-queued`, `status-pending`,
  `status-waiting`, `status-cancelled`, `status-skipped` (a dashed edge at 50) and
  `status-completed-with-errors`.

  Each is at rest as sokkel-ui's `StatusChip` draws it. Its wash at 15 percent is behind its ink,
  resolved flat over `background` and the other surfaces of the chip. good, critical, warning, info
  and neutral keep the variant of their tone.

  `statuses.colors` names the variant of each color in `chip`, and `check.py` makes sure that it has
  a resolved paint. The new `variantsWithout` of a part names the variants that never draw a piece.
  The status variants have no remove button and no remove paints.

  The pin moved to sokkel-ui at its #1157. In the light scheme of tray, `status-pending-ink`,
  `status-skipped-ink`, `status-waiting-ink` and `status-completed-with-errors-ink` became one step
  darker. Thus the new chips hold 4.5:1.
- chart: `minStep` is the least step between the ticks and grid lines of the value axis. It is kept
  where charts share one scale. In a two-axis chart, `axes.left` and `axes.right` each take their
  own. With 1, a value axis over counts from 0 to 1 has ticks at 0 and 1, never at 0.2, 0.4 and so
  on.

  sokkel-ui (as of 8306db3), sokkel-egui (as of 250cd26) and sokkel-tui (as of f841942) put ticks at
  their round steps, however fine these are. Each has a drift entry, and the three records changed
  to partial.
- time-series-panel: `decimals` also sets the least step of the value axis. This is one step of the
  last place written (1 for 0 places, 0.1 for 1), with or without `format`. Thus a panel of counts
  has ticks at whole figures. Every renderer writes the figures to `decimals`, but puts ticks at its
  round steps. Each has a drift entry, and the three records changed to partial.
- open questions: `TimeRangePicker`'s `min`, `max` and `maxDays` and `RangePreset`'s `days` are
  noted beside `times` and `clock`. They are for when the time range of the dashboard enters the
  contract (stage 3).

- The drift that sokkel-tui and sokkel-egui had left, and that the platform of a renderer may
  explain, was settled. sokkel-tui's proposals c13 (item 4), c25 (item 3) and c41 (item 7) were
  settled with it. All follow decision 11's rule (open questions, decision 14).
  - patterns/kiosk: `scale` in cells is the font of the terminal, with `room` drawn as `page` (c41).
    Its sokkel-tui drift entry "scale" was removed.
  - patterns/shell: in cells, the panel toggle raises a sheet below lg. The sheet stands under the
    top bar and the banner, down to the status line. The toggle is over the end of the bar, and the
    head of the sheet keeps 1 column (c25). Its sokkel-tui drift entry "the sheet" was removed. The
    shell had no drift left.
  - task-card: sokkel-tui's pending chip stays drift. The contract is to resolve the paint of a
    status chip for every status, which is an open item (c13).
  - coverage-layer: a renderer with no shading per pixel may calculate the glow of the sweep at the
    vertices of a mesh. zone-layer: a renderer with no blur may draw the glow as stacked lines.
    map-compass: a map engine that cannot turn makes no map with rotate, and the needle stays up.
    track-card: the corners of the thumbnail may be rounded by painting over them, and the detail
    may be taken as text in its look.

    call-stage: where presses cannot pass through the overlay, it holds only what senses no press.
    departure-board: a screen reader may read a row as one node, with its words in the web's order.
    sokkel-egui's drift entries for each were removed: "the sweep's glow", "the glow as stacked
    lines", "the map does not turn", "thumbnail is painted", "detail is text", "overlay presses",
    "tabular figures". Each part has its rendererSpecific.
  - call-bar: sokkel-egui's tray focus stays drift (its own focus_visible lets a press focus the
    first reaction without a ring). track-layer: sokkel-egui's clusters, gathered on the screen,
    stay drift: a port of the web's clustering.
  - The allowances of principle 25 name the new ones.

- segmented, status-wall, text-field, section: sokkel-tui built them as of e996bdf (its PR 127). It
  built the `optionWidth` content of segmented (`Segmented::option_width`) and the `detailLines` of
  status-wall (`StatusTile::detail_lines`). text-field and section were compared side by side with
  sokkel-ui's stories.

  text-field gained `issuePlacement` below and `reason`. The head of section wraps as the web's pane
  header does. The meta is under a title that has less than 12 columns left. The actions are under
  it where it would keep less than 20. Their drift entries "optionWidth", "detailLines" and "not
  compared yet" were removed.
- sokkel-tui's stale drift entries were removed. Each was already built and drawn on sokkel-tui's
  main (as of e996bdf):

  alert-ticker's reduced motion (it moves on every interval, and the next alert is swapped in
  whole). dashboard-panel's head figure, and departure-board's tone, statusWord, fit and more. The
  direction and flat change of stat and stat-panel, and the fill and columns of status-wall.

  The "not built yet" entries of component-section, repeated-group (its drag grip, `RepeatedDrag`),
  swatch-picker, task-card (its state as a status chip), transform-space, transform-tools and
  viewport-overlay.

  These sokkel-tui entries are left: task-card's pending chip, kiosk's scale and the shell's sheet.
- axis-gizmo: sokkel-egui built it as of cc609fb (its PR 136): the letters of the ends are in
  on-fill. Its drift entry "the ends' letters" was removed. The part had no drift left.
- call-bar: sokkel-egui as of cc609fb (its PR 136): the controls wrap into centered rows only where
  the narrow room cannot hold them. The shortcuts dialog lists the bound keys under
  words.shortcutGroup, and a screen reader gets them as aria-keyshortcuts. The submenus of the moved
  device lists and the full list of the reactions have the corners of the open bar. Its drift
  entries "no shortcuts dialog", "no wrap", and "submenus and full list corners" were removed.
- call-stage: sokkel-egui as of cc609fb (its PR 136): the room under the last row follows the height
  of the bar in the same frame. Its drift entry "bar room one frame late" was removed.
- camera-wall: sokkel-egui built it as of cc609fb (its PR 136): an asleep camera shows its poster at
  60 percent under the wake. Its drift entry "asleep picture" was removed. The part had no drift
  left.
- departure-board: sokkel-egui as of cc609fb (its PR 136): a screen reader reads a row as it does on
  the web. For a late one, it reads the planned time and then the new one. It reads the number of
  the track alone. The badge shows the name of its line on hover. The mark is on warning-ink. These
  drift entries were removed: "what a row says", "line badge in a row", "the mark", and "tone,
  statusWord, fit and more" (built as of a917ce2).
- line-badge: sokkel-egui built it as of cc609fb (its PR 136): its hues are on kind-<hue>-ink and
  chart-N-badge. Its drift entries "not built yet" (built as of 44257e1) and "the kind hues' ground"
  were removed. The part had no drift left.
- link-layer: sokkel-egui built it as of cc609fb (its PR 136): the chip of a link yields to track
  and zone labels, by rank in the label registry of the map. Its drift entry was removed. The part
  had no drift left.
- playback-timeline: sokkel-egui built it as of cc609fb (its PR 136). The ticks and the readout read
  the clock of a zone, and follow a change of its offset inside the axis. The day is in the words
  and order of the app. Its drift entry "zone as an offset" was removed. The part had no drift left.
- track-card: sokkel-egui as of cc609fb (its PR 136): the card has its wash while the pointer is
  anywhere over it, also over its affiliation chip. Its drift entry "hover wash only over the card
  itself" was removed.
- track-layer: sokkel-egui as of cc609fb (its PR 136): the cluster is on foreground mixed 86 percent
  into card. There is no ripple while the window is minimized or covered. Its drift entries "ripple
  while hidden" and "a cluster's ground" were removed.
- track-roster: sokkel-egui built it as of cc609fb (its PR 136). The sort menu is the table's
  SortChoices. Names sort without case, and figures sort by their value. While a filter is set, the
  count is the count of the filtered tracks before the search. Rows settle in the same frame. Its
  four drift entries were removed, and the part had no drift left.

- description-list: sokkel-ui built it as of ebd3130 (its PR 1155). Side by side and in a row, a
  term beside its value stands on the xs line (16) inside the value's 20. Their baselines are lined
  up. Thus every such row, also the row of a code value, is 20 tall, the line of the list. The term
  in the anatomy says so. Its drift entry "a code value's row" was removed.
- table: sokkel-tui built it as of a33431a (its PR 126). `Table::plain_bar` is the bar without a
  search. An empty table, whose rows neither load nor failed, draws no bar if the bar would hold
  only the Columns button. `Table::keep_bar(true)` keeps the bar, as the web's `bar: true` does. Its
  drift entry "an empty table's bar" was removed. The table had no drift left.
- table: sokkel-egui built it as of 7e9a022 (its PR 134). An empty table (no rows, neither loading
  nor failed) draws no bar if the bar would hold only the Columns button. `DataTable::keep_bar`
  keeps the bar, as the web's `bar: true` does. Its drift entry "an empty table's bar" was removed
  (sokkel-tui's stays).
- description-list: sokkel-ui changed from built to partial as of 060a176, with a drift entry. Side
  by side, a row with a code value is 21 tall, not the 20 line of the list. The reason is that its
  term and code value stand on one baseline. sokkel-egui, built as of 7e9a022, draws it 20 tall, as
  the spec sets it. This was found when sections were compared in sokkel-egui's PR 133.

## 0.44.0

This is the contract for the 0.44 release train. sokkel-ui, sokkel-tui and sokkel-egui each release
0.44.0 against it. It is a minor because sokkel-tui and sokkel-egui each have breaking changes,
marked in their changelogs. In sokkel-tui, these are the new fields of its map layers, its optional
foot and `Column::stack`. In sokkel-egui, these are new enum arms and struct fields.

The presentation parts are no longer in preview. The rail gained an app's own list, and a frame may
have no foot. A stacked table card reads as a title's line, with its names and values aligned. The
foot of the kiosk stays in sight. Allowed HTML in markdown is drawn in markdown's own looks.

The pin moved to sokkel-ui 060a176. Its tokens and catalogs are those of b1dce7c, so only the commit
changed in the resolved file. Two small sokkel-egui fixes may land after this tag: an empty table's
bar, and the code row of the description list. They change no part of the contract. If they land
before sokkel-egui's 0.44.0, they go out with it.

- sokkel-egui's markdown-view was recorded as built as of 74ca5f6 (its PR 132). Allowed HTML is
  drawn in markdown's own looks, as decision 13 settles f93. `br` is a line break (markdown's own
  hard break is now one too). `blockquote` is a quote, `pre` a code block, `table` a table and an
  `input` checkbox a task's box. `mark` is highlighted.

  The words of a block element are a block of their own, wherever its tags stand. Its last drift
  entry is gone. sokkel-egui's dock-layout stays built, as #466 set it.

- sokkel-egui's round 12 was recorded, each part read from its code.

  table is built as of b1b10b5 (its PR 130). A free title (`Column::stack_title` with
  `StackTitle::Free`, the web's `stackTitle: 'free'`) wraps and grows, with its end values and menu
  at the top of its line. The app's own `Cell::Slot` is drawn in stacked rows and cards: as a cover
  lead at the size that it draws, as the title, and as an end value. The drift entries "a free
  title" and "a cover lead" were closed ("an empty table's bar" stays).

  deck is built as of 9f7f80e (PR 131). `Deck::presenter_window` opens the presenter view in a
  native window of its own beside the app's window. It is an egui viewport drawn from the same deck,
  and its keys work in either window. F there makes that window full screen, and closing it goes
  back to the audience view. Where egui opens no second window, the presenter view stays in the
  deck. The drift on the presenter's own window was closed.

  section is built as of e1a3559 (PR 133). It was compared side by side with sokkel-ui's
  Patterns/Sections/Critical in light and dark, and it matches. Its entry "not compared yet" was
  closed.

- sokkel-tui's markdown-view was recorded as built as of 42ad68a (its PR 124), with decision 13
  drawn. A part whose marker stands in a sentence is drawn under the block of that sentence, with a
  blank row below it (f92).

  Allowed HTML is drawn in markdown's own looks, and a script and a style are dropped with their
  content. `br` is a line break, `blockquote` a quote, `pre` a code block, `table` a table, an
  `input` checkbox a task's box, and `mark` is highlighted. Any other element is its words (f93). A
  mermaid fence stays its source with its copy (f91). Its two drift entries were removed.

- markdown-view: sokkel-ui changed from partial to built as of 060a176 (its PR 1152). With
  `allowHtml`, its sanitizer drops a style with its content, as it drops a script. Thus the rules of
  a style are no longer drawn as words. Its drift entry is gone.

- sokkel-egui's proposals f90 to f93 and sokkel-tui's c117 were settled by decision 11's rule (open
  questions, decision 13).
  - dock-layout: if the drag engine starts a drag only on a move, a held tab lifts with the finger's
    first move after the hold (`states.dragging`). A native renderer remembers the layout where its
    toolkit keeps the state of an app, and the other windows of the app follow it. Two running
    copies of a native app read each other's layout at their next start (`options.id`, f90).
  - markdown-view: a renderer with no diagram engine draws a mermaid fence as its source, a code
    block with its copy (f91). Some renderers cannot set a part among the words of a line. They draw
    a part in a sentence under the block of that sentence (f92). `allowHtml` drops a script and a
    style with their content.

    A renderer with no HTML layout draws what the sanitizer keeps in markdown's own looks. Among
    them are `br` (a line break), `blockquote`, `pre`, `table`, an `input` checkbox and `mark`. It
    draws an element that markdown has no look for as its words (f93, in part).
  - patterns/shell and principle 23: with no foot, a terminal draws a status line over the foot rows
    of the content while there is something to show. It shows there what the status line would show:
    a tip, a reason, the issues of a field, the note of a key sequence, or the result of a move.
    That line is under the sheets, the drawer and the dialogs, and the page stays in place (c117).
    The allowances of principle 25 name the new ones.
  - Renderer states: sokkel-egui dock-layout changed from partial to built. sokkel-egui
    markdown-view stays partial, and its drift is now allowed HTML alone. sokkel-ui markdown-view
    changed from built to partial (the rules of a style drawn as words). sokkel-tui markdown-view
    changed from built to partial as of 614ade1. It does not draw a part in a sentence, and it draws
    allowed HTML as its words with every tag dropped. sokkel-tui's shell stays built.

- sokkel-egui's round 11, data parts, was recorded, each part read from its code.

  code-editor and schema-form are built as of 2668f52 (its PR 118). If the app does not answer for a
  2020-12 document, the document is checked against the contract's vendor/json-schema-2020-12.json.
  If the checker cannot read a pattern, the value stays unchecked, the banner of the form says so,
  and blocking holds.

  board is built as of 4f29bf3 (PR 119, its tasks screens recorded again in PR 125, 6f42cfa). The
  zone of a column scrolls on its own. The due date says `due` and `dueTitle`. Each step of a carry
  is told in the words of dragDrop. Its proposal f69 was closed.

  chart and time-series-panel are built as of 250cd26 (PRs 120, a95b390, and 124). The chart has its
  `label` as its own screen-reader node, and sunburst names on slices of 18 degrees or more. The
  cells of a calendar stretch to the room, as the web's `cellSize` `['auto', 'auto']` does. The
  panel has its figure, its failed state with Retry and its stale mark, and a table legend whose
  rows hide their series.

  markdown-view stays partial as of 304b7c7 (PRs 122, ab2548e, and 126). It built linkSchemes,
  resolveUrl, headingOffset, inlineCode, parts, streaming with its caret, allowHtml, the tree, and
  frontmatter as markdown. Three new drift entries hold what is proposed as allowances. The first is
  a diagram as its source with a copy (f91). The second is a part inside a sentence drawn under its
  block (f92). The third is allowed HTML in markdown's own looks (f93).

- sokkel-egui's frame parts were recorded as of its PRs 117, 121, 123 and 127.

  patterns/shell is built as of 0d60e20. A frame can have no foot (`Shell::foot(false)`): the rail's
  foot cell is at the rail's own foot, and the page keeps its place. railMode is `Shell::rail_mode`
  (`RailMode::Hidden`, the drawer from the menu button at every width, and `Collapsed`). phoneNav
  has tabs (`Shell::phone_nav(PhoneNav::Tabs)`, the rail's first places as a tab bar along the foot
  of a phone). Its drift entries "rail modes and phone tabs" and "a frame with no foot" were
  removed.

  rail: its places scroll under the head, also in a strip (53abe43). section: it is a region
  labelled by its heading, with `Section::heading_id` (e209f1d). Its drift entry "labelled by its
  heading" was removed, and it stays partial for "not compared yet".

  dialog: `initial_focus` names one of the app's own controls. dropdown-menu: a label can be inset
  on its own. Both are built as of e209f1d, and their drift entries were removed.

  table: the lead of a stacked card has its own height, `StackPlace::End` is built, and the values
  are 12 after the names (a7d7635). Its three stacked-card drift entries were removed, and two were
  added, "a free title" and "a cover lead". kiosk: the foot is held in sight (53abe43), and it is
  built again. Its drift entries "the foot in sight" and "scale" (stale, `KioskScale::Room` drawn
  since a917ce2) were removed.

- sokkel-ui's deck was recorded as built as of 3c8e2c0 (its PR 1151). `presenterWindow` opens the
  presenter's view in a window of its own beside the audience's window, drawn from the one deck. The
  keys work in either window. If a popup is blocked, the view stays in the deck. sokkel-ui's
  `parts.test` pins f083b15, and checks the sizes, paints and layout of the presentation parts.

- The presentation parts are no longer in preview. lower-third, chapter-badge, kicker, title-slide,
  statement-slide, quote-slide, slide, steps-slide, comparison-slide, picture-slide, deck and
  deck-player are stable. Their sizes, paints, effects and layout were checked against sokkel-ui's
  presentation package (its `parts.test`). Every renderer had built each of them with no drift left.
  sokkel-egui's proposals f30 to f37 and sokkel-tui's c109 to c114 are settled. The new option of
  the deck, below, is recorded apart.
- The weights of the presentation parts are now the weights that sokkel-ui draws. Its `font-bold` is
  the `font-weight-bold` token, 600, and its `font-semibold` is the `font-weight-semibold` token, 500.
  The specs read them as 700 and 600.

  lower-third: the kicker 500, the headline 600. chapter-badge: the count's number 600, the title 500.
  kicker 500. The headline of title-slide, slide, steps-slide and comparison-slide 600.
  statement-slide: the figure and the statement alone 600, the statement under a figure 500.

  quote-slide: the mark 600, the quote 500, the name 600. steps-slide: the tile's number 600, the
  step's words 500. comparison-slide: the panel's words 500. Nothing changes on screen. sokkel-ui
  and sokkel-egui draw the weight tokens already, and a cell draws them bold as before.
- deck: `presenterWindow` puts the presenter view in a window of its own beside the audience's
  window. The presenter view (P, the button, or view presenter) opens it, and the deck in the page
  shows the slide alone. It is the same deck, so both windows show the same slide, step, captions
  and time. The keys work in either window, and F in it makes that window full screen. Closing it
  goes back to the audience view. Where no window opens (a blocked popup), the presenter view shows
  in the deck.

  sokkel-ui opens it with `window.open` and draws into it from the one deck (its rendererSpecific).
  Its record is partial until it lands there. sokkel-egui can open a second viewport, and is partial
  with a drift entry. A terminal has one screen. sokkel-tui draws the presenter view in the room of
  the deck, as the option allows, and stays built.

- sokkel-tui's table and kiosk were recorded as built as of 614ade1 (its PR 122).

  table: the columns of a card go by place (`Column::stack`, `StackPlace` `Line`, `Lead`, `End`,
  `None`). The title is the first column that is neither a lead nor an end value. End values are at
  the end of the title's line, before the menu, and take at most half the line. The values of the
  lines are two columns after the names (`cardLabelGap`'s 12 px read as the table's own gap between
  cells). Its drift entry "a stacked card's end values" was removed.

  kiosk: the foot is held in sight at the bottom of the room while the frame scrolls. Its drift
  entry was removed, and its record changed back to built. sokkel-tui's pin moved to e1cad0b.
  `Column` gained a public field, which is a breaking change marked in its changelog.

- kiosk: the foot stays in sight. If a room is too short for the frame, the strip along the bottom
  is held at the frame's bottom, on the frame's ground. It is over the gap before it and the padding
  under it, and the rest scrolls behind it. Where everything fits, nothing moves. On a wall nobody
  scrolls, so a strip below the bottom of the room was never read.

  sokkel-ui draws it as of f0af875 (its PR 1144). sokkel-egui (as of dbd4a4b) and sokkel-tui (as of
  b241950) scroll the foot with the rest. Each has a drift entry in patterns/kiosk, and both records
  there changed to partial.

- description-list: an InlineValue is a read-only value beside editable ones. It reaches into the
  gap as the value of an InlineEdit does, so its text starts where the text of a plain value starts.
  sokkel-ui renamed its slot from `inline-value` to `inline-edit-value` in f0af875, so that the one
  rule matches both.

- sokkel-tui's shell was recorded as built as of b241950 (its PR 121). A frame with no foot draws no
  strip and no foot row. The content reaches the bottom edge of the window, and the rail's foot cell
  is at the rail's own foot. The page stays in place when the foot comes and goes. Its drift entry
  was removed.

  The tip of a focused control is then shown in a status line over the foot rows of the content,
  while the tip lasts. sokkel-tui's proposal c117 asks for this. sokkel-tui's `Chrome::foot` became
  an `Option`, which is a breaking change marked in its changelog.

- sokkel-egui's round 10 was recorded, each part read from its code. It has the places, icons, holds
  and windows of the dock layout (its PR 110, d2c60e2). It has the paste and required word of the
  one-time code (PR 112, 0b26f25). It has the note of the field as a part (PR 113, 21583d9). It has
  the lifted copy, finger hold and keyboard pick-up of the repeated group (PR 114, d3f6de8). The
  emoji picker's recent emoji are kept between runs, as f28 settled, with one Tab stop in its grid
  and its tabs (PR 115, af13ff0).

  Built: one-time-code-field, text-field, repeated-group and emoji-picker. dock-layout stays
  partial. A docked tab held still under a finger lifts with its first move after the hold. Two
  running copies of the app share the remembered layout only through what eframe saves
  (sokkel-egui's proposal f90, new).

- table: a stacked card reads as a title's line, then aligned names and values. A column stacked at
  the `end` (a state, an amount) stands at the end of the title's line, before the menu. It takes up
  to half the line, and the title yields.

  The title is the first column that is neither a lead nor an end value. Thus the name of a row is
  the title and never a lead. A lead is a mark, a box or a cover. When a name was in a lead, the
  next column floated beside it as the title. The value of a labeled line stands 12 after the column
  of names (`layout.cardLabelGap`, was 8), so the names read as a column.

  sokkel-ui draws it in the change that pins this. sokkel-egui has no `End` place, and has the value
  8 after the names (as of af13ff0). sokkel-tui has no stack places (as of b241950). Both have drift
  entries in parts/table.

- scene-canvas: the failed word now names the view, as `map.failed` names the map. It is "The 3D
  view could not be loaded." (`sceneCanvas.failed`), where it was "The 3D engine could not be
  loaded.", as f88 settled. The pin moved to sokkel-ui b1dce7c, whose catalogs have the new words
  (nb and fil translated). Every renderer shows the word of the catalog by its id.

- sokkel-tui was recorded with its pin at dc8852e (its PRs 118 to 120).

  Built: chart as of f841942. The zoom has a slider of two thumbs under the last panel, with its
  keys and the pointer. The window of the zoom is told, and the app keeps it. In the calendar, one
  month is a wall calendar, and more months are their weeks across. The day under the pointer is
  told. The names of the weekdays and months are its own words, in English unless the app gives
  those of its locale.

  Built: zone-layer, coverage-layer and link-layer as of bf73cac. They have toned washes from the
  variants, the primary tone, colors, group, and opacity whole above 0. The flow is comets by the
  rate of each link. Glows, halos and casings are not drawn. Built: rail and steps-slide as of
  c92d0cf. The state of the fold button is told as Unfold or Fold, and stepOf tells a slide's own
  step outside a deck.

  Their drift entries were removed. code-editor stays built. Its meta-schema is now the contract's
  `vendor/json-schema-2020-12.json`, fetched at the pin. sokkel-tui's `Zone`, `Link`, `Cone`,
  `RailWords` and `ChartWords` gained fields, and `ChartKind` a kind. This is a breaking change
  marked in its changelog, so its next release is a new minor.

- shell, status-line, rail: a frame with no foot draws no strip. Before, when a shell had a bottom
  strip and no foot, sokkel-ui drew an empty status line beside the rail's foot cell. Now there is
  no foot row at all. The rail keeps its foot cell at its own foot (the rail's `docked` is a shell
  with a foot, not one with a bottom strip). The content, or a bottom strip such as a player,
  reaches the bottom edge of the window.

  When the foot is shown or hidden, the page stays as it is. sokkel-egui (as of f8d12ea) and
  sokkel-tui (as of 7f5db81) always keep the foot row. Each has a drift entry in patterns/shell, and
  sokkel-tui's record there changed to partial.

- table: the lead of a stacked card has its own height, at least the title's line, with the title
  centered on it. A card with leads is as tall as its values take. Thus a lead taller than the line
  (a cover, a name over its code) never runs over the lines under it. sokkel-egui draws the leads on
  a fixed 24 line (as of f8d12ea): a drift entry in parts/table.

- The open proposals of the renderers were settled by decision 11's rule (open questions, decision
  12).
  - code-editor: the contract ships the JSON Schema 2020-12 meta-schema as
    `vendor/json-schema-2020-12.json`. It is sokkel-ui's `JSON_SCHEMA_2020_12`, which `resolve.ts`
    writes from the pin and `--check` compares (sokkel-tui's c96, item 4; `THIRD_PARTY_NOTICES.md`).
    `resolveSchema` checks a 2020-12 document against it where the app does not answer.
  - chart: the zoom of linked and the candlestick in cells is a slider of two thumbs under the last
    panel, with its keys (c101). The calendar in cells is a heatmap of days: one month is a wall
    calendar, and more months are their weeks across.
  - zone-layer, coverage-layer: there is a variant for each tone (friend, hostile, neutral, unknown,
    pending, primary). It paints the fill and edge of a zone, and the nearest band and edge of a
    cone. Thus each toned wash has a flat form (`zone-layer.<tone>.<state>.container`,
    `coverage-layer.<tone>.rest.container`). The plain tone stays in `pieces`.

    zone-layer, coverage-layer and link-layer gained cells notes. A cone is one wash. Glows, halos,
    casings and the glow of the sweep are not drawn. Widths are light and heavy lines, the flow is
    comets on the clock of the app, and opacity is whole above 0 (c115). sokkel-tui's `Link`, `Zone`
    and `Cone` gain fields for them. This is a breaking change, so the release that has it moves the
    train to the next minor.
  - rail: in cells, the sentence title stands in the icon column of the entries, as a caps title
    does. The state of the fold button is told in words, `foldingRail.unfold` or `foldingRail.fold`,
    not by a chevron glyph (c116).
  - emoji-picker: the spec now says where a native renderer keeps recent emoji without `recent`. It
    keeps them in the store of the toolkit that is saved between runs (egui's persisted memory),
    never in a temporary one. A terminal leaves them to the app (sokkel-egui's f28).
  - scene-canvas: the app gives the loading and failed states where the engine is compiled in (f88).
    The view ring and the free ring of the rotate tool are named pieces, `viewRing` in `warning/25`
    and `freeRing` in `muted-foreground` (f89). The web's free ring is in three.js's own gray, as
    rendererSpecific says. The failed word that names the view waits for sokkel-ui's catalog.
  - Renderer states: these changed from built to partial. sokkel-egui section: for a screen reader,
    it is not a region labelled by its heading. sokkel-egui code-editor: a 2020-12 document is
    unchecked without the app's answer, and its stale "not built yet" drift was replaced. sokkel-tui
    steps-slide (a slide's own step outside a deck is not told) and rail (a glyph tells the state of
    the fold button).

    sokkel-tui's chart, zone-layer, coverage-layer and link-layer stay partial. Their drift is now
    what is left to build.

- sokkel-egui's rail was recorded as built as of f8d12ea (its PR 108, the tokens at 1b8d8e7 by its
  PR 106). It has the four options of the app's own list: a sentence title, a parent's open icon
  with its fold button, an entry's menu, and the wash alone. The menu opens from its more button and
  from a secondary click, and is named by `rail.actions`.

  A parent without a page of its own folds on its row, an entry can have no mark, and ArrowRight and
  ArrowLeft fold a parent. Its drift entry was removed.

- Three sets of sokkel-egui work were recorded, each read from its code. The first is its slides
  read aloud (its PR 105, 62cce70). The second is the keys of the media parts, and the arrows,
  states and rotate rings of the scene canvas (PR 107, 6bfea0d). The third is the centered list of
  the steps slide (PR 109, 24bf3bd).

  Built: slide, title-slide, statement-slide, quote-slide, steps-slide, comparison-slide and deck.
  AccessKit gets their words, the current step is marked, and a live region tells the moves of the
  deck. Built: camera-control, detection-timeline and picture-zones (their keys).

  Built: scene-canvas. It has the arrows and Enter, and the loading and failed states as the app
  gives them (sokkel-egui's proposal f88). It has the view ring and free turn of the rotate tool,
  and the specular light. Built: transform-tools (one Tab stop). Proposal f89 asks for paints for
  the view ring and outline of the rotate tool.

- status-line, shell: there is now guidance on when an app draws a status line. The foot of the
  shell is optional, and parts/status-line gained a "When to use" section. A status line is only for
  live state that the reader needs: the saving of an editor, a stream, a connection or a sync, a run
  in progress, or the freshness of a wall. It is never only for "All changes saved" where nothing
  waits to be saved. It is never only for counts that the rail or the page already shows, or for a
  note that never changes. In those cases, the frame has no foot.

  No option, size or paint changes. sokkel-ui's examples follow it from winterop-com/sokkel-ui#1146.

- sokkel-tui's rail was recorded as built as of 7f5db81 (its PR 116, the pin at 1b8d8e7). It has the
  four options of the app's own list, as the cells note reads them: a sentence title, a parent's
  open icon with its fold button, an entry's menu from its more button with no right-click, and the
  wash alone. ArrowRight and ArrowLeft fold a parent. Its drift entry was removed. sokkel-tui's
  proposal c116 asks for two readings: the column of the sentence title, and the state of the fold
  button in words.

- sokkel-tui was recorded as of f6995f7 (its PRs 111 to 115).

  Built: one-time-code-field, scene-canvas and code-editor. In one-time-code-field, the separators
  of a paste are left out, as the input row says. scene-canvas has its frame, states and keys as its
  cells note reads them, with the unavailable word of the spec. In code-editor, a document that
  names the 2020-12 dialect is checked against the meta-schema where the app does not answer.
  sokkel-tui has sokkel-ui's flattened copy until the contract ships one (c96).

  Still partial: chart. The window of the zoom is drawn as the app gives it. Its slider and keys
  wait for c101's reading, and calendar waits for a month's reading. Still partial: zone-layer,
  coverage-layer and link-layer. Toned washes, fades, glows, casings, the flow and opacity have no
  reading in cells, which sokkel-tui's new proposal c115 asks for. The primary tone, colors and
  group are not drawn yet.

- rail: there are four options for an app's own list of things (the sidebar of a chat or notes app).
  Their defaults keep today's look.

  `titleStyle` of a group is `caps`, the default, or `sentence`. With `sentence`, the title is as
  written, at the size of the label, 20 from the start of the rail. `openIcon` of an entry is the
  icon of a parent while it is unfolded, drawn in place of its chevron. On a parent with a page of
  its own, the icon is the fold button (`foldButton`).

  `actions` is the menu of an entry. It opens from a more button at the end of the row and on a
  right-click, as the row menu of parts/tree does. The button shows on hover or keyboard focus. It
  is a Tab stop after the entry, named by the new word `actions`, "Actions for {item}".
  `activeStyle` is `bar`, the default, or `wash`, the active entry on its wash alone, with every
  corner `radius-md`.

  Cells say what a terminal draws for each. There, the more button opens the menu of an entry,
  because a terminal has no right-click menu. sokkel-ui 8702731 (winterop-com/sokkel-ui#1145) draws
  them this way, with `rail.actions` in its catalog, and the pin moved there. sokkel-egui and
  sokkel-tui are partial, and their drift names the four.

## 0.43.0

- date-field, time-field, number-field, money-field and color-field: text that does not read now
  makes the value null (none). Before, the field kept the last value that read. Thus a form never
  sends a value that the field shows as wrong (sokkel-ui #1127). An app that keeps its last value
  and does not take null leaves the text as typed.

- segmented: `optionWidth` is `equal` or `content`. With `equal`, the default, every labelled option
  is as wide as the widest label. With `content`, each option is as wide as its own label, and every
  label has the same padding. This is for labels of very different lengths. With `fill` or on a
  wrapped line, every option grows by the same amount. sokkel-egui and sokkel-tui drift was
  recorded.
- status-wall: the `detailLines` of a tile is how many lines its detail may take before it is cut, 1
  by default. sokkel-egui and sokkel-tui drift was recorded.
- table: an empty table (no rows, neither loading nor failed) draws no bar if the bar would hold
  only the columns button, unless `bar` is true. sokkel-egui and sokkel-tui drift was recorded.
- sokkel-egui was recorded as of d501ba6, its rounds 5 to 8 (its PRs 83 to 99), each part read from
  its code.

  Built: kicker, picture-slide, lower-third, chapter-badge, deck-player, status-line, shell-panel,
  side-panel, button, tooltip, settings-dialog, toast, table, json-tree, run-timeline, tree,
  composer, map-follow and stat-panel.

  Still partial: the shell (railMode hidden and the phone tabs) and dropdown-menu (a label's own
  inset). Still partial: dialog (initialFocus that names an app's control) and markdown-view
  (diagrams, raw HTML, streaming and several options).

  Still partial: board (the zone of a column does not scroll; the words of the due date; the steps
  of a drag not told). Still partial: chart (`label`; the names of a sunburst left out where they do
  not fit; the cells of a calendar stretched). Still partial: time-series-panel (the figure, failed
  and stale states of the frame; the table legend hides nothing, f76).
- These proposals were settled by principle 25 (new): sokkel-egui's f30 to f37, f45 to f50, f53 to
  f55, f60 to f65, f68 to f78 and f80 to f87, and sokkel-tui's c114. The principle says when a
  native renderer may reach what the spec means in its own way. It may do so where its platform
  makes this necessary, or where a reader sees and can do the same. It may never show or do less for
  a reader.

  The text of the parts now allows these for slides and pictures. The sizes of a slide are scaled,
  not the drawn slide (deck, f30, f33). For a title over a picture, the app gives the picture, the
  position and the held room. The backdrop blur is the web's alone (lower-third, chapter-badge,
  f31). A picture is given as a texture or is the app's drawing (picture-slide, f34).

  The app draws the slides from what the deck must know (deck, f35). Full screen and the caption
  settings are asked of the app where they are the app's (deck, f36, c113).

  The sound of the narration is the app's, and the part keeps its clock (deck-player, f37, c114).

  It allows these for menus, dialogs and the shell. The finger hit area of the trigger is its own
  (dropdown-menu, f46). The nested shade starts from the frame after (dialog, f48). Settings are
  open state without a route (settings-dialog, f49).

  A renderer has its own story paths beside a specimen's id (specimens, f50). The keys of the shell
  are data answered by ids. The tabs of the panel strip come from the panel's tab data. The sizing
  of a panel is read a pass late (shell, side-panel, f53 to f55).

  It allows these for trees, text and boards. The one stop of a tree is its only focusable node
  (tree, f61). Math is its source, and an image among words is its alt text (markdown-view, f62,
  f63). A kind icon has the stroke of an icon font (asset-grid, f64). Emoji sequences are left out
  where text is not shaped (emoji-picker, reaction-bar, f65). The drag of a card starts at once, and
  the keyboard carry moves by places (board, f68, f70).

  It allows these for the composer. Dictation, a recording and the frames of a video are the app's.
  A drop over the window and a paste of files are the web's. Touch is learned from the first touch
  (composer, f71 to f74).

  It allows these for charts and maps. The hidden and hovered of a legend are held with the spec
  (chart, f75). Export and full screen are the web's (time-series-panel, dashboard-panel, f77), and
  the drag of the zoom is the chart's (chart, f78). The events of a tile are answered through the
  app's values (principle 25, f80). A follow eases back to what fit frames (map-follow, f81).

  A half dial is kept within its box, and the bands of a sankey overlap by half a point. The dates
  of a time axis are placed by time, and `smooth` is either curve (chart, f82, f83, f85, f86). A
  word that the app gives is used over the word of the catalog. A word at its English default is
  read from the catalog (principle 24, f87).

  In these places, the spec follows sokkel-ui's code. The kicker of lower-third is at 600 and its
  headline at 700. The count of chapter-badge is at 700 and its title at 600. The name of
  quote-slide is at 700 (f33). The count of a folded list in json-tree is `words.items` (f60). The
  presenter notes of deck are at `text.base`, because the aside is a third of the deck and is read
  from near.

  In one place, the spec stands and sokkel-ui follows it: the list of steps-slide is centered under
  the header (sokkel-ui #1139).
- These differences were kept as drift, so the part stays partial for sokkel-egui. deck: a move is
  not told to a screen reader (f35). steps-slide: the current step is not marked for a screen
  reader. slide, title-slide, statement-slide, comparison-slide and quote-slide: a screen reader
  does not get the words of the slide.

  board: the steps of a drag are not told (f69). time-series-panel: the table legend hides nothing
  (f76). chart: the names of a sunburst are left out, and the cells of a calendar are stretched
  (f83).
- steps-slide: the current step is marked for a screen reader (`aria-current="step"` on the web, the
  platform's own mark elsewhere).
- deck-player: `K` plays and pauses the narration while the deck has the keys. In a field, the field
  keeps the key (c114; sokkel-ui #1139).
- chart: the blurred state now covers the marks that a kind draws itself (the bars of a waterfall,
  the target tick of a bullet, OHLC bars). They are at the 25 percent of a bar, not at ECharts' 10
  (sokkel-ui #1139).
- one-time-code-field: a paste drops its separators (spaces, the hyphen, the dashes U+2010 to
  U+2015, the minus sign). It is taken whole when every character that is left is one that the
  places take (sokkel-ui #1139). sokkel-egui and sokkel-tui drift was recorded: they drop only
  spaces.
- money: the contract has no locale data. It names a currency and its minor units by ISO 4217, and
  each renderer writes a sum with its own locale library (f7, c64). The spec now says where a sum
  stands, with the ink and text that each place gives it, as sokkel-ui draws them (f8). The places
  are running text, a table's cell, the aside of a choice-list row, line items, a
  money-choice-field's choices, and a money-field.
- countdown: `start`, `end` and `now` are instants, with the schema's new option type `instant`
  (f15).
- schema-form: if a control has no mark of its own, the issue mark beside it is a button and a
  keyboard stop, as sokkel-ui's IssueMark is. A pattern is an ECMAScript regular expression. A
  renderer that cannot read a pattern shows the `unchecked` banner and does not send the form (c82).
  sokkel-egui drift was recorded: a pattern that it cannot read passes the value.
- segmented: index.json has no window width class (c77). The reason is in its cells note and in the
  open questions (decision 11).
- Renderer states: in sokkel-egui, these changed from built to partial: deck, steps-slide, slide,
  title-slide, statement-slide, comparison-slide, quote-slide and schema-form. In sokkel-egui,
  asset-grid and reaction-bar changed from partial to built. In sokkel-tui, one-time-code-field
  changed from built to partial.

## 0.42.1

- text-field, select, date-field, time-field, period-picker and tree-select, from sokkel-egui's
  proposals f16 to f25:

  A field in a row of parts takes the width that the layout of the row gives it (f16). The trigger
  of a select may keep the focus while the select holds the highlight. Assistive technology gets the
  name of the row where the toolkit can do this (f17). The action of an issue is its words. It is
  called on the web, or reported back by its place where the parts of a renderer hold no callbacks
  (f19). A typed field may give out its own issue in each frame that it holds it, instead of telling
  it once (f20).

  The app may give the rules of a zone to a renderer without a zone database (f21). The field may
  hold the place of an open calendar or time list while the focus stays where it was (f22). A tree
  select may ask for its levels and its search through state (f25). The `autoComplete` of
  secret-field is asked for where the platform lets a renderer ask, as for the one-time code field.

  Recorded in `rendererSpecific`: what a screen reader reads through the parts (f18), and the
  calendar with no loading state (f23). The title of the repeated group gets the focus only when
  asked (f27). Also recorded there: the repeated group's grip on the sortable row's engine (f26),
  and the emoji picker's recent emoji kept for the run (f28).

  Open: which words each renderer must say (f18). Open: whether the spinner of the date field moves
  to sokkel-ui's own (f23). Open: whether a renderer may show where a row lands instead of lifting
  it (f26). Open: where a native renderer keeps what the web keeps in storage (f28).

  sokkel-egui was recorded as of ff63c38: text-field, secret-field, select, yes-no-field,
  number-field, money-field, phone-number, computed-field, repeated-group, tree-select,
  emoji-picker, date-field, time-field and period-picker.
- cells, from sokkel-tui's proposals c109 to c114: notes for the presentation parts.

  slide: the stage is the largest 16:9 that a room holds, in the dark scheme. The lengths of a slide
  are read on the 1024 by 576 px canvas laid over its cells. A headline is bold and balanced. There
  are notes for kicker and title-slide too. statement-slide: the figure is in a block-figure font.
  quote-slide: the mark is in half blocks.

  steps-slide: a tile is a row of number cells, and steps to come are in their faded forms or hidden
  in place. comparison-slide: the arrow is a rule that ends in `arrow-right`, and the bar is a half
  block. picture-slide: the app's picture, or its alt text in a frame. lower-third and
  chapter-badge: their lengths are the player's, and the segments are in left eighth blocks.

  deck: the progress line is in `rule-heavy`, the controls are under the stage, and keys go by the
  typed character. Captions and the presenter view are in cells. deck-player: the app plays the
  narration, the part keeps its clock, and `k` plays and pauses. glyphs.json: the block figures are
  `figure-glyphs` (each character is five rows of three dots), and `captions` and `presenter` are
  new.

  Open: whether the contract says that DeckPlayer's audio element is the renderer's. A cell renderer
  that gives the sound to its app would then follow the same cues. Open: whether `k` is the play
  key. Open: whether full screen is a request to the app.

  sokkel-tui was recorded as of 6c966a1. The twelve presentation parts are built. picture-zones is
  built (a new `draw` sets the cursor back to the middle). code-editor is still partial (the 2020-12
  meta-schema). The `\d`, `\w` and `\b` of its search are now read in ASCII.

- stat: the value stays on one line and never breaks inside a figure. It becomes smaller by steps of
  the type scale (to text.page, text.base, text.sm, text.xs and text.2xs). The step goes by the
  value's own width against the room that its row gives it, not by the width of the tile alone.
  Thus, in a narrow tile, a long figure becomes smaller, and a short one beside it keeps its size.
  Only a value that is too wide at the last step wraps, and only at its spaces.
- deck, deck-player, kicker and the slide layouts (title-slide, steps-slide, statement-slide,
  comparison-slide, quote-slide, picture-slide and slide) are new and `preview`, as they land in
  sokkel-ui's presentation package. They are one slide set, for a talk that a person drives and for
  an explainer that plays to a narration.

  The deck lays out a slide on a 16:9 canvas of 64 by 36 rem and scales it to its box. It is dark in
  either scheme, as a theme scope of its own. The arrows, Space, the page keys, Home and End move
  it. F is for full screen, C is for captions, and P is for the presenter view (the next stop, the
  notes, the app's elapsed time). When it is played timed, the cue in force at a position sets the
  slide and step, and the keys ask for a seek.

  Captions are drawn in the caption settings of the viewer. The stage holds two caption lines at its
  foot, and a lower-third stays above them. The layouts read the step of the slide. The number tiles
  of steps-slide come in at a step (the current one in the accent, those to come dimmed or hidden).
  The after side of comparison-slide and the lower third of picture-slide come in at a step too.

  New words: `deck.*`, `comparisonSlide.before` and `.after`, `deckPlayer.narration`. The pin moved
  to sokkel-ui e38dfac.
- choice-list: `readOnly` holds the choice as it is, for example while its form is sent. A press,
  the arrows and Space select nothing, but the focus still moves through the rows. The radio group
  has `aria-readonly`, and a row draws no hover fill and no pointer.

- cells, from sokkel-tui's proposals c107 and c108: notes for detection-timeline, picture-zones and
  code-editor.

  detection-timeline: the column of a focused playhead is in reverse video. If no time is given, it
  is at the start, where sokkel-ui's slider stands. The status line says `position` and the time. A
  press on a lane gives the playhead the focus.

  picture-zones: the names are one stop, as sokkel-ui's stands, and Space picks too. The focused
  name has the ring's glyphs beside its chip. The status line shows `cursor` and `placed` where the
  web's live region says them.

  code-editor: `reveal` is a call in a cell grid. It is read as sokkel-ui's `range` and `pathRange`
  read it, and is brought to the middle. jq's words are merged as sokkel-ui's `offer` merges them. A
  pattern is matched across lines as CodeMirror's `RegExpCursor` matches it, with the escapes of the
  query.

  Open: how a focused zone name looks, and whether it is placed first so that it is never left out.
  Open: where the contract puts a focused playhead when no time is given. Open: whether `offsets`
  names its unit, which is UTF-16 code units on the web and bytes in a Rust renderer.

  sokkel-tui was recorded as of 6e84d0f. camera-control and detection-timeline are built.
  picture-zones is still partial (the drawing cursor is not set back to the middle for a new
  drawing). code-editor is still partial (the 2020-12 meta-schema, and the `\d`, `\w` and `\b` of a
  pattern, which read Unicode).

- cells, from sokkel-tui's proposals c95, c96, c98 to c101, c104 and c105: notes for code-editor,
  chart, track-layer and problem.

  code-editor: bracket colors go by depth, counted from the start of the document. Indent guides are
  in the box's down. Both are new pieces.

  wrap and its moves go by drawn rows. Ctrl+, and Ctrl+Shift+, are for every block, because
  Mod+Alt+. is an Alt chord. The app's keys come before the editor's own, and a name with Alt or Cmd
  is not matched.

  It also has the limit for a large document. A failed choice is narrowed as sokkel-ui narrows
  ajv's. onDocument and resolveSchema come after the web's 300 and 500 ms, on the clock of the app.
  Ctrl+D works as in the web's one-range editor.

  chart: scatter, histogram, box plot, bullet, range, fan, stream, dual, linked and the candlestick,
  with their axes, legends and status-line words. The zoom was left without a reading. track-layer:
  motion between reports is on the clock of the app, a cell a step, with the trail through the
  report. The effects are as c17 reads them. problem: the technical row under the pointer is in
  foreground.

  Open: a word for a oneOf that more than one branch passes, and the pauses as named values. Open:
  the 2020-12 meta-schema as a file that can be pinned, and the keys of the zoom in cells. Open: how
  a terminal app learns that motion is reduced. Open: a flatOn for the box of the problem under the
  hover of the unfoldable.

  sokkel-tui was recorded as of fe1be36. track-layer, map-area and problem are built. code-editor
  and chart are still partial.

- lower-third and chapter-badge are new and `preview`, as they land in sokkel-ui's media package.

  lower-third is the title of a documentary over a video, at the lower left of the picture. On
  terminal/80, it has an accent bar down its start edge, a kicker and a large headline. The kicker
  is letter-spaced, in capitals, in the ink of the tone. It is shown while open or while the
  playhead is in a span, and slides in from its start edge. It stays above what the player holds at
  its bottom: the controls and two lines of captions. Thus captions keep their line under it.

  chapter-badge shows, at the upper right, where a video stands among its chapters. It has 3 / 10,
  the title, and a segment for each chapter (`chapterBadge.chapterOf` for a screen reader). Both
  take `tone` (`primary`, `neutral`, `warning`, `critical`, each ink at 4.5:1 on the terminal
  ground). Both take `size` (`sm`, `md`, `lg`, which goes up the type scale as the player grows).
- lower-third and chapter-badge moved to sokkel-ui's new presentation package
  (`@winterop-com/sokkel-ui-presentation`), before any release shipped them in media. The chapter
  helpers that chapter-badge reads moved to `lib/chapters` of the core. Their sources follow, and
  the note of chapter-badge no longer names `chapterStarts`. The pin moved to sokkel-ui da76a72, the
  main commit that moves them.

## 0.42.0

- cells, from sokkel-tui's proposals c89 to c94: there is a keyboard carry rule in the cells rules
  of index.json. The arrows carry a thing that a grip picks up to the nearest place that takes it,
  as the carriedTo of the web's DragDrop does. A row counts as two columns tall. The app gathers the
  places and hands over the thing. There are notes for code-editor, schema-form, sortable-grid and
  asset-grid.

  code-editor, folds: the two columns and marks of the fold gutter, and the placeholder of the
  folded row. Each language folds the same blocks as in sokkel-ui's CodeMirror. The notes also give
  how to move over a fold, and the fold keys where the terminal reports them. The pointer's Ctrl
  holds wiki links.

  code-editor, help: the place, paints, order and keys of the completion list, with its docs in the
  status line. Hover is by the clock of the app after 300 ms, at most 56 columns. Its words for the
  word at the caret are in the status line. Where a problem of a schema falls, its tones, and the
  shapes that the completion of a schema puts in are as sokkel-ui's.

  schema-form: the issue mark beside a control with none of its own is a stop that opens its issue
  popover. sortable-grid has a cells note: the grid, the held card, the grip one column in from the
  end of a card's first row, and a card dragged out by kind. asset-grid: the grip is in the top
  corner of the current tile, and the keyboard carries it. sokkel-tui was recorded as of 0b8d41c.

- cells, from sokkel-tui's proposals c84 to c88: there is a pointer rule in the cells rules of
  index.json. A double click goes by the clock of the renderer: a press on the same cell within 500
  ms. Mod and Shift with a press work where the terminal sends them, and a key is kept for the same
  act. The right button is the part's while the mouse is captured. A drag starts when the pointer
  leaves the pressed cell, and a press that is released on it is a click. A drag between parts meets
  in the app.

  dock-layout: the pointer drags a tab. A double click on a tab maximizes, and on an edge it resets
  the size. The layout is kept under dock-layout.<id> where the app keeps its look.

  tree: the place of a drag in one row is inside a branch, after a leaf, or before a row over its
  indent and toggle. The end of the top level is below the rows. For a drop before a row, the row
  above has an underline. The dragged row is faint. The clock of the app times the hold. A double
  click renames, the right button opens the row menu, and modifiers work with a press.

  asset-grid: a double click opens, modifiers work with a press, and a tile or row is dragged out as
  kind asset. board: the foot row of the column, and a card carried into another lane by Up and
  Down. A card opens on a press released on it. The note also has the pointer's drag. axis-gizmo: an
  end looks down its axis on a press released on it. sokkel-tui was recorded as of 9a69666.

- cells, from sokkel-tui's proposals c77 to c83: notes for segmented, reference-field, pane-tabs,
  schema-form and button.

  segmented: md below breakpoint-md is the grid two options wide, and an odd last option spans both.
  The app gives the part the width class of the window. reference-field, loadOptions: the field asks
  the app between frames, and lists what the app last answered. It asks for the next page at the
  last thing. A note row ends the list, with the spinner, Nothing matches. or the failure with
  rotate-cw and Try again.

  pane-tabs: a middle click closes a closable tab where the terminal reports the middle button.
  renderTab gives out the cells of each tab and a drag that starts on a tab. The wrapper makes the
  drag, as dock-layout does on the web.

  schema-form: lists, records, sets of choices, maps and choices of scalar types are their own
  blocks. pattern is checked. If the engine of the renderer cannot read a pattern, the value stays
  unchecked in the banner. The form is then not sent, as sokkel-ui's fails closed. field is the
  app's own control in the cells of the form, one stop. loadReferences is the loadOptions of the
  reference field.

  The cells of button: a link reads the main button alone.
- reference-field: the words of the async select (asyncSelect.loading, loadingMore, empty, failed,
  retry), which sokkel-ui's ReferenceField shows through its AsyncSelect. sokkel-tui was recorded as
  of e4527df.

- money, from sokkel-egui's proposal f8: some renderers do not give a widget the ink or text of what
  holds it. Such a renderer takes them as options, and each part that holds a sum gives the sum its
  own.
- money-field, from sokkel-egui's proposal f9: a phone shows the decimal keyboard where the platform
  lets a renderer ask for one.
- map-area, from sokkel-egui's proposal f10: while the reader draws, Enter works while the map has
  the focus. Where the map does not get the focus, Enter works while nothing has it.
- map-search, from sokkel-egui's proposal f12: a renderer whose parts own no tasks may give out the
  query, and take back the places, or the failure, through state.
- one-time-code-field, from sokkel-egui's proposal f13: `autocomplete` one-time-code and the
  `inputmode` are used where the platform lets a renderer ask. A paste goes in at the caret, cut to
  the places. It is taken whole when every character is one that the places take, and refused whole
  otherwise. The pattern of input-otp takes it in this way in sokkel-ui. One question is open:
  whether spaces in a paste are left out, as sokkel-egui and sokkel-tui do.
- countdown, from sokkel-egui's proposal f15: a renderer reads `start`, `end` and `now` as its
  platform holds a moment.
- money, money-field, money-choice-field, line-items, map-area and shell-panel: sokkel-egui's
  proposals f7, f11 and f14 were recorded in `rendererSpecific`. In f7, sums come from CLDR data
  that the renderer has. Whether the contract has locale data stays open, as sokkel-tui's c64 left
  it. sokkel-egui was recorded as of 586f905.

- table: the `stackLabel` of a column may be a function of the cell's value and the row. The
  function gives the whole fact of a stacked card, value and name. Thus the name follows the value
  ("1 run", "3 runs", "No runs").

  An empty value goes to it too. If it gives nothing for a secondary fact, that fact is left out. A
  line that it gives takes the whole line, unnamed. `true` and a word are as before.
- top-bar and patterns/shell, from sokkel-egui's proposal f4: the trail of a screen may come from
  the route as well as from the screen that states it. Thus a renderer can draw the top bar before
  the page. Some renderers get the trail of a screen only after they draw the bar. They draw the
  frame again, so that no frame shows the old trail.
- dialog, from sokkel-egui's proposal f5: a renderer may give the focus to the first field of the
  body in the frame after the dialog opens. Its keys work from then.
- settings-dialog, from sokkel-egui's proposal f6: the words of a setting are data beside its
  control (`groups`). Thus a renderer may take them as data, and find the rows that a search keeps
  without drawing them.

- cells, from sokkel-tui's proposals c64 to c76: notes for these parts.

  money: one row. The former sum is struck through, and is left out first. The sum is cut at its
  end. The note has the ASCII forms, and a renderer's own locale data where it has no Intl.

  money-field: the control of parts/number-field, with the mark of the currency as its prefix or
  suffix. What is typed is read in the marks of the locale. money-choice-field: the segmented
  choices at md with fill, and the field of Other a blank row under them at regular.

  line-items: two columns, with the sums against their end and never wrapped. The total is after a
  rule row, bold, whatever role has its 600. one-time-code-field: a place is three columns, and a
  group is 4n + 1 with shared edges. The note has the edges of the active place. A paste is taken
  whole or refused, and autoFocus is the app's.

  phone-number: one row that is never cut, with the underline in the color of the ink. The app gets
  the tel: address. code-readout: the label row with its copy button, the code in the statistic role
  at both sizes, and groups a column apart. countdown: the bar is on two rows, the ring is one cell
  by the share that is left, and now is the app's.

  shell-panel: mounted is read as given in each frame. The id of a panel names it, and a new id
  starts again as a new claim does. There are notes for map-note too. map-layer-toggle: pressed is
  in reverse video without color, and focus is then the ring's typed glyphs. map-search: the shape
  of the go-to card, one row for each place, and the app's search. map-area: the heavy edge, no
  casing, handles of one cell, and a cell a step.
- glyphs.json: `copy` (`⧉`, `c`) is the icon of a copy button. `circle-dashed` (`◌`, `o`) is the
  circle of the area tool. `ring-levels` (`○ ◔ ◑ ◕ ●`, `o . : + @`) is the share of a small ring in
  one cell (sokkel-tui's proposals c70, c71 and c76).
- colorDepth.ansi16.reverse: `drawing` is new. Thus, in sixteen colors, map-area's button reads
  while it draws as the ruler's `on` does. Both are the same pressed control button in sokkel-ui
  (sokkel-tui's proposal c76). sokkel-tui drift was recorded.

- shell: `phoneNav` (`drawer`, the default, or `tabs`) and `phoneTabs` (4) are new. With `tabs`,
  below 768, the first places of the rail also stand as a tab bar along the foot of the window. The
  tab bar is above the safe-area inset, and its entries come from the rail's own groups. The new
  word is `places` (`shell.places`).

## 0.41.7

- map-area (preview), new: an area that is drawn on a map and adjusted by hand, in the ink of the
  selection. It is a box from corner to corner or a circle from its center. It works by pointer,
  touch and keyboard. The app gets the positions of its outline and its bounding box.
- map-search (preview), new: a place search over a map, beside map-go-to. It asks the app's own
  search and flies to the place that the reader selects. It frames the bounds of the place or goes
  to its position.
- zone-layer and link-layer: group is new. It is the thing that a zone or a link is a part of.
  Features of any layer that name the same thing are selected as one, and all take the look of the
  selection. sokkel-egui and sokkel-tui drift was recorded.

- one-time-code-field, phone-number, code-readout, countdown and shell-panel are new and `preview`,
  as they landed in sokkel-ui (#1090, #1092, #1093, #1094 and #1100).

  one-time-code-field: a short code typed into its places (digits by default, `groups`,
  `onComplete`, issues under the places). phone-number: a phone number as a value with its `tel:`
  link (`phoneNumber.call`). code-readout: a short code shown large to be read out, with its copy
  button and `expired` (`codeReadout.expired`).

  countdown: the time left before a deadline as a bar or a ring, critical near the end
  (`countdown.left`, `countdown.ended`). shell-panel: the side panel of a screen that the screen
  gives to the shell and holds (`shellPanel.show`, `shellPanel.hide`). The panel of the shell
  pattern names it.

- cells, from sokkel-tui's proposals c57 to c63: notes for these parts.

  table, row actions: the inline ones are before the menu button in the end column. An icon action
  is three columns, and a labeled one is an xs ghost button. They are shown on hover or always, and
  on the title line of a card. A shut action is faded, with its reason in the status line and under
  its label in the menu. A destructive one is in critical-ink. Shift+F10 opens the menu of the
  active row.

  dropdown-menu: the reason of a disabled row is on a row under its label. status-line, the server:
  `status-dot`, the name, and the words of the state while it is wrong, in the help role. top-bar,
  the center: it is centered from md, and the start yields, never the middle. Below md, it is a row
  of its own.

  side-panel: closable tabs, add and more, kept over the page below lg, and the edge of a left
  panel. chip: its menu is under it, at least 16 columns. filter-chip: the comma of the value and
  +{count}, the menu, the search and the editor. color-field: the percent of alpha after the hex,
  the swatch drawn whole, the alpha row of the picker, and one row at every size. composer: the note
  under the controls, and the context chips.

- scene-canvas: `unavailable` is "This view cannot draw the scene.". It names no browser or engine,
  so every renderer can use it (sokkel-tui's proposal c56).

- text-field, number-field, date-field, time-field, select, secret-field, tags-field, yes-no-field
  and color-field: `reason` says why the field cannot be used now. The field is shut, but it stays
  in the tab order as one group named by its label. The reason is in a tooltip on hover, focus and a
  tap, as in parts/button.

  The fields with issues take `issuePlacement` too. With `below`, each issue is a line under the
  control (text-field's new issue line piece) in place of the mark, for a narrow place.
- date-field: `zone` and `valueAs` `instant` are new. The value, min and max are an ISO instant. The
  field reads the instant as its day in the zone, and gives back the first moment of that day there.
- stat: the value is never cut and never goes out of a narrow tile. It becomes smaller by the width
  of the tile and then wraps. The unit and the change are on a line of their own.

- cells, from sokkel-tui's proposals c52 to c56: notes for these parts.

  asset-grid: a row of bar with the two icons of the view switch. Tiles are a column apart at
  tileSize's 10 columns. The edge of the selected tile is edge-start and edge-end down its padding.
  The thumb is square by the shape of the cell. It has the cells of a picture, given to the app, or
  the icon of the kind in the ink of the kind. The list is the list variant of parts/table, and a
  press selects one alone.

  dock-layout: panes in columns and rows on sidebar, with the rule as the resize edge. The step of
  the bottom is a row. Folded strips have titles with one letter in each row. A tab carried from the
  keyboard is in faint, with focus-mark as the insert line. The note has the drop edge, and the pane
  of a phone over the documents. Without browser storage, the app remembers by id.

  viewport-overlay: a column in and no row. The bar is a box in the box glyphs on popover, and the
  label is not drawn. axis-gizmo: a disc of 9 by 5 or 7 by 4 cells. An end is a cell, and a negative
  end is hollow. The axes are in rule and the slant lines, and the label has a one-row edge.

  scene-canvas: the frame, its states and its keys. The app gets the cells and the pointer of the
  scene, and draws the scene, the grid, the outline, the handles and the camera.
- axis-gizmo, from sokkel-tui's proposal c55: orientation gives the direction of each view, the turn
  that a renderer with no camera draws. persp is (0.6, 0.45, 0.66). right and left are along X. top
  and bottom are along Y, and lean 0.001 toward the front. front and back are along Z. These are as
  in sokkel-ui's VIEW_DIRECTIONS and lookOrientation (packages/scene/src/AxisGizmo.shared.ts).
- Glyphs: the new glyph is `status-dot-hollow` (a negative end of an axis gizmo, c55). The new icons
  are `list` (nf-cod-list_unordered), and for the asset kinds `folder`, `file-image`,
  `file-spreadsheet`, `file-braces`, `file-text`, `file-code`, `file-archive`, `blend`,
  `file-music`, `file-terminal`, `boxes`, `package`, `cloud-sun` and `file` (c52).
  `panel-right-close`, `panel-right-open`, `panel-bottom-close` and `panel-bottom-open` are new too
  (c53). `edge-start` and `edge-end` down a tile are the edge of a selected asset, and `layout-grid`
  is also the grid view of the asset grid.

- map-note (preview), new: a short instruction or state over a map, in a corner. It is on the ground
  of the card with the shadow of the controls, and is announced as a status.
- map-layer-toggle (preview), new: the switch of one layer among the controls of a map. It is
  pressed while the layer is shown. The app keeps it through visible.
- map-follow: the first move waits until the map has a size. When the follow ends, the map eases
  back to its bounds or its layers, unless the reader moved it in the meantime. sokkel-egui drift
  was recorded.
- zone-layer, coverage-layer and link-layer: the tone primary is for what belongs to the app itself,
  such as the area that it serves. It is drawn in primary.
- track-layer: the mark of a track is a circle, square or diamond. It is a small shape at the upper
  right of the symbol, in the color of the track. It shows what the track is beyond its kind.

- money, money-field, money-choice-field and line-items (preview), as sokkel-ui draws them. A sum is
  held in whole minor units of its currency. It is written in the locale with the decimals of the
  currency, its symbol or code, and the minus sign U+2212. money: `was` is the sum that it replaces,
  struck through and read as one phrase (`money.was`).

  money-field: number-field in minor units. money-choice-field: a few sums are offered, and Other
  opens a money field. line-items: lines of money with their total, with a credit in good-ink.
- number-field: `places` is the most decimals that a number takes, told with `numberField.places`.
- choice-list: the `aside` of a choice is a value at the end of the row, in tabular figures and
  muted-foreground.
- table: the `stackLabel` of a column can be `true` or a word. It then names a secondary fact on a
  stacked card, after the value as a unit. A word is used in the place of the name, on a line too.

- banner, from sokkel-egui's proposal f1: the dismiss goes with the actions at the end of the row.
  With no actions too, it goes to the end of a wrapped line, where sokkel-ui's lone dismiss starts
  the next line. sokkel-ui drift was recorded.
- tooltip, from sokkel-egui's proposal f2: the finger hit area below 768 is the trigger's own. The
  part that draws the trigger gives it (parts/button and the other parts that draw a trigger). The
  tooltip does not add it.

- cells, from sokkel-tui's proposals c46 to c51: notes for these parts.

  schema-form: the grid, the box of a nested object with its legend, and the inline rows drawn bare.
  Issues and the strip of the marks, fold, and scrolling. For the switch and the switch field, the
  track is in columns and the thumb is `status-dot`. tree: the pieces of the row in columns, the
  four-character head, and the match underlined. The actions button as a tab stop, rename by F2, and
  the drop line and ring.

  pane-tabs: two rows, with the line in `rule-heavy`. A tab closes by the button and the keys only.
  A menu is at least 23 columns. swatch-picker: the heavy box is the ring of the selected swatch,
  bold without color. The app gets the cells of the picture.

  transform-tools and transform-space: tools of three columns, bold when pressed without color, and
  the app keeps the tool. text-field and color-field: their bare form is the row of the control
  alone. The cell rules: > and < stand for Alt with Right and Left. They move the row of a tree into
  the branch above and out beside its parent.
- Glyphs: there are new icons for the transform tools and space: `mouse-pointer-2` (nf-cod-cursor),
  `move` (nf-cod-move), `rotate-3d` (nf-cod-sync), `scaling` (nf-cod-screen_full), `square-dashed`
  (nf-cod-primitive_square), `globe` (nf-cod-globe) and `box` (nf-cod-package). `status-dot` is also
  the thumb of a switch, and `rule-heavy` the line of a pane tab. The heavy box is also the ring of
  the selected swatch in a swatch picker.

- cells, from sokkel-tui's proposals c43 to c45: notes for these parts.

  segmented: the cells of its frame by variant, the selected option on its ground, and the wrap as
  the cells form of md's phone grid. number-field: the stepper is `minus` and `plus`. scrub is a
  step for each column, with the label underlined. slider-field: the filled track is in
  `rule-heavy`, and the thumb is `status-dot`.

  vector-field: a 3-column tag, which wraps below 10 columns for each axis. reference-field:
  `dashed-down` is the drop edge, with the list of the select. property-row: 11 label columns for 96
  px, and a plain underline for scrub. component-section: the off body is in `faint`. text-field,
  the issue popover: while the popover is open, Enter on the mark is the action of the issue. Space
  opens and closes the popover.
- Glyphs: the `minus` icon (nf-cod-remove) is new. `status-dot` is also the thumb of a slider,
  `rule-heavy` its filled track, and `dashed-down` the drop edge of a field.

- button: cells for `href`, from sokkel-tui's proposal c42. It is drawn as the button. Enter alone
  gives the address to the app. There is no OSC 8, middle click or new tab. The status line shows
  the address.

## 0.41.6

- cells, from sokkel-tui's proposal c41: the head of stat-panel takes a second row for the change
  where the title and the change do not both fit whole in one row. The head of dashboard-panel
  writes the figure and where it moves down. departure-board writes its tones and the more row. The
  scale of kiosk is the font of the terminal, with room drawn as page.

- button: `href` is a link drawn as a button. It is a real anchor and is named a link. Enter follows
  it, and Space does not. With `reason` or `busy`, it is drawn as the shut button. sokkel-egui and
  sokkel-tui drift was recorded.

## 0.41.5

- departure-board: the `tone` of a departure (`warning`, `critical`) draws its time, mark, word and
  note in that ink. The critical mark pulses, and an on-time departure with a tone gets the mark
  too. Its `statusWord` takes the place of the board's word. `fit` draws only the rows that fit the
  height of the board. Then a line says how many more there are, and counts `more`, the rows that
  the app did not send (new word `departureBoard.more`). sokkel-egui and sokkel-tui drift was
  recorded.
- alert-ticker: with reduced motion, it still moves to the next alert on every interval. The new
  alert is swapped in place, without the slide. It stops only while it is paused, while the pointer
  is over it, while it has the focus, or with fewer than two alerts. sokkel-egui and sokkel-tui
  drift was recorded.
- status-wall: with `fill`, the given tiles share the row. `columns` is the most tiles in a row.
  sokkel-egui and sokkel-tui drift was recorded.
- kiosk: `scale` is new. With `room`, the root type of the page is sized to the screen: 20 at 1920
  by 1080, and 40 at 3840 by 2160. It is never under the browser's own size. sokkel-egui and
  sokkel-tui drift was recorded.
- time-series-panel: the options of the frame that it passes through are now named: `figure`,
  `error`, `technical`, `onRetry` and `stale`, as sokkel-ui's panel takes them.

## 0.41.4

- stat-panel: `direction` (`up`, `down`, `flat`) sets the arrow of the change, and `flat` is an
  arrow across (cells: `arrow-right`). Without it, the arrow is down for a leading minus: `-`, or
  the minus sign U+2212 that a locale writes. The head sets the title and the change on one line
  only while both fit whole. Otherwise, the change, with what it is against, is under the title.
  sokkel-egui and sokkel-tui drift was recorded.
- dashboard-panel: `figure` is a headline figure in the head, beside the title (value, unit, change
  with its arrow, compared). It moves under the title when the two do not fit. sokkel-egui and
  sokkel-tui drift was recorded.
- stat: `direction` (`up`, `down`, `flat`) sets the arrow of the change, as in stat-panel. Without
  it, the arrow is down for a leading `-` or U+2212. sokkel-egui and sokkel-tui drift was recorded.
- rating: `rating.star` now takes its plural from the total, not from the star: `1 of 5 stars` (was
  `1 of 5 star`). Its word is written as one template, with the plural in its message and its
  samples (`1 of 1 star`).

## 0.41.3

- The contract did not change. sokkel-ui 0.41.3 ships its words in Norwegian Bokmål and Filipino
  beside the English, by the same message ids.

## 0.41.2

- The contract did not change. sokkel-ui 0.41.2 adds `useHashRoute`, a hook that draws nothing.

## 0.41.1

- status-line: a server can be among the facts (`StatusServer`). It shows the dot of its state and
  its name. The words of the state come after the name while the server is neither well nor being
  asked. The states, colors and words are those of parts/server-menu (`serverMenu.up`,
  `serverMenu.down`, `serverMenu.checking`).

  New pieces: `server`, `serverDot`, `serverState`. New sizes: `server` and `serverDot`. New states:
  `serverUp`, `serverDown` and `serverChecking`. sokkel-egui and sokkel-tui drift was recorded.
- table: row actions can be drawn with their label (`inline: 'label'`), and the end column is then
  as wide as that of the widest row. `inlineActions` is `hover` (the default) or `always`. The
  `reason` of an action shuts it. The reason is shown under its label in the menu and in the tooltip
  of its row button. With `inlineActions` always, a stacked row draws them too, before its menu.
  sokkel-egui and sokkel-tui drift was recorded.

## 0.41.0

- Contrast: every text pair reads at 4.5:1 in every theme and scheme, and
  `tokens/contrast-baseline.json` is empty (214 pairs).

  stat-panel: a filled tile stands on the ink of its tone (in dark, the tone 45 then 34 percent into
  background), with faded text at on-fill/90. line-badge: the kind hues are on their ink.
  departure-board: the mark is on warning-ink. button: link is in primary-ink. axis-gizmo: letters
  are in on-fill.

  dock-layout: the words of the drop edge are in muted-foreground. message-composer: an empty send
  and its chevron are in muted-foreground. segmented and yes-no-field: the selected ground in dark
  is at input/50. track-layer: clusters are at 86 percent foreground. sokkel-egui drift was recorded
  for each.
- board: there is a `cells` section, as sokkel-tui draws it. Columns of 34 are a column apart. It
  gives the rows of the cards, the dashed box of the empty zone, and lanes under a heads row. It
  says how the keyboard carries a card.
- toast and board: sokkel-tui was recorded for them (the toast built, the board partial).
- board: the option `align` is `stretch` (the default) or `start`. With `start`, a column is only as
  tall as its cards.
- board: the board now lays out its columns, side by side, 12 apart and as tall as the board.
  Before, the app set them in a row. `lanes` stacks the new heads row (`BoardHeads`) and the lanes,
  4 apart. New piece `heads`, option `lanes`, layout `laneGap`.
- board (new, stable): the board as sokkel-ui draws it.

  Columns have their head, count and limit, zones, the words of an empty zone (now in
  `muted-foreground`), and the foot. Cards have their code, title, labels, due date, counts,
  assignee, grip and menu. There are lanes. The pointer and the keyboard drag cards and columns,
  with locks and `canDrop`. The words come from `boardCard`, `boardColumn`, `boardGrip` and
  `boardLane`.
- toast (new, stable): the library's one toast, as sokkel-ui draws it on Base UI.

  It has a title, a description, one action and the close. The mark of its type is in the ink of the
  type (good, info, warning and critical inks, as the tones of the banner). It has a cell form for
  terminals. The timeout is held while the reader is on the toasts. It has the stack and its open
  column, and the keys F6, Tab and Escape.

  Its words are `close` and the new `region`, the name of the region that a screen reader reads when
  it gets there. With reduced motion, it does not move.
- open-questions: the terminal add-on (`TerminalView`, `Terminal`) is in the scope list. It is an
  engine add-on, as the maps are. The toast and the board are specified next round.
- rating: below md, a choice that is wider than its room wraps. Its rows are a finger apart, as its
  stars are.
- Focus (the design-system review of 2026-12-10): sixteen parts had kept a half-strength `ring/50`
  ring. They now take the decided focus look: the outline in `ring`, `focus-ring-width` wide and
  `focus-ring-offset` off.

  The outline is outside on camera-control's pad, camera-wall's wake, color-field's area,
  detection-gallery's tile, detection-overlay's mark, issue-count's face, picture-zones' handle and
  rating's star.

  It is inside (`inset: all`) where an edge or a scroll would clip it. These are text-field's issue
  mark, and the frame buttons of the date, time and secret fields. They are also emoji-picker's tone
  button, tone choices, cells and tabs, and reaction-bar's chips and add. They are also
  message-composer's actions, add, Send and chevron, notification-inbox's notices and camera-wall's
  tile.
- tags-field: the suggestions have the look of every popup (`radius-surface`, a 1px `border-strong`
  edge, `elevation-pop`), on layer-popover. Their rows are `density.control` tall (a finger below
  768). The arrows or the pointer mark a row in `accent` and `accent-foreground`. The arrows stop at
  the ends, and Home and End go to the ends.
- chart: the tooltip has the look of every popup, `radius-surface` and a `border-strong` edge, on
  layer-popover.
- Principle 5: a target that is drawn smaller takes a finger-sized hit area and does not grow. The
  areas of neighbours meet and do not overlap. The new size key `phoneHitHeight` is a hit area a
  finger tall across the width of the part.

  Below 768, rating's stars take a finger square and stand a finger apart (`layout.phonePitch`).
  chip's sm face and remove are a finger tall (`phoneHitHeight`). picture-zones' handles are a
  finger square. detection-timeline's lanes are a finger tall, a finger apart.
- camera-control: every move and the zoom work from the keyboard. Two arrows held together on the
  pad turn the camera on the diagonal between them. Home on the pad sends the camera home (zoomed
  out to the start, as the home button does). Enter or Space held on a zoom button zooms, as a press
  does.
- picture-zones: with onSelect, the names of the zones are a list of one tab stop. The arrows move
  between them, Home and End go to the ends, and Enter or Space picks, as in the rows of a list.

  Drawing has a cursor that the arrows move (Shift moves it five times as far). Enter places a point
  at the cursor, and finishes on the last point. Escape still stops the drawing. New words: `cursor`
  and `placed`. `drawing` now names the keys.
- detection-timeline: with onSeek, the playhead is a slider, as in playback-timeline. The arrows
  move it one step (`step`, a second by default), and with Shift one tick. PageUp and PageDown move
  it ten steps, and Home and End go to the ends. New word: `position`.
- Pin: sokkel-ui at c37e4b8 (feat/keys-camera-zones-detection), where the three parts do so.
- clip-timeline: I trims the start of the selected clips to the playhead, and O trims their end. The
  trim is held within the source and the neighbors, as a drag is, and skips locked tracks. There is
  no bracket key (principle 17).
- scene-canvas: in the focused viewport, the arrows pick the objects one after the other, in the
  order of the objects. A screen reader reads each name politely. Enter gives the selected object to
  the new `onInspect`. The handles stay pointer only, and the spec says so.
- tour: a backdrop takes the presses outside the spotlight. The focus is trapped in the card, and
  goes back where it was when the tour ends. The new `interactive` of a step lets its target take
  presses.
- Text contrast (the design review of 2026-12-10): `check.py` holds every text pair to 4.5:1 over
  the resolved paints, in every theme and scheme. The pairs that failed when the check was added are
  listed in `tokens/contrast-baseline.json`, which can only become smaller (1,345 then, 214 now).

  There are new tokens: `primary-hover`, `critical-hover`, `chart-<n>-ink` and `chart-<n>-badge`.
  The inks `primary-foreground`, `muted-foreground`, `critical-foreground`, `destructive`,
  `primary-ink`, `editor-gutter-ink`, the tone and kind inks and the new ones changed in each theme
  until they hold. Principle 3 says which text is quiet (`muted-foreground`) and which is not read
  (`faint`).
- button, composer, message-composer: the primary hover is now `primary-hover`, not a fade of the
  fill.
- call-bar: the hover of leave is now `critical-hover`.
- chip: the text of the numbered hues is in `chart-<n>-ink`, and the wash and edge of a selected
  chip come from it.
- line-badge: the block of a numbered hue is `chart-<n>-badge`. It is the chart color, made deeper
  only where the ground of the page needs it to read as the ink of the code. Thus one row keeps one
  ink (preview).
- stat, stat-panel, status-line: a change, a delta and a note in a tone take the ink of the tone.
  The error tone of the status line is `critical-ink`.
- alert-ticker, board-item-panel, command-palette, computed-field, description-list, detail-pane,
  freshness, group-label, json-tree, rail, side-panel, stat, status-line, text-field: their quiet
  words take `muted-foreground`, not `faint`.
- tags-field: Enter and the comma do nothing while an input method composes, as the send of the
  composer does. Text that is pasted with commas now adds every part before the last comma in one
  change. Before, only the last was kept.
- sokkel-egui at 2cd5396 (#57): button now takes inGroup (Button::grouped). It has the full corner
  of the control at every size. Only the outer corners of the group are rounded, and neighbours
  share one edge.
- sokkel-egui at 146be08 (#48): select now draws the names of its groups over their options. It
  lists an option as a name in the code face with a muted detail. chart draws the treemap as ECharts
  does.
- sokkel-egui at f53d164 (#34): property-row is still built. Below md, it now centers a one-line
  control on the line of its label. With a taller control, the label stays by the first line of the
  control.

## 0.40.1

- property-row: below breakpoint-md, the control column of a sm row is at least a finger tall, with
  its control centered in it. Thus a control one line tall (a switch, a check box, a small number
  field, a select) is centered on the line of its label. Before, it stood above that line. A taller
  control (the stacked axes of a vector field, a text area) keeps its label beside its first line.
  The desktop did not change.
- Pin: sokkel-ui at a59d647 (merged, #1013), where PropertyRow does so.

- sokkel-egui at 9bd58c9 (#29): property-row is built. Below md, the label of a sm row is a finger
  tall by the first line of its control. A press on the label gives the control the focus.

  vector-field is built (below md, the axes wrap behind 28 wide tags). component-section is built
  (the chevron turns). number-field is still partial. It now has prefix, and the action of the issue
  mark that puts in the bound. onIssueChange is not drawn yet.

- sokkel-egui at 72342c8 (#32): tree is still partial. It now has lazy levels and the app's search,
  trails, unavailable rows, openOnChoose, cut, keyboard moves, onDrop, the right-click menu and one
  tab stop. It does not yet open down to a choice made outside, window its rows, or let a screen
  reader focus a row outside its stop.

  asset-grid is still partial. It now has the keyboard pick-up of the grip, the list's 16 picture,
  and list rows that are dragged out. egui's icon font cannot draw the icon of the thumb thin.

- sokkel-egui at d7f1c5d (#28, #30): segmented is built (md, icons and icon-only, hints, disabled on
  the whole control, the name of the group). Its egui drift entry is gone.

## 0.40.0

- sokkel-egui at e40bf48 (#27): pane-tabs and dock-layout are partial (were missing). DockLayout is
  in the add-on crate sokkel-egui-dock, on egui_dock. The egui drift entries of component-section,
  asset-grid and tree now say what #25 and #26 built.

- sokkel-egui at abf4a88 (#26): asset-grid is partial (was missing). tree is partial, with several
  choices, rename and its refusal, and row toggles.

- sokkel-egui at 7532ea1 (#25): property-row, vector-field and component-section are partial (were
  missing). number-field is partial, with scrub, sizes, and PageUp and PageDown. slider-field is
  built (editable, sizes, inline filling its row). color-field is built (alpha, sizes).

- dock-layout: `bottomSpan` is `documents`, the default, or `full`. With `full`, the bottom pane
  spans the whole workspace, also under the side panes, like the timeline or console of a video or
  3D editor. The side panes then stand beside the documents alone. On a phone, an opened side pane
  stands over the row above the bottom pane.
- Pin: sokkel-ui at e53881b (merged, #1005; first at be89031, its branch).

- segmented (new, preview): a choice from a small fixed set with every option in view (sokkel-ui's
  Segmented). It is specified as it is.

  It has the `track`, `tint`, `outline` and `solid` looks. It has `sm` and `md` (a grid two wide
  below breakpoint-md), `fill` and wrapping. An option can have a dot, an icon, a count or a hint,
  and can be off on its own. With `iconOnly`, an option is a finger wide below breakpoint-md, with
  its label in a tooltip. sokkel-egui is partial, and sokkel-tui is missing.
- reference-field: its text is 16 below breakpoint-md at every size, as in the other inputs.
- Pin: sokkel-ui at 5ecf79c (merged, #1004; first at 4889d8e, its branch).

- reference-field: `size` (`xs`, `sm`, `md`) sets its height, insets, gap, text and icon, as in the
  other fields of a row. The measures are now given for each size.
- vector-field: below breakpoint-md, the axes wrap (two side by side, three stacked, four two by
  two) and each tag is 28 wide. Thus the reader can use the field on a phone. The desktop did not
  change.
- property-row: below breakpoint-md, the label of a sm row stands by the first line of the control
  (a finger tall). Thus it stays beside the first axis of a wrapped vector.
- asset-grid: the icon-only options of the view switch are a finger wide below breakpoint-md, so
  their hit area stays inside the pane. The grid scrolls up and down only.
- pane-tabs: a tab takes `actions`. These are buttons at the end of the strip, before the add and
  more buttons, while the tab is shown. The panel lays out its content as a column.
- dock-layout: a panel takes `actions`, drawn in the header of its pane while the panel is shown.
- axis-gizmo: the view off the axes is now named Perspective (`axisGizmo.persp`), where it was
  Persp.
- Pin: sokkel-ui at 3add504 (merged, #1003; first at c3fc5a0, its branch).

- tree (new, preview): a hierarchy that opens one level at a time (sokkel-ui's Tree), specified in
  full as it is.

  `nodes` have `icon`, `openIcon`, `meta`, `children` or `hasChildren`, and `renamable`.
  `selectionMode` is `single`, `multiple` or `none`, with `selected` and `onSelectedChange`.
  `selectionBehavior` is `toggle` with checkboxes, or `replace`, as the hierarchy of an editor
  selects.

  Its other options are `query`, `defaultExpanded`, `openOnChoose` and `cut` (`end` or `middle`),
  and `loadChildren`, `childrenVersion`, `search`, `trails` and `unavailable`. `actions` have a row
  control whose `rename` opens the rename field. There are also `rowToggles`, `onMove`, `canMove`,
  `order`, `onDrop`, `accepts` and `nodeOf`.

  `onRename` renames in place from a double-click, F2 or the row menu. It may refuse a name with a
  reason (at once, from a promise, or as the message of a rejection). The field then stays open in
  the critical edge, with the reason under it. Alt with the arrows moves a row, and `tree.moved`
  tells where. Its words are `tree.*`.

  sokkel-egui is partial (one choice, query, row menu, drag moves). sokkel-tui has none yet (its
  TreeSelect draws a tree in a popup).
- Pin: sokkel-ui at 90b1e89 (merged, #1000; first at 4f38338, its branch).

- scene-canvas (new, preview): a 3D viewport drawn by three.js, the one engine for every 3D scene
  (sokkel-ui's SceneCanvas, in the new scene add-on).

  `objects` are kept in step by id. `selected`, `defaultSelected` and `onSelectedChange` hold the
  selection: a click picks, and a click on nothing clears. `tool`, `space` and `view` each have a
  default and a handler. There are `snap` and `snapSteps`. The app gets `onTransformChange` on every
  frame of a handle drag, and `onTransformCommit` once at its end. There are also `defaultCamera`,
  `playing` with `onFrame`, `grid`, and `frame()` on its ref.

  With the focus, Q, W, E and R pick the tool, F frames the selection, and Esc clears it. The grid,
  ground, selection and handles are in the tokens of the theme. Without WebGL, the part says so in
  place of the scene. Its words are `sceneCanvas.*`.
- viewport-overlay (new, preview): pieces that are pinned to a corner or the middle of an edge of a
  viewport (`placement`). With `bar`, they are drawn as a floating bar, a toolbar with `label` and
  `orientation`.
- axis-gizmo (new, preview): the axes, turned as the camera is. When the reader presses an end, the
  camera looks down it. The name of the view is under the axes. Its options are `view`,
  `defaultView`, `onViewChange`, `orientation`, `hideLabel` and `size`. Its words are `axisGizmo.*`.
- transform-tools (new, preview): select, move, rotate, scale and rect as icon toggles, `value`,
  `defaultValue`, `onValueChange`, `tools`, `orientation`, `size`. Its words are `transformTools.*`.
- transform-space (new, preview): world or local for the handles, `value`, `defaultValue`,
  `onValueChange`, `size`. Its words are `transformSpace.*`.
- The bars follow the scene-canvas around them when they get no value of their own. sokkel-egui and
  sokkel-tui have none of the five yet.
- Pin: sokkel-ui at 38cca37 (merged, #998; first at 588f974, its branch). It also has #1001
  (studio's bottom pane on PaneTabs, no change to the contract).

- pane-tabs: a tab takes `count`, drawn after its label in figures as the count of segmented is
  ("Problems 3"). It also takes `disabled` with a `hint`. Such a tab is in the faint ink and cannot
  be shown. It still gets the focus, so the hint says why in a tooltip ("Not run yet").
- Pin: sokkel-ui at 2554ec7 (merged, #999; first at 9478109, its branch).

- dock-layout (new, preview): the workspace of an editor, with left, right and bottom panes around
  the documents (sokkel-ui's DockLayout). Each pane is a pane-tabs strip of panels. It has `panels`,
  `children`, and the layout, as the value trio or remembered by `id`.

  Panes fold to a strip at their edge. Tabs drag between panes (from the keyboard too). A double
  click maximizes a pane until Escape. Panes resize on resize-handle. Closed panels come back
  through the add menu, and the pane menu does every move.

  On a phone, the side panes fold and open over the documents. Its words are `dockLayout.*`.
  sokkel-egui (to wrap egui_dock) and sokkel-tui have it as drift until they build it.
- pane-tabs: `addMenu` is a menu behind the add button, and `renderTab` is a wrapper for each tab.
- Pin: sokkel-ui at aebf7df (merged, #997; first at 09c63d0, its branch).

- schema-form (new, preview): a form drawn from a JSON Schema (sokkel-ui's SchemaForm). It is
  specified as it is, with what this round adds.

  `layout` is `grid`, the default, or `inline`: the property rows of an inspector, with each nested
  object a component section. The schema picks the built-in widgets. A list of two to four numbers
  of one length is a vector. `format: "color"` is a color (with its alpha by `x-alpha` or an
  eight-digit `pattern`). A bounded number with `x-widget: "slider"` is an editable slider.

  `x-widget: "reference"` with `x-accept` is a reference, which gets its data from `references`,
  `loadReferences` and `renderReferenceIcon`. `x-widget` picks a widget, and the `field` renderer
  comes before all of them. Its words are `schemaForm.*`. sokkel-egui is partial (the grid layout,
  no widgets). sokkel-tui has none yet.
- Pin: sokkel-ui at f1c18e6 (merged, #996; first at e16439e, its branch).

- pane-tabs (new, preview): the tab strip of a pane, in small capitals, for any side of a workspace
  (sokkel-ui's PaneTabs). It has `tabs` with `closable` and `content`, the value trio, `onAdd`,
  `onRemove`, `menu`, `end`, `side` (`left`, `right`, `bottom`) and `size` (`xs`, `sm`, `md`).
  Delete or Backspace closes a closable tab. Its words are `paneTabs.*`. sokkel-egui and sokkel-tui
  have it as drift until they build it.
- side-panel: its tabs are now drawn as pane-tabs (small capitals over a primary line, in place of
  pills on secondary). They have `onAdd`, `onRemove`, `menu` and `closable` tabs. `side` is `right`,
  the default, or `left`. The head keeps room for the shell's toggle only in the shell's panel.
  sokkel-tui changed to partial, and both renderers have the new head as drift.
- top-bar: `center` is for controls that are centered on the bar from 768. Below 768, they are a row
  of their own under the rest. sokkel-tui changed to partial.
- shell: with `railMode` `none`, there is no rail, no drawer and no menu button at any width.
  sokkel-tui changed to partial.
- component-section (new, preview): one component of the thing that an inspector shows (sokkel-ui's
  ComponentSection). Its header is over the rows. The header has the fold chevron, the enable box,
  the icon, the title and the more menu (`menu`, the actions of a tree row).

  The enable box has `enabled`, `defaultEnabled` and `onEnabledChange`. Off mutes the title and dims
  the body. The fold has `open`, `defaultOpen` and `onOpenChange`. Its words are
  `componentSection.menu` and `componentSection.enabled`.
- swatch-picker (new, preview): a choice of one from a few pictures (sokkel-ui's SwatchPicker). It
  is a radio group of image tiles, with a ring on the selected one. It has `value`, `defaultValue`,
  `onValueChange`, `options` (`{ value, label, image }`), `size` (`sm`, `md`, `lg`: tiles at least
  64, 88 or 128 wide), `label` and `disabled`. The basemap gallery of the maps add-on is one, with
  three in a row.
- reference-field (new, preview): points at one object or asset (sokkel-ui's ReferenceField). It has
  the icon and name of the thing, a clear button, and a pick button that opens the search list of
  the async select. It also takes a dropped thing of a kind that it `accept`s.

  Its options are `value`, `defaultValue`, `onValueChange`, `options` or `loadOptions`,
  `renderIcon`, `label`, `disabled` and `invalid`. Its words are `referenceField.*`.
- composer: `context` with `onRemoveContext` is chips over the text, for what the message is about.
  `note` is a short line under the controls. Either opens the inline pill into the box. sokkel-egui
  and sokkel-tui have them as drift (sokkel-tui is now partial). They also have the three new parts
  as drift until they build them.
- Pin: sokkel-ui at e68560f, the frame branch on main with the inspector parts (first at 1137c91,
  their branch). It has the new words of the catalogs for both.

- asset-grid (new, preview): the assets of a project as tiles or a list (sokkel-ui's AssetGrid and
  AssetTile).

  It takes its items. The selection has `selected`, `defaultSelected` and `onSelectedChange`. A
  press selects one tile alone. Cmd (Ctrl) adds one, and Shift selects the run from the anchor in
  the order shown. From the keyboard, the arrows, Shift with them, Space, Enter and Mod+A do this.

  The view is `grid` or `list`, and the list is the list variant of parts/table. Its other options
  are `tileSize`, `onOpen`, `draggable` (kind `asset`, with the asset as its row) and the `toolbar`
  of the bar. Its words are `assetGrid.*`, with the names of the kinds among them. sokkel-egui and
  sokkel-tui have it as drift until they build it.
- tree-select: in multiple choice, Shift with a press, or with ArrowDown and ArrowUp, ticks the run
  from the last row pressed. The run is in the order shown (sokkel-ui's Tree now selects runs). A
  plain press still ticks or unticks one row.
- Pin: sokkel-ui at 7a3da58 (merged; first at 703effb, its branch). It has the new words of the
  catalogs for the asset grid, the rename of the tree and the bar of the log view.
- property-row (new, preview): a compact row of an inspector (sokkel-ui's PropertyRow, in a
  PropertyGroup). The name of a property is in a label column, and its control fills the rest, at
  `size` `xs` or `sm`. The group sets the label columns to one width (`labelWidth`, a step of the
  spacing scale, 24 by default). A bare number field with `scrub` in it makes the label its scrub
  handle.
- vector-field (new, preview): two, three or four numbers in one row (`axes` `xy`, `xyz`, `xyzw`).
  Each is behind a tag in the color of its axis. A sideways drag of the tag scrubs the number, a
  `step` for each pixel, and a tenth of it with Shift. It has `value`, `defaultValue`,
  `onValueChange`, `step`, `precision` and `size`. Its words are `vectorField.x` to `vectorField.w`.
- color-field: `alpha` and `size` (`xs`, `sm`, `md`) are new. With `alpha`, the color is kept as
  `#rrggbbaa`, and the hex has an alpha percent beside it. The swatch is over a checkerboard, and
  the picker has an alpha strip (word `colorPicker.alpha`). sokkel-egui and sokkel-tui are partial
  until they draw both.
- Tokens: `axis-x`, `axis-y`, `axis-z` and `axis-w` are the colors of the axes. In sixteen colors,
  they are red, green, blue and magenta.
- number-field (new, preview): the number field as it is, with `scrub` and `size` (`xs`, `sm`,
  `md`). With `scrub`, a sideways drag on the label changes the number, a `step` for each pixel, and
  a tenth of it with Shift. The number is kept within `min` and `max`.
- slider-field (new, preview): the slider field as it is, with `editable` and `size`. With
  `editable`, the value is a number box that the reader can type in, and `size` is for that box.
  Inline, the row fills the width of its container.
- Pin: sokkel-ui at bb74b32 (merged; first at b15cf83, its branch, over 117d688, main after #995).
  It has the axis tokens, and the words of the catalogs for the vector field and the alpha of the
  color picker.

## 0.39.0

- sokkel-egui follows the one naming and the locale round as of 237b5f8 (its #21). button
  (`ButtonSize::Md`, `Button::square` at every size, so square at lg too) and chip (`ChipSize::Sm`
  and `Md`) are on the one size scale. The day of agenda and the phrases of repeat-field are in the
  catalog's en-US words.

  Responses are named for the contract's callbacks (`value_change`, `select`, `open_change`,
  `zones_change`, `SeriesScopeAnswer::Select`). Their drift on size names and old English is gone.
  chip is built again, and button stays partial (its other gaps).
- sokkel-tui follows the one naming and the locale round as of 248f24e (its #60 and #63). button
  (`ButtonSize::Md`, `Button::square`), chip (`ChipSize::Sm` and `Md`) and description-list
  (`ListSize::Md`) are on the one size scale. The day of agenda, the phrases of repeat-field and
  `setWhen` of secret-field are in the catalog's en-US words.

  The busy spinner of text-field is in its own paint. Event variants are named for the contract's
  callbacks. Their drift is gone. button and description-list are built again, and chip stays
  partial (its menu is the app's).
- filter-chip: sokkel-egui draws the focus paints as of 97bfeb9 (its #17). They are the ring outside
  the chip, the focus, focus+hover and focus+open faces, and the inset ring of the remove (c31).
- Pin: sokkel-ui at 9cb709f, its main after #986 (the locale round). It also has #984 and #985.
- agenda, repeat-field, secret-field: the phrases that these parts formatted now have catalog
  messages (sokkel-ui's locale round). They are `agenda.day`, `repeatField.weekly`, `yearly`,
  `weekday`, `weekdayName`, `describe` and `lastDay`, and `secretField.setWhen`. In `setWhen`, the
  relative time is a node that the message puts in its place.

  A date in their English is written as the messages write it in en-US: "Thursday, December 3",
  "Every year on December 3", "March 3, 2027". `describe` takes the rule worked out, and has a
  sample for each frequency. The rule is its frequency, every so many, the weekdays listed in the
  locale, and the first day with its day of the month. sokkel-egui and sokkel-tui have this as drift
  until they read the messages.
- Pin: sokkel-ui at 15667af, the branch that has it.
- One naming (sokkel-ui's 1.0 rule; breaking): every part names a held state `x`, `defaultX` and
  `onXChange`. A pick is `onSelect(item)`. A selection that the part keeps is `selected` and
  `onSelectedChange`. A close is `onOpenChange(false)`. Sizes are on one scale, `2xs` to `2xl`, with
  `md` the ordinary size.
  - button: the sizes are `xs`, `sm`, `md` (the default, was `default`) and `lg`. The icon sizes
    `icon-xs`, `icon-sm`, `icon` and `icon-lg` became the new `square` option at `xs`, `sm`, `md`
    and `lg` (sizes `square-xs` to `square-lg`). Every part that named the size of a button now uses
    these names.
  - chip: the sizes are `sm` (the default, was `default`) and `md` (was `control`).
  - select and description-list: the sizes are `md` (the default, was `default`) and `sm`.
  - banner: `onDismiss` became `onOpenChange`, called with false. There is a new `open` (true by
    default; false draws nothing).
  - emoji-picker: `onPick` became `onSelect`, and `onClose` became `onOpenChange`.
  - series-scope-dialog: `onChoose` became `onSelect`.
  - picture-zones: `onChange` became `onZonesChange`.
  - composer, message-composer, secret-field, code-editor, select: `onChange` became
    `onValueChange`. The mentions of the composer became `onMentionedChange`. Both composers name
    `composer-core.tsx`, which has the text, sending, mentions and files that they now share.
  - dashboard-panel: its overlay comes from `Loading.tsx`, because `Loaders.tsx` was merged into it.
  - Drift: sokkel-egui (as of c1d312d) and sokkel-tui (as of 0288491) still use the old size names.
    These are `Default` of button and chip (and `Control` of chip), and `Default` of sokkel-tui's
    description list. button and description-list in sokkel-tui, and chip in sokkel-egui, are
    partial until they follow.
- Pin: sokkel-ui at 1dcc070, the branch that has it.

- text-field: busy is no longer only proposed. sokkel-ui's TextField takes `busy`: the value is held
  read only, with a spinner at the end of the control, before the issue mark. Enter and Escape call
  nothing until it is done. The spec gained the `busy` option, the spinner piece (muted-foreground,
  standing on the field) and its layout. It also gained the end padding while both show (64).
  sokkel-ui built it.
- table: where the catalog does not have the word, counts in sokkel-ui's English words follow the
  locale of the app. Its drift is gone, and sokkel-ui is built.
- Pin: sokkel-ui at ce337be, the branch that has both.

  sokkel-tui follows the contract's answer for the camera-wall. sokkel-tui follows the contract's
  answer for the composer. sokkel-tui follows the contract's answer for the chart. sokkel-tui
  follows the contract's answer for the code-editor. sokkel-tui follows the contract's answer for
  the dashboard-panel. sokkel-tui follows the contract's answer for the table.

  sokkel-ui was pinned at a70f093, in place of that PR's branch commit. This is its main after #982
  (the focus ring of the filter chip, the dictation word and the pin catch-up). sokkel-tui's
  follow-ups to C32, C33, C35 to C38 were recorded as drift on table, dashboard panel, code editor,
  chart, composer and camera wall. Stale "not built yet" drift was removed from chip and problem.

  sokkel-tui's composer takes a drop, dictation and the dialog of a video. sokkel-tui's code editor
  selects, matches brackets and finds. sokkel-tui draws the kiosk pattern. sokkel-tui draws the wake
  and facts of the camera wall. sokkel-tui draws bars, gauges, a heatmap, a donut and a funnel.

  sokkel-tui's filter bar follows C31. sokkel-tui's filter chips follow C31. sokkel-tui draws the
  tools of an arranged grid. sokkel-tui draws the date editor and grid view of the table.

  sokkel-egui draws the kiosk pattern. sokkel-egui's filter bar follows its spec. sokkel-egui's
  filter chip follows its spec. sokkel-egui draws the map ruler. sokkel-egui draws map coordinates.
  sokkel-egui draws the map compass.

  sokkel-egui draws the zone layer. sokkel-egui draws the track layer. sokkel-egui draws the link
  layer. sokkel-egui draws the coverage layer. sokkel-egui draws map go-to. sokkel-egui draws map
  follow.

  sokkel-egui draws the call bar. sokkel-egui draws the call stage. sokkel-egui draws the call tile.
- composer: `dictation.refused` now reads "The microphone is not allowed. Allow it to dictate.", as
  sokkel-ui now words it for any renderer (open questions, C37). The id did not change.
- filter-chip: sokkel-ui draws a ring for keyboard focus (open questions, C31). On the face, the
  ring is around the whole chip outside its edge, as the ring of a button. This is now the effect of
  the focus state. On the remove, the same ring is inside the button, its `focus` paint.
- Pin: sokkel-ui at 4cc91c3, which has both.
- kiosk: it has a cells note and a keyboard list, as sokkel-tui's proposal c39 asks (open questions,
  C39).

  The breakpoint is md's 90 columns of the frame's own width. The padding is 2 columns from that
  breakpoint and 1 below it, with a blank row down at regular. The ends of the head wrap onto a
  second row (the clock first). The clock is one row, with no block figures. It is in the statistic
  role (bold) from md, and in the page role below.

  Counters are at least 17 columns, and the aside is 30, 38 or 46 columns. The stage is at least 8
  rows, and the scroller is in the last column. PageUp, PageDown, Home and End scroll the frame, or
  the aside, for every renderer. No paint changes.
- camera-wall: it has a cells note and a keyboard list, as sokkel-tui's proposal c38 asks (open
  questions, C38).

  The asleep picture and its dimming are the app's. The wake is one row in the middle of the
  picture. Under the pointer, it is on the flat hover ground of the tile, because its own hover
  flattens to its rest.

  The wake is a Tab stop whether or not the wall has onFocusChange, with enlarge a stop of its own
  after it. Without onWake, there is the moon alone in terminal-faint. The facts are chips after the
  name, with icons from the app. No paint changes.
- Glyphs: moon (c38). It has no Nerd Font form, because no codicon draws one.
- kiosk: the spec now says that the clock's 500 below 768 is sokkel-ui's font-semibold
  (font-weight-semibold is 500 since the weights became one step lighter). From 768, it is
  text.statistic's own weight. Thus nobody reads it as 600. What is drawn did not change.
- composer: it has a cells note, as sokkel-tui's proposal c37 asks (open questions, C37).

  The drop is a paste of paths, and accept is read by the name. There is no over state or drop
  overlay, and the tip of attach tells about the drop. Dictation is the app's: the microphone, the
  strip with its level in primary, the failure rows, and Escape after that of the mention list.

  A file is one Tab stop, with Delete and Backspace. The row of a video has play, which opens the
  dialog, and the 16:9 body of the dialog is the app's. The row of a recording is the row of a file,
  with no waveform. The new word is player.play, with the video player's own key videoPlayer.play.
- Glyphs: mic and play (c37).
- table: it has a cells note, as sokkel-tui's proposal c32 asks (open questions, C32).

  Cards, stacked or in the grid, are under the bar in the frame. The cards of the grid are at least
  23 columns and have one height. The sort button and its menu are over cards, and in a table
  without heads. The view switch is the table and layout-grid icons alone. The controls of the bar
  are Tab stops in their order. The date editor has its calendar as the popup of the date field.
- dashboard-panel: it has a cells note and a keyboard list, as sokkel-tui's proposal c35 asks (open
  questions, C35). They give the grip, configure, size and remove tools of an arranged grid, and the
  arrows of the grip, with , and . too. They also give the size menu, and the second row of the head
  when it is narrow.
- code-editor: it has a cells note and a keyboard list, as sokkel-tui's proposal c33 asks (open
  questions, C33). They give the selection, the matching bracket and the find bar in cells. They
  also give the selection and clipboard keys, and Enter and Tab in the find bar.

  There are new pieces with resolved paints, so a cell renderer has their opaque forms.
  matchingBracket has its focus wash and ring, and no longer the focus paint of the selection.
  searchField and searchButton are as sokkel-ui's find bar draws them. searchMatch is warning/24,
  and the current match is warning/48. appText.phrases lists CodeMirror's phrases.
- chart: it has a cells note, as sokkel-tui's proposal c36 asks (open questions, C36).

  It gives bars up and along, and a bar that starts inside a cell (reverse video in sixteen colors).
  It gives the shade of a series without color. It gives the waterfall, the gauge, the heatmap, the
  donut and the pie as a bar, and the funnel. It gives the height of each kind, and the kinds that
  are left out. sokkel-ui's BarGauge is read there until its stage-2 spec.

  The hidden state now fades legendItem at disabled-opacity, so a cell renderer has its resolved
  faded.hidden form.
- Color depth: in sixteen colors, the matching bracket is underlined as well as reversed. A search
  match is underlined in warning on the plain ground, and a reversed mark on a reversed line is
  drawn plain. Without color, each series of a chart takes a shade by its order.
- Glyphs: table, layout-grid (c32), stretch-horizontal (c35), bar-levels, shades and swatch-hollow
  (c36). Cell rules and principle 17: some specs give a move to the plain arrows on a focused
  handle. Such a move keeps the arrows, and has , and . too.
- filter-chip, filter-bar: new parts, stable, as sokkel-ui's FilterChip and FilterBar draw them.
  Each has its cells note, as sokkel-tui's proposal c31 asks (open questions, C31).

  The unset and set looks of the chip are variants. Thus the set edge (primary/40 over accent) and
  the wash of the face have opaque forms. Add and Clear all are in muted-foreground, as the bar's
  own paints. In cells, the fields menu and the editor of a filter read as dropdown menus, with a
  search row past eight rows. sokkel-ui is built. sokkel-egui and sokkel-tui are partial, and their
  drift was recorded.
- Glyphs: list-filter (c31).
- track-roster: its bar names parts/filter-bar. sokkel-tui's filter-menu drift moved there.
- track-roster: sokkel-tui draws its filter bar (08d710e, proposal c31). The menus have no search
  yet.
- board-item-panel: sokkel-egui draws it (e774c88). Two drift entries record where it differs.
- table: sokkel-tui follows C30 (b410be2): the place and inks of the grip, and the Columns button as
  columns-3 and a Tab stop of its own. A column that cannot be hidden is ticked in muted-foreground.
- table: it has a cells note, as sokkel-tui's proposal c30 asks (open questions, C30).

  The row grip is two columns before the first cell and before the title line of a card. The Columns
  button is the columns-3 icon alone and a Tab stop of its own. Its menu is read as a dropdown menu,
  where , and . move a column. There is no columns menu over stacked cards.

  Its sokkel-tui drift is the place and held ink of the grip, and the face of the button and how the
  reader reaches it. It is also a column that does not hide.
- Glyphs: columns-3 (c30). Cell rules and principle 17: the move buttons of a menu row are , and .
  too.
- letter: sokkel-egui draws it (8cfcd03), with no drift.
- table: sokkel-tui reorders rows on , and . (C29), opens a cell on F2 and draws the columns menu
  (9d7f886, proposal c30). The date editor and the grid view remain.
- rail: sokkel-tui follows C29 (5341188): it reorders on , and . and has its foot items. No drift is
  left.
- agenda: sokkel-egui draws it (7f715f8), with no drift.
- rail: it has a cells note, as sokkel-tui's proposal c29 asks (open questions, C29). A strip
  without labels has the collapsed width (7 columns), and a labeled strip has 9. The note has the
  compact face of the account. The items of the foot are stacked up from the foot row, and the link
  home is the first stop. Its sokkel-tui drift is reordering, and a foot of more than the account.
- Cell rules and principle 17: a move that a spec gives to Alt with an arrow is `,` and `.` in a
  terminal (c29). The nudge of the clip timeline is the same (C27). The reordering of the rail and
  of the table use them.
- rail: sokkel-tui draws the strip without labels, the compact face of the account and the link home
  (60ed0dc, proposal c29). Reordering is its one gap.
- run-timeline: sokkel-tui draws all of it (1b687af). The legend wraps, and timeZone is read by
  name.
- series-scope-dialog: sokkel-egui draws it (eb82f0a), with no drift.
- picture-zones, playback-timeline, run-timeline: sokkel-tui follows C28 (8de9263): the fill and
  edge of each tone, the larger step, and the line glyphs. picture-zones and playback-timeline have
  no drift left.
- repeat-field: sokkel-egui draws it (e5f7b5b). Three drift entries record where it differs.
- picture-zones: it has a cells note, as sokkel-tui's proposal c28 asks (open questions, C28).
  Outlines go in steps through cells, and a cell is the least step of the arrow. The larger step is
  on Shift with an arrow, where the terminal reports it, and on PageUp, PageDown, Home and End. A
  press on the cell of the last point finishes.

  Each tone (primary, warning, critical) is a variant. Its paints resolve its fill at rest and
  picked (`picture-zones.<tone>.rest.container`, `.selected.container`), in place of
  `picture-zones.base.rest.region`. Its sokkel-tui drift says where sokkel-tui differs from the
  note.
- Glyphs: line-rising and line-falling (c28). Cell rules and principle 17: a larger step on Shift
  with an arrow is also PageUp and PageDown. For a point that moves both ways, Home and End move it
  across.
- clip-timeline: sokkel-tui follows its cells note (ad6784e). Its four drift entries are gone.
- picture-zones: sokkel-tui draws it (ba9edff) as its proposal c28 reads it in cells. Three drift
  entries record the region fill, the step of the arrow and the crosshair pointer.
- clip-timeline: it has a cells note, as sokkel-tui's proposal c27 asks (open questions, C27).

  Narrow is by the timeline's own width (76 columns). tickRoom is the width of the timecode and two.
  The waveform is in spark-levels. `,` and `.` are the nudge, and PageDown and PageUp move a second.
  Ripple is only with Shift. The playhead keeps the letter of a label in primary.

  Its paints resolve the waveform of each color (`clip-timeline.<color>.rest.waveform`, its solid
  ink) and its faded forms (`states.faded` fades the color's own paint). `check.py` takes
  `container` as the piece of an effect in a part with variants. Its sokkel-tui drift says where
  sokkel-tui differs from the note.
- Glyphs: the film, audio-lines, type, volume-2, volume-x, lock and lock-open icons with their
  codicons. Also playhead-knob, dashed-across and dashed-down, and the box's teeTop, teeBottom and
  cross (c27).
- clip-timeline: sokkel-tui draws it (cda703e) as its proposal c27 reads it in cells. Four drift
  entries record what a terminal cannot show yet.
- playback-timeline: sokkel-egui draws it (2a1cd53). Its drift is the time zone, which it reads as
  an offset.
- track-roster: sokkel-egui draws it (27a4934). Four drift entries record where it differs.
- shell: as of 9c46e67, sokkel-tui draws the panel toggle from panel-right in glyphs.json, and reads
  cells.breakpoints.xl. Its panel toggle glyph drift is gone.
- Glyphs: panel-right is the panel toggle of the shell (lucide PanelRight;
  nf-cod-layout_sidebar_right, ◨, ASCII ]), as sokkel-tui's proposal c25 asks (open questions, C25
  and C26).
- Breakpoints: xl is 1280 px (sokkel-ui's Shell asks (min-width: 80rem)). From xl, the rail keeps
  its width beside an open side panel. The value has no token until the tokens have breakpoint-xl.
  `cells.breakpoints.xl` is 150 columns, read down as md and lg are (c26). `check.py` takes a
  breakpoint that gives its px where it has no token, and makes sure that the columns rise with the
  px.
- shell: its cells note says xl, the panel toggle (`cells.pieces.panelToggle`, three columns that
  draw panel-right) and the strip of the panel below md. That strip is `cells.pieces.panelStrip`, a
  rule row and the tabs under the status line. It is in the paints of side-panel by reference
  (`side-panel.base.rest.panel`, `side-panel.base.<state>.tab`), as in sokkel-ui's PanelTabStrip
  (c26). The panel toggle glyph drift stays until sokkel-tui reads panel-right.
- track-card: sokkel-egui built it as of 9ef4ec4 (`TrackCard`). Its drift was recorded: a painted
  thumbnail, the detail as text, and the hover wash only over the cover of the card.
- shell: sokkel-tui built it as of 2236436. It has the strip of the panel below md. From lg up to
  xl, the rail is narrowed to its icons while the panel is open. sokkel-tui's proposal c26 asks for
  cells.breakpoints.xl, and for the cells and paints of the strip.
- shell, side-panel: sokkel-tui draws the panel toggle, and the head of the side panel level with
  the top bar, as of e8bdfc9. side-panel is built. The shell stays partial (the strip of the panel
  and the narrowed rail). The glyph of the toggle and the sheet were recorded as drift.
- track-glyph, task-card: sokkel-egui built TrackGlyph as of 137b0f5. The line ends of the task card
  take one, so its line glyphs drift is gone.
- task-card, repeated-group: sokkel-tui built them as of 876c158 (the state as a status chip, with
  pending's chip recorded as drift) and 10fea67 (the drag grip).
- task-card: sokkel-egui built it as of 7b1be9c (`TaskCard`). Its drift was recorded: Lucide icons
  in place of track glyphs, times as milliseconds, and facts that a screen reader does not reach
  yet.
- departure-board: sokkel-egui built it as of f03adfa (`DepartureBoard`). Its drift was recorded:
  digits in tabular slots, one name for each row, and the line badge without a node of its own.
- status-wall, service-notice: sokkel-egui built them as of fbe73ef (`StatusWall`, `StatusTile`,
  `ServiceNotice`).
- freshness, alert-ticker: sokkel-egui built them as of e5bcd38 (`Freshness`, `AlertTicker`). Its
  drift was recorded: there is no shared clock, the tooltip time is UTC en-US, and reduced motion
  comes only from the app's Motion setting.
- camera-wall, detection-gallery, detection-timeline: sokkel-tui as of d7948e8 draws both hover
  washes (the wall's over terminal, as #245 put it). detection-gallery is now built.
- camera-wall: the tile now stands on terminal (`standsOn.tile`), its own ground. sokkel-ui draws
  the hover wash and the inset focus ring on the press button of the tile, over the tile's
  `bg-terminal`.

  The flat form of its hover (`base.hover.tile`, terminal-foreground at 5 percent) is now laid over
  terminal. It is a step lighter than the tile in light and dark. Before, it was laid over
  background, and was near-white on a dark tile in light. The flat form of the focus ring moved over
  terminal with it.

  The cells note of the tile draws the hover wash on that flat ground. The hover wash of
  detection-gallery is correct as it is: its tile has no ground and sits on the page.
- detection-timeline: in cells, a span is drawn at its full-strength form, its hover form. This is
  the same at rest and under the pointer. It is never at 85 percent over the lane, which is
  translucent and cannot be resolved. The owner decided this on C10's first point (open questions,
  C10). C10 is done.
- composer, message-composer: Home and End go to the first and last person in the open mention list,
  as in every list of choices. The owner decided this on sokkel-tui's proposal c16, item 9 (open
  questions, C16 item 9).

  The `cells` of the mention list (`parts/composer`, `cells.pieces.mentionList`) are as sokkel-tui
  reads it. It is a popup in the paints of the dropdown menu over the line of the caret, 30 columns,
  at most 15 rows. Each person has a row with the name, the detail and `@handle`, and the selected
  row is on accent. It has the empty and searching words.

  The cells of message-composer point to it. For now, sokkel-ui leaves Home and End to the caret.
- Health states: `error` keeps the color of critical. Its words make it different from `fail`, until
  an app asks for something else. The owner decided this (open questions, C4 to C7).
- detail-pane: sokkel-egui built it as of 89cbb0d (`DetailPane`, `DetailSection`). side-panel: the
  heading row of its panel section is 28 tall with actions. Only the rule under the last section is
  left.
- message-composer: sokkel-tui built it as of 50f5be4, with the markdown preview. What it does not
  draw (the over state, the mark of a held file) is as the cells note says.
- rail: `labels` (default true) is new on the strip. With `false`, the strip has the size of the
  collapsed rail (57 wide, a 32 tile). Each entry is an icon entry with its label in the tooltip,
  and the flyout and group rules are those of the collapsed rail. The strip keeps its foot and the
  link home of its tile. sokkel-ui builds it, and sokkel-egui and sokkel-tui do not yet.
- rail: `stripAccount` is the compact face of the account in the foot of a strip, with or without
  labels. It is the avatar alone on a `density.control-lg` tile (`density.control` without labels).
  Its name is in the tooltip, and its menu is beside the strip. hover and open are on `hover`.
  sokkel-ui builds it, and sokkel-egui and sokkel-tui do not yet.
- detection-overlay, video-follow: sokkel-tui as of 31a6c59 draws the stepped-back form, selected
  wash and lost crosshair of a track color in the forms of primary, as C10 decides. The C10 gap is
  gone from both records.
- detection-overlay, video-follow: in cells, the stepped-back form and selected wash of a track
  color are those of primary. The owner decided this on C10's second point (open questions, C10). A
  mark of any affiliation steps back to primary's faded steppedBack form. The inner cells of a
  selected mark take primary's selected flat ground. The crosshair of a lost follow takes primary's
  stepped-back form. The span's 85 percent over the lane stays open.
- composer, message-composer: sokkel-tui as of 2f7ea4b draws the mention list. Its proposal c16,
  item 9, asks for a `cells` note on `mentionList` and settles Home and End on it.
- emoji-picker: sokkel-egui as of 5c4599d: the group heads stick as the grid scrolls, and the
  popover form is built (`EmojiPickerPopover`). The emoji sequences and its height are left.
- Video parts: sokkel-tui as of ec843a9 draws all six as C10 reads them. detection-timeline,
  camera-control, detection-overlay and video-follow are built (the forms that C10 left unresolved
  are drawn at full strength). camera-wall is partial (the asleep wake, the facts, the hover wash),
  and detection-gallery is partial (the hover wash). Finding: the flat form of camera-wall's
  `base.hover.tile` is resolved over background, not terminal.
- renderers.py is new. `.github/workflows/renderers.yaml` runs it each day, on main and on a pull
  request. It fails if a part or pattern is recorded missing for a renderer whose code has its
  symbol. The symbol is the id in PascalCase, or the name that `scripts/renderer-symbols.json`
  gives. A part or pattern recorded built or partial with no symbol is a warning. A pull request
  fails only on the parts that it changes.
- Cells: the owner decided proposal c10 (open questions, C10). A picture is the app's: a renderer
  that cannot draw it leaves the cells of the picture to the app and draws the rest.
  `cells.pxPerRow` (16.8) is beside `pxPerColumn`. A 16:9 picture w columns wide is round(w * 9 / 32)
  rows, and a square is round(w / 2). Where the terminal reports no key release, a held control
  stops 500 ms after the last press. This is in principle 21 and `index.json`'s cell rules, and
  `check.py` holds both lengths.
- detection-timeline, camera-control, detection-overlay, video-follow, camera-wall and
  detection-gallery: each says how it is drawn in cells, from sokkel-tui's reading (c10). sokkel-tui
  has not drawn them yet. A renderer in cells may leave out the trail of detection-overlay.
- detection-overlay: the `steppedBack` state is the rest of the marks while one is selected, with
  the mark at 45 percent. Thus the faded form of the mark over terminal resolves.
- camera-wall: the state and fact chips and the wake stand on terminal, with their opaque forms laid
  over it. detection-gallery: the confidence is painted (terminal/75, terminal-foreground, text.2xs
  450, radius-mini) on terminal. sokkel-ui's parts test finds the piece when it moves its pin.
- Glyphs: arrow-left, arrow-right, house, zoom-in, zoom-out, crosshair, scan-eye, maximize-2 and
  minimize-2, with their Nerd Font codicons. Also the four diagonals of the camera pad and
  video-off, which no codicon draws, and the heavy box for a selected outline.
- Not resolved yet (open questions, C10): the span's 85 percent over the lane, and each track
  color's forms (the paints carry them for primary).

- shell: sokkel-tui as of ab44f08: its account menu keeps principle 9 (no Light and Dark of its own;
  9d2862c). Below md, the drawer opens by keys and keeps Tab inside it, with the account a stop
  (7d37124, ab44f08). Only the panel toggle is left.
- top-bar: sokkel-egui as of 7313257: the button of the palette has the keyboard focus look of the
  frame (d888007). Below 768, the search field yields to it (7313257). Both drift entries are gone.
- Patterns: sokkel-tui as of f137bfe.

  shell is partial. It is on its runtime, with words by message id and the status vocabulary. It
  does not have principle 9 yet (its account menu offers Light and Dark) or the panel toggle. prompt
  is partial: a secret has no reveal, because it is a masked text field. kiosk is missing: there are
  full screen and the status wall, but not this frame.
- message-composer: sokkel-tui is partial as of f137bfe, not built. Its plan lists the mention list
  and the markdown preview as not drawn yet.
- tooltip: the box now stands 6 from its trigger (`sideOffset`, `layout.gap`), up from 4, so that
  the 10 arrow clears the trigger. The owner decided this (open questions). sokkel-egui has drawn 6
  since c82bd69 and follows, and its drift entry for the gap is gone. sokkel-tui shows a tooltip in
  the status line and has no gap in cells. sokkel-ui draws it so as of de9aaf0, which the contract
  now pins.
- Cells: a pulse is drawn still, as with reduced motion, and never changes in steps between inks. A
  part that is drawn so is built. The owner decided this on proposal c15's reading (open questions,
  C15): principle 21 and `index.json`'s cell rules. alert-ticker, freshness, status-wall and
  server-menu stay built in sokkel-tui, and their notes cite the rule.
- Renderers: the state of sokkel-egui as of ebf2a56 was read from its code, plan and parity docs.
  This was for every part and pattern whose record was older (except rail and top-bar).

  clip-timeline is built (4686236, c9d6add) and status-line is built (dfb6079 fixed its drift).
  chart, composer, dashboard-panel and secret-field are drawn, partial.

  The 27 partial parts stay partial, and their drift was read again. These fixed entries were
  removed: button's secondary hover, page-header's lines and count, page-state's code chip and retry
  icon, and section's insets. Also the dialogs' widths, edges, shadows and footers, the menus' rows
  and popups, yes-no-field's issues, text-field's mono, and the shell's panel toggle.

  The rest got a new date, and new gaps were recorded. 28 parts and kiosk stay missing, as of
  ebf2a56.
- verify-colors draws a part with `scheme: dark` (call-stage) under the dark class in both schemes,
  as the resolver resolves it. Thus its light-scheme paints are compared with what they are.
- Renderers: the state of sokkel-tui as of f137bfe (v0.15.0) was read from its plan and proposals
  c11 to c17.

  Of the parts that said missing, 35 are built: alert-ticker, api-link, badge, board-item-panel,
  call-bar, choice-list, color-field, computed-field, date-field, description-list, emoji-picker,
  freshness, group-label, issue-count, item-card, json-tree, letter, the five map controls,
  period-picker, playback-timeline, reaction-bar, server-menu, stat, status-wall, time-field, tour,
  track-card, track-glyph, tree-select, unfoldable and yes-no-field.

  12 are partial: chip, composer, coverage-layer, link-layer, problem, repeated-group, run-timeline,
  sortable-grid, task-card, track-layer, track-roster and zone-layer. The six video parts,
  clip-timeline and picture-zones stay missing.

  banner, command-palette, detail-pane, dropdown-menu and secret-field are built (c14). chart,
  dashboard-panel, side-panel and table stay partial, and each note names what is not drawn. Stale
  sokkel-tui drift entries are gone from the parts that it builds.
- top-bar: sokkel-egui as of ebf2a56 draws the end in the contract's order since dfb6079 (the
  actions last, 6 apart, with the palette's button 12 before them). Its chevrons are 14 and its
  crumbs 4 apart. It has linked and code crumbs and the phone layout (1f7fa7f). Those drift entries
  are gone.

  Still drift: `trailEnds: ancestor` and the back chevron, the ring of the palette's button on any
  focus, and the search field that is drawn below 768. Open questions: egui follows the decided
  order.
- Renderers: sokkel-tui v0.15.0 (f137bfe) builds contract 0.38.12 with the legibility wording of
  #222. It has sixteen colors by the source token of each paint, faintWash, reverse, and dim faint
  block fills. Words in a hue on the plain ground fall back to the foreground of the terminal. Quiet
  words and marks keep their index.
- Renderers: sokkel-egui (ebf2a56) builds contract 0.38.12. command-palette, message-composer and
  line-badge are built. code-editor is built, with keys, languageWords, yamlVersion and
  resolveSchema (no meta-schema for the 2020-12 dialect). It has rail's pressed look, strip, flyout,
  resizing and reordering, and markdown-view's `line`.
- colorDepth.ansi16.legibility: words in ansi-bright-black (muted-foreground, faint) keep their
  index on the terminal's own ground. Only words in a hue fall back to the foreground of the
  terminal. Thus quiet text stays quiet in a light terminal.
## 0.38.12

- colorDepth.ansi16 (c24): `paints` names every color token, and check.py fails one that is left
  out. Among them are the charts, the code colors, `invalid-ring`, the map and track colors, and the
  sidebar, table-head and page-foot tokens.

  `faintWash`: a ground under half its token takes `default` at rest, and reverse video where it
  tells a state. A mark on a run of text draws in reverse video. `reverse`: a reverse ground draws
  in reverse video only where it differs from the rest ground of the piece. Thus a resting secondary
  button or chip stays plain.
- colorDepth.ansi16, c24 settled with sokkel-tui: a toned state (toneCritical, warning, down) is the
  piece at rest in its tone, and stays plain. `reverse` lists the states that a reader acts in. An
  ink or an edge on a `reverse` token takes `default`. code-editor's lineMark draws in reverse video
  with the text marks. A faint block fill takes ansi-bright-black.
- colorDepth.ansi16.legibility: words on the terminal's own ground are read against the background
  of the theme. Under 3:1, they take the foreground of the terminal. Marks (glyphs, edges, block
  fills) keep their index, so a tone at rest stays shown (c24, light schemes).
- Renderers: sokkel-tui v0.14.2 (87a5672) builds contract 0.38.11. In sixteen colors, a selected
  table row goes by the source of its paint and draws in reverse video.
- Renderers: sokkel-tui v0.14.1 (2e82af6) builds contract 0.38.11. A route change leaves the focus
  where the new page put it. If the page did not put it anywhere, the route change moves it to the
  first stop of the page.

## 0.38.11

- shell: a route change leaves the focus where a part of the new page put it, as markdown-view
  opened at a `line` does. It then does not move the focus to the heading of the page.
- Renderers: sokkel-tui v0.14.0 (0b43cef) builds contract 0.38.10. It has markdown-view `line`, and
  the run timeline and map layers cite `stateWash` and `mapWash` (c23 settled).

## 0.38.10

- colorDepth.ansi16: `stateWash` says that a reverse wash is left out under marks that show a state,
  and that an edge shows the choice. `mapWash` says that a map layer lays no ground over the map.
  run-timeline, zone-layer, coverage-layer and track-layer say so in their cells notes (c23).
- markdown-view: `line` opens the text at a line of its source. The block written there is scrolled
  into view, marked on `warning/10` (the `reached` piece), and gets the focus. A tree has the lines
  in the `position` of its nodes.
- Renderers: sokkel-tui v0.13.1 builds contract 0.38.9 (262e8cf).
- Renderers: sokkel-tui v0.13.2 (93baacb) is still on contract 0.38.9. It takes the middle dot of
  the map from glyphs.json. The sixteen-color answers of four parts were removed, and
  `colorDepth.ansi16.legibility` replaced them.
- Renderers: the command palette rows of sokkel-egui have code and meta (098a4d1). Its code editor
  is listed (00f78b4), and Escape then Tab leaves it. Two-line palette rows are not built.

## 0.38.9

- Renderers: sokkel-tui v0.13.0 builds contract 0.38.8 (e960423): the entryIcon of rail, and the
  leave word of the code editor in the status line.
- code-editor: in variant line, Tab and Shift+Tab move the focus as from a field, and there is no
  leave hint. The other variants indent (the terminal's reading).

## 0.38.8

- code-editor: words.leave (codeEditor.leave) is new. A screen reader reads it on the text of an
  editable editor: Tab indents, and Escape then Tab moves on.
- Renderers: in sokkel-egui, the command palette rows and group titles are sized from the tokens.
  The rule between groups is there only while nothing is typed.

## 0.38.7

- Renderers: sokkel-tui v0.12.0 builds contract 0.38.6 (44e535d): the rail's pressed state.
- rail: entryIcon, the icon of an expanded entry, is now a piece of its own. It is in the ink of the
  row, and in sidebar-primary while pressed. Before, a note said this, and now a field does (the
  terminal's c22).
- Renderers: sokkel-tui v0.11.0 builds contract 0.38.5 (c927669): the sixteen-color legibility rule,
  app colors, and the line badge, departure board and service notice in cells.

## 0.38.6

- rail: a pressed press entry (onSelect, active) now has its own state, pressed: the accent on its
  icon alone and no wash. Thus it never reads as a second place shown. active is for the place
  alone.
- Renderers: sokkel-egui meets contract 0.38.4. The section list of its settings dialog is sized
  from the text roles (425190c).

## 0.38.5

- Sixteen colors (c18): after a frame is drawn, an ink under 3:1 on its ground changes. It takes the
  one of the terminal's own two colors that reads farther from the ground. Block glyphs and inks on
  ansi-black are kept. An app's own color (the color of a line) has no index, and draws a ground in
  reverse video.
- line-badge: it has the least widths 28, 36 and 56 (minWidth, new in a size), semibold at every
  size, and its cells.
- departure-board, service-notice: they have cells, as the terminal reads them (c19).
- Glyphs: middle-dot, replacement-bus and arrow-up-right.

## 0.38.4

- Sixteen colors: inside a dark-scheme part, a `default` paint takes the index of terminal for a
  ground, and that of terminal-foreground for an ink. Thus the call bar stays dark in a light
  terminal. An ink on ansi-black keeps its index, whatever a legibility pass measures against the
  gray of the theme.
- call-tile: in sixteen colors, the ground of a variant takes no index. The tile stands on the
  ground of the stage, and only the initials have the color.
- command-palette: under fuzzy matching, the groups are now in the order of their best command too,
  as under terms and an app's score. Each group lists its best first.
- Renderers: sokkel-egui meets 0.38.2 for every part that it draws (88cc214). The facts of the
  status line are left out whole. The rail unfolds a parent that the active entry reaches. The
  camera wall has the asleep state, facts and controls (with no poster: an asleep tile dims the
  app's picture). The markdown view has mentions.
- Renderers: the rail and command palette of sokkel-egui (5a45415) close every drift except what is
  not built yet. For the rail, these are the inset, corners, collapsed groups, focus and tooltip.
  For the palette, these are the ends, rows, search icon, empty, edge, list and matching.

## 0.38.3

- Sixteen colors: terminal takes ansi-black, and terminal-foreground takes ansi-white. Thus the call
  stage stays dark in a light terminal.
- Cells: an inset focus ring is a box in the color of the ring, round the outermost cells of the
  piece. A region that scrolls and gets the focus draws it so.
- Call tile: its grounds are now variants, resolved for each color. A tile without a color is plain.
  The key of the plain tile is now call-tile.plain.rest.container, no longer base. The speaking ring
  is in cells.
- Markdown view: the mention that names the reader is now a piece of its own, mentionMe, on
  warning/20 in foreground.
- Message composer, agenda, repeat field and series scope dialog: the specs say how each lays out in
  cells. In a terminal, a drop is a paste of paths. The All day of the agenda is the word of the
  calendar.
- Repeat field: the end of the rule is now in catalog words of its own (endsCount, endsUntil over
  lastDay, withEnd). describe gives the rule without its end.
- Series scope dialog: Enter on the choices confirms a change. A delete needs a press on Delete.
- Renderers: sokkel-egui (f75a8a6) built the meter, rating, tags field, color field, notification
  inbox, tour, detection overlay, video follow, camera wall, detection timeline, detection gallery,
  picture zones and camera control. It built the emoji picker and reaction bar without emoji
  sequences (no skin tones or flags), and the tables of the markdown view.

## 0.38.2

- Call stage: it has the dark scheme in either scheme, as a field that the resolver reads (scheme
  dark). Thus its paints resolve in dark under both, and a renderer draws its tiles and bar with the
  paints of dark.

  The least width of a column is now a size (160). The bar keeps its own height, and 12 under the
  last row, not 80. Its corners are square in cells, which round only an edge. A filled stage gets
  the focus, and the keys scroll it (words.label, callStage.label).
- Schema: a part may have a scheme (scheme). Its paints resolve in that scheme under both schemes.
- Message composer: attach is new, with files and onFilesChange. add opens the file picker. Files
  that are picked, pasted or dropped on the composer are held as an attachment list between the text
  and the row. Send then gives them to onSend, which now gets them. Send is open with files alone.
  Files that are dragged over the box draw a ring on its edge.
- Call tile: color is the ground of the tile in the kind color of the person at 25 percent. speaking
  is a ring 3 wide in good inside its edge (words.speaking, callTile.speaking).
- Markdown view: mentions is new. Each @handle of the given people is drawn as a chip on primary/12,
  and the reader's own on warning/20. With onOpen, the chip is a button.
- Rail: after the rail is drawn, a parent unfolds when the active entry moves to it or into it. A
  parent that is itself the active entry starts unfolded.
- Agenda, repeat field and series scope dialog, new in preview. The agenda shows the events of
  several days as one list, under heads that stay at the top. The repeat field gives how an event
  repeats: a ready rule named from its first day, or a custom one, with its end and the rule in
  words under it. The series scope dialog asks what a change to a repeating event is for: this
  event, this and the following ones, or all of them.

## 0.38.1

- Call stage, new in preview: the tiles of a call, in two, three or four columns by how many are on
  the call. They are on its dark ground, with the dark scheme in either scheme. The call bar floats
  over its foot.
- Status line: a fact with no room left is now left out whole, from the end. Before, the last fact
  was cut at the edge of the strip.

## 0.38.0

- Breaking: the states of the camera wall gained asleep, so a renderer or app that names every state
  must name it too.
- Line badge, departure board and service notice, new in preview. The line badge shows the code of a
  transit line in its color (a hue of the theme, or the line's own color and ink). The departure
  board shows the departures of a station under a head with the clock, with their times, lines,
  statuses, tracks and stops. The service notice tells about an incident, work in progress or
  planned work, and unfolds into the lines and stations that it may touch.
- Camera wall: the facts of each camera (its battery, signal, how far behind live) are chips at the
  foot of its tile. The asleep state is new. A camera that rests its battery shows its last picture
  under a button that wakes it (onWake, words.asleep and words.wake).
- Camera wall: a player in the picture of a tile leaves out its own controls, because the tile gives
  the name and state of the feed itself.

## 0.37.7

- The contract did not change. sokkel-ui's tour draws a step without a target in the middle of the
  page, as the spec of the tour already says. Its examples gained the camera watch.

## 0.37.6

- Meter, rating, tags field and notification inbox: sokkel-tui builds them (as of e14b359). Each
  spec says how the part is drawn in cells, from sokkel-tui's reading.
- Glyphs: the star, bell and bell-off icons, with their Nerd Font codicons, and the star-empty glyph.
- Tags field: the frame has paints for refused (critical/80 edge) and disabled (disabled-opacity).
  The option piece is new: a suggestion is on the hover ground while it is marked or the pointer is
  over it, with the hover and marked states. The suggestions and their options stand on popover.
  `full` is a plural: Up to 1 tag. A warning issue paints nothing on the frame, and the issue mark
  shows it.
- Chip: also stands on field, as in a tags field.
- Notification inbox: a notice stands on popover. When the reader presses a notice, the inbox stays
  open.
- Chip: the remove button is drawn in the ink of the chip (`inherit`).

  Paints: in a part with variants, a piece whose ink is `inherit` also has a key for each variant
  (`chip.good.rest.remove`). It is laid over that variant at rest and in each state that it paints
  (`chip.good.selected+hover.remove`). `solid` (and `solidOn`) has its own opacity folded in. Thus a
  renderer that cannot blend draws the remove button in each tone. No paint that was already
  resolved changes, except the base keys of the remove, which gained the ink.

## 0.37.5

- Every part in preview is now stable, with its sizes and paints checked against sokkel-ui.

  These are the map compass, coordinates, follow, go-to and ruler. They are the track, coverage,
  link and zone layers, the freshness dot, and the track glyph, card and roster. They are the
  playback timeline, task card, message composer, status wall and alert ticker.

  They are also the detection overlay, video follow, camera wall, detection timeline, detection
  gallery, picture zones and camera control. They are also the color field, tags field, meter,
  rating, tour and notification inbox.
- Medium text is 450, as sokkel-ui draws it.

  This is the tag of the detection overlay, the name of the video follow, and the state and name of
  the camera wall. It is also the name of the picture zones, the Alerts lane of the detection
  timeline and the confidence of the detection gallery. It is also the critical value of the meter
  and the unread title of the notification inbox.

  The name of the detection gallery is text.badge, and the label of the meter is text.action.
- Focus: the color field, rating, notification inbox, detection overlay, camera wall, detection
  gallery, picture zones and camera control draw a ring on a focused control. The ring is in ring/50
  at the width of the focus ring.
- Tour: the spotlight has a ring 2 wide in primary (it was an edge). Detection timeline: the gap of
  the container is 12 across, between the name of a lane and its track, and the lanes are 4 apart
  down. Video follow: the banner pads 8 at its start and 2 at its end.

## 0.37.4

- Markdown view: measureAlign (start, center) is new. When it is centered, the prose stands in a
  reading column in the middle of the pane. A table grows past the column to the width of the pane.
  Code in a table cell stays on one line.

## 0.37.3

- The contract did not change. sokkel-ui's shell gives the focus to the heading of a new page
  without scrolling to it. No part spec covers this.

## 0.37.2

- Detection overlay: new, in preview. It draws, over the picture, what a finder sees in a video.
  Each detection has a box, corner brackets or a marker with its tag, in the track color of its
  affiliation. It moves with the video, and can have a trail. When one is selected, the rest step
  back.
- Video follow: new, in preview. It keeps the view of a video on one detection, and zooms in on the
  part of the picture around it. A banner says what is followed, or that it is lost, and stops the
  follow.
- Camera wall: new, in preview. Cameras are side by side, each with its name, state, detection count
  and an alert ring. The focused one is first and two tiles across.
- Detection timeline: new, in preview. It shows where things were seen over a video. Alerts are on a
  lane of their own, and each label has a lane. It has a playhead, and a press seeks.
- Detection gallery: new, in preview. Each sighting is a tile cropped from its frame around what was
  found. The tile has its confidence, label, place and time, a preview on hover and an alert ring.
- Picture zones: new, in preview. They are regions and tripwire lines over a picture. The reader
  picks them with a press, reshapes them by their corners and draws new ones point by point.
- Camera control: new, in preview. It has a pan, tilt and zoom pad that acts while it is held, a
  home button, and the presets of the camera.
- Color field: new, in preview. The reader types a color as hex or rgb(), or picks it from an area
  of saturation and brightness, a hue strip and swatches. It is kept as #rrggbb.
- Tags field: new, in preview. It holds several short values as chips in one field. Enter or a comma
  adds a value. It has suggestions and a max, and refuses duplicates.
- Meter: new, in preview. It shows how much of something there is on a scale. Its bar is good,
  warning or critical against its bounds.
- Rating: new, in preview. It is a rating in stars. The reader selects it as a radio group, or it is
  shown filled to a fraction.
- Tour: new, in preview. It is a guided tour of a page, one step at a time. Each step is beside the
  part that it is about, which is cut out of a dimmed page.
- Notification inbox: new, in preview. A bell shows the count of the unread notices and opens the
  list of notices, with Mark all as read.
- Rail: an entry with onSelect in place of href is a press. It is a button with the face of the
  entry, pressed while active, and it changes no address.
- Shell: paletteWidth (sm, md, lg) passes a width to its command palette, sm by default.

## 0.37.1

- The contract did not change. sokkel-ui's Tree fades the words of a row under its actions button
  with one mask rule, and its size budgets hold the parts of 0.37.0. No part spec covers this.

## 0.37.0

- Markdown tree: `\[...\]` is display math only on lines of its own. Inside a sentence, `\[` and
  `\]` are now escaped brackets and read as words, where they read as inline math before (fixture
  `math-brackets`). `\(...\)` stays inline math.
- Chip: a menu item may have `href` in place of `onSelect`. The item is then a link in the menu (an
  anchor, so a modified or middle click opens it in a new tab).

## 0.36.0

- Rail: with `trafficLights`, the expanded head holds only its end control beside the buttons of the
  window. The mark and the name stand in a row just below it, at the full width of the rail. The
  mark of the collapsed rail already stood there. A long name is no longer cut there.

## 0.35.0

- The contract did not change. sokkel-ui's `styles.css` leaves out the primitives that no part
  draws. Its EditPreview pane variant shows one pane at a time on a phone. No part spec covers
  either.

## 0.34.9

- The contract did not change. sokkel-ui's GraphCanvas keeps a dragged box where the reader released
  it, until the app moves it. No part spec covers this.

## 0.34.8

- Markdown tree: `\[...\]` on lines of its own inside a quote or callout is display math. Inline
  math over several lines of a quote leaves out the markers of the quote (fixture `math-quotes`). A
  `$` inside an autolink or a raw HTML tag is never math, and is left as written. A tag, and a
  frontmatter key, reads letters with their combining marks, so `#हिंदी` is one tag (fixture
  `tags-marks`).

## 0.34.7

- The contract did not change. sokkel-ui's Tree puts the ellipsis of a middle cut right before the
  tail, with no gap. No part spec covers this.

## 0.34.6

- The contract did not change. If a row is too narrow for the head and the whole tail of a long
  label, sokkel-ui's Tree cuts the label at its end. No part spec covers this.

## 0.34.5

- The contract did not change. sokkel-ui's Tree cuts a long label in the middle of a narrow row and
  does not lose its head. No part spec covers this.

## 0.34.4

- Renderers: sokkel-egui is on contract 0.34.3 as of cac5a03. `tree-select` as of 2959f94: a label
  that is cut gives its whole text on hover. `rail` as of 0bec480: `collapseWith` mark, with no link
  home because it has no markHref. Its code face draws 450 at 500, as specified.

## 0.34.3

- Renderers: sokkel-egui as of 435c0f2 draws the lighter weights. It reads every weight above that
  of a role from `font-weight-medium`, `-semibold` and `-bold`. The count weight drift of `rail` was
  closed.
- tree-select: a row's label that is cut gives its whole text, and the trail of a search result, as
  its title on hover. A label that fits gives none.

## 0.34.2

- rail: `collapseWith` is `button` (the default, as before) or `mark`. With `mark`, the tile of the
  mark is the one toggle. It collapses an expanded rail, and shows the collapse icon under the
  pointer. The control at the end of the head is gone, and with markHref only the name leads home.
  In the drawer, and with no mark, the head keeps its control.

## 0.34.1

- foundations: text is now one weight step lighter. The medium, semibold and bold weights are 450,
  500 and 600. Every text role and `table-head-weight` moved with them (500 to 450, 600 to 500, 700
  to 600), as `text` and `textSizes` give them. The paints and words of every part that name a
  weight say the new one. The code face, which is not variable, draws 450 at 500.
- foundations: the `numbers` of each theme and scheme in `tokens.resolved.json` now names the weight
  scale: `font-weight-medium`, `font-weight-semibold` and `font-weight-bold` (450, 500 and 600).
  Thus a renderer that writes a weight outside a text role reads it by name, and follows a later
  step.

- Renderers: sokkel-egui as of ebeb584: only the last fact of `status-line` yields, and the tabs of
  `side-panel` stand as icons when the labels do not fit. Both are still partial. It also draws the
  default text size from 768 up (as of 3eedf2d). It draws the dark scheme of a map over a dark
  basemap (as of ec59998). These two have no renderer field of their own.

## 0.34.0

- foundations (breaking): the text sizes are now `small`, `normal`, `large` and `larger` (body text
  13, 14, 15 and 16 px), and `normal` is the default. They were `smaller`, `small`, `regular` and
  `large`. `large` is the theme's own sizes, which `text` and the sizes of a part give. The messages
  `appearanceCommand.smaller` and `themePicker.smaller` are gone, and `.normal` and `.larger` are
  new.
- foundations: `tokens.resolved.json` gives each theme and scheme its text roles at every text size:
  size, line height, weight and tracking. They are `textSizes.<level>.<role>`, beside `text` (which
  stays the theme's own sizes). Thus a renderer draws the default level, or any other, and does not
  have to find which step a role names.

## 0.33.6

- foundations: from the md breakpoint up, the default text size is small (14px body text), under
  `default.textSize` in `tokens.resolved.json`. Phones keep the theme's own sizes. The sizes of a
  part are still given at the theme's own scale.

- Maps: over a dark basemap in the light scheme, a map has the dark scheme, in the theme of the
  page. Thus its layers, labels, chips, legend and controls take the paints of the dark set (README,
  A map's scheme).

- side-panel: the labels of the tabs may not fit the head beside the toggle. If every tab then has
  an icon, each tab stands as its icon, named by its label in a tooltip. Tabs without icons scroll.
  A tab never runs under the toggle.
- status-line: each fact keeps its whole width, except the last. Only the last yields.
- status-wall, alert-ticker and kiosk now say what they already did. The series is inset by 1 from
  the foot and top of the tile. The ticker also stops with an interval of 0 or less. The padding of
  the kiosk is on an inner column that grows to the height of the frame.

- foundations: there is now a text size beside the density. `index.json` lists `textSizes` (smaller,
  small, regular, large). `tokens.resolved.json` gives the steps of the text scale for each level as
  `textSize` (size over line height in px; body text 13, 14, 15 or 16). The default is under
  `default.textSize`. Regular is the theme's own sizes.

  A role takes the step that it names at whichever level. A level applies from the md breakpoint up,
  and a phone keeps regular. Spacing and control heights stay with the density.
- shell: Settings › Appearance offers the text size beside the theme and the density.
- markdown tree: a `%% comment %%` is dropped as an HTML comment is, inline or over several lines.
  One that is inside code, written escaped (`\%%`) or left open stays words. The fixture is
  `percent-comments`.
- markdown-view: a diagram's pie slices and xychart bars and lines take `chart-1` to `chart-5`, in
  order.
- shell: the heading that a route change focuses shows no focus ring when the reader last used the
  pointer and not a key.
- tree-select: a branch is a node that is given a list of children, even an empty one, or is marked
  as having some to load. A leaf has neither. An open branch with nothing in it shows `emptyRow`,
  with `words.emptyBranch` (`treeSelect.emptyBranch`, Empty).

## 0.33.5

- The `status` of a part or pattern is `stable` or `preview`. A preview part is new in its round and
  is specified in full, as it landed. Its sizes, paints and layout may still move. sokkel-ui checks
  only its words, messages, options, keys and routes, and the other renderers may wait before they
  port it.

  Preview now: `track-layer`, `track-glyph`, `track-card`, `track-roster`, `task-card`, `freshness`,
  `playback-timeline`, `zone-layer`, `coverage-layer`, `link-layer`, `map-ruler`, `map-coordinates`,
  `map-go-to`, `map-follow`, `map-compass`, `status-wall`, `alert-ticker` and the pattern `kiosk`.
- Map layers are now specified by meaning, not by their drawing constants.

  These are out of `layout`: `coneFill`, `coneFade` and `sweepEdge` of `coverage-layer`;
  `greatCircleStep`, `arcHeight`, `arcSteps`, `flowWidth` and `flowLine` of `link-layer`;
  `glowWidth` and `glowBlur` of `zone-layer`; `rippleWidth` and `step` of `track-layer`.

  The anatomy of the cone, sweep, line, arc, flow, glow, halo, ripple, pulse and trail says what
  each shows. It keeps their periods and trails, and leaves out the fractions and exponents of the
  shader.
- markdown tree: an escaped `\[[`, `\![[` and `\#` read as the words that they are, never as a
  `wikiLink`, an `embed` or a `tag`. In the same way, an escaped `\=` already never opened a
  `highlight`. The fixture `escapes` has them at the start of a paragraph, in a quote and in a list.

## 0.33.4

- markdown-view: `links` takes `href(target, heading)`, the address of a `[[link]]` and of the
  framed link of an embed. A plain press still follows the link through `onOpen`. A press with a
  modifier key or the middle button is the browser's. Without `href(target, heading)`, or when it
  returns nothing, a link has `#`.
- markdown-view: a diagram is now drawn whole, and shrinks to fit the width of its frame at any
  width. Before, it shrank only until its labels reached `text.2xs`, and then scrolled. In the
  window, it keeps that floor, and pans where the window is narrower.

## 0.33.3

- These are specified as sokkel-ui draws them at f0e8943. `status-wall` is a wall of data sources
  for a screen across a room. Each tile is a status with its figure, detail, freshness and readings
  over time. `alert-ticker` is the latest alerts in one strip, one at a time. The pattern `kiosk` is
  the frame of a wall or kiosk view, with no rail and no top bar.
- `track-layer` moves a track with a speed and a heading between reports (`motion`). The track
  settles onto each report and never moves back. It is drawn over a glow. A halo breathes round the
  selected track, a new one ripples, and a hostile one pulses.

  Its trail fades along its length, with a head that runs on. The track scales with the zoom. Each
  effect stops with reduced motion. `satellite` is a kind of track in `track-layer`, `track-glyph`
  (with its outline) and `track-card`, as sokkel-ui draws it at 67997fe.
- `coverage-layer` takes `sweep` (a turning beam with a phosphor trail). `link-layer` takes `arc`
  (links lifted into arcs) and `flow` with a `rate` for each link. `flow` is light that runs along
  each link, faster and brighter when the link is busier. `zone-layer` takes `glow`. Each stops with
  reduced motion.
- `map-coordinates` takes `formatPosition`, and `map-go-to` takes `parse`. Thus an app writes and
  reads positions in a reference system that the map does not know (MGRS). `track-layer` takes
  `bands`, colors by band name, painted in place of the color of the affiliation.
- Corrections from sokkel-ui's checks: the name of `track-card` and the title of `task-card` are
  `text.sm` at 500. The arrows of `track-roster` move the active row and Enter picks it, as in the
  table. The label of a zone yields to the label of a track, and the chip of a link yields to both.
- Tracking, as sokkel-ui draws it at b05ad7e. New are the map overlays `zone-layer`,
  `coverage-layer` and `link-layer`, and the core parts `track-glyph`, `freshness`, `track-card`,
  `track-roster`, `task-card` and `playback-timeline`. The theme `darkroom` is new (red ink on
  near-black for red-lit rooms).

  `map-ruler`, `map-compass` and `map-follow` were corrected: radiusMax 12, the dark edge of the
  outline button, and `text.badge` for their chips and banner. The pin on sokkel-ui moved to
  b05ad7e.
- Maps for tracking, specified as sokkel-ui-maps draws them (982188f): `track-layer`, `map-ruler`,
  `map-coordinates`, `map-go-to`, `map-follow` and `map-compass`.

  `track-layer` has heading-turned symbols for each kind, and the affiliation colors `track-friend`,
  `track-hostile`, `track-neutral`, `track-unknown` and `track-pending`. It also has fading trails,
  labels, the selection ring and clustering. The pin on sokkel-ui moved to 982188f for the tokens
  and words.
## 0.33.2

- call-tile: nothing in a tile can be selected as text. Thus a press, a double press or a drag on it
  never highlights the name.
- call-tile: it is now a part of its own, as sokkel-ui's CallTile draws it. It is a 16:9 tile on
  terminal-foreground at 10 percent. Video fills it, or the picture is centered at 16 percent of its
  width (64 to 160). The name is at its foot on terminal at 70 percent, with the muted and
  raised-hand marks. Its words are `muted` and `handRaised` (`callTile.muted`,
  `callTile.handRaised`).

  It has four specimens. The pin on sokkel-ui moved to b615777.
- call-bar: the reactions now open in the bar's own surface, a tray over its controls, and not in a
  popover over the call. The floating bar grows upward. While it is open, its corners are half a
  control and its pad.

  Its menus and the full list of the reactions stand 12 above the bar (`menuOffset`, in place of
  `popoverEdge`). They have the corners of the open bar, and the menus are padded 8.
  `reactionsPopover` is gone, and `tray` has the gap.
- chip: the paints of a selected hue chip are as sokkel-ui draws them: the wash of its ink at 20
  percent, with an edge in its ink.
- Renderers: sokkel-egui as of abba973: `chip` is built, with a selected hue from its resolved
  paints. As of 5532f68: `table` is built, with the selected look on labeled cards, the labeled list
  and the card grid. When the table is grouped, a range is taken in the order drawn (group by group,
  without folded groups), as in sokkel-ui.

## 0.33.1

- Renderers: sokkel-egui as of 84556df: the trees of `table`, and its own loading and failed states,
  are built. The table is partial for Shift and Cmd/Ctrl selection, and for the indent of a tree in
  the stacked and card views.
- chip: it is now a part of its own, specified as sokkel-ui draws it.

  It has tones (neutral, good, critical, warning, info, outline, absent) and hues (the five of the
  chart palette and the kind colors). It has the sizes default and control, mono, and an icon. It
  can be a button (`onSelect`, a toggle with `selected`), a link (`href`, `external`) or the trigger
  of a menu (`menu`, `menuAlign`). It can have a remove button (`onRemove`). No press reaches a row
  or card around it.

  Its words are `remove` and `newTab` (`chip.remove`, `chip.newTab`). It has six specimens.
- Renderers: sokkel-egui as of 3ffb400: `description-list` is built (`numeric` through tabular
  figures). The editing, band heads and aggregates of `table` are built, and EntryGrid is gone. The
  table is partial for trees and for its own loading and failed states. Every use of the code face
  goes through its code font.
- The markdown tree: a reader that is asked to keep positions gives a position to the nodes that
  notes add (links, embeds, tags, highlights). The position is that of what was written for each.
  Each text that is cut from another has the position of its own words.
- Renderers: sokkel-egui as of cb26531: `group-label`, `badge`, `stat`, `api-link`, `unfoldable`,
  `choice-list`, `issue-count`, `server-menu`, `item-card` and `sortable-grid` are built, and the
  prompt pattern too. `description-list` is partial for `numeric` alone. `table` is partial for
  EntryGrid and the text gap of a band.
- stat: the trend is 8 under the number in all: the 4 of the column's gap and 4 more, as sokkel-ui
  draws it.

## 0.33.0

- The markdown tree: an escaped `=` (`\=\=`) neither opens nor closes a highlight. A marker that is
  a word that every object has (`[!constructor]`) leaves a quote (fixture `escapes`).
- The markdown tree: a renderer draws no `data` of a node from a tree that it is given. Frontmatter
  keys may be in any script and have up to four words (`created at`). A key that is written twice
  keeps its last value (fixture `frontmatter-keys`).
- The markdown tree: the words of a highlight may run through inline nodes (`==a **b** c==`). The
  `value` of the frontmatter has `\n` line ends.

  There are five more fixtures: highlights across inline nodes, empty, `...`-closed and unreadable
  frontmatter, and nesting. Nesting is a callout in a list item, and links and embeds in table cells
  and headings. It is also a callout title with a link and a highlight.
- code-editor: the markdown language colors vault syntax with the colors that it has. The `---`
  lines of the frontmatter are punctuation, and its keys are properties. Callout markers are
  keywords, `![[embeds]]` are links, and `==highlights==` are inserted. HTML comments (over lines
  too) are comments.
- There are specimens for the parts specified since 2026-11-17 and for the markdown view: badge,
  stat, description-list, unfoldable, choice-list, api-link, issue-count, server-menu, item-card,
  sortable-grid and group-label (from its new stories). There are also specimens for the prompt, the
  candlestick chart, and eight markdown stories (140 full, 118 pair).
- The markdown tree: a text is read once into a tree that every renderer draws.

  `markdown/README.md` says what the tree holds: mdast with `yaml` and its properties, `callout`,
  `calloutTitle`, `wikiLink`, `embed`, `tag`, `highlight` and `part`. It holds syntax only, and the
  app's policy applies when it is drawn. `schema/markdown-tree.schema.json` gives its shape.

  `markdown/fixtures/` has nine texts and the trees that they read into. `check.py` holds these to
  the schema, and every reader must match them. markdown-view: the option `tree`.
- markdown-view: a new part, specified as it is in sokkel-ui a2afcc0.

  It gives what is drawn for each kind of node, and the heading roles at the `message` and
  `document` scales (no new prose roles: headings take those of the page). It gives the paints of
  the five callout kinds, the further markers drawn as each, and titled and folded callouts. It
  gives the diagram frame and frontmatter (`hide`, `show`, `markdown`).

  Comments are never drawn. It also gives `==highlights==`, `![[...]]` embeds, `resolveUrl`, and
  `live` and `highlight`, which open-questions listed as unspecified. Its words are the titles of
  the callouts (`markdown.*`).

## 0.32.2

- chart: the candlestick kind is specified as it landed in sokkel-ui.

  Its options are `ohlc` (open, high, low, close, volume, style candles or bars), `averages` and
  `zoom`. Its pieces are candleRise (`good`), candleFall (`critical`), and volumeRise and volumeFall
  (each 45 percent into `card`). Its anatomy is candle, OHLC bar, volume bar and average.

  Its layout is candleWidth (14) and averageWidth (1.25). Its words are `open`, `close` and
  `average` (`chart.open`, `chart.close`, `chart.average`).
- Renderers: sokkel-egui as of fc9d27e was compared with the specs of the staged parts.

  `group-label` is built. `unfoldable`, `choice-list`, `api-link`, `issue-count`, `server-menu`,
  `badge`, `stat`, `description-list`, `item-card` and `sortable-grid` are partial, with each gap in
  its drift. The editing of the table has no `cellFocus`, number editor, band heads or aggregates
  (`EntryGrid` is still its own widget). The prompt is missing.

  In all of egui, there are no message ids yet. In some places, the code face is at a plain 13
  regular and not `mono_font` at `mono_size`.
- table: it has the paints of each `cellFocus` value, from sokkel-ui's `CELL_FOCUS`, and those of a
  refused cell. The 2px start bar of the active row is a literal 2, not `focus-ring-width`, as
  sokkel-ui draws it.
- unfoldable: its focus ring is drawn inside the edge of the row, flush (`inset: all`, no offset),
  as `ring-inset` draws it.
- stat: `emphasis` is the color of the dot at 55 percent alpha, `<dot>/55`. It is not a token,
  because the app gives the dot.
- `as` of group-label and `labelledBy` of choice-list moved to `rendererSpecific` (sokkel-ui's
  elements and ids). Principle 3: a renderer that cannot select OpenType features does not have to
  draw tabular figures.
- issue-count: `layout.listWidth`, min(352, window - 32).
- badge: kind shares `KIND_CHIP` with sokkel-ui's `Chip`. That is a part of its own, and is not in
  the contract yet (open-questions).
- code-editor: the option `yamlVersion` (`1.2`, `1.1`) is the YAML version by which the plain values
  of a document are read. 1.1 reads yes/no/on/off as booleans and 010 as octal, as a YAML 1.1 server
  does.
- prompt: sokkel-tui draws it (ff8ae76). It is partial: a secret has no reveal yet.
- New parts are specified as they are in sokkel-ui 11f3a2b. sokkel-egui had built them before there
  was a spec.

  They are `group-label`, `unfoldable` (with `forced`), `choice-list`, `badge` (its variants and
  `kind`), `stat` (`plain` and `tile`, size `lg`), `description-list` (`side`, `stacked` and `row`,
  `columns`, size `sm`), `api-link`, `issue-count`, `server-menu`, `item-card` and `sortable-grid`.
  The staged list of open-questions is done.
- table: the options `editing` and `cellFocus` are new. An entry grid is this table, grouped, banded
  and editable. It is not a part of its own.
- detail-pane: its facts are now `description-list` in the side layout.
- Renderers: sokkel-tui as of b99664f (contract 0.31.0).

  banner is on its own paints (`banner.{tone}.rest.container`). The side panel and the detail pane
  are on `side-panel.base.rest.panel`. The mask of the secret field, and the stale, swatch and
  spark-levels glyphs of the chart family, come from `glyphs.json`.

  Not yet built: message ids, the status vocabulary, the shell's rule of 0.31.0 and the reveal of
  the secret field. Also not yet built: the tabs and head of the side panel, problem, json-tree and
  the new fields.

  The table as of 555b9ae: heads wrap to two rows (`layout.headLines`). The paints drift of banner
  is gone.
- prompt: a new pattern, a dialog that asks for one value (sokkel-ui's `PromptDialog`).

  It is parts/dialog at sm with one text field or secret field, Cancel and Submit, and Enter
  submits. The app's check is the issue of the field. The dialog is busy while the value is taken,
  and a failure is shown in the status slot. Its words are `promptDialog.*`.

  The pin moved to sokkel-ui 7f043d4 (tokens unchanged). This resolved the Prompt question in
  open-questions (c6).

## 0.32.1

- table (cells): a head wraps to two rows where it must (layout.headLines). A content column starts
  at its whole head. When the table has too little room, the column yields down to the longest word
  of its head, as sokkel-tui draws it.
- table: a sortable content column keeps room for its sort arrow (18) while it is not sorted. Thus a
  sort never wraps its head and never makes the head row grow.

## 0.32.0

- shell: sokkel-ui's appearance rows are now `useThemeSettings`, a hook (was `themeSettings`).
- table: a head that is wider than its column now wraps between its words onto a second line, and
  the head row grows to hold it. It is cut only past two lines (`layout.headLines`), with its whole
  name on hover. Before, it was cut on one line. A `content` column is never narrower than the
  longest word of its head.

## 0.31.2

- The contract did not change. The release fixes the first fit of a graph, which the contract does
  not cover.

## 0.31.1

- tokens: the `leading-*` tokens (`leading-code`, 24 px at the default) are now resolved into the
  lengths. Before, they were left out.
- code-editor: markdown #tags are `code-attribute`, and jq's $ names stay in the ink of the text, as
  sokkel-ui draws them (the spec said code-link and code-variable).

## 0.31.0

- Status: nothing in the contract is a draft. `section` and `text-field` are stable, and their drift
  says what egui and the terminal have not compared yet. The schema and `check.py` take `stable`
  alone, and the README says what status means.
- Words: counts group their thousands in every sample ("1,200 errors"), as sokkel-ui's English and
  ICU now both do.

  The words that had no ids now have them: `letter.to`, `secretField.replaceLabel`,
  `repeatedGroup.item`, `schema.*` for the issues of code-editor, and `panel.*` for the column names
  of time-series-panel. json-tree has `items`. repeated-group has `itemAction`, `first` and `last`.
  tree-select lost `actions`. The year messages of period-picker write the year without groups.
- Parts follow sokkel-ui's fixes.

  secret-field: the issue edge and the invalid ring in a field. yes-no-field: its edge is on its
  choice. period-picker: `fieldInvalid` is on its trigger. repeated-group: a shut Move can be
  reached, with a reason. problem: its mark is in the ink of its tone. side-panel: it is in
  `sidebar-foreground`.

  tree-select: its Clear has the focus outline.
- glyphs: the Nerd Font name and codepoint of every icon were checked against the `glyphnames.json`
  of Nerd Fonts v3.5.1, vendored as `vendor/nerd-fonts.json` (`scripts/nerd-fonts.py`). All were
  correct.
- The pin moved to sokkel-ui f9b9c45.

- themes: terminal, phosphor and phosphor-bright set their capital table heads at `text-sm`, the
  size of the cells. Capitals with tracking already stand a step above the rows.
- Message ids: the words of every spec now have their id in sokkel-ui's catalogs. This is `messages`
  (`{ id, en, with? }` by word, `null` where the catalog has none), with the English as an ICU
  MessageFormat string, as the catalog holds it.

  The resolver writes sokkel-ui's catalogs at the pin as one, `messages/en.json`, and
  `resolve --check` compares it. `check.py` fails a word without an entry, an id that the catalog
  does not have, and English that is not the catalog's.

  Principle 24: renderers key their strings by these ids and read the same catalogs, so one
  translation serves all three. The site shows the id and ICU English of each word. The words with
  no catalog message are findings in open-questions.md.
- shell, principle 9: the reader selects light and dark only in Settings › Appearance and the
  command palette. The Appearance entry of the account menu opens Settings there. There is never a
  scheme toggle in the top bar or the account menu (owner's decision; sokkel-ui #685).
- Status vocabulary: `index.json`'s `statuses` is new. It has the run states and the health states
  that every status part knows. It has the dot and ink tokens of each color, and the live state. The
  health states are `ok` good, `warn` warning, and `fail` and `error` critical (sokkel-ui #687).
  `colorDepth.ansi16.paints` maps the tokens of the run states by hue. `check.py` holds them.
- New parts are specified as they are in sokkel-ui b1cf984.

  They are `banner`, with cells (four tones, painted so that their opaque forms resolve). They are
  also `side-panel` (with its panel section), `problem`, `json-tree`, and `secret-field` (masked,
  the Show and Hide reveal, sealed with Replace). They are also the fields `yes-no-field`,
  `time-field`, `computed-field`, `repeated-group`, `period-picker` and `tree-select`. The rest of
  what egui built before a spec is staged in open-questions.md.
- Cells for the chart family (sokkel-tui c4): `dashboard-panel`, `stat-panel`, `time-series-panel`
  and `chart`. The glyphs are `spark-levels`, `stale`, `swatch` and `mask`, and the icons are
  `circle-check`, `eye`, `eye-off`, `key-round` and `maximize`.
- Renderers:

  sokkel-egui as of 1a87987: run-timeline is built from its spec, except for the keys and touch hold
  of the handle. The table has grouping, details, row heights and the column-head role. section is
  flat. The field frame has the issue mark, and inputs are 32 tall (the 33 drift is gone). It has
  select codes and a placeholder, and the panel and banner of the shell.

  sokkel-tui as of 64f4b19: button, text-field, page-header, section, dialog, select, stat-panel and
  time-series-panel are built. table, rail, dropdown-menu, command-palette, dashboard-panel, chart,
  detail-pane and the shell are partial.
- The pin moved to sokkel-ui b1cf984 (tokens unchanged; the catalogs and the health states).

## 0.30.1

- principle 3 was corrected. A column head stands one text step above the cell text below it, at
  medium weight. It is in the foreground or the head ink that a theme names, and is never weaker
  than its rows. 0.30.0 said the opposite ("never louder than what it heads").
- table: the head and the group heads are now `text.column-head` (16 / 24 at 500, one step above the
  rows' `text.body`). They are in `table-head-ink`, which is `foreground` in the base theme. The
  quieter `text.head` of the group heads from 0.30.0 was reverted. The labels of a stacked card stay
  `text.xs` in `muted-foreground`, because they label one value and are not column heads.
- tokens: the text role `column-head` is new. `table-head-size` is `text-base`, and
  `table-head-weight` is 500. `text.head` keeps 13 / 20 at 600 on its own (the boxed head of section
  did not change). cells lists `column-head`.

## 0.30.0

- themes: three are new, resolved from sokkel-ui 1a34d88. `phosphor` is green CRT text on
  near-black, with a derived light. `phosphor-bright` is high-contrast green on black, with a
  derived light. `tray` is a grey tray with white cards and green accents, and its dark keeps a deep
  blue strip.
- code-editor: the keys for folding need no bracket. Mod+. and Mod+Shift+. are for the block, and
  Mod+Alt+. and Mod+Alt+Shift+. are for every block. CodeMirror's bracket keys stay second
  (principle 17).
- time-series-panel: `marks` are lines across at values (a target, a limit). They are dashed, with
  the label and value at the end, and the axis reaches each, as sokkel-egui's mark draws them.
  chart: `targets`.
- chart: a hidden legend entry is at `disabled-opacity`.
- stat-panel: it has the `border-strong` edge of the dashboard panel and the focus outline of its
  tools. The `track` of the meter is `muted` (`on-fill/25` filled). There is no value foot under a
  target meter.
- table: the head of a group is `text.head` in `table-head-ink`, never louder than its rows.
  Principle 3 says that a head is never louder than what it heads.
- rail: the widths are sokkel-ui's `RAIL_SIZE`.
- open-questions: the five findings of the chart round were decided and are done.
- The pin moved to sokkel-ui 25edcde (tokens unchanged).
- code-editor, date-field: two new parts, specified as they are in sokkel-ui 8567f05.

  `CodeEditor`: its variants and sizes, its languages and their `code-*` token colors, marks and
  problems. Also completions with schema snippets, folding, search, the caret line, the following of
  a `[[link]]`, and the schema's words with samples. `DateField`: the typed date in three formats,
  bounds, the calendar that it opens, and its keys. There are specimens for their stories.
- The chart family starts (owner's decision).

  `chart` is the look that every kind shares: axes, grid, the series palette and `statuses`, the
  tooltip, the legend, and the missing dash. `dashboard-panel` is the frame that every panel stands
  in: head, tools and menu, loading, empty, failed and stale. `stat-panel` has thresholds, the
  change and the target meter. `time-series-panel` has fills, threshold lines and the threshold
  legend.

  The rest of the family is staged in open-questions.md. There are specimens for their stories, one
  for a new Targets story.
- T1 was decided: sixteen colors by role, `colorDepth.ansi16.paints`. Red, yellow, green and blue go
  by tone, and bright black is for the quiet inks. The terminal's defaults are for grounds and inks,
  and reverse video is for hover, the accent and a selection. `check.py` holds the map.
- T2 was decided: under a layer with a scrim, truecolor and 256 colors flatten each cell at run
  time. This is the one blend that principle 20 allows. Sixteen colors and no color draw it in two
  fixed colors (`colorDepth.underLayer`). The cells of the overlays say so.
- Renderers: sokkel-egui as of b7e1763 on the new parts: date-field, stat-panel and
  time-series-panel are partial, with the date-only form, the target meter and the mark built. On
  text-field, a text input is 33 tall at regular since egui 0.37, which is drift. sokkel-tui as of
  933b2da is missing on the new parts.
- The pin moved to sokkel-ui 8567f05 (tokens unchanged).
- open-questions: findings from the new parts. They are folding's bracket keys, the marks of the
  time series, and the opacity of a hidden legend entry. They are also the two focus looks and edges
  of the panels, and the run-time track of the target meter.

- There are three renderers: sokkel-ui, sokkel-egui and sokkel-tui (ratatui, in a terminal), listed
  in `index.json`'s `renderers`. Every part and pattern has `renderers`, the state of each renderer
  (`missing`, `partial` or `built`) as of a commit of its own repository.

  sokkel-ui is built (partial on table and text-field, by their drift). sokkel-egui is partial on
  fifteen, and missing on the six newest. sokkel-tui is missing on all, and its spike draws the
  frame and a table by hand.

  Status is the contract's. The schema requires `renderers`, and `check.py` fails a stable part that
  sokkel-ui has not built. `sources`, `rendererSpecific` and `drift` take `sokkel-tui`.
- Opaque paints: every part says what its pieces stand on (`standsOn`, an opaque surface in every
  theme, which `check.py` checks).

  The resolved paints have `flat` and `faded`. `flat` is each field that is not opaque (or is
  `inherit`), laid over that surface in sRGB as a browser composites. `faded` is the paint drawn at
  the opacity of a fading state (`disabled` at `disabled-opacity`). `paintSources` names the
  `standsOn` of each paint. verify-colors draws both in Chromium: 32253 comparisons, all within
  2/255.
- Cells: `index.json`'s `cells` has the grid and the text roles in cells.

  The grid is 8.4 px a column, md 90 and lg 120 columns, and the check sizes 60x20, 80x24, 120x40
  and 200x50. It has the rules for rows, blank rows, density, corners and shadows. Text roles are
  bold from weight 500, with no italics, in the ink of the piece.

  The optional `cells` of a part gives its rows, padding, gaps, width and glyphs. It is written for
  button, text-field, page-state, page-header, section, table, rail, top-bar, status-line, tooltip
  and the shell.
- Color depth is `index.json`'s `colorDepth`. Truecolor comes from the opaque forms of the paints.
  256 colors are the nearest of xterm's indices 16 to 255 in OKLab. Sixteen are the new `ansi-*`
  tokens, which sokkel-ui's `TerminalView` now reads too. With no color, words and glyphs tell the
  meaning.
- `glyphs.json` is each glyph that a part draws in cells, with Unicode and ASCII forms. These are
  sort arrows, chevrons, the frames of the spinner, the status dot, the missing dash, check boxes,
  and box corners and sides. It also has the icons with their Nerd Font codepoints.
- Principles: 17 says what Mod is in a terminal, and has no Alt chords and no `[` or `]` as the
  primary key of a part. New are 21 (in cells, a row is a line) and 22 (color at the depth of the
  terminal, meaning without it). New is also 23 (a tip that a renderer cannot float is shown in the
  status line).
- open-questions: five questions for the terminal, each with a recommendation. T1 is the
  sixteen-color paints, and T2 is the scrim in cells. T3 is an edge on a one-row control, and T4 is
  keyboard focus in cells. T5 is one name for the egui renderer.
- Site: the parts index shows the state of each renderer. The page of a part shows its renderers,
  surfaces, cells and the opaque forms of the paints. A Cells page shows the grid, color depths,
  text roles and glyphs.
- The pin moved to sokkel-ui with the `ansi-*` tokens.
- call-bar, letter, detail-pane, board-item-panel: four new parts, specified as they landed in
  sokkel-ui 97f92d8.

  `CallBar` is floating or docked. It has its device lists, reactions, more, Leave, the room that it
  measures, and Mod+D and Mod+E. `Letter` is a letter in a thread that folds over its body.
  `DetailPane` is the sections, facts and verbs of one thing in a side panel. `BoardItemPanel` with
  `BoardChecklist` is a work item and its checklist, where `CheckboxField`'s `quiet` draws its done
  steps.

  Each has words with samples, options, sizes, paints and keys. They are stable from the start, and
  sokkel-egui and sokkel-tui are missing. There are fifteen specimens for their stories.
- table: `searchBy` and `searchField` are a search of the table's own. A press on the lead of a
  stacked card opens the row, unless it lands on a control. A card whose primary value may take more
  lines is as tall as its values. Stacked cards are drawn only in view. The select of the pager, the
  row menus and the own search load on first use (sokkel-ui). There are specimens for Stacked cards
  and Bands.
- rail: the `places` of a body is `behind` (the default) or `above`. With `above`, the places are
  over the body, with no row back. There is a specimen for Places above.
- command-palette: sokkel-ui now draws its own list (`ui/cmdk`, taken from cmdk 1.1.1 without its
  dialog). The keys, matching and rows that the spec gives did not change.
- The owner decided T3 and T4.

  The edge of a one-row control is `edge-start` and `edge-end` (`▏` and `▕`, `[` and `]` in ASCII).
  They are at its ends, in the flat color of the edge, inside its padding.

  Keyboard focus on such a control is `focus-ring-start` and `focus-ring-end` (`┃`, `>` and `<` in
  ASCII). They are in `ring` beside each end, in the gap between controls. Without color, it is
  reverse video. On the row of a table or a list, it is `focus-mark` in `ring` at the start of the
  row.

  This is in principle 21, `index.json`'s cell rules, `glyphs.json` and the cells of button,
  text-field, select and table.
- T5: the egui renderer is now `sokkel-egui` everywhere. `sources`, `rendererSpecific`, `drift` and
  the schema take the name that `renderers` has, and `index.json` notes no second name.
- Opaque paints over other surfaces: a part names the other surfaces that it may stand on
  (`alsoStandsOn`). Each paint has `flatOn` and `fadedOn` for each of them. `check.py` makes sure
  that they are opaque, and verify-colors draws them. The button names card, popover,
  section-head-ground and sidebar. The controls of the call bar name the background that they stand
  on when docked.
- The resolver writes every combination that a spec paints, whether it is listed in `states` or not.
  The combinations are the warning frame and mark of the page state (`failed+warning`), and eight
  more in the dropdown menu, rail, run timeline and table.
- `glyphs.json`: `rule-heavy` (`━`, `=`) is the top line of a critical section. `grid-dot` (`·`,
  `.`) is the dot grid of the graph tone. The edge and focus glyphs above are there too.
- cells for dialog, dropdown-menu, select, command-palette and settings-dialog, from sokkel-tui's
  proposal (c3). What is under an overlay waits for T2.
- Renderers:

  sokkel-tui as of 7bf2ece: page-state, top-bar, status-line, settings-dialog and tooltip are built.
  button, text-field, page-header, section, table, rail, dialog, dropdown-menu, select,
  command-palette and the shell are partial, and each says what is left. The rest are missing.

  sokkel-egui as of 9038006: its drift for table, section, page-header, rail, top-bar, status-line
  and the shell now agrees with what it has built. sokkel-ui is as of 97f92d8.
- open-questions: a scope section lists what sokkel-ui changed today that no part covers. These are
  maps, graphs, charts, the checkbox field, the time range picker, the code editor, the tree,
  markdown and the track list.

  There are also findings from the new parts. These are the call bar's off ink under the pointer,
  and the count of the checklist. They are also the opacity of a disabled checkbox row, and the
  hyphen of a missing fact.
- The pin moved to sokkel-ui 97f92d8 (tokens unchanged).
- call-bar: a control that is off keeps `critical-ink` under the pointer (`off+hover`).
- board-item-panel: the heading of the checklist is the word `checklist.title`,
  `Checklist {done}/{total}`, with samples. A read-only step fades once at `disabled-opacity`, and
  its box fades with it.
- detail-pane: a missing fact is the dash, `—`, as principle 10 says.
- CI: every workflow has only read permission at the top, and write permission only in the job that
  deploys. Actions are pinned by commit. The contract job runs the install and scripts of the pinned
  sokkel-ui. It has a read-only token, keeps no credentials and restores no cache.
- site: tags are removed from the labels of a table and the anchor of a heading until none is left.

## 0.29.3

- run-timeline, clip-timeline, emoji-picker, reaction-bar: four new parts, specified as they landed
  in sokkel-ui.

  They are `RunTimeline`, `ClipTimeline`, `EmojiPicker` and `EmojiPickerPopover`, and `ReactionBar`,
  `ReactionPopover` and `ReactionChips`. `ClipTimeline` has its drop target, its readable fit in a
  narrow room, and its pinned ruler, headers and corner.

  Each has words with samples, options, sizes, paints and keys, and says how it drags, snaps,
  scrolls and loads. They are stable from the start, with egui's not-built drift on each. There are
  nineteen specimens for their stories.
- The pin moved to sokkel-ui 93fd42f (tokens unchanged). The resolved paints now include those of
  the new parts.
- schema: a text role may have digits (`text.2xs`), because the plain sizes became roles in 0.29.0.
- README: a part that lands in sokkel-ui is specified in the same round and is stable from the start.
- verify-colors: the channels of a partly transparent paint are now compared within what a canvas
  reads back through premultiplied bytes (255 / alpha). Thus `kind-green/25` and `kind-teal/25` in
  dark no longer fail on the rounding of the readback.
- composer, message-composer: two new parts, specified as they landed in sokkel-ui.

  Both boxes are rounded by the new `radius-composer` token (twice the control radius), and their
  send, attach and add buttons are round. `Composer` takes `layout`, which is `stacked` or `inline`.
  With `inline`, a pill opens into the box when the text needs a line of its own, or when files,
  dictation or a failure show. Its corners ease over `motion-base`.

  The specs have words, options, sizes, paints, keys and the inline switch. Enter sends, and
  Shift+Enter breaks the line. On a touch screen, Enter breaks the line and only Send sends. The
  suggestions have their keys too. There are nine specimens.
- emoji-picker: with the arrow keys, the group tabs stop at the first and the last.
- reaction-bar: the arrow keys stop at the first and last button of the bar. A reaction and the more
  button with keyboard focus have the focus outline in `ring`, drawn inside the circle. Thus a given
  reaction shows it beside its pressed ring.
- The pin moved to sokkel-ui 6220600, with `radius-composer`.

## 0.29.2

- tokens: `typeface-emoji` is the color emoji faces in order. `text-emoji` is the size of an emoji
  in a picker or a reaction (1.5rem on a line as tall). It is a text role in `tokens.resolved.json`.

## 0.29.0

- tokens: the sizes of the switch (`spacing-switch-width`, `-height` and their `-sm` pair) are now
  tokens. Eight colors that no part used are gone (`brand-foreground`, `critical-wash`,
  `panel-line`, `binding-ink` and the four `terminal-node` and `terminal-graph` inks). No spec named
  them.
- tokens: every text size is now a text role in `tokens.resolved.json`. The plain sizes are `2xs` to
  `display`, and `graph-title` and `graph-small`, the title and small lines of the graph node. They
  are at weight 400 where the token names none. The roles that were there did not change.

## 0.28.2

- Where a part always stands on one surface, its inks are now named, so a renderer without
  inheritance reads a color.

  `foreground` is the ink of select's field trigger, text-field's label and page-state's failed
  heading. `popover-foreground` is the ink of select's rows, of dropdown-menu's items, check items
  and submenu triggers, and of settings-dialog's phone list entries.

  `inherit` stays only where a part follows its surroundings (outline and ghost buttons, the quiet
  select, status-line's live dot). Each says so in its note, and the README says what it resolves
  to.
- table: below 768, the edit field of a stacked card, and its open editor, are at least a finger
  tall. The line that holds them is a finger and 4 (`layout.cardEditLine`, 36 from md). The cards
  are placed at the height at which the line is drawn.

## 0.28.1

- top-bar: below 768, the menu button and the palette's button draw their focus outline inside the
  square, by its offset (`phone+focus`, ring `inset` all). Thus the top edge of the window does not
  cut it.
- tooltip: `tap` is new. A tap by touch or pen on the trigger shows the box. It stays for `tip-hold`
  (4000 ms, a new duration token), or until the next press anywhere or a second tap on the trigger
  (`layout.tapHold`). A mouse press, hover and focus are as before.
- button: a `reason` now shows on a tap by touch or pen too, because a touch screen has no hover.
  The reason of an icon button does the same.
- command-palette: the app's search shows its wait only after it has run for `wait-shown` (300 ms, a
  new duration token, `layout.searchingAfter`). It then shows Searching where nothing is listed, or
  the earlier results, dimmed and passed over (the new `searching` state).

  A faster answer draws neither. The earlier results are then only out of reach, and the empty line
  stays. With `debounce` 0, each change is asked for immediately.

## 0.28.0

This is the first version. It carries out the open questions that the owner decided on 2026-11-14.

### The contract

- `index.json` has a `version` (0.28.0, sokkel-ui's) in place of `contract`. It has a `status` for
  every part and pattern, `tokens.pin`, and `changelog`.

  Stable: button, table, rail, top bar, status line, page header, page state, select, dropdown menu,
  tooltip, dialog, settings dialog, command palette, and the shell. Draft: section and text field,
  which egui has not built from their specs yet (README, "Versions and status").
- `sokkel-ui.json` pins the sokkel-ui commit whose `tokens.json` the contract reads (D1).
- The resolver moved here from sokkel-ui-egui, in TypeScript (D2). `scripts/resolve.ts` writes
  `tokens/tokens.resolved.json` from the pinned commit, or from a checkout with `--from`.

  It now resolves durations (`durations`, in ms), easing curves (`easings`), structured elevations
  (`elevations`) and the breakpoints. It also resolves every paint that the specs name (`paints`,
  with their expressions in `paintSources`). The resolved file names the sokkel-ui commit that it
  was made from.
- `verify-colors` moved here too. It checks the paints and elevations as well as every color token
  (18044 comparisons), against the CSS that the pinned sokkel-ui generates.
- `.github/workflows/contract.yaml` runs the resolver's check, `check.py`, `fmt.py` and
  `verify-colors` against the pinned sokkel-ui.
- `check.py` reads `tokens/tokens.resolved.json`. It now also fails these:

  a resolved file made from another commit than the pin, and a part whose status differs from that
  in the index. It also fails a word that interpolates or counts without samples, and resolved
  paints that break `schema/paints.schema.json`.
- The ring of a paint with an offset is resolved as an `outline`, which stacks with a `ring`. Thus
  the invalid ring of a button and its focus outline both show (`schema/paints.schema.json`).
- Principle 20: every color and ring that a spec paints is drawn from the resolved paints. Colors
  that an app gives at run time stay free (D10).
- These plans were recorded: patterns as egui apps need them (D5), and one app shape as data (D6).
  Also the gate of the shell for egui (D7, `patterns/shell.md`), and specimens that copy the data of
  the web story (D8).

### Tokens

These tokens were adopted in sokkel-ui's `tokens.json`. Where the specs gave the values, they now
name the tokens:

`focus-ring-width` and `focus-ring-offset` (2 and 2), `invalid-ring` (`critical` at 20 percent, 40
in dark) and `invalid-ring-width` (3), and `disabled-opacity` (0.5). `motion-fast` (100 ms),
`motion-base` (200 ms) and `motion-ease` (ease-out). `busy-release` (5000 ms) is how long a busy
palette or dialog holds before it offers Stop waiting.

`layer-drawer`, `layer-dialog`, `layer-popover` and `layer-toast` (40, 50, 60, 70).
`elevation-dialog` (`elevation-pop` for now). `breakpoint-md` and `breakpoint-lg` (768 and 1024),
and `scrollbar-width` (10).

Every elevation is now layers of x, y, blur, spread and color. In the tokens, `page-title-ink` and
`section-head-ink` fall back to `foreground`.

### Schema

- A color no longer takes the `a|b` fallback form. The inks that used it now fall back in the
  tokens.
- The `width` and `offset` of a ring take a length token as well as px. An `opacity` takes a number
  token (`disabled-opacity`). A `layout` value takes a duration token (`motion-fast`). The `width`
  of a breakpoint takes a breakpoint token (`below breakpoint-md`).
- `samples` is for a word that is a function. It gives what the word is at zero, one and many, and
  with each value that it interpolates (D9).

### Parts

- button: focus is `focus-ring-width` and `focus-ring-offset`, and disabled is `disabled-opacity`.
  The invalid ring is `invalid-ring` and `invalid-ring-width`, and `phoneBelow` is `breakpoint-md`.
  A `reason` is also the description of the button, from a visually hidden copy that is always in
  the page. Stable.
- command-palette: a disabled row is at `disabled-opacity`. There are samples for `searchFailed` and
  `seeAll`. The box has a `border-strong` edge on `elevation-dialog`. The active row is on `accent`,
  with its icon, hint, code, meta and kind in `accent-foreground` (F20). A meta is
  `muted-foreground` on a two-line row too, and a tone is kept (F24, state `twoLine`).

  Keys: the arrows stop at the ends, and Home and End go to them (F21). cmdk's Ctrl keys are gone,
  and Mod+K closes the open palette, in a Shell or not (F22).

  A running command holds the palette open against Escape, a press outside, its Close and Mod+K. It
  does so until it has run for `busy-release` (`layout.busyRelease`, option `busyRelease`). Then a
  Stop waiting row (`stopWaiting`, state `released`), Escape and the Close let it go, and its answer
  is ignored. The signal of the command is aborted, so that it can stop and the app can say how it
  ended (F23).

  Its width is from 768 (`widthFrom` `breakpoint-md`). Stable.
- dialog: a shut confirm is at `disabled-opacity`. The dialog opens over `motion-fast` on
  `layer-dialog`. There is one limit, at 768 (`phoneBelow` `breakpoint-md`). Below it, the dialog is
  a sheet with no edge or shadow, and a fit dialog is a box at its width (F17).

  There is no blur under the backdrop, and its `rendererSpecific` entry is gone (F18). The box has a
  `border-strong` edge on `elevation-dialog` (F19).

  A busy confirm releases the dialog after `busy-release` (`layout.busyRelease`, option
  `busyRelease`, state `released`). Then Escape closes it, and Cancel says Stop waiting
  (`stopWaiting`). The confirm is busy until the work settles, and to let it go calls the confirm's
  `onStopWaiting` (F23). Stable.
- dropdown-menu: disabled rows are at `disabled-opacity`. It opens over `motion-fast` on
  `layer-popover`. Rows are `density.control` tall, and a finger below 768 (F11). It has the look of
  every popup, a `border-strong` edge on `elevation-pop`, and so does the submenu (F16). The arrows
  stop at the ends (F21). Stable.
- page-header: the title is in `page-title-ink`. The focus of the back button is by the focus ring
  tokens. Stable.
- page-state: stable.
- rail: the focus of the home, collapse and strip entries is by the focus ring tokens. The width
  eases over `motion-base`. The tooltip of a collapsed entry is the library's one, inverted, 12 by 6
  (F14). Stable.
- section: the heads are in `section-head-ink`. Draft.
- select: disabled is at `disabled-opacity`, and the invalid ring is by its tokens. The list opens
  over `motion-fast` on `layer-popover`. The list pads every row 4, and a group has no padding of
  its own (F10). Rows are `density.control` tall (F11).

  There is 8 between a lead and its label in the trigger too (F12). `swatch` is a general option of
  the field, the theme picker's part (F13). It has the look of every popup (F16). Stable.
- settings-dialog: the focus of an entry is by `focus-ring-width`. There are samples for
  `resetSection` and `resetSectionDetail`. Below 768, it is a sheet and a list of sections
  (`phoneBelow` `breakpoint-md`, F17). There is no blur (F18). The box has a `border-strong` edge on
  `elevation-dialog` (F19). Stable.
- status-line: stable.
- table: the keyboard focus of a card is by `focus-ring-width`. There are samples for its counted
  and interpolated words. Stable.
- text-field: disabled is at `disabled-opacity`, and the invalid ring is by its tokens. The focus of
  the issue mark is by `focus-ring-width`, and `phoneBelow` is `breakpoint-md`. There are samples
  for `errors` and `warnings`. The issue popover has the look of every popup, a `border-strong` edge
  on `elevation-pop` (F16). Draft.
- tooltip: it is on `layer-popover`. It is the library's one tooltip, and those of the rail and the
  switch field moved to it (F14). It waits 500 ms under the pointer, the primitive's own default
  with or without a provider. It shows immediately on keyboard focus (F15). Stable.
- top-bar: `phoneBelow` `breakpoint-md`. Stable.
- shell: the focus of the panel toggle is by the focus ring tokens. The bar of the content is
  `scrollbar-width` on a solid track. Its breakpoints are by `breakpoint-md` and `breakpoint-lg`,
  and the drawer slides over `motion-base`.

  The spec has the gate that an egui app passes before it follows the shell. Below 768, dialogs are
  sheets and a ConfirmDialog is a box (F17). The second press of Mod+K is held while a command runs
  (F23). Stable.
