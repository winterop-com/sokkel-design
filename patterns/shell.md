# Shell

The frame every sokkel app has, on every target. An app on the web, in Tauri, in Electron or in
egui opens on the same frame: the rail of places, a thin top bar with the trail, search and palette,
the page with its header as the one thing that scrolls, the status foot, settings as a dialog on its
own route over the page, and pages whose reads land in distinct states. This is what makes a native
app and a web app "built in a similar fashion". The structured spec is [`shell.json`](shell.json).

The rail, the top bar, the status line, the page header, the section, the page state, the dialog,
the settings dialog and the command palette are parts with specs of their own:
[`parts/rail`](../parts/rail.md), [`parts/top-bar`](../parts/top-bar.md),
[`parts/status-line`](../parts/status-line.md), [`parts/page-header`](../parts/page-header.md),
[`parts/section`](../parts/section.md), [`parts/page-state`](../parts/page-state.md),
[`parts/dialog`](../parts/dialog.md), [`parts/settings-dialog`](../parts/settings-dialog.md) and
[`parts/command-palette`](../parts/command-palette.md). This pattern says how the frame lays them
out and what it holds besides them.

Sources: sokkel-ui `Shell.tsx` (`Shell`, `Page`, `ShellTop`, `ShellHead`, `ShellWords`); the
settings route is `useOverlayRoute` in `hooks/use-overlay-route.ts`. The context is
`docs/plan.md`'s Themes section. sokkel-egui: `crates/core/src/widgets/frame.rs` (`Shell`, story
`Patterns/Shell`), with working apps on it, `examples/runs` and `examples/tasks`.

## Anatomy

| Region | What it holds |
|---|---|
| rail | The app's places at the window's start: [`parts/rail`](../parts/rail.md). Its foot cell (the account) stands level with the foot; with no foot it stays at the rail's own foot. `railMode` narrows it (`collapsed`) or hides it behind the top bar's menu button (`hidden`); `none` draws no rail, no drawer and no menu button at any width, for a frame with no places to go, such as an editor's |
| top bar | Over the content: [`parts/top-bar`](../parts/top-bar.md). It is as tall as the rail's head, so the two read as one strip across the window. Its rule ends at the rail's edge: the rail's head draws none, in the frame or in the drawer |
| panel toggle | A side panel's toggle in the window's top-right corner: over the top bar's end while the panel is closed or a sheet, in the panel header's corner while it is a column and open |
| banner | A state that holds (the server not answering), between the top bar and the content, not scrolling |
| content | The one scroller, its bar `scrollbar-width` (10) wide on a solid track that keeps its room either way, `scroll-track` with a `scroll-thumb` (egui's bars float over the content unless set solid) |
| page header | [`parts/page-header`](../parts/page-header.md): the title, what is known about it, the actions with the primary last. Held above the scroller with `ShellHead`. **No trail: the trail lives in the top bar**, where the page header states its own (`trailInTop`, its default in the frame); the trail may come from the route instead, so a renderer can draw the bar before the page (sokkel-egui's proposal f4) |
| page | Content at the page inset, its sections ([`parts/section`](../parts/section.md)) a page gap apart |
| page state | [`parts/page-state`](../parts/page-state.md): loading, failed, empty, or the content |
| panel | Optional: a right column, a sheet, or tabs in a strip at the foot; a screen may hand its own while it is mounted ([shell-panel](../parts/shell-panel.md)) |
| foot | Optional: [`parts/status-line`](../parts/status-line.md), one fixed row, level with the rail's foot cell so account and status read as one bar. It draws the strip itself; the shell gives it the room. An app gives one only when it reports live state the reader needs; otherwise the frame has no foot (the status line's "When to use"): no strip and no foot row, the rail's foot cell at the rail's own foot and the content reaching the window's bottom edge. Showing or hiding the foot keeps the page as it is (a renderer that mounts it does not mount it again). In cells, with no foot, what the status line would say (a focused control's tip, a disabled control's reason, a field's issues, a key sequence's note while it waits, what a move said) is said in a status line over the content's foot rows while there is something to say, over the page and under the panel's sheet, the drawer and the dialogs; the page keeps its rows and its place (principle 23, sokkel-tui's proposal c117) |
| overlays | [`parts/command-palette`](../parts/command-palette.md) (Mod+K, as wide as `paletteWidth`: `sm` by default, `md` or `lg`), [`parts/settings-dialog`](../parts/settings-dialog.md) (`#/settings`), the shortcuts dialog (`?`) in [`parts/dialog`](../parts/dialog.md), the drawer (below 768) |

