# Map coordinates

The pointer's position on a map, latitude first with each hemisphere's letter, or Offscreen while the pointer is off the map. Before it is a scale bar of a round length that follows the zoom. The part is in a corner, the bottom left by default. The structured spec is [`map-coordinates.json`](map-coordinates.json).

Sources: sokkel-ui `packages/maps/src/MapCoordinates.tsx`, `packages/maps/src/geodesy.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A chip in its corner: card at 95 percent, padded 8 across and 4 down, rounded by radius-control. It has the surface's elevation and a 1 ring of foreground at 10 percent. Its parts are 12 apart, in text.xs in tabular figures. |
| scale | The round length (1, 2 or 5 times a power of ten) that fits in 96. Its words are in text.2xs in muted-foreground, over a bar as wide as that length. The bar is a 1 line in foreground at 70 percent with its two ends turned up 4. |
| position | The pointer's position, `60.3913° N, 5.3221° E` to four places, or degrees, minutes and seconds. While the pointer is off the map, it is words.offscreen in muted-foreground. It is at least 176 wide, so it does not jump when the figures change. |

## Options

- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): The corner that it is in.
- `format` (`decimal`, `dms`): Decimal degrees, or degrees, minutes and seconds.
- `scale`: Draws the scale bar.
- `unit` (`km`, `mi`, `nmi`): The scale bar's unit; meters below a kilometer.
- `formatPosition`: Writes the cursor's position in place of format, for a reference system that the map does not know. An example is MGRS from the tracking add-on's toMgrs.

## Sizes

- container: padX `8`, padY `4`, gap `12`, text `text.xs`, radius `radius-control`. 

## States

- rest: The pointer is on the map: the chip shows its position.
- offscreen: The pointer is off the map: the chip shows words.offscreen.

## Words

- `label` (`mapCoordinates.label`): "Cursor position"
- `offscreen` (`mapCoordinates.offscreen`): "Offscreen"
- `north` (`mapCoordinates.north`): "N"
- `south` (`mapCoordinates.south`): "S"
- `east` (`mapCoordinates.east`): "E"
- `west` (`mapCoordinates.west`): "W"

## Where each renderer stands

- sokkel-egui, as of d9bd396: built. MapCoordinates follows sokkel-ui-maps'. It is drawn after
  MapView::show in the map's layer and in the map's scheme.
  - It is in its corner (MapCorner, the bottom left by default), 12 in, and over the credits when the
    basemap has them. It is a chip of card at 95% with a 1 ring of foreground at 10% outside it and
    elevation-surface under it. It has radius-control, is padded 8 across and 4 down, and has its parts 12
    apart.
  - The scale bar is first: the round length (1, 2 or 5 times a power of ten, round_scale) that fits
    in 96. The length is measured in each frame across 100 at the map's middle along the great circle. Its
    words are in text.2xs set solid in muted-foreground, 2 over a 1 rule in foreground at 70%. The rule is
    as wide as the length, with its ends turned up 4.
  - Then comes the pointer's position in text.xs in tabular figures in card-foreground, at least 176 wide.
    It is latitude first to four places (60.3913° N, 5.3221° E). It can also be CoordinateFormat::Dms (60°
    23′ 29″ N, 5° 19′ 20″ E), or what format_position writes. While the pointer is off the map, it is
    words.offscreen in muted-foreground.
  - A screen reader reads the part as a group named words.label, with the position as a label.
  - DistanceUnit is km (meters below a kilometer), mi or nmi (NM). scale(false) leaves the bar out.
  - MapCoordinatesWords has label, offscreen and the hemispheres' letters (Hemispheres: north, south,
    east, west).
- sokkel-tui, as of f137bfe: built. It follows proposal c17: one row, the scale bar in box glyphs with its
  words after it, and the position at least 21 columns.
- sokkel-gpui, as of e224d77: built.
