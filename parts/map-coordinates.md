# Map coordinates

Where the pointer is on a map, latitude first with each hemisphere's letter, or Offscreen while it is off the map, after a scale bar of a round length that follows the zoom. It stands in a corner, the bottom left by default. The structured spec is [`map-coordinates.json`](map-coordinates.json).

Sources: sokkel-ui `packages/maps/src/MapCoordinates.tsx`, `packages/maps/src/geodesy.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A chip in its corner: card at 95 percent, padded 8 across and 4 down, rounded by radius-control, with the surface's elevation and a 1 ring of foreground at 10 percent, its parts 12 apart, text.xs in tabular figures. |
| scale | The round length (1, 2 or 5 times a power of ten) that fits in 96: its words in text.2xs in muted-foreground over a bar that wide, a 1 line in foreground at 70 percent with its two ends turned up 4. |
| position | The pointer's position, `60.3913° N, 5.3221° E` to four places, or degrees, minutes and seconds; words.offscreen in muted-foreground while the pointer is off the map. At least 176 wide, so it does not jump as the figures change. |

## Options

- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where it stands.
- `format` (`decimal`, `dms`): Decimal degrees, or degrees, minutes and seconds.
- `scale`: Draws the scale bar.
- `unit` (`km`, `mi`, `nmi`): The scale bar's unit; meters below a kilometer.
- `formatPosition`: Writes the cursor's position in place of format, for a reference system the map does not know, such as MGRS from the tracking add-on's toMgrs.

## Sizes

- container: padX `8`, padY `4`, gap `12`, text `text.xs`, radius `radius-control`. 

## States

- rest: The pointer is on the map: its position.
- offscreen: The pointer is off the map: words.offscreen.

## Words

- `label` (`mapCoordinates.label`): "Cursor position"
- `offscreen` (`mapCoordinates.offscreen`): "Offscreen"
- `north` (`mapCoordinates.north`): "N"
- `south` (`mapCoordinates.south`): "S"
- `east` (`mapCoordinates.east`): "E"
- `west` (`mapCoordinates.west`): "W"

## Where each renderer stands

- sokkel-egui, as of d9bd396: built. MapCoordinates after sokkel-ui-maps', drawn after MapView::show
  in the map's layer and the scheme the map wears, in its corner (MapCorner, the bottom left by
  default; 12 in, over the credits when the basemap has them): a chip of card at 95% with a 1 ring
  of foreground at 10% outside it and elevation-surface under it, radius-control, padded 8 across
  and 4 down, its parts 12 apart. The scale bar first: the round length (1, 2 or 5 times a power of
  ten, round_scale) that fits in 96, measured across 100 at the map's middle along the great circle
  each frame, its words in text.2xs set solid in muted-foreground, 2 over a 1 rule in foreground at
  70% as wide, its ends turned up 4; then the pointer's position in text.xs in tabular figures in
  card-foreground, latitude first to four places (60.3913° N, 5.3221° E) or CoordinateFormat::Dms
  (60° 23′ 29″ N, 5° 19′ 20″ E), or format_position's own writing, at least 176 wide;
  words.offscreen in muted-foreground while the pointer is off the map. Said as a group named
  words.label, its position as a label. DistanceUnit km (meters below a kilometer), mi or nmi (NM);
  scale(false) leaves the bar out. MapCoordinatesWords holds label, offscreen and the hemispheres'
  letters (Hemispheres: north, south, east, west).
- sokkel-tui, as of f137bfe: built. As proposal c17 reads it: one row, the scale bar in box glyphs
  with its words after it, the position at least 21 columns.
- sokkel-gpui, as of 07075b4: built.
