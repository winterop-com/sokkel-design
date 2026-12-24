# Zone layer

Areas on a map, each in its tone: its inside a light wash of the tone, diagonal lines in it or nothing, inside a solid or a dashed edge, and its label written at its middle. The zone under the pointer deepens; the selected zone is edged in the selection color. With glow, a soft blurred line in each zone's tone stands just outside its edge. The structured spec is [`zone-layer.json`](zone-layer.json).

Sources: sokkel-ui `packages/maps/src/ZoneLayer.tsx`, `packages/maps/src/tone.ts`, `packages/maps/src/layer.ts (placeClear)`.

## Anatomy

| Piece | What it is |
|---|---|
| fill | solid: the tone at 0.18 of full, 0.24 under the pointer, 0.3 selected. hatched: diagonal lines in the tone, 1 wide every 6, rising to the right, on nothing, at 0.7 of full, 0.95 under the pointer, full selected. none: nothing, though the inside still answers the pointer. |
| edge | Round the zone and its holes, 1.5 wide in the tone, 2 under the pointer, 2.5 selected in map-selection over a 5 wide halo in card; dashed 3 on 2 when the edge is dashed. |
| label | The zone's label at the middle of its area (of its largest part's), centered on it: text.2xs at 450 on card at 80 percent, padded 4 across, rounded by radius-mini. A label that would cover another zone's is left out; the selected zone's never is, and is placed first, on card, ringed 1 in map-selection. |
| glow | With glow, under the edge: a soft blurred line round the zone just outside it, in the tone. Not animated. A renderer with no blur may draw it as lines stacked from wide to narrow along the same place, each faint, so it is strongest along its middle (open questions, decision 14). |

## Options

- `zones`: Each zone { id, area, tone?, fill?, edge?, label?, group? }: the area an outline of positions (longitude, latitude) or a polygon or multipolygon, holes included. Plain unless given. The tone is friend, hostile, neutral, unknown or pending, drawn in that track affiliation's token (track-friend and the rest); primary, for what belongs to the app itself such as the area it serves, drawn in primary; or plain, drawn in muted-foreground. group names the thing the zone is a part of: features of any layer naming the same thing are selected as one, a press on any of them selecting the thing, and all take the selection's look.
- `fill` (`solid`, `hatched`, `none`): How each zone's inside is drawn unless the zone says.
- `edge` (`solid`, `dashed`): How each zone's edge is drawn unless the zone says.
- `labels`: Writes each zone's label at its middle.
- `colors`: Colors for the tones in place of their tokens.
- `opacity`: How opaque the whole layer is.
- `visible`: Draws the layer.
- `interactive`: Zones answer the pointer and presses; a press selects one as the map's selection.
- `glow`: A soft glow in each zone's tone just outside its edge.

## Sizes

- label: padX `4`, radius `radius-mini`. Centered on the zone's middle; text.2xs at 450, as its paint says.

## States

- rest: A zone drawn.
- hover: The pointer is over the zone: its inside deepens and its edge thickens.
- selected: The map's selected zone, or a zone of the selected thing: edged in the selection color over a halo, its label marked.

## Tones

Each tone is a variant (friend, hostile, neutral, unknown, pending, primary), so a renderer that
cannot blend reads each tone's wash in its flat form: its solid fill (the tone at 18, 24 under the
pointer and 30 selected) and its edge (map-selection selected), keyed
`zone-layer.<tone>.<state>.container`. A plain zone's are `pieces.fill` and `pieces.edge`
(sokkel-tui's proposal c115).

## Where each renderer stands

- sokkel-egui, as of bf83556: built. ZoneLayer (sokkel-egui-maps), a MapLayer holding its zones,
  handed to MapView::show_with before the layers drawn over it: each Zone (an outline, polygons or a
  GeoJSON polygon or multipolygon, holes included, a ring it cannot read leaving its polygon out) in
  its MapTone (track-<affiliation> or muted-foreground for plain; colors override). Solid: the tone
  at 0.18, 0.24 under the pointer, 0.3 selected, filled even-odd so holes stay open; hatched: lines
  1 wide every 6 rising to the right at 0.7, 0.95, 1; none: nothing, the inside still answering. The
  edge round the zone and its holes 1.5 in the tone, 2 under the pointer, 2.5 selected in
  map-selection over a 5 wide halo in card, dashed 3 on 2 line widths when dashed. With glow, a soft
  line in the tone just outside the edge (offset 5, into the holes). The label at the middle of the
  largest part's area in text.2xs at medium weight on card/80, padded 4, radius-mini, left out where
  it would cover another zone's, the selected one's first on card ringed 1 in map-selection. opacity
  fades the whole layer; a press (or within 2 of an edge) selects the zone as the map's selected.
  Drawn under the map's routes and markers, labels over them, each zone placed at its label so a
  MapPopup finds it by point_of.
- sokkel-tui, as of bf73cac: built. As proposal c17 reads it and its cells note says: the edge
  stepped through cells, light at rest and heavy under the pointer or selected, dashed two cells of
  three, hatched in any tone, a plain zone's fill in 24-bit and 256 colors, its label kept whole
  under later layers' lines, the selected one's placed first and ringed. As the cells note reads
  them (c115, with the pin at dc8852e): a toned zone's wash its tone's variant in its flat form
  (zone-layer.<tone>.<state>.container, MapTone with the primary tone) at rest, under the pointer
  and selected; a zone in a color the app gives (ZoneLayer::colors) its lines in it and no wash;
  group selecting every zone and link naming the same thing, a press selecting the group; opacity
  whole above 0 and nothing at 0 (ZoneLayer::opacity); the glow and the halo not drawn (principle
  21); no fill in sixteen colors.
- sokkel-gpui, as of 07075b4: built.

## Cells

As sokkel-tui's proposal c17 reads a zone and c115 its washes. The edge is stepped through cells,
light at rest and the heavy box under the pointer and selected, whatever its width (1.5, 2 or 2.5);
dashed two cells of three. A solid fill is the zone's wash in its flat form over card, in 24-bit and
256 colors: a plain zone's zone-layer.base.<state>.fill, a toned zone's
zone-layer.<tone>.<state>.container (friend, hostile, neutral, unknown, pending and primary), at
rest, under the pointer and selected; a zone in a color the app gives in colors has no resolved flat
form, so it lays no wash, its edge and hatching carrying it. Hatched in its tone's edge in any tone.
The glow and the selected zone's halo are blurs and lines under a line, below a cell: not drawn in
cells, and a zone drawn without them is built, as principle 21 says of a pulse drawn still. opacity
is a blend: the layer is drawn whole at any opacity above 0, and not at all at 0. group selects
every feature naming the same thing, as the web's. In sixteen colors a zone draws no fill: its edge
and hatching carry it, and the map under it stays read (colorDepth.ansi16.mapWash).
