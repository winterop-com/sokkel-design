# Asset grid

A project's assets, such as a scene's materials, clips, scripts and prefabs, as tiles as many to a row as the box holds, or as a list. A tile is its picture, or its kind's icon where it has none, over its name. A press chooses a tile alone, Cmd (Ctrl) adds or takes one away, and Shift chooses the run from the last tile pressed, in the order shown; a double-click or Enter opens it. A tile drags out to a target elsewhere on the page, such as a reference field or a viewport. AssetTile is one tile, drawn alone. The structured spec is [`asset-grid.json`](asset-grid.json).

Sources: sokkel-ui `packages/core/src/components/AssetGrid.tsx`, `packages/core/src/components/AssetGrid.shared.ts`, `packages/core/src/lib/range-select.ts`, `packages/core/src/components/FileList.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| bar | Over the assets, when it has something: the app's toolbar at its start (such as kind filters and a tile size), then the view switch at its end, a Segmented of two icon-only options (layout-grid, list) named by the grid and list words, each option a finger wide below breakpoint-md so its hit area stays inside the switch and the pane. Its controls wrap as the room needs, 6 apart, 6 above the assets. |
| grid | The tiles in rows, each at least tileSize wide (88 by default, never wider than the box) and sharing the row's rest evenly, 6 apart; it scrolls up and down inside its box, never sideways. A listbox that chooses several, named by the app's label. |
| tile | One asset: the thumb over its name, 4 inside and 4 between, corners radius-surface, an edge that shows only while chosen. An option of the listbox, holding its one tab stop while it is the current tile. |
| thumb | A square, corners radius-control, on muted with a border edge: the asset's picture covering it, or its kind's icon (sokkel-ui's FileTypeIcon: its kind's icon in its kind's color) half its width, drawn thin.; a renderer that draws its icons from a font, at the font's one weight, draws it at that stroke (sokkel-egui's proposal f64) |
| name | The asset's name on one line in text.xs, cut with an ellipsis. |
| grip | With draggable, a grip in the tile's top right corner on a card wash, shown on hover or focus (never on a touch screen, where the tile itself drags): what the keyboard picks the asset up by. |
| list | The list view: parts/table's list variant with a box on each row, its columns the name (the picture 16 across or the kind's icon, then the name) and the kind's name in muted-foreground. |

## Options

- `items`: The assets, each an id, a name, a kind (a FileKind: the asset kinds material, audio, script, scene, prefab and sky beside the documents') and a thumbnail.
- `label`: What the assets are, for a screen reader: the folder they are in.
- `selected`: The ids chosen, held from outside with onSelectedChange.
- `defaultSelected`: The ids chosen at the start when selected is not given.
- `onSelectedChange`: Hears the ids chosen, in the order shown, whoever changed them.
- `view` (`grid`, `list`): Tiles or a list, held from outside with onViewChange.
- `defaultView` (`grid`, `list`), default `"grid"`: The view at the start when view is not given.
- `onViewChange`: Hears the view switch, which shows in the bar given this or defaultView.
- `tileSize`, default `88`: The narrowest a tile gets, in px, before a row holds one fewer.
- `onOpen`: Opens an asset, by a double-click or Enter; in the list, by a press or Enter on its row.
- `draggable`, default `false`: A tile, or a row of the list, drags out to a target inside the same drag area as kind asset, carrying the asset as its row.
- `toolbar`: The app's tools at the start of the bar, such as kind filters and a tile size.
- `empty`: What shows while there are no assets, in place of the empty word.

## Sizes

- md: padX `4`, padY `4`, gap `4`, radius `radius-surface`, text `text.xs`. A tile's padding and the gap between its thumb and its name; the thumb is square, as wide as the tile within its padding.

Layout: tiles at least `tileSize` (88) wide, `6` apart; the bar's controls `6` apart; the thumb's corners `radius-control`.

## States

- rest: A tile drawn.
- hover: The pointer over a tile: washed.
- selected: A tile chosen: washed in primary, edged in primary, its name in primary-ink.
- focus: Keyboard focus on a tile: the focus ring.
- dragging: A tile being dragged: faded in its place while a copy follows the pointer.

## Paints

- tile at rest: ground `none`, edge `none`, ink `inherit`. The surface's ink.
- tile at hover: ground `hover`.
- tile at selected: ground `primary/12`, edge `primary/50`, ink `primary-ink`.
- tile at selected+hover: ground `primary/18`, edge `primary/50`, ink `primary-ink`.
- thumb at rest: ground `muted`, edge `border`.

## Keyboard

- Click: Chooses the tile alone, and makes it the anchor.
- Shift+Click: Chooses the run from the anchor (the last tile pressed, else the last chosen) to the tile, in the order shown.
- Mod+Click: Adds the tile to the choice or takes it away, and makes it the anchor.
- DoubleClick: Opens the tile (onOpen).
- ArrowLeft, ArrowRight (a tile has focus): Moves to the tile before or after, stopping at the ends.
- ArrowUp, ArrowDown (a tile has focus): Moves a row up or down, staying put at the first or last row.
- Home, End (a tile has focus): Moves to the first or the last tile.
- Shift+ArrowLeft, Shift+ArrowRight, Shift+ArrowUp, Shift+ArrowDown, Shift+Home, Shift+End (a tile has focus): Moves and chooses the run from the anchor to the tile reached.
- Space (a tile has focus): Adds the tile to the choice, or takes it away, as Cmd (Ctrl) with a press does.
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

`drag` says "Drag beam.lua" for the asset beam.lua.

## In cells

One row of bar over the assets while it has something: the app's toolbar at its start (its columns
handed to the app), the view switch at its end, parts/segmented's two icons alone (`layout-grid` and
`list`). The grid stands a column in from each side; as many tiles to a row as fit at `tileSize` (88
px: 10 columns), a column apart, the row's rest shared evenly, no blank row between rows; taller
than its room it scrolls, never sideways. A tile is a column of padding each side, the thumb, then
its name on the next row in the help role, cut with `ellipsis`; every tile in a row as tall as the
widest's. Chosen, `edge-start` and `edge-end` in the selected edge's flat `primary/50` down its
padding columns, `[` and `]` in ASCII, so it reads without color. The thumb is square by the cell's
shape on `muted`; a picture's cells are handed to the app, else the kind's icon stands in its middle
in its kind's ink (`folder`, `file-image`, `file-spreadsheet`, `file-braces`, `file-text` for a text
and a PDF, `file-code`, `file-archive`, `blend`, `file-music`, `file-terminal`, `boxes`, `package`,
`cloud-sun`, `file`). Focus is `focus-ring-start` and `focus-ring-end` beside the current tile on
each of its rows, and the status line says the label, the name and the kind. The list is
parts/table's list variant: the box (`checkbox-on`, `checkbox-off`), the kind's icon, the name and
the kind's word. A press chooses alone and a double click opens (index.json's pointer rule); Ctrl
and Shift with a press add one or the run where the terminal sends them, and Enter opens, Space adds
or takes away, Shift with the arrows chooses the run (proposal c52). With `draggable` a tile or a
list row dragged off its cell is carried, `faint` in its place, the status line its name, and the
drag handed out as kind `asset` for the app to give the part under the pointer (proposal c86).
With `draggable` the grid view's current tile, and the one under the pointer, shows its grip:
`grip-vertical` on the card ground in its top corner, a column in from its end. Tab from the tile
reaches it, its ring beside it, the status line saying `drag`. Space or Enter picks the asset up,
the tile faint in its place, and it is carried by the keyboard as index.json's keyboard carry rule
has it, to the places other parts give that take kind `asset` (a tree's rows); Space or Enter lets
it go, Escape puts it back. The list's rows have no grip, as on the web (proposal c94).

## Where each renderer stands

- sokkel-egui, as of 72342c8: built. AssetGrid and AssetTile draw the grid and the list views with the view switch, tile sizes, kind icons and pictures (the list's 16 across), one or several chosen (a press, Cmd one more, Shift the run, the arrows with Shift, Space, Cmd+A), open on a double click or Enter, a tile or a list row dragged out as a DragData of kind asset, the grip reached by Tab from its tile that picks the asset up from the keyboard (Space or Enter, the arrows from one drop target to the next, Space or Enter to let go, Escape to put it back; a target takes it through carry_target, as Tree's drops do), the toolbar and the empty state. The thumb's kind icon is drawn at the icon font's one stroke, as anatomy.thumb allows: Lucide is drawn from its font in egui, whose glyphs carry no stroke width (proposal f64).
- sokkel-tui, as of 0b8d41c: built. Tiles or a list, the view switch and the toolbar in the bar, the
  kinds' icons, the pictures' cells handed to the app, one or several chosen by keys and a press,
  Enter opens, scrolling. As its cells note reads them (c84, c86): a double click opening, Ctrl and
  Shift with a press adding one or the run; draggable, a tile or a list row dragged off its cell,
  faint in its place, the status line its name, handed out (AssetEvent::Carry, Drop) with what it
  carries (AssetGrid::drag_data, kind asset) for the app to give the part under the pointer (a
  tree's drag_over and drop_on). The grip (c94): grip-vertical on the card ground in the current
  tile's top corner, a column in from its end, shown on focus and under the pointer, Tab from the
  tile reaching it, Drag {name} in the status line; Space or Enter picks the asset up
  (AssetEvent::Lift), the tile faint and the status line its name, and the app hands the keys to
  AssetGrid::carry with the places that take it (a tree's Tree::carry_targets): the arrows carry it
  to the nearest place that way (carried_to, KeyCarry), Space or Enter lets it go, Escape puts it
  back.
- sokkel-gpui, as of 07075b4: partial. Picking up from the keyboard: an asset is dragged by the
  pointer alone; there is no grip to pick it up by with the keys, and words.drag is not said.
