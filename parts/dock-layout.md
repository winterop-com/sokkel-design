# Dock layout

The workspace of an editor: panes on the left, the right and the bottom around the documents. Each
pane is a [`pane-tabs`](pane-tabs.md) strip of panels. A person can do these things:

- fold a pane to a strip of the icons of its panels at its edge
- drag the edge of a pane to resize it
- drag a tab onto another pane, or onto the edge of an empty pane
- double-click a tab, which gives its pane the whole workspace until Escape
- close a panel, and bring it back with the add button.

The pane menu does every move without a drag. The layout is plain data that the app can keep, or that
the part can remember by id. The part has no floating windows, and it does not split a pane into new
panes. The structured spec is [`dock-layout.json`](dock-layout.json).

Sources: sokkel-ui `packages/core/src/components/DockLayout.tsx` (`DockLayout`, `DockLayoutProps`,
`DockPanel`, `DockPane`, `DockLayoutValue`, `DockLayoutInput`, `DockAction`, `DockSide`,
`DockBottomSpan`), `DockLayout.shared.ts` (`DOCK_LAYOUT_WORDS`, `dockLayout`, `dockLayoutReduce`,
`dockPlace`, `DOCK_PANE_SIZE`, `DOCK_PANE_MIN`) and `PaneTabs.tsx` (the strip of each pane, its
`addMenu` and `renderTab`). Stories: Patterns/Dock layout (Panes, Folded, Maximized, Closed, Held,
Actions, Full-width bottom, Full-width bottom folded, Editor workspace). sokkel-gpui:
`crates/dock/src/dock_layout.rs` (`DockLayout`).

## Anatomy

| Piece | What it is |
|---|---|
| workspace | Fills the box that it is given and never scrolls, on `background`. With `bottomSpan` `documents` (the default): the left pane, then a column of the documents over the bottom pane, then the right pane. With `bottomSpan` `full`: a row of the left pane, the documents and the right pane, over the bottom pane. The bottom pane then spans the whole workspace, under the side panes too |
| documents | The app's children, between the side panes and over the bottom pane. They take the remaining room, and what does not fit scrolls. They stay mounted while a pane is maximized |
| pane | An open pane: a pane-tabs strip (size `sm`, its side) over the content of the shown panel, on `sidebar`. It has a 1px rule in `border` on its edge toward the documents. A side pane is its size wide, and the bottom pane is its size tall. Each is limited so that the documents keep at least 160 |
| end | At the end of the strip, from pane-tabs. It has the actions of the shown panel, the add button, the more button with the pane menu, and the fold button. The fold button is restore while the pane is maximized. The add button opens a menu of the closed panels. When no panel is closed, the menu shows the `noneClosed` word, disabled |
| menu | The pane menu ([`dropdown-menu`](dropdown-menu.md)). It has fold and maximize (restore while maximized), then a separator. Then it has a move entry for each other side, which names the shown panel, and a separator. Close is last, and it names the shown panel |
| edge | Between an open pane and the documents (a resize handle, `ResizeHandle` in sokkel-ui). A drag on it changes the size of the pane between its least and the room that the documents leave. The arrows move it, and a double click or Enter gives back the default of the side. It is not drawn while the pane is maximized or on a phone |
| strip | A folded pane: a toolbar at its edge, 4 in, on `sidebar` with the rule of the pane. It has the open button, then a button for each panel. A side strip is vertical, and the bottom strip is horizontal |
| stripButton | One button of a strip: the `xs`, ghost, square form of [`button`](button.md) with the icon of the panel. Its title is in a tooltip toward the documents. A panel without an icon shows its title in small capitals on its side. A press opens the pane at the panel. A pointer or a finger can drag it as the tab of the panel |
| dropEdge | While a tab is dragged, a pane with no panels shows as an edge 32 wide (32 tall at the bottom) on `sidebar`. It shows the `drop` word in `muted-foreground` on its side. A tab that is dropped there starts the pane again. At other times, nothing is drawn for an empty pane |
| insert | While a dragged tab is over a tab: a 2 wide line in `primary` at the start of that tab. It is 4 in from the top and the bottom of the tab. The dragged tab lands there |
| overlay | On a phone, the side pane that is opened from its strip. It is over the documents from its edge at its size, up to 48 short of the width of the workspace, with the pop shadow. With `bottomSpan` `full`, it is over the row above the bottom pane, which stays in view. The strip stays beside it, and a press beside it folds it again |

## Options

- `panels`: every panel that the layout can have, each `{ id, title, icon?, content, actions? }`. The
  title names its tab, its strip button and its menu entries. The icon is its button in a folded
  strip, and is on its tab when the titles do not fit. `actions` are buttons that act on the panel.
  They are in the header of its pane while the panel is shown.
