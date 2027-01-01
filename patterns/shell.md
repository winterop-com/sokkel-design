# Shell

The frame that every sokkel app has, on every target. An app on the web, in Tauri, in Electron or in
egui opens on the same frame:

- the rail of places
- a thin top bar with the trail, search and palette
- the page with its header, which is the one thing that scrolls
- the status foot
- settings as a dialog on its own route over the page
- pages that show distinct states for their reads.

This makes a native app and a web app "built in a similar fashion". The structured spec is
[`shell.json`](shell.json).

These are parts with specs of their own: the rail, the top bar, the status line, the page header,
the section, the page state, the dialog, the settings dialog and the command palette. Their specs
are [`parts/rail`](../parts/rail.md), [`parts/top-bar`](../parts/top-bar.md),
[`parts/status-line`](../parts/status-line.md), [`parts/page-header`](../parts/page-header.md),
[`parts/section`](../parts/section.md), [`parts/page-state`](../parts/page-state.md),
[`parts/dialog`](../parts/dialog.md), [`parts/settings-dialog`](../parts/settings-dialog.md) and
[`parts/command-palette`](../parts/command-palette.md). This pattern says how the frame lays them
out and what else is in it.

Sources: sokkel-ui `Shell.tsx` (`Shell`, `Page`, `ShellTop`, `ShellHead`, `ShellWords`); the
settings route is `useOverlayRoute` in `hooks/use-overlay-route.ts`. The context is
`docs/plan.md`'s Themes section. sokkel-egui: `crates/core/src/widgets/frame.rs` (`Shell`, story
`Patterns/Shell`), with working apps on it, `examples/runs` and `examples/tasks`.

## Anatomy

| Region | What it holds |
|---|---|
| rail | The app's places at the window's start: [`parts/rail`](../parts/rail.md). Its foot cell (the account) is level with the foot. With no foot, the cell stays at the rail's own foot. `railMode` narrows the rail (`collapsed`) or hides it behind the top bar's menu button (`hidden`). `none` draws no rail, no drawer and no menu button at any width. It is for a frame with no places to go, such as an editor's |
| top bar | Over the content: [`parts/top-bar`](../parts/top-bar.md). It is as tall as the rail's head, so the two look like one strip across the window. Its rule ends at the rail's edge: the rail's head draws none, in the frame or in the drawer |
| sidebar button | At the window's start, after the window's own buttons, at the same place in every app and editor ([`rail`](../parts/rail.md), "The start of the window"). It collapses and expands the rail. Mod+B presses it |
| panel toggle | A side panel's toggle in the window's top-right corner. While the panel is closed or a sheet, the toggle is over the top bar's end. While the panel is a column and open, the toggle is in the panel header's corner |
| banner | A state that lasts (the server does not answer), between the top bar and the content (`banner`). It does not scroll |
| content | The one scroller. Its bar is `scrollbar-width` (10) wide on a solid track that always keeps its room. The track is `scroll-track` with a `scroll-thumb` (egui's bars float over the content unless set solid) |
| page header | [`parts/page-header`](../parts/page-header.md): the title, the known facts about it, and the actions with the primary last. `ShellHead` keeps it above the scroller. **No trail: the trail lives in the top bar**, where the page header states its own (`trailInTop`, its default in the frame). The trail can come from the route instead, so a renderer can draw the bar before the page (sokkel-egui's proposal f4) |
| page | Content at the page inset, with its sections ([`parts/section`](../parts/section.md)) a page gap apart |
| page state | [`parts/page-state`](../parts/page-state.md): loading, failed, empty, or the content |
| panel | Optional: a right column, a sheet, or tabs in a strip at the foot. A screen can give its own while it is mounted ([shell-panel](../parts/shell-panel.md)) |
| foot | Optional: [`parts/status-line`](../parts/status-line.md), one fixed row, level with the rail's foot cell, so account and status look like one bar. The part draws the strip itself, and the shell gives it the room. An app gives a foot only when it reports live state that the reader needs (the status line's "When to use"). Otherwise the frame has no foot: there is no strip and no foot row. The rail's foot cell is then at the rail's own foot, and the content reaches the window's bottom edge. When the foot shows or hides, the page stays as it is (a renderer that mounts it does not mount it again). In cells, with no foot, a status line shows over the content's foot rows while there are words for it. These are a focused control's tip, a disabled control's reason, a field's issues, a key sequence's note while it waits, and the words for a move. That status line is over the page and under the panel's sheet, the drawer and the dialogs. The page keeps its rows and its place (principle 23, sokkel-tui's proposal c117) |
| overlays | [`parts/command-palette`](../parts/command-palette.md) (Mod+K, as wide as `paletteWidth`: `sm` by default, `md` or `lg`), [`parts/settings-dialog`](../parts/settings-dialog.md) (`#/settings`), the shortcuts dialog (`?`) in [`parts/dialog`](../parts/dialog.md), the drawer (below 768) |