The places are **data** (the rail's groups), and so are the settings sections and the palette's
groups. The same data draws the frame on every target.

## Sizes

| | Value |
|---|---|
| Top bar, rail head | `spacing-shell-top` (46): see the parts |
| Foot, rail foot cell | `spacing-shell-foot` (46): see the parts |
| Panel toggle | `density.control` square (32 / 28), `radius-md`, icon 16; centered in the top bar's height, 8 from the window's end |
| Page | inset `density.page-inset-wide` (32 / 16) when the content box is 640 or wider, else `-narrow` (16 / 12); top `density.page-top`; gap `density.page-gap`; 40 at the foot |
| Panel strip tab | `spacing-shell-tabs` (56) |
| Desktop window, title bar hidden | `spacing-traffic-lights` (80) left for the window's buttons |

## Breakpoints

| Window | Form factors | The frame |
|---|---|---|
| below 768 (`breakpoint-md`) | foldable folded 344; phone 360, 390, 430; foldable open 690 | The rail becomes a **drawer** from the top bar's menu button (the rail's `drawer` state). It is drawn expanded with the account in it, and closed by a press outside, a link, Escape or a route change. The top bar keeps its last crumb and its palette's button is an icon (the top bar's `phone` state). With `phoneNav` tabs the rail's first places also stand as a tab bar along the foot, the whole rail still in the drawer. The panel is a sheet, or a tab strip at the foot. Dialogs fill the screen as sheets and settings opens on its list of sections; a ConfirmDialog stays a box sized to its words. Rows and tabs are a finger tall. The frame keeps clear of the notch and home indicator |
| 768 to 1023 | tablet 768 | The rail is in the frame, as the app holds it. The panel is a sheet from the right |
| from 1024 (`breakpoint-lg`) | tablet 1024; desktop 1280, 1440, 1920 | The panel is the right column, level with the top bar. Desktop is the main target |
| 1024 to 1279 | tablet 1024 | While the panel is open as a column the rail narrows to its icons; from 1280 (`xl`, a value until the tokens have `breakpoint-xl`) it keeps its own width |

Below md, with `phoneNav` tabs, the rail's first places with an icon (`phoneTabs`, four by default)
stand as a tab bar along the window's foot, under the status line and any panel strip: a rule row,
then the tabs, each its icon over its label, a finger tall or more, in the rail's paints (the
`sidebar` ground, a place shown on `sidebar-accent` with `aria-current`, a count or dot at the
icon's corner as the strip's). The bar's ground runs on under the home indicator and its tabs stand
above the safe-area inset. It is fed from the rail's own groups, so an app names its places once;
the whole rail, the account with it, stays in the drawer. Its name is the word `places`.

The window's width decides the frame. The page inset decides by the content's own box (640), as the
table stacks by its own box.

