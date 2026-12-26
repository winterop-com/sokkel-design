# Coverage layer

The area that sensors cover, under the tracks. Each cone is a wedge from the position of its sensor, turned to its bearing and opened to its width (360 is a whole disc). It is in its tone, and fades out with distance to its range, inside a faint edge.

Range rings are dashed circles at given distances round a position, and each shows its distance. The layer does not respond to the pointer. With sweep, a radar's beam turns round each cone once each period: a bright leading edge, with a phosphor glow that fades behind it. The structured spec is [`coverage-layer.json`](coverage-layer.json).

Sources: sokkel-ui `packages/maps/src/CoverageLayer.tsx`, `packages/maps/src/geodesy.ts (arc, destination)`, `packages/maps/src/tone.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| cone | Bands from the sensor out, each a wedge along the great circle in the tone. They are faint and fade with distance, so that the far end is almost not visible. |
| edge | A line round the wedge from the sensor and back, or round the disc. It is 1 wide in the tone at 0.55 of full. |
| ring | A circle at each distance, 1 wide in the tone at 0.7 of full, dashed 2 on 2. |
| distance | Each ring's distance, centered where its label bearing (north unless given) meets the ring. It is text.2xs in muted-foreground, in tabular figures, on card at 80 percent, padded 4 across, rounded by radius-mini. It is in the unit, with no more figures than it has (20 km, 2.5 NM), and in whole meters under a kilometer. |
| sweep | With sweep, over the cones: a beam on a line from the sensor to its range. It turns clockwise once each period (4000 ms). The list below the table gives the rest. |

The beam of the sweep turns and fades in this way:

- Round a disc, it turns from north. Across a sector, it turns from one edge to the other, and continues until its trail has left. The turn is the width and the trail. Each cone starts at its own point of the turn, drawn from its id.
- The leading edge is bright in the tone (lighter in the dark scheme). A glow fades behind it over the trail (90 degrees), and both are dimmer toward the range.
- With reduced motion (the look's motion setting, else the system's), the beam does not move. It then stands three tenths of the way round its turn. It stops while the map is out of sight: the document hidden, or the map's element off the screen.
- A renderer with no shading per pixel may calculate the glow at the vertices of a mesh. The vertices are every 2 degrees and 6 rings behind the beam, and the glow is blended between them. The leading edge then keeps vertices of its own, so that it stays sharp (open questions, decision 14).

## Options

- `cones`: Each cone { id, position, range, bearing?, width?, tone? }: the range in meters, the bearing in degrees from north (0), the width in degrees (360). The tone is plain unless given.
  - A tone of friend, hostile, neutral, unknown or pending is drawn in the token of that track affiliation (track-friend and the rest).
  - The tone primary is drawn in primary. It is for what belongs to the app itself, such as the area that it serves.
  - The tone plain is drawn in muted-foreground.
- `rings`: Each set of rings { id, position, distances, tone?, labelBearing? }: the distances in meters, the label bearing in degrees from north (0).
- `bands`: How many bands a cone fades out over.
- `unit` (`km`, `mi`, `nmi`): The unit of the rings' distances. Below a kilometer, they are in meters.
- `labels`: Writes each ring's distance on it.
- `colors`: Colors that replace the tokens of the tones.
- `opacity`: How opaque the whole layer is.
- `visible`: Draws the layer.
- `sweep`: A radar's beam that turns round each cone: true, or { period?, trail? }. The period is in milliseconds (4000) and the trail in degrees (90). It is off unless given.

## Sizes

- distance: padX `4`, text `text.2xs`, radius `radius-mini`. Centered on the ring.

## States

- rest: The cones and rings are drawn.
- sweeping: The beam turns round each cone.
- still: The beam does not move. It is three tenths of the way round its turn.

## Tones

Each tone is a variant (friend, hostile, neutral, unknown, pending, primary). Thus a renderer that
cannot blend reads each tone's wash in its flat form, keyed `coverage-layer.<tone>.rest.container`. The
form has the nearest band (the tone at 28) and the edge (at 55). The paints of a plain cone are
`pieces.cone` and `pieces.edge` (sokkel-tui's proposal c115).

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. CoverageLayer is as sokkel-ui's. It is a MapLayer given to
  MapView::show_with. That function draws layers over the areas and under the routes and markers, with
  their labels over the markers.
  - Each SensorCone { id, lat, lon, range, bearing, width, tone } is cut into bands (6) from the sensor
    out. Each band is a ring of triangles (a fan for the nearest) along destination's great circle, in the
    token of its MapTone. The token is track-friend and the rest, or muted-foreground for plain. A band is
    at 0.28 x its nearness to the power 1.6, inside an edge 1 wide at 0.55.
  - RangeRings { id, lat, lon, distances, tone, label_bearing } are dashed 2 on 2, 1 wide at 0.7. Each
    distance is centered where its label bearing meets the ring, and is drawn only in view. It is in
    text.2xs muted-foreground, in tabular figures on card/80, padded 4 across, rounded by radius-mini.
    ring_distance writes it (20 km, 2.5 NM, whole meters under a kilometer).
  - The options bands, unit (DistanceUnit km, mi, nmi), labels, colors (ToneColors), opacity and visible
    are as on the web.
  - With sweep (CoverageSweep { period 4000, trail 90 }), a fan is drawn in steps of 2 degrees and 6 rings
    behind the beam. Each vertex is lit 0.6 x glow + 0.7 x edge (edge 1.2 degrees), and 0.45 dimmer toward
    the range. In the dark scheme, white is mixed in by half the edge.
  - A disc turns from north, and a sector turns across its width and on over its trail. Each cone starts
    from its id's FNV phase. The beam is held at 0.3 of the turn with reduced motion (the app's or the
    system's). It asks for frames only while the map is in sight.
  - The layer does not respond to the pointer.
- sokkel-tui, as of bf73cac: built. It is drawn as proposal c17 reads it, over the app's cells.
  - Cones and range rings are stepped through cells, and the rings are dashed with their distances on
    chips.
  - The sweep's beam turns on the app's clock, and is held three tenths round with reduced motion.
  - The fill of a plain cone is one wash in 24-bit and 256 colors.
  - The next points are as the cells note reads them (c115, with the pin at dc8852e).
  - A toned cone is one wash, whatever its bands. The wash is its tone's variant in its flat form
    (coverage-layer.<tone>.rest.container), and its edge is the variant's. The primary tone is one of
    these (MapTone). A cone in a color that the app gives (CoverageLayer::colors) has its lines in that
    color and no wash.
  - The opacity is whole above 0, and nothing is drawn at 0. The fade over the bands and the glow of the
    sweep are not drawn (principle 21).
- sokkel-gpui, as of e224d77: built. gpui has no conic gradient, so the trail of the sweep is a run of
  thin sectors.

## Cells

Proposal c17 of sokkel-tui reads a cone, and c115 reads its wash. Cones and range rings are stepped
through cells, and the rings are dashed with their distances on chips.

A cone is one wash, whatever bands says, because a cell cannot fade. The wash is the flat form of its
nearest band over card, in 24-bit and 256 colors. For a plain cone it is
coverage-layer.base.rest.cone. For a toned cone it is coverage-layer.<tone>.rest.container (friend,
hostile, neutral, unknown, pending and primary). A cone in a color that the app gives in colors has no
resolved flat form. Thus it has no wash, and only its edges show it.

The sweep's beam is a light line in the sweep's tone that turns on the app's clock. With reduced motion,
it is held three tenths round. The glow behind the beam is a blur smaller than a cell, and is not drawn.
A sweep drawn without it is built (principle 21).

opacity is a blend: the layer is drawn whole at any opacity above 0, and not at all at 0. In sixteen
colors a coverage cone draws no fill. Its edges show it, and the map under it can still be read
(colorDepth.ansi16.mapWash).