The places are **data** (the rail's groups). The settings sections and the palette's groups are
data too. The same data draws the frame on every target.

## Sizes

| | Value |
|---|---|
| Top bar, rail head | `spacing-shell-top` (46): see the parts |
| Foot, rail foot cell | `spacing-shell-foot` (46): see the parts |
| Panel toggle | `density.control` square (32 / 28), `radius-md`, icon 16. It is centered in the top bar's height, 8 from the window's end |
| Page | Inset `density.page-inset-wide` (32 / 16) when the content box is 640 or wider, else `-narrow` (16 / 12). Top `density.page-top`, gap `density.page-gap`, 40 at the foot |
| Panel strip tab | `spacing-shell-tabs` (56) |
| Desktop window, title bar hidden (`desktop`) | `spacing-traffic-lights` (80) left for the window's buttons |

## Breakpoints

| Window | Form factors | The frame |
|---|---|---|
| below 768 (`breakpoint-md`) | foldable folded 344; phone 360, 390, 430; foldable open 690 | The rail becomes a **drawer** from the top bar's menu button (the rail's `drawer` state). It is drawn expanded with the account in it. A press outside, a link, Escape or a route change closes it. The top bar keeps its last crumb and its palette's button is an icon (the top bar's `phone` state). With `phoneNav` tabs, the rail's first places are also a tab bar along the foot, and the whole rail is still in the drawer. The panel is a sheet, or a tab strip at the foot. Dialogs fill the screen as sheets, and settings opens on its list of sections. A ConfirmDialog stays a box sized to its words. Rows and tabs are a finger tall. The frame keeps clear of the notch and home indicator |
| 768 to 1023 | tablet 768 | The rail is in the frame, in the state that the app keeps. The panel is a sheet from the right |
| from 1024 (`breakpoint-lg`) | tablet 1024; desktop 1280, 1440, 1920 | The panel is the right column, level with the top bar. Desktop is the main target |
| 1024 to 1279 | tablet 1024 | While the panel is open as a column, the rail narrows to its icons. From 1280 (`xl`, a value until the tokens have `breakpoint-xl`), it keeps its own width |

Below md, with `phoneNav` tabs, the rail's first places with an icon (`phoneTabs`, four by default)
are a tab bar along the window's foot. The bar is under the status line and any panel strip. It is
a rule row, then the tabs, each with its icon over its label, a finger tall or more. The tabs have
the rail's paints: the `sidebar` ground, and a shown place on `sidebar-accent` with `aria-current`.
A count or dot is at the icon's corner, as in the strip.

The bar's ground continues under the home indicator, and its tabs are above the safe-area inset.
The rail's own groups supply it, so an app names its places once. The whole rail, with the account,
stays in the drawer. Its name is the word `places`.

The window's width decides the frame. The content's own box (640) decides the page inset, as the
table stacks by its own box.