In cells the breakpoints are md 90, lg 120 and xl 150 columns (`index.json`'s `cells.breakpoints`).
Below md, with `panelStrip`, the panel's tabs stand in a strip at the window's foot under the status
line: a rule row, then the tabs, each its icon over its label, in side-panel's paints as the web's
strip wears them (`side-panel.base.rest.panel` for the strip's ground and rule,
`side-panel.base.<state>.tab` for a tab). The panel toggle is three columns and draws glyphs.json's
`panel-right`. The shell's `cells.pieces` hold both. Below lg the sheet the toggle raises stands in
the content's rows, under the top bar and the banner and down to the status line, the window's width
less 6 columns from its end, over the rail and the page under the scrim; the top bar's row stays under
the scrim with the toggle over its end, in the window's corner as on the web, so the sheet's head keeps
1 column at its end rather than 6 (sokkel-tui's proposal c25, open questions, decision 14).

## Tokens

- Panel toggle: `muted-foreground`, hover `hover` and `foreground`, `foreground` while the panel is
  open; keyboard focus a `ring` outline `focus-ring-width` (2) wide, `focus-ring-offset` (2) off.
- Focus: one keyboard focus look for every control of the frame, the button's own: a `ring` outline
  `focus-ring-width` wide, `focus-ring-offset` off, on keyboard focus only. The rail's entries (expanded and collapsed), its mark,
  home link and collapse control, the top bar's menu button, crumbs and palette's button, the panel
  toggle and the account control in the rail's foot cell all wear it.
- page: `background`, `foreground`.
- Dialogs: in [`parts/dialog`](../parts/dialog.md). The drawer and sheets: `sidebar`, with
  `elevation-pop` and `scrim`, sliding in over `motion-base` on `motion-ease`, still when motion is
  reduced.
- Layers, from the bottom: the drawer (`layer-drawer`), dialogs and sheets (`layer-dialog`), popups
  (`layer-popover`, so a popup opened in a dialog shows over it), toasts (`layer-toast`).
- The rail, the top bar, the foot, the page header, sections and page states: in their parts.

## Before an egui app follows the shell

Decided (open questions, D7): this list is the gate. An egui app follows the shell only once
sokkel-egui has every item, its behavior and its accessibility included, not only its look:

1. The rail's resize: its edge pulled, Enter, Space and the arrows, the width kept.
2. The top bar's search field at its start, with `/` to focus it.
3. Section (`parts/section`), with its boxed and flat heads.
4. Keyboard navigation through the frame: Tab order, the rail's and the lists' arrows.
5. Focus returned to what opened a layer when it closes, and moved to the new page's heading on a
   route change, with no ring there when the reader last pressed the pointer rather than a key.
6. The shortcuts registry (Mod+K, `?`, `/`, sequences), quiet in a field and under an overlay.
7. A back stack, settings over the page as one of its entries, Back closing it.
8. The appearance kept: theme, scheme and density under the same keys as the web.

The other patterns (forms with their issue count, list beside detail, dashboards) come when an egui
app needs them (D5).

## Light and dark

The scheme, light or dark, is chosen in two places only: Settings › Appearance, beside the theme and
the density, and the command palette's appearance commands. The account menu's Appearance entry
opens Settings at Appearance; the menu holds no Light, Dark or System rows of its own. No renderer
puts a scheme toggle in the top bar or in the account menu (owner's decision, 2026-11-17). In
sokkel-ui, `useThemeSettings` draws the Appearance section, `appearanceCommands` gives the palette its
commands, and `AccountMenu`'s `onAppearance` opens the settings there (#685 removed its `scheme`
rows).

## The settings route

Settings are only ever a dialog over the page the reader is on, on `#/settings`. They are never a
page, and never set into the layout. Back, Done or Escape returns to that page. A link that opens
the app on `#/settings` draws the app's home under the dialog. The footer says changes are kept as
they are made, ends with Done, and offers Reset to defaults for the shown section (a section with
nothing to put back has none). In sokkel-ui, `useOverlayRoute(route, 'settings')` draws it: handed
the app's route as its parts, it says whether the dialog is open and which page to draw under it,
and `close` goes back to that page, back in the history when the dialog was opened from it, so Back
afterwards does not open it again. It goes through the history and the hash unless the app hands it
its router's `back` and `replace`, so the library needs no router. In egui there is no URL: the
route is app state with a back stack, and "settings open" keeps the page under it.

## Keyboard

`Mod+K` opens the palette (a second press closes it; on a Mac Ctrl+K too). `?` opens the shortcuts
dialog. Escape closes the layer on top and gives focus back. A sequence such as G then D goes to a
place, its second key within a second. Keys are named by the character they type, so `?` and `/`
work on a Norwegian keyboard. Keys are quiet in a field and under an overlay unless a binding asks.
A route change moves focus to the new page's heading, unless a part of the page moves it into the
page first, as markdown-view opened at a `line` does. How long sokkel-ui waits for a page still
loading (3 s) is its own detail. The rail's keys (its parents, its edge, reordering) and the top
bar's (`/` for its search) are in their parts.

## Words

The shell's default words are in the JSON (`Open the navigation`, `Close the navigation`, `Open the
command palette`, ...). The rail's, the top bar's, the page header's, the page states', the
dialog's, the settings dialog's and the palette's are in their parts. The app gives its name, its places, the trail, page titles and the settings'
sections. Actions follow their context: on Runs the button is "New", not "New run".

## Renderer-specific

- **sokkel-ui:** media queries at `breakpoint-md` and `breakpoint-lg` (768 and 1024), and a `cqi` clamp for the page inset. Real anchors
  through `LinkProvider`. `useOverlayRoute` for the settings route. `useOverlay` makes the page inert
  under an overlay. `useScrollMemory`. The safe-area insets. In Electron and Tauri the top strip is
  the title bar.
- **sokkel-egui:** the available rect for the window's width, and the content rect for the inset
  (wide or narrow end only). A route is app state with a back stack. `Modal` serves dialogs and the
  drawer, and `Popup` serves menus. The page must refuse input under them. A hidden title bar drags
  with `ViewportCommand::StartDrag`.

## Where the renderers differ from the spec today

- **sokkel-egui:** as of 0d60e20, built. The frame: the rail, the top bar, the status line level
  with the rail's foot cell, the banner slot, the bottom strip, the side panel as a column with its
  toggles (each the density's control square, 8 from the window's end), the drawer below 768, the
  desktop title bar, the palette on Mod+K, settings over the page. railMode as
  Shell::rail_mode(RailMode): App (as the app holds it, Shell::collapsed), Collapsed (narrowed to
  its icons at every width it stands in the frame, its mark widening it for the reader until the
  mode changes, narrowed again once it comes back), Hidden (out of the frame, the top bar's menu
  button, the density's control square 12 from its start, opening it as the drawer at every width)
  and None (no rail, no drawer and no menu button at any width; Shell::rail(false) is None). Below
  1024 the open panel is a sheet from the window's end on the scrim; below 768 with
  Shell::panel_strip the side panel's tabs stand at the window's foot under the status line, each a
  Tab stop with its icon and label, a tab raising the panel as a sheet across the window under the
  top bar and the open tab lowering it (proposal f54). A page's stated trail reaches the top bar
  from the frame before, the frame drawn again when it changes (proposal f4). The keys: Shell::keys
  takes the app's bindings (KeyBinding) and hands back the ids pressed this pass, heard after the
  page has drawn (proposal f53): a symbol such as ? or / by the character typed, a letter by its
  key, a sequence (then) waiting a second for its second press, Escape dropping the wait, quiet in a
  field and under a dialog, popup, sheet or drawer unless the binding says otherwise (in_fields,
  in_dialogs); Shell::shortcuts opens the keyboard shortcuts dialog (ShortcutsDialog) on ?, every
  labelled binding grouped, the ungrouped under General, a sequence's presses with then between,
  then the app's own groups. The foot is optional (Shell::foot(false), since 0d60e20): with none
  there is no strip and no foot row, the rail's foot cell (ShellPart::RailFoot) at the rail's own
  foot, the content or the bottom strip reaching the window's bottom edge and ShellPart::Foot not
  asked for; each part is drawn under an id of its own, so the page keeps its place (its scroll
  offset) as the foot comes and goes. phoneNav as Shell::phone_nav(PhoneNav::Tabs) with
  Shell::phone_tabs (4): below 768 the rail's first places that have an icon (a parent that is no
  place of its own left out) stand as a tab bar along the window's foot, under the status line and
  the panel's strip: a rule on sidebar, then the tabs spacing-shell-tabs tall, 8 in and 4 apart,
  each its icon (20) in a 48 by 28 tile over its label in text-xs, the place shown (or a parent
  holding it) on sidebar-accent in sidebar-accent-foreground with its label medium in foreground, a
  pressed press's icon in sidebar-primary, a count or the unread dot at the icon's corner, the bar a
  navigation named by ShellWords::places (shell.places). The Rail drawn in ShellPart::Rail hands the
  shell its places (drawn unseen while the drawer is shut) and takes the tab pressed on its next
  draw, its place or a press handed to Rail::presses, so the app names its places once; the whole
  rail, the account with it, stays in the drawer.
- **sokkel-gpui:** a `PanelHandle` of the app's holds the panel as a column that is kept and a sheet that
  is not (`Shell::panel_held_by`), for a command that turns it and an app that keeps it.
  `set_window_phone` says for one window whether it is a phone's, and `hangs_open` whether a list, a
  menu or a dialog in it takes Escape.
- **sokkel-tui:** as of b241950, built. The frame on its runtime, with the side panel (a column
  level with the top bar from lg, a sheet below it) and its toggle in the window's top-right corner
  (its glyph glyphs.json's panel-right, c25), below md the panel's strip at the window's foot
  raising the panel as a sheet, the rail narrowed to its icons from lg up to xl (150 columns) while
  the panel is open (c26), the banner's slot, the drawer under its scrim (T2), full screen, words by
  message id and the status vocabulary. The account menu keeps principle 9 (9d2862c), and below md
  the menu button opens the drawer by keys, which keeps Tab inside it with the account a stop
  (7d37124, ab44f08). railMode is drawn in its four modes (`Shell::rail_mode`): app, collapsed
  (narrowed to its icons at every width), hidden (the drawer from the menu button at every width)
  and none (no rail, no drawer and no menu button). The sheet the toggle raises below lg stands
  under the top bar, the toggle over the bar's end, as the cells note allows (open questions,
  decision 14). The foot is optional
  (`Chrome::foot`): with none there is no strip and no foot row, the content reaching the window's
  bottom edge and the rail's foot cell at the rail's own foot, and the page keeps its place as the
  foot comes and goes. What the status line would say (a focused control's tip, which a terminal
  says there by principle 23, a key sequence waiting, what a move said) is then said in a status
  line over the content's foot rows while there is something to say, as the cells note reads it
  (sokkel-tui's proposal c117).
