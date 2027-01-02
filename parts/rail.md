# Rail

The app's places, down the start of the window. It has a head with the sidebar button and the name, groups
of entries, and a foot cell for the account. Expanded, an entry is its icon and label, with a description
under it when it has one. Collapsed, the rail is only its icons, and a tooltip names each one.

As a strip, it is a narrow column of icons over short labels. With `labels={false}`, a strip is icons
alone at the size of the collapsed rail. The end edge resizes the rail, and expands a collapsed rail when
the reader pulls it outward.

The rail also lists an app's own things, as the sidebar of a chat or notes app does. It then has titles
as written, folders that open, a menu on each entry, and the place shown on its wash alone. As an editor's
ribbon (`ribbon`), the presses that switch a sidebar beside it show the selection, and no place is marked.
The structured spec is [`rail.json`](rail.json).

Sources: sokkel-ui `packages/core/src/components/Rail.tsx` (`Rail`, `RailProps`, `RailGroup`,
`RailEntry`, `RailWords`/`RAIL_WORDS`, `rowClass`, `iconClass`, `HEAD_BUTTON`, `Strip`, `GroupRule`,
`COLLAPSED_WIDTH`, `RailParent`, `WithMenu`, `MENU_FADE`), `row-menu.tsx` (the menu's items, shared with
`Tree`), `ResizeHandle.tsx` (the edge), `GroupLabel.tsx` (the group title), `Count.tsx` (a count over an
icon), `RailDrops.tsx` (reordering), `shell-context.ts` (`ShellDrawer`, `ShellRailMode`,
`ShellFootCell`, `ShellDesktop`), `Shell.tsx` (the drawer and the foot row), `hooks/use-panel-size.ts`.
sokkel-egui: `crates/core/src/widgets/frame.rs` (`Rail`, `RailGroup`, `RailEntry`).

## Anatomy

