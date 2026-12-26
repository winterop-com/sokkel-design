# Link layer

Lines between two positions, each in its tone over a casing in the card color. They are straight on the map or along the great circle, and solid or dashed. With measure, a chip midway shows the distance and the bearing from the start of the link, as the ruler's chip does. The link under the pointer becomes thicker, and the selected one is drawn in the selection color. Hundreds of links stay cheap to draw.

With arc, the links curve off the line between their ends. With flow, light runs along each link from its start to its end. It is faster, more frequent and brighter when the link is busier. The structured spec is [`link-layer.json`](link-layer.json).

Sources: sokkel-ui `packages/maps/src/LinkLayer.tsx`, `packages/maps/src/geodesy.ts (greatCircle, rhumbBearing, rhumbDistance, rhumbMiddle)`, `packages/maps/src/tone.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| line | From one end to the other: along the great circle, or straight on the map (the rhumb line). Its width (1.5) is in the tone. It is wider under the pointer, and wider still when selected, in map-selection. It is dashed when dashed, and round-capped, over a casing 2.5 wider in card at 80 percent. |
| chip | Over the link's middle (along the great circle, or halfway along the straight line on the map), 8 above it. It shows words.measured with the distance and the bearing, as the ruler's chip. It is text.xs at 450 in tabular figures on card, padded 6 across and 2 down. It is rounded by radius-control, with the surface's elevation and a 1 ring of foreground at 10 percent. A chip that would cover another is left out, but the selected link's chip is never left out, and is placed first. Only chips whose middle is in view are written. |
| arc | With arc, each link is lifted off the line between its ends into an arc. The lift is highest at the middle and none at the ends. It is to the north side of the line, or to its west where the line runs due north or south. A measure is written at the arc's middle. |
| flow | With flow, light runs along each link from its start to its end in the tone (lighter at its head in the dark scheme). The higher the link's rate, the more lights run at once, and the faster and brighter they are. Each link starts at its own point, drawn from its id. The other lines step back, with their casing, except the link under the pointer and the selected one. The light does not move with reduced motion (the look's motion setting, else the system's). It stops while the map is out of sight: the document is hidden, or the map's element is off the screen. |

## Options

- `links`: Each link { id, from, to, tone?, path?, dashed?, measure?, rate?, group? }.
  - The rate is how busy the link is, from 0 to 1 (0.5 unless given), and the flow reads it.
  - The tone is plain unless given. friend, hostile, neutral, unknown or pending is drawn in that track affiliation's token (track-friend and the rest). primary is for what belongs to the app itself, such as the area that it serves, and is drawn in primary. plain is drawn in muted-foreground.
  - group names the thing that the link is a part of. Features of any layer that name the same thing are selected as one. A press on any of them selects the thing, and all get the selection's look.
- `path` (`straight`, `great-circle`): How each link runs, unless the link sets it.
- `dashed`: Dashes each link, unless the link sets it.
- `measure`: Shows each link's distance and bearing midway, unless the link sets it.
- `unit` (`km`, `mi`, `nmi`): The unit in which a measure's distance is written. Under a kilometer, it is in whole meters.
- `width`: The width of a link.
- `colors`: Colors for the tones instead of their tokens.
- `opacity`: How opaque the whole layer is.
- `visible`: Draws the layer.
- `interactive`: Links react to the pointer and to presses. A press selects a link as the map's selection.
- `arc`: Lifts each link into an arc. Its height at the middle is this share of the link's length on the map. true is 0.2, and false or 0 is a plain line.
- `flow`: Light that runs along each link from its start to its end, by its rate.

## Sizes

- chip: padX `6`, padY `2`, text `text.badge`, radius `radius-control`. 

## States

- rest: A link as drawn.
- hover: The pointer is over the link, and the link becomes thicker.
- selected: The map's selected link, or a link of the selected thing. It is drawn in the selection color, and its chip is placed first.
- flowing: Comets run along each link.
- still: The comets stay where they are 1.2 seconds in.

## Words

- `measured` (`link.measured`): "{distance} · {bearing}"

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. LinkLayer follows sokkel-ui's. It is a MapLayer given to
  MapView::show_with.
  - Each link is a MapLink { id, from, to, tone, path, dashed, measure, rate }. It is along the great
    circle (in steps of at most 50 km, at most 64) or straight on the map (LinkPath). It is width 1.5 in
    its MapTone's token, round-capped, over a casing 2.5 wider in card/80. Dashed is 3 on 2 line widths.
  - The link under the pointer (within its width and 4) becomes 0.75 thicker, and the pointer becomes a
    hand. A press makes it the map's selection, drawn 1 wider in map-selection.
  - With measure, a chip is 8 above the middle (the rhumb middle when straight, the great circle's when
    not, the arc's middle with arc). It shows words.measured (LinkWords, a closure of the distance and
    the bearing, format_distance and format_bearing). The chip is text.badge (xs at 450) in tabular
    figures, foreground on card. It is padded 6 by 2, radius-control, with elevation-surface and a 1 ring
    of foreground/10.
  - The selected link's chip is placed first and always. Any other is left out where it would cover a
    placed one. Only chips whose middle is in view are placed.
  - arc lifts each link off its chord on the Mercator map by a half sine (ARC_HEIGHT 0.2). The lift is to
    the north side, or west where the link runs due north or south.
  - flow runs comets along each link, one to three by its rate, faster when the link is busier. Their
    brightness is 0.45 + 0.55 x rate, with white mixed in at the head in the dark scheme. They run on a
    strip 3 wider than the line, soft across, each from its id's phase. The other lines and casings are
    at 0.3. The comets stay at 1.2 seconds in while motion is off.
  - path, dashed, measure, unit, width, colors, opacity, visible and interactive are as the web's.
- sokkel-tui, as of bf73cac: built. It follows proposal c17.
  - Links are stepped through cells, straight or along the great circle, dashed, with their measures and
    arcs. They are heavier under the pointer or when selected, and the selected one's measure is placed
    first.
  - The next points follow the cells note (c115, with the pin at dc8852e).
  - The width is the light and heavy box.
  - The flow (LinkLayer::flow, Flow::At on the app's clock) is one to three comets of two heavy cells by
    each link's rate (Link::rate). The comets are faster when the link is busier, each from its own
    point, and stay at 1.2 s in while still.
  - There are the primary tone (MapTone) and an app's colors (LinkLayer::colors).
  - group selects every link and zone that names the same thing, and a press selects the group.
  - opacity is whole above 0 and nothing at 0. The casing is not drawn (principle 21).
- sokkel-gpui, as of e224d77: built.

## Cells

This section follows sokkel-tui's proposal c17 for a link and c115 for its flow. Each link is stepped
through cells, straight or along the great circle, in its tone's ink (primary for primary). A color that
the app gives in colors is drawn as given, and in sixteen colors as colorDepth.ansi16.appColor reads it.
A dashed link is dashed two cells of three.

A link is light at rest, and in the heavy box under the pointer and when selected. width is a line's,
below a cell, and is not read. The casing under a line is not drawn, and a link that is drawn without it
is built (principle 21).

With flow, each link has one to three comets by its rate. Each comet is a run of two cells of the heavy
box in the link's tone. It moves a cell at a time from the link's start to its end, along its stepped
cells, on the app's clock. It is faster when the link is busier. Each link starts at its own point, drawn
from its id. The other lines are drawn as they are, because to step them back is a blend.

With reduced motion, the comets stay at 1.2 seconds in, as on the web. opacity is a blend: the layer is
drawn whole at any opacity above 0, and not at all at 0. group selects every feature that names the same
thing, as the web's does.
