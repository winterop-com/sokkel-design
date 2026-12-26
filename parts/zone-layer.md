# Zone layer

Areas on a map, each in its tone. The inside of a zone is a light wash of the tone, diagonal lines in it, or nothing. Its edge is solid or dashed, and its label is at its middle.

The zone under the pointer becomes deeper. The selected zone is edged in the selection color. With glow, a soft blurred line in each zone's tone is just outside its edge. The structured spec is [`zone-layer.json`](zone-layer.json).

Sources: sokkel-ui `packages/maps/src/ZoneLayer.tsx`, `packages/maps/src/tone.ts`, `packages/maps/src/layer.ts (placeClear)`.

## Anatomy

| Piece | What it is |
|---|---|
| fill | solid: the tone at 0.18 of full, 0.24 under the pointer, 0.3 selected. hatched: diagonal lines in the tone, 1 wide every 6, which rise to the right, on nothing. They are at 0.7 of full, 0.95 under the pointer, full selected. none: nothing, though the inside still answers the pointer. |
| edge | Round the zone and its holes, 1.5 wide in the tone, 2 under the pointer. When selected, it is 2.5 in map-selection over a 5 wide halo in card. It is dashed 3 on 2 when the edge is dashed. |
| label | The zone's label at the middle of its area (of its largest part's), centered on it. It is text.2xs at 450 on card at 80 percent, padded 4 across, rounded by radius-mini. A label that would cover another zone's label is not drawn. The selected zone's label is always drawn. It is placed first, on card, with a ring 1 wide in map-selection. |
| glow | With glow, under the edge: a soft blurred line round the zone just outside it, in the tone. Not animated. A renderer that cannot blur may draw it as lines from wide to narrow, one over the other along the same place. Each line is faint, so the glow is strongest along its middle (open questions, decision 14). |

## Options

- `zones`: Each zone { id, area, tone?, fill?, edge?, label?, group? }.
  - The area is an outline of positions (longitude, latitude) or a polygon or multipolygon, holes included.
  - The tone is plain unless given. The tones friend, hostile, neutral, unknown and pending are drawn in that track affiliation's token (track-friend and the rest). The tone primary is drawn in primary, and is for what belongs to the app itself, such as the area that it serves. The tone plain is drawn in muted-foreground.
  - group names the thing that the zone is a part of. Features of any layer that name the same thing are selected as one. A press on any of them selects the thing, and all take the selection's look.
- `fill` (`solid`, `hatched`, `none`): How each zone's inside is drawn, unless the zone gives its own.
- `edge` (`solid`, `dashed`): How each zone's edge is drawn, unless the zone gives its own.
- `labels`: Writes each zone's label at its middle.
- `colors`: Colors for the tones in place of their tokens.
- `opacity`: How opaque the whole layer is.
- `visible`: Draws the layer.
- `interactive`: Zones answer the pointer and presses. A press selects a zone as the map's selection.
- `glow`: A soft glow in each zone's tone just outside its edge.

## Sizes

- label: padX `4`, radius `radius-mini`. Centered on the zone's middle. text.2xs at 450, as its paint gives.

## States

- rest: A zone drawn.
- hover: The pointer is over the zone: its inside becomes deeper and its edge thicker.
- selected: The map's selected zone, or a zone of the selected thing. It is edged in the selection color over a halo, and its label is marked.

## Tones

Each tone is a variant (friend, hostile, neutral, unknown, pending, primary). Thus a renderer that
cannot blend reads each tone's wash in its flat form, keyed `zone-layer.<tone>.<state>.container`. This
gives its solid fill (the tone at 18, 24 under the pointer and 30 selected) and its edge (map-selection
when selected). A plain zone's are `pieces.fill` and `pieces.edge` (sokkel-tui's proposal c115).

## Where each renderer stands

- sokkel-egui, as of bf83556: built. ZoneLayer (sokkel-egui-maps) is a MapLayer that keeps its zones. The
  app gives it to MapView::show_with before the layers that are drawn over it.
  - Each Zone is an outline, polygons or a GeoJSON polygon or multipolygon, holes included. If it cannot
    read a ring, it leaves out that ring's polygon.
  - A zone is in its MapTone (track-<affiliation>, or muted-foreground for plain; colors override).
  - Solid is the tone at 0.18, 0.24 under the pointer, 0.3 selected, filled even-odd so that holes stay
    open. Hatched is lines 1 wide every 6 that rise to the right, at 0.7, 0.95, 1. None is nothing, and the
    inside still answers.
  - The edge round the zone and its holes is 1.5 in the tone, 2 under the pointer. When selected, it is 2.5
    in map-selection over a 5 wide halo in card. A dashed edge is 3 on 2 line widths.
  - With glow, a soft line in the tone is just outside the edge (offset 5, into the holes).
  - The label is at the middle of the largest part's area. It is in text.2xs at medium weight on card/80,
    padded 4, radius-mini. It is not drawn where it would cover another zone's label. The selected zone's
    label is placed first, on card with a ring of 1 in map-selection.
  - opacity fades the whole layer.
  - A press (or one within 2 of an edge) selects the zone as the map's selected.
  - Zones are drawn under the map's routes and markers, and labels over them. Each zone is placed at its
    label, so a MapPopup finds it by point_of.
- sokkel-tui, as of bf73cac: built. It follows proposal c17 and its cells note.
  - The edge is stepped through cells, light at rest and heavy under the pointer or selected, dashed two
    cells of three.
  - A zone is hatched in any tone. A plain zone's fill shows in 24-bit and 256 colors.
  - A zone's label stays whole under later layers' lines, and the selected zone's label is placed first,
    with a ring.
  - The rest follows the cells note (c115, with the pin at dc8852e).
  - A toned zone's wash is its tone's variant in its flat form, at rest, under the pointer and selected. The
    variant is zone-layer.<tone>.<state>.container (MapTone with the primary tone). A zone in a color that
    the app gives (ZoneLayer::colors) has its lines in that color and no wash.
  - group selects every zone and link that names the same thing, and a press selects the group.
  - The layer is whole at an opacity above 0, and is not drawn at 0 (ZoneLayer::opacity).
  - The glow and the halo are not drawn (principle 21). There is no fill in sixteen colors.
- sokkel-gpui, as of e224d77: built.

## Cells

A zone in cells comes from sokkel-tui's proposal c17, and its washes from c115. The edge is stepped
through cells, whatever its width (1.5, 2 or 2.5). It is light at rest, and the heavy box under the
pointer and when selected. A dashed edge is two cells of three.

A solid fill is the zone's wash in its flat form over card, in 24-bit and 256 colors, at rest, under the
pointer and selected. A plain zone's is zone-layer.base.<state>.fill. A toned zone's is
zone-layer.<tone>.<state>.container (friend, hostile, neutral, unknown, pending and primary). A zone in a
color that the app gives in colors has no resolved flat form. Thus it has no wash, and its edge and
hatching show it. A hatched zone is in its tone's edge in any tone.

The glow and the selected zone's halo are blurs and lines under a line, smaller than a cell. They are not
drawn in cells. A zone that is drawn without them is built, as principle 21 says of a pulse that is drawn
still. The opacity is a blend: the layer is drawn whole at any opacity above 0, and is not drawn at 0.

group selects every feature that names the same thing, as on the web. In sixteen colors, a zone draws no
fill. Its edge and hatching show it, and the map under it stays legible (colorDepth.ansi16.mapWash).