| Piece | What it is |
|---|---|
| frame | The column, as tall as the window: `sidebar` ground, a 1px edge at its end |
| head | As tall as the top bar (`spacing-shell-top`), so the rule of the top bar ends level with it. It draws no rule of its own, in the frame or in the drawer. In the frame: the sidebar button, then the name (a link home with `markHref`). It has no mark. Collapsed: the button alone. In the drawer: the name, then the control at the end that closes the drawer |
| sidebar button | The `panel-left` icon in both states, first in the head. It collapses and expands the rail. It is at the same place in both states, and always in view, above the rail's edge. Its tooltip is below it, with its name and its keys. The keys are not there if the app uses them for something else |
| name | The app's name, cut with an ellipsis. An app with several workspaces can give the name of the workspace |
| groups | The title of a titled group is in upper case (`GroupLabel`), or with `titleStyle: 'sentence'` as written at the label's size. A group without a title is at the top. Collapsed, a rule replaces each title |
| sentence title | `titleStyle: 'sentence'`: the title as written (sentence case), `text.label` in `muted-foreground`, 20 from the rail's start, level with the entries' marks. It is for pinned items or projects, not for the app's sections |
| entry | A mark (an icon, a color `dot`, or nothing in a rail of text), a label and an optional `description` under the label. At its end is a count, a value, an unread dot or a parent's chevron. The active one has a 2 wide bar at its start over a wash. An entry with `onSelect` in place of `href` is a press. It looks the same but is a button, it is pressed while active, and it changes no address. It is marked more quietly than the place shown (pressed). In a ribbon, a press while active is marked as the place shown would be, and no place is marked |
| entryIcon | The mark of an expanded entry: its icon, color dot or nothing, in the row's ink. It is in the accent only while the entry is a press that is on |
| parent | An entry with `entries`. Expanded, a chevron at its end folds them under it, aligned under its label. A parent with a page of its own has its own chevron button. A parent without one folds on a press anywhere on its row. Collapsed or in a strip, it opens them in a flyout beside the rail |
| open icon | A parent's `openIcon` (a folder that opens). While the parent is unfolded, it is drawn in the place of its icon, and no chevron is drawn. On a parent with a page of its own, the icon is a button of its own (the fold button). It is 28 square over the icon's place, 6 from the row's start. The parent's label names it, with `aria-expanded`. The link beside it leads to the page |
| entry menu | A more button, when `actions` gives the entry items. It is parts/button's ghost xs square, the ellipsis, at the row's end, 4 in (32 in, beside a chevron). It shows while the pointer is over the row, while it has keyboard focus or while its menu is open. The row's count, value or dot is then hidden, and its words fade under the button. It is a Tab stop after the entry, named "Actions for {item}". It opens the items in parts/dropdown-menu, 192 wide, aligned to its end. A right-click anywhere on the row opens the same items at the pointer. Only expanded rows and their children have it |
| wash entry | `activeStyle="wash"`: the place shown is on its wash alone, with no bar (the room for the bar is kept), and every corner is `radius-md` |
| icon entry | Collapsed, and in a strip without labels: a tile 36 wide and `density.row` tall. It has only its icon, with a count or dot at its corner, and a tooltip beside it names it |
| edge | `ResizeHandle` along the end edge, with an 8 wide area for presses. A 2 wide `primary` line shows while the pointer is over it, while it has the focus or while it is dragged |
| foot cell | The cell of the account control, `spacing-shell-foot` tall, level with the status line. In a shell with a foot, it is drawn in the shell's foot row on the foot's ground (`ShellFootCell`) |
| body | With `body`, app content replaces the groups (a tree with its search), under a row that goes back to the places ("All places"). With `places: 'above'`, it is under the places. Both then show at once, and there is no row back |
| strip | `variant="strip"`: 72 wide, with the workspace's tile at the top. Each entry is a 36 tile over its 11px label, and the foot's items are stacked at the bottom. It does not collapse or resize. With `labels={false}` it is the size of the collapsed rail: 57 wide, with its tile the head's 32. This is for an icon strip beside a sidebar of the app's own. Each entry is then an icon entry that a tooltip names. The flyout of a parent and the rules of the groups are as in the collapsed rail (a rule before each group after the first). Its tile is still a link to `markHref`, and its foot's items are still stacked at the bottom, 4 apart |
| scroll fade | For a narrow column (collapsed, or a strip with or without labels) whose places are taller than it. It scrolls by wheel, touch and keyboard, never sideways. No scroll bar takes its width, and each entry keeps its width. Its top edge fades out while there is more above, and its bottom edge while there is more below. Each fade grows in as the column leaves that end. A place reached by keyboard scrolls clear of the fades. The fade is a mask, with no color of its own. The expanded rail keeps the platform's scroll bar |
| strip account | The account (`AccountMenu`) in a strip's foot, with or without labels. It has its compact face: only the avatar, centered on a square tile as large as the strip's other foot controls. The library's tooltip shows the person's name. Its menu opens beside the strip, level with its foot. It takes this from the strip (`RailStripFoot`), whatever `collapsed` says |

The places (`groups`) are data (`RailGroup`: `{ id, title?, titleStyle?, entries, onReorder? }`; `RailEntry`:
`{ id, label, description?, icon?, openIcon?, href?, active?, count?, countTone?, value?, unread?, dot?,
keywords?, entries?, drop? }`),
the same on every target. The command palette lists them too (`placeCommands`).

## Options

- `variant`: `nav` (default) or `strip`.
- `labels`: in a strip, whether each entry draws its short label (default `true`). `false` draws
  the strip at the size of the collapsed rail, and keeps its foot and its tile's link home. A `nav` rail
  ignores it.
- `value` on an entry: a short reading of the place, already written by the app, such as `75%` or
  `315 KB/s`. It is at the end of the expanded row, and the label is cut before the value is. An entry
  shows one thing at its end: its count, or else its value, or else its unread dot. A collapsed rail
  and a strip leave it out.
- `countTone` on an entry: how its count over the icon looks, in a collapsed rail and a strip. `quiet` (the
  default) is gray, for a total and for things that wait. `critical` is in the critical color. Use it only
  for something wrong that a person must look at, such as open alerts.