- `value` with `onValueChange`: the layout, kept by the app. It is `{ left, right, bottom, maximized,
  closed }`, and each pane is `{ panels, active, size, folded }`. A pane or a field that is left out
  takes its default. Panels that the layout does not name go to the end of the left pane.
  `onValueChange` gets every change of the layout, from any source, as a complete layout.
- `defaultValue`: the layout at the start, when `value` is not given and nothing is remembered under
  `id`. Without it, every panel is in the left pane.
- `id`: remembers the layout under this name in the storage of the browser (the prefix of the app,
  then `dock-layout.` and the id). Thus the layout stays after a reload and follows another tab. It is
  not used while `value` has the layout.
- `bottomSpan`: `documents` (the default) or `full`. It says how wide the bottom pane is: under only
  the documents, or across the whole workspace, under the side panes too. With `full`, the side panes
  are beside only the documents, at the same height. It is not part of the value of the layout: the
  app sets it.
- `children`: the documents that the panes are around.
- `toggleOutside`: the sides whose fold button and open button the app draws in another place. An editor
  gives its start side here, and puts the button in its top bar ([`top-bar`](top-bar.md), `sidebar`). The
  strip of that side keeps a button for each panel, and the pane menu keeps fold.
  - While another pane is maximized, the side counts as closed. Opening it restores that pane.
  - A side with no panel has no button. Below 768, the option has no effect on the side panes.
- `words`: the words below, each with its English default.

A native renderer keeps the layout of an `id` where its toolkit keeps the state of an app between
runs. The other windows of the app that draw the layout follow it. Two running copies of a native app
are not two tabs of a browser. Each copy reads what the other saved at its next start (sokkel-egui's
proposal f90).

## Sizes

| Length | Value | What it is |
|---|---|---|
| `paneLeft` | 280 | The width of a left pane when the layout gives none. A double click on its edge gives this width back |
| `paneRight` | 300 | The default width of a right pane |
| `paneBottom` | 200 | The default height of the bottom pane |
| `sideMin` | 160 | The least width that a drag can give a side pane |
| `bottomMin` | 80 | The least height that a drag can give the bottom pane |
| `documentsMin` | 160 | The room that a pane leaves for the documents. A side pane is limited to half the width of the workspace less 80, and the bottom pane to its height less 160 |
| `stripInset` | 4 | The padding of a folded strip. Its buttons are 2 apart |
| `dropEdge` | 32 | The edge of an empty pane while a tab is dragged |
| `insertWidth` | 2 | The line where a dragged tab lands |
| `overlayGap` | 48 | How far short of the width of the workspace a pane over the documents stops at most |

## Breakpoints

On a phone, below `breakpoint-md` (phone 360, 390, 430, and foldable 344):

- The side panes show as their strips, whatever `folded` says in the layout. The layout keeps its own
  value. A press on a button of a strip opens the pane over the documents at that panel (the overlay).
  Its fold button, Escape or a press beside it folds it again.
- No pane draws a resize edge. The bottom pane stays at its size, under the documents. With
  `bottomSpan` `full`, it is under the whole row, with the side strips.
- Thus the page never scrolls sideways at 344 or 390.

## States and tokens

| State | What it means | How it is reached |
|---|---|---|
| rest | The panes are open at their sizes around the documents | |
| folded | A pane is folded to its strip at its edge | The fold button, fold in the pane menu, `folded` in the layout |
| maximized | One pane has the whole workspace. The other panes and the documents are hidden, and the documents stay mounted. The fold button shows as restore, pressed | A double click on a tab, maximize in the pane menu, `maximized` in the layout |
| dragging | A tab is dragged. A copy of its title follows the pointer on a card. The tab itself is at half opacity, and every empty pane shows its drop edge | A press that moves on a tab or a strip button, or a finger held on one without a move. Also, Space or Enter on the shown tab |
| dropOver | A dragged tab is over a pane, a strip or a drop edge. If it is dropped, it goes to the end of that place | A drag over the place |
| insertOver | A dragged tab is over a tab. The insert line shows at the start of that tab | A drag over a tab |
| overlay | On a phone, a side pane is open over the documents | A press on a button of a side strip, below `breakpoint-md` |

