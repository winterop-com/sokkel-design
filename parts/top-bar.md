# Top bar

The thin bar over the content. It has a search field at its start, then the trail to the current
screen. After the trail come the button that opens the command palette and the screen's actions,
at the end. On a phone, the trail keeps its last crumb and the palette's button is an icon. The
page header never repeats the trail (principle 8). The structured spec is
[`top-bar.json`](top-bar.json).

Sources: sokkel-ui `packages/core/src/components/TopBar.tsx` (`TopBar`, `TopBarProps`, `Crumb`,
`TrailEnd`, `TopBarWords`/`TOP_BAR_WORDS`). `Shell.tsx` draws the bar around it (its `header`, the
menu button, the panel toggle's room) and `AppBar.tsx` draws it for a screen without the shell.
Also `shell-context.ts` (`ShellTrail`, `ShellPalette`, `useShellTrail`), `SearchField.tsx` (`/`),
`ui/kbd.tsx`, and `lib/keys.ts` (`shortcutLabel`). sokkel-egui:
`crates/core/src/widgets/frame.rs` (`TopBar`, `search_button`).

## Anatomy

In order, start to end:

| Piece | What it is |
|---|---|
| bar | `spacing-shell-top` tall, `sidebar` ground, with a `border-strong` rule under it. It has the same height as the rail's head |
| menu | The shell's menu button. It opens the rail as the drawer, below 768 or at every width while the rail is hidden. It is never there with `railMode="none"`. Its name is the shell's `menu` word. It looks like the rail's sidebar button |
| sidebar | With `sidebar`: the sidebar button, for a frame without a rail, such as an editor's. It is at the bar's start, after the window's buttons, at the same place and with the same look as the rail's ([`rail`](rail.md), "The start of the window") |
| mark | With `mark`: the app's mark on a 28 tile, for a screen without the shell (`AppBar`). An app's frame and an editor do not draw it |
| search | With `search`: the app's search field (`SearchField`, or `Search` with its results). It is 224 wide (256 from 1024, at most 320), and `/` gives it the focus. Below 768, the palette's button takes its place |
| trail | The crumbs, which take the room left, named by `words.trail`. A crumb with `href` is a link. The current screen's crumb is plain words at 450, marked as the page. Chevrons (14, `faint`) are between crumbs |
| palette | The button that opens the command palette. With no search field, it looks like a field and is 224 wide: a magnifier, the word Search and the keys in a key cap. Beside a field, it shows only the keys (as small code text) or the magnifier. Below 768, it is an icon, a finger square, with no edge or ground |
| actions | The screen's actions, at the very end, 6 apart. The bar's order is the search, the trail, the palette's button, then the actions, 12 between those groups |
| center | With `center`: the app's controls in the bar's middle (play controls, a mode switch), 6 apart. From 768, the bar is three columns, and the outer two have equal shares. Thus the middle is at the bar's center, whatever is at the start and the end. That is the window's center if the bar is as wide as the window (the shell's `railMode="none"` with no panel column). Below 768, the center wraps to a row of its own under the start and the end, centered. The bar becomes taller to have room for both rows (4 between and around them). The center never overlaps them |

While the panel is closed, a shell panel's toggle is in the window's corner over the bar's end.
The bar keeps 48 at its end for it. That toggle is the shell's (`patterns/shell`).

## Options

- `trail` (`{ label, href?, code? }`, `code` in the code face), and `trailEnds`: `current` or
  `ancestor`.
  - `current` is the default: the last crumb is the current screen, and on a phone it is the only
    crumb shown.
  - `ancestor` has only the screens above.
  - Every crumb with an `href` is a link, and a chevron is after the last.
  - On a phone, only the last crumb shows. It is the way back, after a back chevron.
  - In a narrow room, the crumbs before the last one lose their text first. A crumb of up to six letters
    stays whole. The last crumb always shows ("Sizes" gives the order).
- `sidebar` (`{ open, onOpenChange }`): the sidebar button of a frame without a rail. A shell with a rail
  has the button in the rail. Below 768, the button and its keys are not there.
- `mark`, `search`, `actions`, and `center` (controls centered on the bar; below 768, a row of
  their own under the rest).
- `palette` (default true; false leaves the button out, as for a specimen on a page), `onSearch`,
  and `shortcut` (the keys, shown only when bound). The name of the button for a screen reader does not
  include the keys.
- Context made explicit (rule 2):
  - `inShell`: in a `Shell`, a mounted screen's `useShellTrail` replaces the bar's trail. The
    button opens the shell's palette and shows `shortcutLabel('k')`. That trail can come from the
    route as well as from the screen, so a renderer can draw the bar before the page. If a
    renderer gets a screen's trail only after it draws the bar, it draws the frame again. Thus no
    frame shows the old trail (sokkel-egui's proposal f4).
  - `menu`: the shell's menu button.
  - `panelToggle`: the room for a panel's toggle (`pr-12`).
  - `trafficLights`: the bar leaves `spacing-traffic-lights` where no rail head does. Beside a
    collapsed rail, it leaves room for the rail's sidebar button: the button, then 8. If a strip is
    narrower than the window's buttons, the bar leaves the rest of the room.

## Sizes

| | Regular | Compact | |
|---|---|---|---|
| Bar | 46 | 46 | `spacing-shell-top`; pad 12; 8 between the menu button and the row, 12 between the row's pieces |
| Menu button | 32 | 28 | `density.control` square, `radius-md`, icon 16; a finger square (44) below 768 |
| Palette button | 32 | 28 | `density.control`; 224 wide, pad 10, gap 8, icon 16, `radius-control`, `text.body`. Beside a field, pad 8. Below 768, a finger square (44) |
| Key cap | 20 | 20 | at least 20 wide, pad 4, `radius-sm`, `text.badge` |

The trail is `text.body`, with crumbs and chevrons 4 apart. The back chevron is 16, 2 before its
crumb. The mark's tile is 28. The actions are 6 apart.

When the trail has too little room, this is the order:

1. The crumbs before the last lose their text, down to 24 for the words (`leastCrumb`). One of up to six
   letters stays whole.
2. The last crumb loses its text, down to 96 (`leastLast`), or its own width if that is less.
3. The first crumbs are not shown, one after the other. The last crumb by itself takes all the room.

A crumb that is not shown gets no focus, or it shows while it has the focus.

## States and tokens

| State | Piece: paint |
|---|---|
| rest | Bar: `sidebar`, rule `border-strong`. Crumb: `muted-foreground`. Chevrons: `faint`. Palette: `field`, edge `border`, ink `muted-foreground`. Keys: `muted` / `muted-foreground`. Menu: `muted-foreground` |
| hover | Crumb link: `foreground`. Palette: edge `border-strong`, ink `foreground`. Menu: ground `hover`, ink `foreground`, as the rail's sidebar button. The sidebar button is the same |
| focus (keyboard) | The menu button, a crumb's link (`radius-sm`) and the palette's button have the button's own focus look. It is a 2px `ring` outline 2 off, as for every control of the frame. Below 768, the menu button and the palette's button are finger squares in a bar that is only a little taller. They draw that outline its offset inside them (`inset` all), where the window's top edge cannot cut it |
| current | the current crumb: `foreground` at 450 |
| phone (below 768) | palette: no ground, no edge, a finger square. The crumbs before the last, the chevrons and the search field are not drawn |

## Keyboard

- Tab reaches the menu button or the sidebar button, the search field, each crumb that is a link, the palette's button
  and the actions, in that order.
- Mod+B presses the sidebar button, as in the rail.
- `/` gives the search field the focus, if the focus is not in a field (`SearchField`'s shortcut).
- Enter or Space on the palette's button opens the palette. `Mod+K` is the shell's.

## Words

`TOP_BAR_WORDS`: `search` "Search" (the button's word with no field), `palette` "Open the command
palette" (its name beside a field), `trail` "Where you are". The sidebar button: `hideSidebar` "Hide
the sidebar" while the sidebar is open, `showSidebar` "Show the sidebar" while it is closed. The menu
button has the shell's `menu`. The app gives every crumb, the keys (as `shortcutLabel` writes them) and the actions. The
actions follow their context: on Runs the button is "New", not "New run".

## Renderer-specific

- **sokkel-ui:** the shell's `header` (or `AppBar`) is the bar, and `TopBar` is the row inside it.
  A screen draws its own with `ShellTop` or states its trail with `useShellTrail`. Crumbs are
  `Link`. The phone layout is media queries (`max-md`, `md:hidden`). In a desktop window, a drag on
  the bar moves the window.
- **sokkel-egui:** a crumb's `href` is a route that the app goes to on a press.
  - The trail is laid out from the start and the end's controls from the end, so a long trail is
    cut short before them.
  - The available width decides the phone layout.
  - The shell draws the bar before the page. A page states its trail (`state_shell_trail`, or
    `PageHeader::in_shell`) into the frame's memory. The bar draws the trail that was stated in
    this frame or the one before. If the trail changed, the frame is discarded and drawn again
    (proposal f4).

## In cells

The center's controls are a column apart. From md, they are centered on the bar, whatever is at its
start and end. The outer two take one share each, as sokkel-ui's three columns do. Thus the middle
always keeps its room. The start's trail is cut short, with two columns kept before the middle, and
the end's controls keep their width.

Below md, they take a row of their own under the start and the end, centered. The bar is then a row
taller, and its rule is under both. Each control is a stop after the trail and before the palette's
button (sokkel-tui's proposal c59).

## Where sokkel-egui differs today

As of 7cd68d3, built.

- Since dfb6079, the end is in the contract's order (the actions last, 6 apart, the palette's
  button 12 before them).
- It has chevrons 14 and crumbs 4 apart, linked crumbs with a hover, code crumbs and the phone
  layout (1f7fa7f).
- The palette's button has the frame's keyboard focus look, a 2px ring outline 2 off (d888007).
  A press gives a button no focus in egui.
- Below 768, the palette's button takes the place of the search field (7313257).
- The center slot (TopBar::center) is centered on the bar, measured on the frame before
  (8884b60).
- trailEnds ancestor (TopBar::ancestor): a chevron is after the last crumb. Below 768, only the
  last crumb shows, as the way back behind its chevron.
- In a Shell, the trail that a page states (state_shell_trail, PageHeader::in_shell) takes the
  place of the bar's own, from the frame before (proposal f4).

## Where sokkel-tui stands

- sokkel-tui, as of c350c86: built. It is drawn from the spec in cells, and it has the center
  slot (c59). The slot's controls are in the bar's middle, centered. Below md, they are on a row
  of their own.
