# Rail

The app's places down the window's start. A head with the mark and the name, groups of entries,
and a foot cell for the account. Expanded, an entry is its icon and label, with a description
under it when it has one. Collapsed, the rail is its icons alone, each named in a tooltip. As a
strip, it is a narrow column of icons over short labels, or with `labels={false}` icons alone at
the collapsed rail's size. Its end edge resizes it, and pulled
outward expands a collapsed rail. It also lists an app's own things, as a chat or notes app's
sidebar does: titles as written, folders that open, a menu on each entry, and the place shown on its
wash alone. As an editor's ribbon (`ribbon`), the presses that switch a sidebar beside it carry the
selection, and no place is marked. The structured spec is [`rail.json`](rail.json).

Sources: sokkel-ui `packages/core/src/components/Rail.tsx` (`Rail`, `RailProps`, `RailGroup`,
`RailEntry`, `RailWords`/`RAIL_WORDS`, `rowClass`, `iconClass`, `HEAD_BUTTON`, `Strip`,
`GroupRule`, `COLLAPSED_WIDTH`, `RailParent`, `WithMenu`, `MENU_FADE`), `row-menu.tsx` (the
menu's items, shared with `Tree`),
`ResizeHandle.tsx` (the edge), `GroupLabel.tsx` (the group title), `Count.tsx` (a count over an
icon), `RailDrops.tsx` (reordering), `shell-context.ts` (`ShellDrawer`, `ShellRailMode`,
`ShellFootCell`, `ShellDesktop`), `Shell.tsx` (the drawer and the foot row),
`hooks/use-panel-size.ts`. sokkel-egui: `crates/core/src/widgets/frame.rs` (`Rail`, `RailGroup`,
`RailEntry`).

## Anatomy

| Piece | What it is |
|---|---|
| frame | The column, the window's full height: `sidebar` ground, a 1px edge at its end |
| head | As tall as the top bar (`spacing-shell-top`), so the top bar's rule ends level with it. It draws no rule of its own, in the frame or in the drawer. Expanded: the mark and the name (one link home with `markHref`), then the collapse control at its end, or in the drawer the control that closes the drawer. With `collapseWith="mark"` the mark collapses the rail instead, showing the collapse icon under the pointer, the name alone is the link home, and the control at the end is gone (in the drawer, and with no mark, the head is as without it). Collapsed: the mark alone, which expands the rail and shows the expand icon under the pointer. As a toggle the mark has a tooltip beside it with its name |
| groups | A titled group's title in upper case (`GroupLabel`), or with `titleStyle: 'sentence'` as written at the label's size; a group without a title stands at the top. Collapsed, a rule takes each title's place |
| sentence title | `titleStyle: 'sentence'`: the title as written (sentence case), `text.label` in `muted-foreground`, 20 from the rail's start, level with the entries' marks; for pinned items or projects rather than the app's sections |
| entry | Mark (an icon, a color `dot`, or nothing in a rail of text), label, optional `description` under the label, and at its end a count, an unread dot or a parent's chevron. The active one wears a 2 wide bar at its start over a wash. An entry with `onSelect` in place of `href` is a press: the same face as a button, pressed while active, changing no address, and marked more quietly than the place shown (pressed). In a ribbon a press while active is marked as the place shown would be, and no place is marked |
| entryIcon | An expanded entry's mark: its icon, color dot or nothing, in the row's ink; in the accent alone while the entry is a press that is on |
| parent | An entry with `entries`. Expanded, a chevron at its end folds them under it, lined up under its label. A parent with a page of its own has its own chevron button; one without folds on a press anywhere on its row. Collapsed or in a strip, it opens them in a flyout beside the rail |
| open icon | A parent's `openIcon` (a folder that opens): drawn in its icon's place while it is unfolded, and no chevron is drawn. On a parent with a page of its own the icon is a button of its own (the fold button), 28 square over the icon's place, 6 from the row's start, named by the parent's label with `aria-expanded`; the link beside it leads to the page |
| entry menu | With `actions` giving an entry items: a more button (parts/button's ghost xs square, the ellipsis) at the row's end, 4 in (32 in, beside a chevron), shown while the row is pointed at, holds keyboard focus or its menu is open, its count or dot hidden and its words faded under it; a Tab stop after the entry, named "Actions for {item}". It opens the items in parts/dropdown-menu, 192 wide, aligned to its end; a right-click anywhere on the row opens the same items at the pointer. Expanded rows and their children only |
| wash entry | `activeStyle="wash"`: the place shown on its wash alone, no bar (its room kept), every corner `radius-md` |
| icon entry | Collapsed, and in a strip without labels: a tile 36 wide and `density.row` tall, its icon alone, a count or dot at its corner, named in a tooltip beside it |
| edge | `ResizeHandle` along the end edge: an 8 wide hit area, a 2 wide `primary` line while hovered, focused or dragged |
| foot cell | The account control's cell, `spacing-shell-foot` tall, level with the status line. In a shell with a foot it is drawn in the shell's foot row on the foot's ground (`ShellFootCell`) |
| body | With `body`, app content in place of the groups (a tree with its search), under a row back to the places ("All places"); with `places: 'above'`, under the places, both shown at once and no row back |
| strip | `variant="strip"`: 72 wide, the workspace's tile at the top, each entry a 36 tile over its 11px label, the foot's items stacked at the bottom. It neither collapses nor resizes. With `labels={false}` it is the collapsed rail's size, for an icon strip beside a sidebar of the app's own: 57 wide, its tile the head's 32, each entry an icon entry named in a tooltip, a parent's flyout and the groups' rules as the collapsed rail draws them (a rule before each group after the first), and still its tile a link to `markHref` and its foot's items stacked at the bottom, 4 apart |
| scroll fade | A narrow column, collapsed or a strip (with or without labels), whose places are taller than it: it scrolls by wheel, touch and keyboard with no scroll bar taking its width and never sideways, each entry keeping its width. Its top edge fades out while more waits above and its bottom edge while more waits below, each fade growing in as the column leaves that end, and a place reached by keyboard scrolls clear of the fades. The fade is a mask, with no color of its own. The expanded rail keeps the platform's scroll bar |
| strip account | The account (`AccountMenu`) in a strip's foot, with or without labels: its compact face, the avatar alone centered on a square tile as large as the strip's other foot controls, the person's name in the library's tooltip, its menu opening beside the strip, level with its foot. It takes this from the strip (`RailStripFoot`), whatever `collapsed` says |

The places are data (`RailGroup`: `{ id, title?, titleStyle?, entries, onReorder? }`; `RailEntry`:
`{ id, label, description?, icon?, openIcon?, href?, active?, count?, unread?, dot?, keywords?,
entries?, drop? }`),
the same on every target. The command palette lists them too (`placeCommands`).

## Options

- `variant`: `nav` (default) or `strip`.
- `labels`: in a strip, whether each entry draws its short label (default `true`). `false` draws
  the strip at the collapsed rail's size, keeping its foot and its tile's link home; a `nav` rail
  ignores it.
- `collapsed` with `onCollapsedChange`. Without the handler there is no collapse control.
- `size` with `onSizeChange`, else the rail holds its own from `defaultSize` (240), between
  `minSize` 200 and `maxSize` 360. `resizable={false}` keeps it fixed.
- `mark`, `name`, `markHref`, `foot`.
- `collapseWith`: `button` (the default), the control at the head's end; or `mark`, the mark's tile
  as the toggle in both states.
- `expanded` with `onExpandedChange`, or `defaultExpanded`. A parent that is or holds the active
  entry starts unfolded, and one the active entry moves to or into later unfolds however it was
  reached, the others staying as the reader left them; held from outside, `onExpandedChange` hears
  it. `defaultFlyout` names a flyout open at the start.
- `body` with `view` (`places` or `body`) and `onViewChange`.
- A group's `titleStyle`: `caps` (the default), small, upper case and tracked; or `sentence`, as
  written at the label's size.
- A parent's `openIcon`: its icon while unfolded, in place of its chevron.
- `actions(entry)`: an entry's menu items (`DataAction`s, as parts/tree's `actions`), from its more
  button and a right-click; an entry given nothing, or only separators, has no menu.
- `activeStyle`: `bar` (the default), the accent bar over the wash; or `wash`, the wash alone.
- `ribbon`: an editor's ribbon (off by default), below.
- Context made explicit (rule 2):
  - `narrowed`: the shell's `railMode="collapsed"`, `useRailMode`, or an open panel on a window
    under 1280 (`ShellRailMode`). The rail draws collapsed whatever the app holds, and its mark and
    edge widen it until the ask changes.
  - `inDrawer`: the shell's drawer below 768 (`ShellDrawer`). The rail is drawn expanded, without
    its edge, and the head's control closes the drawer with the shell's `close` word.
  - `docked`: a shell with a foot (`ShellFootCell`). The foot cell stands in the shell's foot row,
    under any bottom strip; in a shell with no foot it stays in the rail.
  - `trafficLights`: a desktop window with its title bar hidden (`ShellDesktop`). The head leaves
    `spacing-traffic-lights` at its start and drags the window. The mark and the name stand
    in a row 40 tall just below the head. In a rail that collapses the mark is the toggle in both
    states, as with `collapseWith="mark"`, and the name alone is the link home: nothing stands
    beside the window's buttons. What the rail holds stands 12 further in, and collapsed it is 81
    wide, so the mark and the icons are centered under the buttons in both states and the edge runs
    straight up past them.

## Ribbon

An editor keeps a strip at the window's start, most often without labels, whose presses switch a
sidebar beside it: Pages, Search and Tags, each an entry with `onSelect` and `active` while its
column shows, with a place or two among them, such as Home. Without `ribbon` the place shown wears
the wash and an active press the accent on its icon alone, both at once, as a rail of places with a
press or two beside them needs. In a ribbon readers take the washed place for the selection: with
the sidebar folded it is the one marked entry, and pressing it opens nothing.

With `ribbon` the presses carry the selection. A press while active wears the active paints of its
piece in place of the pressed ones: an icon entry's and a strip tile's wash, an expanded row's wash
and bar (or the wash alone with `activeStyle="wash"`), with `aria-pressed`. No place is marked as
shown, whatever its `active` says, nor a parent, a collapsed parent or a flyout's row holding it:
each is drawn at rest, hover and focus as ever. With the sidebar folded nothing is marked; with
Pages open, Pages alone is.

The place shown keeps `aria-current="page"` in a ribbon. The attribute is still true, and a screen
reader says it as "current page", a different thing from a press's "pressed", so the confusion the
ribbon takes away, two marks seen as one selection, does not reach a reader that hears them; taking
it away would hide where the reader is. A renderer with no such attribute says the place as its
platform says the current one.

Use it for a rail whose presses fold a column beside it; leave it off for a rail of places, and for
one with a press or two beside its places, where the place shown is the selection. Any variant takes
it, though an editor's ribbon is most often a strip without labels.

## Sizes

| | Regular | Compact | |
|---|---|---|---|
| Head | 46 | 46 | `spacing-shell-top`; pad 12, gap 8; mark tile 32 square, `radius-md` |
| Entry | 40 | 34 | `density.row`; a finger (44) tall below 768. Pad 12 both ends, the 2 wide bar inside the start pad; gap 12; icon 16; `text.body` |
| Described entry | at least 40 | at least 34 | grows with its description (`text.help`); pad 6 down; the icon and the end level with the label |
| Icon entry | 40 x 36 | 34 x 36 | collapsed, and a strip's without labels; icon 16 |
| Strip account | 36 | 32 | `density.control-lg` square, `radius-md`; the avatar 32, round |
| Strip account without labels | 32 | 28 | `density.control` square, `radius-md`; the avatar 24, round |
| Foot cell | 46 | 46 | `spacing-shell-foot` |

Fixed at both densities: the rail 240 wide (200 to 360), 57 collapsed (3.5rem and its edge; 81 under a window's buttons), 72 as
a strip, 57 as a strip without labels (its tile 32, as the head's). Groups pad 8 across, entries 4 apart. A group title has 16 above it, a 20 line and 6 below,
8 in (16 from the rail's start), in `text.badge`, upper case and tracked 0.025em. A collapsed rail
keeps the same room and centers its 1px rule in that 20 line. A group without a title at the top
keeps 4 above its first entry, room for the entry's focus look. Expanded entries have `radius-sm` at
the start corners and `radius-md` at the end. A child row pads its start 38 under a parent with an
icon, so its label stands under the parent's, and 22 in a rail of text. The chevron button is 28,
4 from the row's end. A count over an icon is 16 tall, fully round, 11 text at 500, and 99+ above
99. The unread dot is 8. The edge moves 16 a press. A flyout is at least 176 wide, 12 beside a
collapsed rail or a strip without labels (8 beside a labeled strip). A tooltip is the library's one (`parts/tooltip`), 8 away. The width
eases over `motion-base` (200 ms) as far as motion allows. What the rail holds stands still
meanwhile, laid out at the expanded width with the edge passing over it, and gives way to the icons
once the rail is as narrow as they are: the mark and each icon stand at the same place in both
states. A narrow column that scrolls fades 40 at each edge (at most 12
percent of its height), each fade full once the column is 96 from that end, and keeps 40 at either
end clear when a place reached by keyboard scrolls into view.

## States and tokens

| State | Piece: paint |
|---|---|
| rest | frame: `sidebar`, ink `sidebar-foreground`, edge `border-strong`. mark: `primary` / `primary-foreground`. name: `text.detail-title` tracked -0.025em. group title: `muted-foreground`, `text.badge`. entry: ink `muted-foreground`, no ground. description: `muted-foreground`, `text.help`. count: `foreground` at 500. unread dot: `foreground`. chevron: `muted-foreground`. corner count: `critical` / `critical-foreground` at 500, ringed 2 in `sidebar` |
| hover | entry, icon entry, collapse control: ground `hover`, ink `foreground`. chevron button: ground `hover`. strip entry: ink `foreground`, its tile `hover`. strip account: ground `hover` |
| focus (keyboard) | every control of the rail (the home link, the collapse control, the collapsed mark, an expanded, icon or strip entry, a parent's chevron or fold button, an entry's more button): the button's own focus look, a 2px `ring` outline 2 off. edge: its line shows |
| active | entry: ground `sidebar-accent`, ink `sidebar-accent-foreground` at 450, a 2 wide `sidebar-primary` bar at its start; hover leaves it as it is. Its description: `sidebar-accent-foreground/75`. icon entry and strip tile: `sidebar-accent` / `sidebar-accent-foreground`. In a ribbon, a press while active, and never a place |
| pressed | a press entry while active, beside the place shown, outside a ribbon: no wash and no bar. entry and strip entry: ink `foreground` at 450. entry icon: `sidebar-primary`. icon entry and strip tile: ink `sidebar-primary`, no ground |
| holding | a parent unfolded over the active entry, outside a ribbon: ink `foreground` at 450 |
| sentence title | `muted-foreground`, `text.label`, as written |
| wash entry | as an entry, but active: ground `sidebar-accent`, ink `sidebar-accent-foreground` at 450, no bar; `radius-md` all round |
| fold button | the icon in the row's ink (`muted-foreground`; `sidebar-accent-foreground` active, `foreground` holding); hover: ground `hover`, ink `foreground` |
| more button | `muted-foreground`, parts/button's ghost; hover: ground `hover`, ink `foreground`. Unseen until the row is hovered, holds keyboard focus or its menu is open |
| open | a collapsed parent or a strip parent while its flyout is open, and the strip's account while its menu is open: ground `hover`. An unfolded parent's chevron turns 90 degrees |
| collapsed | icons alone; `border-strong` rules in the titles' places |
| dragging | the edge's line shows |
| docked | foot cell: `page-foot-ground` under a `page-foot-line` rule, ink `sidebar-foreground`, its end edge `border-strong` |
| drawer | expanded, no edge, the head's control closes the drawer |

## Keyboard

- Tab reaches the home link, the head's control, each entry (a parent's row, or its link and its
  chevron or fold button), each entry's more button after it, and the edge.
- Enter follows an entry's link. On a parent without a page of its own it folds or unfolds it, and
  on a collapsed parent it opens the flyout.
- In the expanded rail, ArrowRight unfolds the focused parent. ArrowLeft folds it, and from one of
  its entries folds it and moves focus to its row (`RailParent`'s `keys`).
- On a collapsed rail's edge, Enter, Space or ArrowRight expand the rail (`ResizeHandle`'s
  `onExpand`).
- On the expanded rail's edge, ArrowLeft and ArrowRight move it 16 a press and Home and End go to
  the narrowest and the widest. Enter, or a double click, puts back `defaultSize`.
- In a group with `onReorder` inside `RailDrops`, Alt with ArrowUp or ArrowDown moves the focused
  entry a place, and focus stays on it.
- Enter, Space or ArrowDown on an entry's more button opens its menu, focus on the first item.
- Escape closes an open flyout, and an entry's menu (focus back on its more button). In the drawer
  it closes the drawer (the shell's).

## Words

`RAIL_WORDS`: `collapse` "Collapse the navigation", `expand` "Expand the navigation", `resize`
"Resize the navigation", `unread` "Unread" (the dot's name), `places` "All places" (the row back
from a body), `actions` "Actions for {item}" (an entry's more button, `rail.actions`). In the
drawer the head's control says the shell's `close`. The app gives its name, every group title,
label, description and keyword, and a body's title.

## Renderer-specific

- **sokkel-ui:** entries and the home link are `Link`, drawn as the app's `LinkProvider` says, and
  the active entry says `aria-current="page"`, in a ribbon too, where it is drawn at rest. Tooltips are the library's one (`parts/tooltip`) and
  flyouts Base UI's popover, and a flyout opened from the keyboard focuses its first entry. Reordering loads the drag engine only inside
  `RailDrops`. A body stays mounted while hidden. In a desktop window the head is a drag region.
- **sokkel-egui:** there are no URLs, so a press sets the app's active place. The rail fills the
  rect the `Shell` gives it, and a width the reader drags is app state the `Shell` is told. A
  collapsed entry's name shows in the library's tooltip. As of ec82cfe a parent that is or holds
  the active entry starts unfolded, and one the active entry later moves to or into unfolds; the
  unfolded set is kept inside the widget, with no `expanded` held from outside. An entry's menu is
  the library's `DropdownMenu` from its more button and its context form at the pointer on a
  secondary click, the same `MenuItem`s in both, as the tree's row menu; the item chosen comes back
  as a `RailAction` (the entry's id and the item's index) for the app to apply.

## In cells

A terminal draws the four as the cells note says: a sentence title as written in muted ink from the
entries' icon column, the column a caps title starts in too; an unfolded parent's open icon in its
icon's column with no chevron, and on a parent with a page of its own that column a stop of its own
after the row, the status line saying the parent's label and what Enter does to it in words,
`foldingRail.unfold` (Unfold) while folded and `foldingRail.fold` (Fold) while open, since a chevron
glyph alone says a symbol, not a state (sokkel-tui's proposal c116); the active entry on its
wash with no bar glyph; and an entry's menu from its more button (the ellipsis in the row's last
three columns), a Tab stop after the entry, shown while the row has focus, hover or its menu open,
Enter, Space or Down opening it under the row. A terminal's right button is its own, so there is no
right-click menu in cells: the more button is the menu's way, as in parts/tree's cells. In a ribbon a
press while active takes the cells of the active entry in its form, and no place is marked.

## Where sokkel-egui differs today

As of ed5558c, not built: what the rail holds standing still while its width eases, and with
`trafficLights` the mark as the toggle and the rail centered under the window's buttons.

As of 82ee4f5, built. collapseWith as Rail::collapse_with(RailCollapse::Mark): the mark toggles in
both states, the drawer and a rail with no mark keep the head's control. A parent that is or holds
the active entry starts unfolded, and one the active entry later moves to or into unfolds. A
described entry takes its label and description line heights from the tokens (body and text.help),
as describedEntry says, and a group's title line takes text-xs's line height; the collapsed rail
centers its rule in that line. The tasks and analytics rails match web shots at 0.38.3 to the pixel.
Built since (to ebf2a56): unread dots, a collapsed parent's flyout, resizing by the end edge, the
strip, reordering by drag and Alt+arrows, and a pressed entry wearing the accent on its icon alone
in the expanded and collapsed rail, the strip and the flyout. Built since (to 7cd68d3): the strip
without labels (labels false) at the collapsed rail's size, each place an icon named in a tooltip,
its foot stacked at the bottom, and the account's compact face in a strip's foot. Built since (to
f8d12ea), the app's own list's four options: a sentence title
(`RailGroup::title_style(RailTitleStyle::Sentence)`), a parent's open icon (`RailEntry::open_icon`)
with its fold button on a parent with a page of its own (`RailEntry::page(false)` for one without,
folding on a press on its row), an entry's menu (`Rail::actions`, `MenuItem`s through `DropdownMenu`
as the tree's row menu takes them, `rail.actions`, the same items on a secondary click, the chosen
item a `RailAction`), and the wash alone (`RailActiveStyle::Wash`, in the flyout too); with them
`RailEntry::text`, an entry with no mark (collapsed, its initial), and ArrowRight and ArrowLeft
folding a parent from its row or one of its entries. Built since (to 0d60e20): the places scroll
under the head while they are taller than the rail (an egui ScrollArea; the head stays, a strip's
foot stays under them, 12 under the last group inside the scroller, over a body they take at most
half the rail, the body the rest; a strip with labels the same, as of 53abe43), and the shell's rail
mode narrows the rail (RailMode::Collapsed) with its mark widening it for the reader, and takes the
phone's tab bar's places from it (PhoneNav::Tabs, patterns/shell). Built since (to ed5558c): the
ribbon as Rail::ribbon. Built since (to 82ee4f5): markHref
as Rail::home, the head's mark and name and a strip's tile one link home; expanded and
onExpandedChange as Rail::expanded, held by the app.

- **Scroll fade:** as of ed5558c, not built: the places scroll in a vertical egui ScrollArea (never
  sideways), with the scroll bar the app's egui style draws and no edge fade.

## Where sokkel-tui differs today

As of c92d0cf, built, as the cells note says (open questions, C29): the strip with and without
labels, the account's compact face, foot items stacked up from the foot row, the link home, and
reordering on , and . in a group that reorders. With the pin at 1b8d8e7, the app's own list's four
options: a sentence title (`RailTitleStyle::Sentence`), a parent's open icon
(`RailEntry::open_icon`) with its fold button on a parent with a page of its own
(`RailEntry::own_page`, `ShellApp::fold`), an entry's menu from its more button
(`RailEntry::actions`, `ShellApp::rail_action`, `rail.actions`, no right-click), and the wash alone
(`RailActiveStyle::Wash`); with them the rows' hover ground, the holding parent, and ArrowRight and
ArrowLeft folding a parent. The sentence title stands in the entries' icon column, as the cells note
now says (its proposal c116). With the pin at dc8852e the fold button's state is said in words: the
parent's label and Unfold or Fold (`foldingRail.unfold`, `foldingRail.fold`).

- **Scroll fade:** as of ce4d82d, not built: the places do not scroll; rows that reach the foot
  are not drawn, and nothing shows that more waits below.