- `collapsed` with `onCollapsedChange`. Without the handler there is no sidebar button. Give it in every app
  with a `nav` rail, so that a person finds the button at the same place in each app.
- `size` with `onSizeChange`. Without them, the rail keeps its own size, from `defaultSize`, between
  `minSize` 200 and `maxSize` 360. `defaultSize` is 240, or 264 in a desktop window with the window's buttons. `resizable={false}` keeps the size fixed.
- `name`, `markHref`, `foot`.
- `mark`: in a strip, the mark on its tile. A `nav` rail draws no mark ("Why there is no mark", below).
- `expanded` with `onExpandedChange`, or `defaultExpanded`. A parent that is or holds the active
  entry starts unfolded. If the active entry later moves to a parent or into it, that parent unfolds,
  however the entry was reached. The others stay as the reader left them. If the app keeps `expanded`,
  `onExpandedChange` tells the app of this. `defaultFlyout` names a flyout that is open at the start.
- `body` with `view` (`places` or `body`) and `onViewChange`.
- A group's `titleStyle`: `caps` (the default) is small, upper case and tracked. `sentence` is as
  written, at the label's size.
- A parent's `openIcon`: its icon while it is unfolded, in place of its chevron.
- `actions(entry)`: the menu items of an entry (`DataAction`s, as parts/tree's `actions`), from its more
  button and a right-click. An entry that gets nothing, or only separators, has no menu.
- `activeStyle`: `bar` (the default) is the accent bar over the wash. `wash` is the wash alone.
- `ribbon`: an editor's ribbon (off by default), below.
- Context made explicit (rule 2):
  - `narrowed`: the shell's `railMode="collapsed"`, `useRailMode`, or an open panel on a window
    under 1280 (`ShellRailMode`). The rail draws collapsed, whatever the app sets. Its sidebar
    button and its edge widen it until this request changes.
  - `inDrawer`: the shell's drawer below 768 (`ShellDrawer`). The rail is drawn expanded, without
    its edge. The head's control closes the drawer, with the shell's `close` word.
  - `docked`: a shell with a foot (`ShellFootCell`). The foot cell is in the shell's foot row, under any
    bottom strip. In a shell with no foot, it stays in the rail.
  - `trafficLights`: a desktop window with its title bar hidden (`ShellDesktop`). The head leaves
    `spacing-traffic-lights` at its start and drags the window.
    - The sidebar button is directly after that room in both states, so it never moves. The name is
      after the button.
    - The content of the rail is 12 further in, and the collapsed rail is 81 wide. Thus the icons are
      centered under the window's buttons in both states, and the edge runs straight up past them.
    - The button is beside the collapsed rail, over the start of the top bar. The top bar leaves room
      for it: the button, then 8. The button is still the rail's own control, so a press moves no focus.
    - In a shell with no top bar, the button and the name are in a row 40 tall below the head, in both
      states.
    - In full screen, and on Linux and Windows, no buttons are at the start. The head is then the same as
      in a browser.

## The start of the window

One rule is the same in a browser and in a desktop window, and in an app and an editor:

1. The window's own buttons, where the system draws them at the start.
2. The sidebar button.
3. The name of the app or the workspace while the sidebar is open. In an editor, the trail.

Without the window's buttons, the sidebar button is 12 from the window's start. Its icon is then level
with the icons of the entries. An editor has no rail. Its top bar draws the button
([`top-bar`](top-bar.md), `sidebar`), and it folds the start pane ([`dock-layout`](dock-layout.md),
`toggleOutside`).

**Why there is no mark.** A control that is hidden behind a mark is found only by chance, and never with
a finger. A mark beside the button takes the room of the name. The system already shows which app it is:
the Dock, the taskbar or the browser's tab. The sign-in screen keeps the mark.

## Ribbon

An editor keeps a strip at the start of the window, most often without labels. Its presses switch a
sidebar beside it: Pages, Search and Tags. Each is an entry with `onSelect`, and is `active` while its
column shows. A place or two can be among them, such as Home.

Without `ribbon`, the place shown has the wash, and an active press has the accent on its icon alone. Both
show at once, as a rail of places with a press or two beside them needs. In a ribbon, readers think that
the washed place is the selection. When the sidebar is folded, that place is the one marked entry, and a
press on it opens nothing.

With `ribbon`, the presses show the selection. A press while active has the active paints of its
piece in place of the pressed ones, with `aria-pressed`. For an icon entry and a strip tile this is the
wash. For an expanded row it is the wash and bar (or the wash alone with `activeStyle="wash"`).

No place is marked as shown, whatever its `active` says. A parent, a collapsed parent or a flyout's row
that holds the place is not marked either. Each is drawn at rest, hover and focus as usual. With the
sidebar folded, nothing is marked. With Pages open, only Pages is marked.

The place shown keeps `aria-current="page"` in a ribbon. The attribute is still true, and a screen
reader reads it as "current page", which is different from the "pressed" of a press. The ribbon removes
the confusion of two marks that look like one selection. This confusion does not affect a person who uses
a screen reader. Without the attribute, that person would not know where they are. A renderer with no such
attribute tells the place as its platform tells the current one.

Use it for a rail whose presses fold a column beside it. Do not use it for a rail of places. Also do not
use it for one with a press or two beside its places, where the place shown is the selection. Any
variant takes it, but an editor's ribbon is most often a strip without labels.

## Sizes

| | Regular | Compact | |
|---|---|---|---|
| Head | 46 | 46 | `spacing-shell-top`; pad 12, gap 8; the sidebar button 32 square, `radius-md`, icon 16 |
| Entry | 40 | 34 | `density.row`. A finger (44) tall below 768. Pad 12 both ends, with the 2 wide bar inside the start pad; gap 12; icon 16; `text.body` |
| Described entry | at least 40 | at least 34 | grows with its description (`text.help`); pad 6 down; the icon and the end are level with the label |
| Icon entry | 40 x 36 | 34 x 36 | collapsed, and a strip's without labels; icon 16 |
| Strip account | 36 | 32 | `density.control-lg` square, `radius-md`; the avatar 32, round |
| Strip account without labels | 32 | 28 | `density.control` square, `radius-md`; the avatar 24, round |
| Foot cell | 46 | 46 | `spacing-shell-foot` |

These are fixed at both densities:

- **Rail:** 240 wide (200 to 360). In a desktop window with the window's buttons it is 264, because the buttons
  come before the name. It is also 264 when that window is in full screen. Collapsed it is 57 (3.5rem and its edge), or 81 under a window's
  buttons. A strip is 72, and a strip without labels is 57 (its tile 32, as the head's).
- **Groups:** they pad 8 across, with entries 4 apart. A group title has 16 above it, a 20 line and 6
  below. It is 8 in (16 from the rail's start), in `text.badge`, upper case and tracked 0.025em. A
  collapsed rail keeps the same room and centers its 1px rule in that 20 line. A group without a title at
  the top keeps 4 above its first entry, as room for the entry's focus look.
- **Entries:** expanded entries have `radius-sm` at the start corners and `radius-md` at the end. A child
  row pads its start 38 under a parent with an icon, so that its label is under the parent's label. In a
  rail of text it pads 22. The chevron button is 28, 4 from the row's end.
- **Marks:** a count over an icon is 16 tall, fully round, 11 text at 500, and 99+ above 99. It is gray, or in
  the critical color with `countTone: critical`. The unread dot is 8.
- **Edge:** it moves 16 for each press.
- **Flyout and tooltip:** a flyout is at least 176 wide. It is 12 beside a collapsed rail or a strip
  without labels, and 8 beside a labeled strip. A tooltip is the library's one (`parts/tooltip`), 8 away.

The width eases over `motion-base` (200 ms) as far as motion allows. Meanwhile, the content of the rail
does not move. It is laid out at the expanded width, and the edge passes over it. The icons replace it
when the rail is as narrow as they are. The sidebar button and each icon are at the same place in both
states.

A narrow column that scrolls fades 40 at each edge (at most 12 percent of its height). Each fade is full
when the column is 96 from that end. When a place reached by keyboard scrolls into view, the column keeps
40 clear at either end.

When the place shown changes, also without a press on the rail, the places scroll one time, as little as
possible, until its entry is in view. This also occurs when the rail is first drawn. If its parent is
folded, the parent comes into view. An entry in view does not move, so a press never moves it under the
pointer. After that, the places stay where a person scrolls them.

## States and tokens

| State | Piece: paint |
|---|---|
| rest | frame: `sidebar`, ink `sidebar-foreground`, edge `border-strong`. sidebar button: `muted-foreground`. a strip's mark: `primary` / `primary-foreground`. name: `text.detail-title` tracked -0.025em. group title: `muted-foreground`, `text.badge`. entry: ink `muted-foreground`, no ground. description: `muted-foreground`, `text.help`. count: `foreground` at 500. value: `muted-foreground` at 400. unread dot: `foreground`. chevron: `muted-foreground`. corner count: `muted-foreground` / `sidebar` at 500, ringed 2 in `sidebar`. alert count (`countTone: critical`): the same, `critical` / `critical-foreground` |
| hover | entry, icon entry, sidebar button: ground `hover`, ink `foreground`. chevron button: ground `hover`. strip entry: ink `foreground`, and its tile `hover`. strip account: ground `hover` |
| focus (keyboard) | every control of the rail (the sidebar button, the home link, a strip's tile, an expanded, icon or strip entry, a parent's chevron or fold button, an entry's more button): the button's own focus look, a 2px `ring` outline 2 off. edge: its line shows |
| active | entry: ground `sidebar-accent`, ink `sidebar-accent-foreground` at 450, a 2 wide `sidebar-primary` bar at its start. Hover does not change it. Its description: `sidebar-accent-foreground/75`. icon entry and strip tile: `sidebar-accent` / `sidebar-accent-foreground`. In a ribbon, a press while active has this state, and a place never has it |
| pressed | a press entry while active, beside the place shown, outside a ribbon: no wash and no bar. entry and strip entry: ink `foreground` at 450. entry icon: `sidebar-primary`. icon entry and strip tile: ink `sidebar-primary`, no ground |
| holding | a parent that is unfolded over the active entry, outside a ribbon: ink `foreground` at 450 |
| sentence title | `muted-foreground`, `text.label`, as written |
| wash entry | as an entry, but active: ground `sidebar-accent`, ink `sidebar-accent-foreground` at 450, no bar, and `radius-md` on every corner |
| fold button | the icon in the row's ink (`muted-foreground`; `sidebar-accent-foreground` active, `foreground` holding); hover: ground `hover`, ink `foreground` |
| more button | `muted-foreground`, parts/button's ghost; hover: ground `hover`, ink `foreground`. It is hidden until the pointer is over the row, it has keyboard focus or its menu is open |
| open | a collapsed parent or a strip parent while its flyout is open, and the strip's account while its menu is open: ground `hover`. The chevron of an unfolded parent turns 90 degrees |
| collapsed | icons alone, with `border-strong` rules in the places of the titles |
| dragging | the edge's line shows |
| docked | foot cell: `page-foot-ground` under a `page-foot-line` rule, ink `sidebar-foreground`, and its end edge `border-strong` |
| drawer | expanded, with no edge. The head's control closes the drawer |

## Keyboard

- Tab reaches the sidebar button, the home link, each entry, each entry's more button after it, and the
  edge. For a parent it reaches its row, or its link and its chevron or fold button.
- Mod+B presses the sidebar button. It is quiet in an editor of rich text, where the keys make text bold.
  A binding of the app's own comes first.
- Enter follows an entry's link. On a parent without a page of its own, it folds or unfolds the parent.
  On a collapsed parent, it opens the flyout.
- In the expanded rail, ArrowRight unfolds the focused parent. ArrowLeft folds it. From one of its
  entries, ArrowLeft folds the parent and moves the focus to its row (`RailParent`'s `keys`).
- On a collapsed rail's edge, Enter, Space or ArrowRight expand the rail (`ResizeHandle`'s
  `onExpand`).
- On the expanded rail's edge, ArrowLeft and ArrowRight move the edge 16 for each press. Home and End go
  to the narrowest and the widest. Enter, or a double click, sets `defaultSize` again.
- In a group with `onReorder` inside `RailDrops`, Alt with ArrowUp or ArrowDown moves the focused
  entry one place, and the focus stays on it.
- Enter, Space or ArrowDown on an entry's more button opens its menu, with the focus on the first item.
- Escape closes an open flyout. It also closes an entry's menu, and the focus goes back to its more
  button. In the drawer it closes the drawer (the shell's).

For a screen reader, the name of a collapsed entry includes its count or its unread mark. The name of the
account button includes the person and the detail. The edge of a collapsed rail is a button that opens the
rail.

## Words

`RAIL_WORDS`: `collapse` "Collapse the navigation", `expand` "Expand the navigation", `resize`
"Resize the navigation", `unread` "Unread" (the dot's name), `places` "All places" (the row back
from a body), `actions` "Actions for {item}" (an entry's more button, `rail.actions`). In the
drawer, the head's control has the shell's `close` word. The app gives its name, every group title,
label, description and keyword, and the title of a body.

## Renderer-specific

- **sokkel-ui:** entries and the home link are `Link`, drawn as the app's `LinkProvider` says.
  - The active entry has `aria-current="page"`, in a ribbon too, where it is drawn at rest.
  - Tooltips are the library's one (`parts/tooltip`), and flyouts are Base UI's popover. A flyout that the
    keyboard opens gives the focus to its first entry.
  - Only inside `RailDrops` does reordering load the drag engine.
  - A body stays mounted while it is hidden.
  - In a desktop window the head is a drag region.
- **sokkel-egui:** there are no URLs, so a press sets the app's active place.
  - The rail fills the rect that the `Shell` gives it. A width that the reader drags is app state, and the
    `Shell` is told of it.
  - The name of a collapsed entry shows in the library's tooltip.
  - As of ec82cfe, a parent that is or holds the active entry starts unfolded. A parent that the active
    entry later moves to or into unfolds. The widget keeps the unfolded set, and the app cannot keep
    `expanded`.
  - An entry's menu is the library's `DropdownMenu` from its more button, and its context form at the
    pointer on a secondary click. Both have the same `MenuItem`s, as the tree's row menu. The chosen item
    comes back as a `RailAction` (the entry's id and the item's index) for the app to apply.

## In cells

A terminal draws the four options of an app's own list as the cells note says:

- **A sentence title:** as written, in muted ink, from the entries' icon column. A caps title starts in
  the same column.
- **An open icon:** in the icon's column of an unfolded parent, with no chevron. On a parent with a page
  of its own, that column is a stop of its own after the row. The status line shows the parent's label
  and what Enter does to it in words. These are `foldingRail.unfold` (Unfold) while folded and
  `foldingRail.fold` (Fold) while open. The reason is that a chevron glyph alone tells a symbol, not a
  state (sokkel-tui's proposal c116).
- **The active entry:** on its wash, with no bar glyph.
- **An entry's menu:** from its more button (the ellipsis in the row's last three columns), a Tab stop
  after the entry. It shows while the row has focus, hover or its menu open. Enter, Space or Down opens
  the menu under the row. The right button of a terminal is the terminal's own, so there is no
  right-click menu in cells. The more button is the way to the menu, as in parts/tree's cells.

In a ribbon, a press while active takes the cells of the active entry in its form, and no place is marked.

## Where sokkel-egui differs today

As of ed5558c, two things are not built. The content of the rail does not stay still while its width
eases. With `trafficLights`, the mark is not the toggle, and the rail is not centered under the window's
buttons.

As of 82ee4f5, built. For collapseWith there is Rail::collapse_with(RailCollapse::Mark). The mark
toggles in both states, and the drawer and a rail with no mark keep the head's control. A parent that is
or holds the active entry starts unfolded, and one that the active entry later moves to or into unfolds.

A described entry takes the line heights of its label and description from the tokens (body and
text.help), as describedEntry says. A group's title line takes the line height of text-xs, and the
collapsed rail centers its rule in that line. The tasks and analytics rails match web shots at 0.38.3 to
the pixel.

Built since (to ebf2a56): unread dots, a collapsed parent's flyout, resizing by the end edge, the strip,
and reordering by drag and Alt+arrows. A pressed entry has the accent on its icon alone in the expanded
and collapsed rail, the strip and the flyout.

Built since (to 7cd68d3): the strip without labels (labels false) at the size of the collapsed rail. Each
place is an icon that a tooltip names, and its foot is stacked at the bottom. The account has its compact
face in a strip's foot.

Built since (to f8d12ea), the four options of the app's own list:

- A sentence title (`RailGroup::title_style(RailTitleStyle::Sentence)`).
- A parent's open icon (`RailEntry::open_icon`), with its fold button on a parent with a page of its own.
  `RailEntry::page(false)` is for a parent without a page, which folds on a press on its row.
- An entry's menu (`Rail::actions`, `rail.actions`): `MenuItem`s through `DropdownMenu`, as the tree's row
  menu takes them. A secondary click opens the same items, and the chosen item is a `RailAction`.
- The wash alone (`RailActiveStyle::Wash`, in the flyout too).

With these came `RailEntry::text`, an entry with no mark (collapsed, its initial). ArrowRight and
ArrowLeft fold a parent from its row or from one of its entries.

Built since (to 0d60e20): the places scroll under the head while they are taller than the rail (an egui
ScrollArea). The head stays, and a strip's foot stays under them, 12 under the last group inside the
scroller. Over a body, the places take at most half the rail, and the body takes the rest. A strip with
labels does the same, as of 53abe43. The shell's rail mode narrows the rail (RailMode::Collapsed), and its
mark widens it for the reader. The shell also takes the places of the phone's tab bar from the rail
(PhoneNav::Tabs, patterns/shell).

Built since (to ed5558c): the ribbon as Rail::ribbon. Built since (to 82ee4f5): markHref as Rail::home,
with the head's mark and name and a strip's tile as one link home. For expanded and onExpandedChange
there is Rail::expanded, which the app keeps.

- **The place shown in view:** as of ed5558c, not built.
- **Scroll fade:** as of ed5558c, not built. The places scroll in a vertical egui ScrollArea (never
  sideways), with the scroll bar that the app's egui style draws and no edge fade.

## Where sokkel-tui differs today

As of c92d0cf, built, as the cells note says (open questions, C29):

- the strip with and without labels
- the account's compact face
- foot items stacked up from the foot row
- the link home
- reordering on , and . in a group that reorders

With the pin at 1b8d8e7, the four options of the app's own list are built:

- A sentence title (`RailTitleStyle::Sentence`). It is in the entries' icon column, as the cells note now
  says (its proposal c116).
- A parent's open icon (`RailEntry::open_icon`), with its fold button on a parent with a page of its own
  (`RailEntry::own_page`, `ShellApp::fold`).
- An entry's menu from its more button (`RailEntry::actions`, `ShellApp::rail_action`, `rail.actions`),
  with no right-click.
- The wash alone (`RailActiveStyle::Wash`).

With these came the rows' hover ground, the holding parent, and ArrowRight and ArrowLeft to fold a parent.
With the pin at dc8852e, the state of the fold button is told in words: the parent's label and Unfold or
Fold (`foldingRail.unfold`, `foldingRail.fold`).

- **The place shown in view:** as of ce4d82d, not built.
- **Scroll fade:** as of ce4d82d, not built. The places do not scroll. Rows that reach the foot
  are not drawn, and nothing shows that there is more below.
