# Link layer

Lines between two positions, each in its tone over a casing in the card color: straight on the map or along the great circle, solid or dashed, and with measure a chip midway saying the distance and the bearing from where it starts, as the ruler's does. The link under the pointer thickens; the selected one is drawn in the selection color. Hundreds of links stay cheap. With arc the links curve off the line between their ends; with flow, light runs along each from its start to its end, faster, more often and brighter the busier the link. The structured spec is [`link-layer.json`](link-layer.json).

Sources: sokkel-ui `packages/maps/src/LinkLayer.tsx`, `packages/maps/src/geodesy.ts (greatCircle, rhumbBearing, rhumbDistance, rhumbMiddle)`, `packages/maps/src/tone.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| line | From one end to the other: along the great circle, or straight on the map (the rhumb line); the width (1.5) in the tone, wider under the pointer and wider still selected in map-selection, dashed when dashed, round-capped, over a casing 2.5 wider in card at 80 percent. |
| chip | Over the link's middle (along the great circle, or halfway along the straight line on the map), 8 above it: words.measured with the distance and the bearing, as the ruler's chip: text.xs at 450 in tabular figures on card, padded 6 across and 2 down, rounded by radius-control, with the surface's elevation and a 1 ring of foreground at 10 percent. A chip that would cover another is left out; the selected link's never is, and is placed first. Only chips whose middle is in view are written. |
| arc | With arc, each link lifted off the line between its ends into an arc, highest at the middle and none at the ends, rising to the north side of the line, or to its west where the line runs due north or south. A measure is written at the arc's middle. |
| flow | With flow, light runs along each link from its start to its end in the tone (lighter at its head in the dark scheme): more at once, faster and brighter the higher the link's rate, each link starting at its own point drawn from its id. The other lines step back, with their casing, except the link under the pointer and the selected one. It holds still where motion is reduced (the look's motion setting, else the system's), and stops while the map is out of sight: the document hidden, or the map's element off the screen. |

## Options

- `links`: Each link { id, from, to, tone?, path?, dashed?, measure?, rate?, group? }: the rate how busy it is, from 0 to 1 (0.5 unless given), which the flow reads. Plain unless given. The tone is friend, hostile, neutral, unknown or pending, drawn in that track affiliation's token (track-friend and the rest); primary, for what belongs to the app itself such as the area it serves, drawn in primary; or plain, drawn in muted-foreground. group names the thing the link is a part of: features of any layer naming the same thing are selected as one, a press on any of them selecting the thing, and all take the selection's look.
- `path` (`straight`, `great-circle`): How each link runs unless the link says.
- `dashed`: Dashes each link unless the link says.
- `measure`: Shows each link's distance and bearing midway unless the link says.
- `unit` (`km`, `mi`, `nmi`): The unit a measure's distance is written in; whole meters under a kilometer.
- `width`: The width of a link.
- `colors`: Colors for the tones in place of their tokens.
- `opacity`: How opaque the whole layer is.
- `visible`: Draws the layer.
- `interactive`: Links answer the pointer and presses; a press selects one as the map's selection.
- `arc`: Lifts each link into an arc rising this share of its length on the map at the middle; true is 0.2, false or 0 a plain line.
- `flow`: Light running along each link from its start to its end, by its rate.

## Sizes

- chip: padX `6`, padY `2`, text `text.badge`, radius `radius-control`. 

## States

- rest: A link drawn.
- hover: The pointer is over the link: it thickens.
- selected: The map's selected link, or a link of the selected thing: drawn in the selection color, its chip placed first.
- flowing: Comets running along each link.
- still: The comets held where they stand 1.2 seconds in.

## Words

- `measured` (`link.measured`): "{distance} · {bearing}"

## Where each renderer stands

- sokkel-egui, as of d22cf9d: built. LinkLayer after sokkel-ui's, a MapLayer given to
  MapView::show_with: each MapLink { id, from, to, tone, path, dashed, measure, rate } along the
  great circle (in steps of at most 50 km, at most 64) or straight on the map (LinkPath), width 1.5
  in its MapTone's token, round-capped, over a casing 2.5 wider in card/80; dashed 3 on 2 line
  widths. The link under the pointer (within its width and 4) thickens by 0.75 and the pointer
  becomes a hand; a press makes it the map's selection, drawn 1 wider in map-selection. With measure
  a chip 8 above the middle (rhumb middle when straight, the great circle's when not, the arc's
  middle with arc): words.measured (LinkWords, a closure of the distance and the bearing,
  format_distance and format_bearing) in text.badge (xs at 450) in tabular figures, foreground on
  card, padded 6 by 2, radius-control, elevation-surface and a 1 ring of foreground/10; the selected
  link's placed first and always, any other left out where it would cover one placed, only those
  whose middle is in view. arc lifts each link off its chord on the Mercator map by a half sine
  (ARC_HEIGHT 0.2), to the north side, or west where it runs due north or south. flow runs comets
  along each link (one to three by its rate, faster the busier, brightness 0.45 + 0.55 x rate, white
  mixed in at the head in the dark scheme) on a strip 3 wider than the line, soft across, each from
  its id's phase, the other lines and casings at 0.3; held at 1.2 seconds in while motion is off.
  path, dashed, measure, unit, width, colors, opacity, visible, interactive as the web's.
- sokkel-tui, as of bf73cac: built. As proposal c17 reads it: links stepped through cells, straight
  or along the great circle, dashed, with their measures and arcs, heavier under the pointer or
  selected, the selected one's measure placed first. As the cells note reads them (c115, with the
  pin at dc8852e): the width as the light and heavy box; the flow (LinkLayer::flow, Flow::At on the
  app's clock) as one to three comets of two heavy cells by each link's rate (Link::rate), faster
  the busier, each from its own point, held 1.2 s in while still; the primary tone (MapTone) and an
  app's colors (LinkLayer::colors); group selecting every link and zone naming the same thing, a
  press selecting the group; opacity whole above 0 and nothing at 0; the casing not drawn (principle
  21).
- sokkel-gpui, as of 07075b4: built.

## Cells

As sokkel-tui's proposal c17 reads a link and c115 its flow. Each link is stepped through cells,
straight or along the great circle, in its tone's ink (primary for primary; a color the app gives in
colors as given, and in sixteen colors as colorDepth.ansi16.appColor reads it), dashed two cells of
three, light at rest and the heavy box under the pointer and selected; width is a line's, below a
cell, and not read. The casing under a line is not drawn, and a link drawn without it is built
(principle 21). With flow, each link carries one to three comets by its rate, each a run of two
cells of the heavy box in the link's tone moving a cell at a time from its start to its end along
its stepped cells on the app's clock, faster the busier, each link starting at its own point drawn
from its id; the other lines are drawn as they are, since stepping them back is a blend. While
motion is reduced the comets hold 1.2 seconds in, as the web holds them. opacity is a blend: the
layer is drawn whole at any opacity above 0, and not at all at 0. group selects every feature naming
the same thing, as the web's.