Some drag engines start a drag only on a move. There, the tab lifts with the first move of the finger
after the hold, and an earlier move drags nothing (sokkel-egui's proposal f90).

| Piece | Paint |
|---|---|
| workspace | `background` |
| pane, strip | `sidebar`, with a 1 wide rule in `border` on the edge toward the documents. With `dropOver`: `hover`, with a 2 wide ring in `ring` inside it |
| stripButton | The ghost variant of button, in `muted-foreground`. A title without an icon is in `text.2xs` at 500, uppercase and tracked wide |
| dropEdge | `sidebar`, with the word in `muted-foreground` at `text.2xs` and a rule in `border`. With `dropOver`: `hover`, with a 2 wide ring in `ring` inside it |
| insert | `primary` |
| overlay | `sidebar`, with the pop shadow |

## Keyboard

- Escape, while a pane is maximized: restores the pane, wherever the focus is outside a menu or a
  dialog.
- Escape, while a side pane is open over the documents: folds the pane.
- Space or Enter on the shown tab: picks the tab up to move it. The focus goes to the workspace while
  the tab is carried. On a tab that is not shown, these keys show it, as in pane-tabs.
- The arrows, while a tab is picked up: carry the tab to the nearest tab, pane, strip or drop edge in
  that direction.
- Space or Enter, while a tab is picked up: drops the tab where it is. That place is before the tab
  that it is over, or at the end of the pane. The tab gets the focus again.
- Escape, while a tab is picked up: puts the tab back.
- On the edge of a pane: the arrows resize the pane 16 for each press. Home and End go to its least
  and its most. Enter goes back to its default.

## Words

| Word | English | Id |
|---|---|---|
| `left` | Left pane | `dockLayout.left` |
| `right` | Right pane | `dockLayout.right` |
| `bottom` | Bottom pane | `dockLayout.bottom` |
| `openLeft` | Open the left pane | `dockLayout.openLeft` |
| `openRight` | Open the right pane | `dockLayout.openRight` |
| `openBottom` | Open the bottom pane | `dockLayout.openBottom` |
| `fold` | Fold | `dockLayout.fold` |
| `maximize` | Maximize | `dockLayout.maximize` |
| `restore` | Restore | `dockLayout.restore` |
| `moveLeft` | Move {panel} to the left | `dockLayout.moveLeft` |
| `moveRight` | Move {panel} to the right | `dockLayout.moveRight` |
| `moveBottom` | Move {panel} to the bottom | `dockLayout.moveBottom` |
| `close` | Close {panel} | `dockLayout.close` |
| `reopen` | Reopen a panel | `dockLayout.reopen` |
| `noneClosed` | No closed panels | `dockLayout.noneClosed` |
| `drop` | Drop here | `dockLayout.drop` |
| `resize` | Resize the pane | `dockLayout.resize` |

The app gives the title, the icon and the content of each panel, and the documents.

## In cells

The part takes all of the box that it is given: the panes in columns and rows, and the documents in
the remaining cells. Density changes nothing: the panes keep their sizes in columns and rows.

- **pane.** A side pane has its size in columns (280 and 300 px: 33 and 36). The bottom pane has its
  size in rows (200 px: 12).
  - It is on `sidebar`. Its last column toward the documents (the first row of the bottom pane) is
    the 1 px rule. That line of cells is also its resize edge, because a cell cannot have a rule and
    a handle beside it.
  - Inside is pane-tabs at `sm` (two rows), with three columns at its end for the fold button. Then
    come the rows of the shown panel, which are the app's.
  - A side pane is limited to half the workspace less 10 columns (80 px). The bottom pane is limited
    to its height less 10 rows (160 px). A pane too short for its strip draws only its ground.
  - With `dropOver`, it has its flat ground, with `focus-ring-start` and `focus-ring-end` in `ring`
    in its first and last columns.
- **end.** The buttons are the ghost `xs` icon buttons of button, three columns each. Fold is
  `panel-left-close`, `panel-right-close` or `panel-bottom-close`, by the side. Restore is
  `minimize-2`, pressed.
- **menu.** The pane menu has maximize and restore. A double click on a tab also maximizes its pane or
  restores it, read by the clock of the renderer (the pointer rule of `index.json`).
- **edge.** With the focus, under the pointer or dragged, it is `scroll-thumb` in `primary` down the
  edge of a side. Across the edge of the bottom, it is `rule-heavy`. Without color, it is the glyph of
  the focus ring.
  - The arrows step 16 px: 2 columns at a side, and a row at the bottom. Home and End go to the least
    and the most. Enter or a double click goes back to the default of the side. A drag on it resizes
    by whole cells.
  - It is not drawn on a phone.
- **strip.** It is at its edge on `sidebar` with the rule of the pane. At a side, it is three columns
  and the rule. The open button is at its top (`panel-left-open` or `panel-right-open`), then each
  panel has a button on a row. At the bottom, it is a row under the rule: the open button
  (`panel-bottom-open`), then the buttons across, a column apart.
- **stripButton.** It is the icon of its panel in three columns, or its title in upper case. At a
  side, the title goes down the column, a letter on each row, because a cell has no rotated text. At
  the bottom, it goes across. The status line shows its title.
- **dropEdge.** While a tab is carried, an empty pane shows it on `sidebar` with its rule. It is 4
  columns at a side (32 px) and 2 rows at the bottom. The `drop` word is in upper case in
  `muted-foreground`, a letter on each row down a side.
- **insert.** `focus-mark` in `primary`, in the cell before the tab that the carried tab lands in
  front of.
- **overlay.** Below 90 columns (`breakpoint-md`), the side panes show as their strips. A button of a
  strip opens its pane over the documents from its edge at its size, with the strip beside it. The
  pane is at most the workspace less 6 columns (48 px). Escape, its fold button or a press beside it
  folds it. No edge is drawn. The pop shadow has no cell form: the ground and the rule of the pane
  mark it.

To carry a tab, press Space or Enter on the shown tab. The arrows go to the nearest place in that
direction, by the centers of the cells. A place is a tab, the end of a pane, a strip or a drop edge.
Space or Enter drops the tab, and Escape puts it back. The carried tab is drawn in `faint`, because
half opacity has no cell form. The words of the status line are the copy that follows the pointer
(Move Runs to the bottom, Console: Drop here).

The pointer can also drag a tab off its cell (pane-tabs gives the drag). The tab is then carried in
the same way to the place under the pointer. Over no place, the status line shows only its title, and
the tab would go back.

Where a renderer has no browser storage, the app remembers the layout under `id`. A terminal app keeps
it where it keeps the look, under `dock-layout.<id>` in the shape of the web. From sokkel-tui's
proposal, sections c53 and c84.

## Renderer-specific

- **sokkel-ui:**
    - Tabs drag on the drag engine of the library (`DragDrop`, dnd-kit). Each tab can be dragged and is
      also a place that takes a tab. It is drawn through the `renderTab` of `PaneTabs`. Each pane,
      strip and drop edge is a place too, and the smallest place under the pointer is used.
    - `ResizeHandle` on each pane resizes it. Nested resizable panel groups are not used: the panes are
      boxes of their own size around a flexible middle, so each needs one edge.
    - `dockLayoutReduce` is the steps of the layout as a pure function (show, move, reopen, fold, open,
      maximize, close, resize), which an app can also use. `dockLayout` makes a given layout complete
      for the panels that it has.
    - While a tab is carried from the keyboard, the workspace has the focus. Base UI's tablist would
      otherwise take the arrows.
- **sokkel-egui:**
    - `DockLayout` is in the add-on crate sokkel-egui-dock, on egui_dock, so the core carries no
      third-party engine. egui_dock draws the tabs, their drag, the edges and the drop highlight in
      tokens. The crate draws the end buttons of each pane, the folded strips and the pane of a phone
      over the documents.
    - The drag of a docked tab starts only when the pointer moves. A finger that has held still for
      300 ms within 8 can drag the tab. The tab lifts with the first move after the hold. The button
      of a folded strip belongs to the crate, and it lifts when the hold ends.
    - The layout of an `id` is in the persisted memory of egui under `dock-layout.<id>`. Every window
      of the app that draws the layout reads it again. A second running copy of the app reads it at
      its next start.
- **sokkel-gpui:**
    - A finger that holds a tab does not pick it up. The menu of the pane moves the panel.
    - gpui has no live region. The place of a carried panel is on an element of the status role that
      draws nothing.

## Where each renderer stands

- sokkel-ui, as of e53881b: built.
- sokkel-egui, as of d2c60e2: built. It draws the panes, the tabs dragged between them, the resize
  edges and the drop edge of an empty pane. It also draws the folded strips, the reopen menu, the pane
  menu, maximize and `bottomSpan`.
  - It carries a tab from the keyboard. On a phone, a pane opens over the documents.
  - The layout is plain data (`dock_layout`, `dock_layout_reduce`), kept by the app or by the part,
    and remembered under an id.
  - The JSON gives the full record.
- sokkel-tui, as of 9a69666: built. It has panes with tab strips, resize edges, folded strips, the add
  and pane menus, and maximize.
  - It carries a tab from the keyboard. The pointer drags a tab from its strip to a tab, an open pane,
    a strip or a drop edge.
  - It has the form of a phone, and the layout as data. The layout is kept under an id where the app
    keeps its look.
  - The rest follows its cells note (c84).
- sokkel-gpui, as of 7ef9d91: built.
