# Swatch picker

A choice of one of a few pictures, such as a sky, a basemap or a backdrop. Each picture is a tile, with the picture over its name. A row has as many tiles as the box holds, and the chosen tile is ringed in primary. It is a radio group: the arrow keys move between the tiles and choose, and Tab enters at the chosen one. The picker is sokkel-ui's SwatchPicker, and the maps add-on's BasemapGallery is one, three to a row. The structured spec is [`swatch-picker.json`](swatch-picker.json).

Sources: sokkel-ui `packages/core/src/components/SwatchPicker.tsx`, `packages/core/src/components/SwatchPicker.shared.ts`, `packages/maps/src/BasemapSwitcher.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| grid | The tiles in rows, 6 apart. Each is at least the size's width (sm 64, md 88, lg 128), and the tiles share the rest of the row evenly. It is a radio group, named by label. |
| tile | One picture: its image over its name, 4 inside and 4 between, corners radius-md. It is a radio of the group. |
| image | The picture, 4 by 3, as wide as the tile within its padding, corners radius-mini. It covers its box. It is an image's address drawn as an image, or the app's node. A 1 wide foreground/15 ring is around it. When it is chosen, the ring is 2 wide in primary. |
| name | The picture's label on one line, cut with an ellipsis, in muted-foreground. When it is chosen, it is in foreground at 450. It is text.2xs at sm, and text.xs at md and lg. |

## Options

- `value`: The value of the chosen picture. The app keeps it, with onValueChange.
- `defaultValue`: The picture that is chosen at the start when value is not given.
- `onValueChange`: Called with the picture that a press or the arrow keys choose.
- `options`: The pictures: { value, label, image }. The image is an address (a URL or a data URI) or
  a node.
- `size` (`sm`, `md`, `lg`), default `"md"`: How wide a tile is at least: 64, 88 or 128.
- `label`: What the choice is called, for a screen reader.
- `disabled`, default `false`: Shows the choice at disabled-opacity and takes no press.

## Sizes

- sm: width `64`, padX `4`, padY `4`, gap `4`, radius `radius-md`, text `text.2xs`. These are the tile's least width, its padding, and the gap between its picture and its name.
- md: width `88`, padX `4`, padY `4`, gap `4`, radius `radius-md`, text `text.xs`.
- lg: width `128`, padX `4`, padY `4`, gap `4`, radius `radius-md`, text `text.xs`.

Layout: gridGap `6`, imageRadius `radius-mini`.

## States

- rest: A picture not chosen.
- hover: The pointer is over a tile, which is washed.
- chosen: The chosen picture. Its image is ringed in primary, and its name is in foreground at 450.
- focus: Keyboard focus is on a tile, with the focus ring around it.
- disabled: The choice is shut. It is at disabled-opacity and takes no press. Effect on tile:
  opacity `disabled-opacity`, cursor `not-allowed`.

## Paints

- tile at rest: ground `none`, ink `muted-foreground`.
- tile at hover: ground `hover`.
- tile at chosen: ink `foreground`.
- tile at focus: ring `ring` focus-ring-width wide.
- image at rest: ring `foreground/15` 1 wide.
- image at chosen: ring `primary` 2 wide.

## Keyboard

- Tab: Reaches the chosen tile, or the first when none is chosen. Tab again leaves the group.
- ArrowRight, ArrowDown (a tile has focus): Moves to the next tile and chooses it. It wraps at the
  end.
- ArrowLeft, ArrowUp (a tile has focus): Moves to the tile before and chooses it. It wraps at the
  start.
- Click: Chooses the tile.

## Words

None of its own. The app gives the name of the choice and the label of each picture.

## In cells

A row has as many tiles as fit at the size's least width (8, 10 and 15 columns). The tiles are a
column apart, with no blank row between rows. A tile has a column of padding on each side. The
picture's ring is a rounded box in the rest ring, or the heavy box in `primary` when the picture is
chosen. The name is on the next row, cut with an ellipsis. Inside the ring, the app draws in the
picture's cells, `round(w * 3 / 8)` rows at `w` columns.

Without color, the chosen name is bold. Focus is `focus-ring-start` and `focus-ring-end` beside the
tile, on each of its rows. When the choice is disabled, names and rings are in `faint`. The arrows
choose and wrap. The status line says the label of the group and the label of the focused picture
(proposal c50).

## Where each renderer stands

- sokkel-egui, as of 586f905: built. SwatchPicker is in the core, and BasemapGallery is built on it.
  - Each picture has a tile. The picture is 4 by 3 with radius-mini and a 1 ring of foreground at 15
    percent. It is an image that egui loads, or the app paints it. Its name is on one line in
    muted-foreground, cut.
  - A row has as many tiles as the size's least width holds (sm 64, md 88, lg 128), or the columns
    given. The tiles share the rest, 6 apart.
  - The chosen tile is ringed 2 in primary, with its name in foreground at 450. The hover wash is
    drawn.
  - It is a radio group named by label. Tab reaches the chosen tile (the first when none is chosen).
    The arrows move and choose, and wrap. A press chooses.
  - enabled(false) is at disabled-opacity and takes no press. The app keeps value (&mut
    Option<String>).
- sokkel-tui, as of edede76: built. It has the tiles, the heavy ring of a chosen tile, the keys, the
  press and disabled. The app draws the picture of a swatch in its cells.
- sokkel-gpui, as of e224d77: built. A picture rounds its own corners, because gpui clips to
  rectangles only.
