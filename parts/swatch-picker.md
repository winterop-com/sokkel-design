# Swatch picker

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

One of a few pictures to choose, such as a sky, a basemap or a backdrop: a tile each, its picture over its name, as many to a row as the box holds, the chosen one ringed in primary. It is a radio group: the arrow keys move between the tiles and choose, and Tab enters at the chosen one. sokkel-ui's SwatchPicker; the maps add-on's BasemapGallery is one, three to a row. The structured spec is [`swatch-picker.json`](swatch-picker.json).

Sources: sokkel-ui `packages/core/src/components/SwatchPicker.tsx`, `packages/core/src/components/SwatchPicker.shared.ts`, `packages/maps/src/BasemapSwitcher.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| grid | The tiles in rows, each at least the size's width (sm 64, md 88, lg 128) and sharing the row's rest evenly, 6 apart. A radio group, named by label. |
| tile | One picture: its image over its name, 4 inside and 4 between, corners radius-md; a radio of the group. |
| image | The picture, 4 by 3 as wide as the tile within its padding, corners radius-mini, covering its box: an image's address drawn as an image, or the app's node. A 1 wide foreground/15 ring around it; chosen, a 2 wide primary ring. |
| name | The picture's label on one line, cut with an ellipsis, in muted-foreground; chosen, in foreground at 500. text.2xs at sm, text.xs at md and lg. |

## Options

- `value`: The value of the chosen picture, held from outside with onValueChange.
- `defaultValue`: The chosen picture at the start when value is not given.
- `onValueChange`: Hears the picture chosen, by a press or the arrow keys.
- `options`: The pictures: { value, label, image }, the image an address (a URL or a data URI) or a node.
- `size` (`sm`, `md`, `lg`), default `"md"`: How wide a tile is at least: 64, 88 or 128.
- `label`: What the choice is called, for a screen reader.
- `disabled`, default `false`: Shows the choice at disabled-opacity and takes no press.

## Sizes

- sm: width `64`, padX `4`, padY `4`, gap `4`, radius `radius-md`, text `text.2xs`. The tile's least width, its padding and the gap between its picture and its name.
- md: width `88`, padX `4`, padY `4`, gap `4`, radius `radius-md`, text `text.xs`.
- lg: width `128`, padX `4`, padY `4`, gap `4`, radius `radius-md`, text `text.xs`.

Layout: gridGap `6`, imageRadius `radius-mini`.

## States

- rest: A picture not chosen.
- hover: The pointer over a tile: washed.
- chosen: The chosen picture: its image ringed in primary, its name in foreground at 500.
- focus: Keyboard focus on a tile: the focus ring around it.
- disabled: Shut: at disabled-opacity, taking no press.

## Paints

- tile at rest: ground `none`, ink `muted-foreground`.
- tile at hover: ground `hover`.
- tile at chosen: ink `foreground`.
- tile at focus: ring `ring` focus-ring-width wide.
- image at rest: ring `foreground/15` 1 wide.
- image at chosen: ring `primary` 2 wide.

## Keyboard

- Tab: Reaches the chosen tile, or the first when none is chosen; Tab again leaves the group.
- ArrowRight, ArrowDown (a tile has focus): Moves to the next tile and chooses it, wrapping.
- ArrowLeft, ArrowUp (a tile has focus): Moves to the tile before and chooses it, wrapping.
- Click: Chooses the tile.

## Words

None of its own: what the choice is called and each picture's label are the app's.

## In cells

As many tiles to a row as fit at the size's least width (8, 10 and 15 columns), a column apart, no
blank row between rows. A tile has a column of padding each side; the picture's ring is a rounded
box in the rest ring, the heavy box in `primary` when chosen, and the name on the next row cut with
the ellipsis. Inside the ring the picture's cells are handed to the app, `round(w * 3 / 8)` rows at
`w` columns. Without color the chosen name is bold. Focus is `focus-ring-start` and
`focus-ring-end` beside the tile on each of its rows; disabled draws names and rings in `faint`.
The arrows choose with wrapping, and the status line says the group's label and the focused
picture's (proposal c50).

## Where each renderer stands

- sokkel-egui, as of 586f905: built. SwatchPicker, in the core (BasemapGallery is built on it): a
  tile each, the picture 4 by 3 with radius-mini and a 1 ring of foreground at 15 percent (an image
  egui loads, or painted by the app), its name on one line in muted-foreground, cut; as many to a
  row as the size's least width holds (sm 64, md 88, lg 128) sharing the rest, 6 apart, or columns
  given; the chosen one ringed 2 in primary, its name in foreground at 500; the hover wash; a radio
  group named by label, Tab reaching the chosen tile (the first when none is), the arrows moving and
  choosing with wrapping, a press choosing; enabled(false) at disabled-opacity, taking no press.
  value is the app's (&mut Option<String>).
- sokkel-tui, as of edede76: built. Tiles, a chosen tile's heavy ring, keys, press, disabled; a
  swatch's picture is the app's to draw in its cells.