In cells, the breakpoints are md 90, lg 120 and xl 150 columns (`index.json`'s `cells.breakpoints`).
Below md, with `panelStrip`, the panel's tabs are in a strip at the window's foot under the status
line. It is a rule row, then the tabs, each with its icon over its label. It has side-panel's paints,
as the web's strip has: `side-panel.base.rest.panel` for the strip's ground and rule,
`side-panel.base.<state>.tab` for a tab.

The panel toggle is three columns and draws glyphs.json's `panel-right`. The shell's `cells.pieces`
have both.

Below lg, the toggle raises a sheet in the content's rows, under the top bar and the banner and down to
the status line. The sheet is the window's width less 6 columns, from the window's end. It is over the
rail and the page, which are under the scrim. The top bar's row stays under the scrim, with the toggle
over its end, in the window's corner as on the web. Thus the sheet's head keeps 1 column at its end and
not 6 (sokkel-tui's proposal c25, open questions, decision 14).

## Tokens

- Panel toggle: `muted-foreground`, hover `hover` and `foreground`, `foreground` while the panel is
  open. Keyboard focus is a `ring` outline `focus-ring-width` (2) wide, `focus-ring-offset` (2)
  off.
- Focus: one keyboard focus look for every control of the frame, the button's own. It is a `ring` outline `focus-ring-width` wide,
  `focus-ring-offset` off, on keyboard focus only. These have it: the rail's entries (expanded and collapsed), its sidebar button and
  home link. The top bar's menu button, crumbs and palette's button have it too. The panel toggle and the account
  control in the rail's foot cell also have it.
- page: `background`, `foreground`.
- Dialogs: in [`parts/dialog`](../parts/dialog.md). The drawer and sheets: `sidebar`, with
  `elevation-pop` and `scrim`. They slide in over `motion-base` on `motion-ease`, and do not move
  with reduced motion.
- Layers, from the bottom: the drawer (`layer-drawer`), dialogs and sheets (`layer-dialog`), popups
  (`layer-popover`), toasts (`layer-toast`). Thus a popup that is opened in a dialog shows over it.
- The rail, the top bar, the foot, the page header, sections and page states: in their parts.

## Before an egui app follows the shell

Decided (open questions, D7): this list is the gate. An egui app follows the shell only when
sokkel-egui has every item. The item's behavior and accessibility count, not only its look:

1. The rail's resize: a pull on its edge, Enter, Space and the arrows, and the width is kept.
2. The top bar's search field at its start, with `/` to give it the focus.
3. Section (`parts/section`), with its boxed and flat heads.
4. Keyboard navigation through the frame: Tab order, the rail's and the lists' arrows.
5. When a layer closes, the focus goes back to the control that opened it. On a route change, the
   focus moves to the new page's heading. If the reader last pressed the pointer and not a key,
   there is no ring there.
6. The shortcuts registry (Mod+K, `?`, `/`, sequences), quiet in a field and under an overlay.
7. A back stack, with settings over the page as one of its entries. Back closes it.
8. The appearance is kept: theme, scheme and density under the same keys as the web.

The other patterns (forms with their issue count, a list beside its detail, dashboards) come when
an egui app needs them (D5).

## Light and dark

The reader selects the scheme, light or dark, in two places only. One is Settings › Appearance, beside
the theme and the density. The other is the command palette's appearance commands. The account menu's
Appearance entry opens Settings at Appearance. The menu has no Light, Dark or System rows of its own.
No renderer puts a scheme toggle in the top bar or in the account menu (owner's decision, 2026-11-17).

In sokkel-ui, `useThemeSettings` draws the Appearance section, and `appearanceCommands` gives the
palette its commands. `AccountMenu`'s `onAppearance` opens the settings there (#685 removed its
`scheme` rows).

## The settings route

Settings are always a dialog over the page that the reader is on, on `#/settings`. They are never a
page, and never set into the layout. Back, Done or Escape returns to that page. A link that opens
the app on `#/settings` draws the app's home under the dialog. The footer says that changes are
kept as they are made, and ends with Done. It has Reset to defaults for the shown section (a
section with nothing to put back has none).

In sokkel-ui, `useOverlayRoute(route, 'settings')` draws it. The app gives it the app's route as
its parts. It tells the app whether the dialog is open and which page to draw under it. `close`
goes back to that page. If the dialog was opened from that page, `close` goes back in the history,
so Back afterwards does not open it again. It uses the history and the hash unless the app gives it
its router's `back` and `replace`, so the library needs no router.

In egui, there is no URL. The route is app state with a back stack, and "settings open" keeps the
page under it.

## Keyboard

`Mod+K` opens the palette. A second press closes it. On a Mac, Ctrl+K does the same. `?` opens the
shortcuts dialog. Escape closes the layer on top and gives the focus back. A sequence such as G
then D goes to a place, if its second key comes within a second.

Keys are named by the character that they type, so `?` and `/` work on a Norwegian keyboard. Keys
are quiet in a field and under an overlay unless a binding asks. A route change moves the focus to
the new page's heading. The exception is a part of the page that moves the focus into the page
first, as markdown-view opened at a `line` does. How long sokkel-ui waits for a page that is still
loading (3 s) is its own detail. The rail's keys (its parents, its edge, reordering) and the top
bar's (`/` for its search) are in their parts.

## Words

The shell's default words are in the JSON (`Open the navigation`, `Close the navigation`, `Open the command palette`, ...). These have their words
in their parts: the rail, the top bar, the page header, the page states, the dialog, the settings dialog and the palette. The app gives its name,
its places, the trail, page titles and the settings' sections. Actions follow their context: on Runs the button is "New", not "New run".

## Renderer-specific

- **sokkel-ui:** media queries at `breakpoint-md` and `breakpoint-lg` (768 and 1024), and a `cqi` clamp for
  the page inset.
  - Real anchors through `LinkProvider`.
  - `useOverlayRoute` for the settings route.
  - `useOverlay` makes the page inert under an overlay.
  - `useScrollMemory`.
  - The safe-area insets.
  - In Electron and Tauri, the top strip is the title bar.
- **sokkel-egui:** the available rect for the window's width, and the content rect for the inset
  (wide or narrow end only). A route is app state with a back stack. `Modal` is for dialogs and the
  drawer, and `Popup` is for menus. The page must refuse input under them. A drag on a hidden title
  bar uses `ViewportCommand::StartDrag`.

## Where the renderers differ from the spec today

- **sokkel-egui:** as of 0d60e20, built.
  - The frame has the rail, the top bar, the status line level with the rail's foot cell, the banner
    slot and the bottom strip. It has the side panel as a column with its toggles (each the
    density's control square, 8 from the window's end). It also has the drawer below 768, the
    desktop title bar, the palette on Mod+K, and settings over the page.
  - railMode is Shell::rail_mode(RailMode). App is as the app keeps it (Shell::collapsed).
  - Collapsed is narrowed to its icons at every width at which it is in the frame. Its mark widens
    it for the reader until the mode changes, and it is narrowed again when the mode comes back.
  - Hidden is out of the frame. The top bar's menu button, the density's control square 12 from its
    start, opens it as the drawer at every width.
  - None has no rail, no drawer and no menu button at any width; Shell::rail(false) is None.
  - Below 1024, the open panel is a sheet from the window's end on the scrim. Below 768 with
    Shell::panel_strip, the side panel's tabs are at the window's foot under the status line. Each
    is a Tab stop with its icon and label. A tab raises the panel as a sheet across the window under
    the top bar, and the open tab lowers it (proposal f54).
  - A page's stated trail reaches the top bar from the frame before, and the frame is drawn again
    when it changes (proposal f4).
  - The keys: Shell::keys takes the app's bindings (KeyBinding) and gives back the ids pressed in
    this pass, after the page has drawn (proposal f53). A symbol such as ? or / goes by the
    character typed, and a letter by its key. A sequence (then) waits a second for its second press,
    and Escape ends the wait. Keys are quiet in a field and under a dialog, popup, sheet or drawer
    unless the binding says otherwise (in_fields, in_dialogs).
  - Shell::shortcuts opens the keyboard shortcuts dialog (ShortcutsDialog) on ?. It has every
    labelled binding in groups, with the ungrouped under General, and a sequence's presses with then
    between. After these it has the app's own groups.
  - The foot is optional (Shell::foot(false), since 0d60e20). With none, there is no strip and no
    foot row. The rail's foot cell (ShellPart::RailFoot) is at the rail's own foot, and the content
    or the bottom strip reaches the window's bottom edge. ShellPart::Foot is not asked for. Each
    part is drawn under an id of its own, so the page keeps its place (its scroll offset) when the
    foot shows or hides.
  - phoneNav is Shell::phone_nav(PhoneNav::Tabs) with Shell::phone_tabs (4). Below 768, the rail's
    first places that have an icon are a tab bar along the window's foot. The bar is under the
    status line and the panel's strip. A parent that is no place of its own is left out.
  - The bar is a rule on sidebar, then the tabs spacing-shell-tabs tall, 8 in and 4 apart. Each tab
    has its icon (20) in a 48 by 28 tile over its label in text-xs. The place shown (or a parent
    that has it) is on sidebar-accent in sidebar-accent-foreground, with its label medium in
    foreground. A pressed press's icon is in sidebar-primary, and a count or the unread dot is at
    the icon's corner. The bar is a navigation named by ShellWords::places (shell.places).
  - The Rail drawn in ShellPart::Rail gives the shell its places (drawn unseen while the drawer is
    shut). It takes the pressed tab on its next draw: the tab's place, or a press given to
    Rail::presses. Thus the app names its places once. The whole rail, with the account, stays in
    the drawer.
- **sokkel-gpui:** a `PanelHandle` of the app's keeps the state of the panel (`Shell::panel_held_by`): a
  column that is kept, and a sheet that is not. It is for a command that turns the panel and an app that
  keeps it. `set_window_phone` says for one window whether it is a phone's. `hangs_open` says whether a
  list, a menu or a dialog in it takes Escape.
- **sokkel-tui:** as of b241950, built. The frame is on its runtime.
  - It has the side panel (a column level with the top bar from lg, a sheet below it). Its toggle is
    in the window's top-right corner (the glyph is glyphs.json's panel-right, c25). Below md, the
    panel's strip at the window's foot raises the panel as a sheet. From lg up to xl (150 columns),
    the rail is narrowed to its icons while the panel is open (c26).
  - It has the banner's slot, the drawer under its scrim (T2), full screen, words by message id and
    the status vocabulary. The account menu keeps principle 9 (9d2862c).
  - Below md, the menu button opens the drawer by keys. The drawer keeps Tab inside it, with the
    account a stop (7d37124, ab44f08).
  - railMode is drawn in its four modes (`Shell::rail_mode`): app, collapsed, hidden and none.
    Collapsed is narrowed to its icons at every width. Hidden is the drawer from the menu button at
    every width. None has no rail, no drawer and no menu button.
  - The sheet that the toggle raises below lg is under the top bar, with the toggle over the bar's
    end. The cells note allows this (open questions, decision 14).
  - The foot is optional (`Chrome::foot`). With none, there is no strip and no foot row. The content
    reaches the window's bottom edge, and the rail's foot cell is at the rail's own foot. The page
    keeps its place when the foot shows or hides.
  - With no foot, the status line's words show in a status line over the content's foot rows while
    there are words to show. This is as its cells note says (sokkel-tui's proposal c117). These are
    a focused control's tip, which a terminal shows there by principle 23, a waiting key sequence,
    and the words for a move.
