# Asset grid

A project's assets, such as a scene's materials, clips, scripts and prefabs. They are tiles, as many to a row as the box has room for, or a list. A tile is its picture over its name, or its kind's icon if it has no picture.

A press chooses one tile alone, and Cmd (Ctrl) adds or removes one. Shift chooses the run from the last tile pressed, in the order shown. A double-click or Enter opens a tile. A tile can be dragged to a target elsewhere on the page, such as a reference field or a viewport. AssetTile is one tile, drawn alone. The structured spec is [`asset-grid.json`](asset-grid.json).

Sources: sokkel-ui `packages/core/src/components/AssetGrid.tsx`, `packages/core/src/components/AssetGrid.shared.ts`, `packages/core/src/lib/range-select.ts`, `packages/core/src/components/FileList.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| bar | Over the assets, when it has something to show. The app's toolbar is at its start (such as kind filters and a tile size), and the view switch is at its end. The switch is a Segmented of two icon-only options (layout-grid, list), named by the grid and list words. Below breakpoint-md each option is a finger wide, so its hit area stays inside the switch and the pane. Its controls wrap if there is no room. They are 6 apart, and 6 above the assets. |
| grid | The tiles in rows, 6 apart. Each tile is at least tileSize wide (88 by default, never wider than the box), and the tiles share the rest of the row evenly. The grid scrolls up and down inside its box, never sideways. It is a listbox in which more than one can be chosen, named by the app's label. |
| tile | One asset: the thumb over its name, 4 inside and 4 between, with corners in radius-surface. Its edge shows only while it is chosen. It is an option of the listbox, and has the one tab stop of the listbox while it is the current tile. |
| thumb | A square with corners in radius-control, on muted with a border edge. It shows the asset's picture, which covers it, or its kind's icon, half its width and drawn thin. The icon is sokkel-ui's FileTypeIcon: its kind's icon in its kind's color. A renderer that draws its icons from a font with one weight draws the icon at that stroke (sokkel-egui's proposal f64). |
| name | The asset's name on one line in text.xs, cut with an ellipsis. |
| grip | With draggable, a grip in the tile's top right corner on a card wash. It shows on hover or focus, but never on a touch screen, where the tile itself drags. With it, the keyboard picks up the asset. |
| list | The list view: parts/table's list variant with a box on each row. Its columns are the name and the kind's name in muted-foreground. The name column has the picture (16 across) or the kind's icon, then the name. |

## Options

- `items`: The assets. Each has an id, a name, a kind and a thumbnail. The kind is a FileKind: the documents' kinds, and the asset kinds material, audio, script, scene, prefab and sky.
- `label`: What the assets are, for a screen reader: the folder that they are in.
- `selected`: The ids chosen, when the app keeps them, with onSelectedChange.
- `defaultSelected`: The ids chosen at the start, when selected is not given.
- `onSelectedChange`: Tells the app the ids chosen, in the order shown, whatever changed them.
- `view` (`grid`, `list`): Tiles or a list, when the app keeps the view, with onViewChange.
- `defaultView` (`grid`, `list`), default `"grid"`: The view at the start, when view is not given.
- `onViewChange`: Tells the app when the view switch changes the view. The switch shows in the bar when this or defaultView is given.
- `tileSize`, default `88`: The smallest width of a tile, in px, before a row has one tile fewer.
- `onOpen`: Opens an asset, by a double-click or Enter. In the list, a press or Enter on its row opens it.
- `draggable`, default `false`: A tile, or a row of the list, can be dragged to a target inside the same drag area. The drag is of kind asset and has the asset as its row.
- `toolbar`: The app's tools at the start of the bar, such as kind filters and a tile size.
- `empty`: What shows while there are no assets, in the place of the empty word.

## Sizes

- md: padX `4`, padY `4`, gap `4`, radius `radius-surface`, text `text.xs`. A tile's padding, and the gap between its thumb and its name. The thumb is square, as wide as the tile inside its padding.

Layout: tiles at least `tileSize` (88) wide, `6` apart; the bar's controls `6` apart; the thumb's corners `radius-control`.

## States

- rest: A tile as drawn.
- hover: The pointer is over a tile, which has a wash.
- selected: A tile is chosen. It has a wash and an edge in primary, and its name is in primary-ink.
- focus: Keyboard focus on a tile: the focus ring.
- dragging: A tile is dragged. It is faded in its place while a copy follows the pointer.

## Paints

- tile at rest: ground `none`, edge `none`, ink `inherit`. The surface's ink.
- tile at hover: ground `hover`.
- tile at selected: ground `primary/12`, edge `primary/50`, ink `primary-ink`.
- tile at selected+hover: ground `primary/18`, edge `primary/50`, ink `primary-ink`.
- thumb at rest: ground `muted`, edge `border`.

## Keyboard

- Click: Chooses the tile alone, and makes it the anchor.
- Shift+Click: Chooses the run from the anchor to the tile, in the order shown. The anchor is the last tile pressed, else the last chosen.
- Mod+Click: Adds the tile to the choice or removes it, and makes it the anchor.
- DoubleClick: Opens the tile (onOpen).
- ArrowLeft, ArrowRight (a tile has focus): Moves to the tile before or after, and stops at the ends.
- ArrowUp, ArrowDown (a tile has focus): Moves a row up or down, and does not move at the first or last row.
- Home, End (a tile has focus): Moves to the first or the last tile.
- Shift+ArrowLeft, Shift+ArrowRight, Shift+ArrowUp, Shift+ArrowDown, Shift+Home, Shift+End (a tile has focus): Moves, and chooses the run from the anchor to the tile that the move reaches.
- Space (a tile has focus): Adds the tile to the choice or removes it, as Cmd (Ctrl) with a press does.
- Enter (a tile has focus): Opens the tile (onOpen).
- Mod+A (a tile has focus): Chooses every tile.

## Words

- `view` (`assetGrid.view`): "View"
- `grid` (`assetGrid.grid`): "Grid"
- `list` (`assetGrid.list`): "List"
- `name` (`assetGrid.name`): "Name"
- `kind` (`assetGrid.kind`): "Kind"
- `empty` (`assetGrid.empty`): "Nothing here."
- `drag` (`assetGrid.drag`): "Drag {name}"
- `kinds.folder` (`assetGrid.kinds.folder`): "Folder"
- `kinds.image` (`assetGrid.kinds.image`): "Image"
- `kinds.table` (`assetGrid.kinds.table`): "Table"
- `kinds.json` (`assetGrid.kinds.json`): "JSON"
- `kinds.text` (`assetGrid.kinds.text`): "Text"
- `kinds.code` (`assetGrid.kinds.code`): "Code"
- `kinds.pdf` (`assetGrid.kinds.pdf`): "PDF"
- `kinds.archive` (`assetGrid.kinds.archive`): "Archive"
- `kinds.material` (`assetGrid.kinds.material`): "Material"
- `kinds.audio` (`assetGrid.kinds.audio`): "Audio"
- `kinds.script` (`assetGrid.kinds.script`): "Script"
- `kinds.scene` (`assetGrid.kinds.scene`): "Scene"
- `kinds.prefab` (`assetGrid.kinds.prefab`): "Prefab"
- `kinds.sky` (`assetGrid.kinds.sky`): "Sky"
- `kinds.other` (`assetGrid.kinds.other`): "File"

`drag` is "Drag beam.lua" for the asset beam.lua.

## In cells

The bar is one row over the assets while it has something to show. The app's toolbar is at its start
(the app gets its columns). The view switch is at its end: parts/segmented's two icons alone
(`layout-grid` and `list`).

The grid is one column in from each side. A row has as many tiles as fit at `tileSize` (88 px: 10
columns), one column apart. They share the rest of the row evenly, and there is no blank row between
rows. If the grid is taller than its room, it scrolls, but never sideways.

A tile has a column of padding at each side. It is the thumb, then its name on the next row in the
help role, cut with `ellipsis`. Every tile in a row is as tall as the widest tile. When a tile is
chosen, `edge-start` and `edge-end` are down its padding columns, in the selected edge's flat
`primary/50` (`[` and `]` in ASCII). Thus the choice shows without color.

The thumb is square by the shape of the cell, on `muted`. The app gets a picture's cells. Without a
picture, the kind's icon is in the middle in its kind's ink. The icons are `folder`, `file-image`,
`file-spreadsheet`, `file-braces`, `file-text` for a text and a PDF, `file-code`, `file-archive`,
`blend`, `file-music`, `file-terminal`, `boxes`, `package`, `cloud-sun` and `file`.

Focus is `focus-ring-start` and `focus-ring-end` beside the current tile on each of its rows. The
status line shows the label, the name and the kind. The list is parts/table's list variant: the box
(`checkbox-on`, `checkbox-off`), the kind's icon, the name and the kind's word.

A press chooses one alone and a double click opens it (index.json's pointer rule). Where the
terminal sends them, Ctrl and Shift with a press add one or the run. Enter opens, Space adds or
removes, and Shift with the arrows chooses the run (proposal c52).

With `draggable`, a tile or a list row can be dragged off its cell. It is `faint` in its place, and
the status line shows its name. The app gets the drag as kind `asset`, to give to the part under the
pointer (proposal c86).

With `draggable`, the grid view's current tile and the tile under the pointer show their grip. It is
`grip-vertical` on the card ground in the tile's top corner, one column in from its end. Tab from
the tile reaches it. Its ring is beside it, and the status line shows `drag`.

Space or Enter picks up the asset, and the tile is faint in its place. The keyboard then moves it as
index.json's keyboard carry rule gives. It goes to the places that other parts give and that take
kind `asset` (a tree's rows). Space or Enter drops it, and Escape puts it back. The list's rows have
no grip, as on the web (proposal c94).

## Where each renderer stands

- sokkel-egui, as of 72342c8: built. AssetGrid and AssetTile draw the grid and the list views with the view switch, the toolbar and the empty state. They draw tile sizes, kind icons and pictures (16 across in the list).
  - A press chooses one tile, Cmd one more, and Shift the run. The arrows with Shift, Space and Cmd+A choose too. A double click or Enter opens.
  - A tile or a list row can be dragged as a DragData of kind asset. Tab from a tile reaches its grip. There, Space or Enter picks up the asset, and the arrows go from one drop target to the next. Space or Enter drops it, and Escape puts it back. A target takes it through carry_target, as Tree's drops do.
  - The thumb's kind icon is drawn at the icon font's one stroke, as anatomy.thumb allows. The reason is that egui draws Lucide from its font, whose glyphs have no stroke width (proposal f64).
- sokkel-tui, as of 0b8d41c: built. It has tiles or a list, the view switch and the toolbar in the
  bar, and the kinds' icons. The app gets the pictures' cells.
  - Keys and a press choose one or more, Enter opens, and the grid scrolls.
  - The next points are as its cells note reads them (c84, c86).
  - A double click opens, and Ctrl and Shift with a press add one or the run.
  - With draggable, a tile or a list row can be dragged off its cell. It is faint in its place, and
    the status line shows its name. The app gets the drag (AssetEvent::Carry, Drop) with what it has
    (AssetGrid::drag_data, kind asset). The app gives it to the part under the pointer (a tree's
    drag_over and drop_on).
  - The grip (c94) is grip-vertical on the card ground in the current tile's top corner, one column
    in from its end. It shows on focus and under the pointer. Tab from the tile reaches it, with
    Drag {name} in the status line.
  - Space or Enter picks up the asset (AssetEvent::Lift). The tile is then faint, and the status
    line shows its name. The app gives the keys to AssetGrid::carry with the places that take the
    asset (a tree's Tree::carry_targets). The arrows move it to the nearest place that way
    (carried_to, KeyCarry). Space or Enter drops it, and Escape puts it back.
- sokkel-gpui, as of e224d77: built.
