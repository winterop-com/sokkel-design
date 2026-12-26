# Track layer

Moving things on a map. Each track is a symbol for its kind, turned to its heading, in its affiliation's color. It has a ring in the card color over a soft glow. Its label is beside it, and its trail behind it fades into the past.

A track with a speed and a heading continues to move between reports, and settles onto each new one. Any other track glides to its position. The selected track has a ring in the selection color inside a halo that breathes. A new track appears in a ripple, and a hostile one pulses.

With reduced motion, nothing moves except to its reported position. Dense tracks may gather into counted clusters. The structured spec is [`track-layer.json`](track-layer.json).

Sources: sokkel-ui `packages/maps/src/TrackLayer.tsx`, `packages/maps/src/layer.ts (useRenderedPoints)`.

## Anatomy

| Piece | What it is |
|---|---|
| symbol | One for each track, the size option square (24 by default). At a heading of 0 it points north, and the heading turns it clockwise with the map. A vessel is a hull with a pointed bow. An aircraft is a notched arrowhead. A vehicle is a box with a point on its front. A sensor is a ring round a dot (not turned). A satellite is a body with a pointed nose between two solar panels. Any other kind is a triangle. It is filled in the affiliation's color (or its band's), with a 1.25 halo in card. With scale on, it is drawn at 0.72 of the size at zoom 3 and further out. It is the size at zoom 6, and 1.25 of it at zoom 11 and closer in. Between these, the scale changes in a straight line. Every measure below that uses the size follows it. |
| glow | Under each symbol, a soft circle in the symbol's color that fades from its middle. It is fainter on a light map, and fainter when there are more tracks, so that a crowded map stays calm. |
| trail | The track's past positions, oldest first, as one 2 wide line. It fades along its length from nothing at its oldest end to the color at its newest. Then comes its head, a 2 wide line in the color from the newest position to where the track is drawn. The head moves with the track while the trail stays. With fade off, both are even. They are in the affiliation's color, or in the band's for the first eight bands. |
| label | The track's label, 0.75 of the drawn size plus 4 right of its point, centered on it. It is text.2xs on card at 80 percent, padded 4 across, rounded by radius-mini. A label that would cover another label or another track's symbol is left out, in the order that the tracks are given. The selected track's label is never left out, and is placed first. |
| ring | Under the symbol, a circle 0.75 of the size in radius. At rest there is none. Under the pointer it is a 1.25 line, in foreground mixed 55 percent into card, at 80 percent. For the selected track it is a 2 line in map-selection over a fill of map-selection at 18 percent. The label of the selected track is at 450 weight on card, with a ring 1 wide in map-selection. |
| halo | Around the selected track, under its ring: a soft circle in map-selection that breathes. It grows and fades over 3.2 seconds and back. With reduced motion it does not move, and is at its smallest. |
| ripple | Where a track first appears after the layer's own start: a ring in its color that spreads out and fades over 1.8 seconds, once. There is none with reduced motion, and none while the page is hidden. |
| pulse | Under each hostile track, below its glow: a soft circle in track-hostile that swells and fades every 3.6 seconds. It is fainter on a light map, and fainter when there are more tracks. There is none with reduced motion. |
| cluster | With cluster on, nearby tracks gather into a circle with their count. The circle is foreground mixed 86 percent into card. Its radius is 12 under 10 tracks, 15 to 50, 18 to 150, and 22 beyond. Its ring is 2 in card, or 3 in track-hostile when it holds a hostile track. The count is in text.2xs at 450 in card, in tabular figures. A press zooms to where the cluster divides. |

## Options

- `tracks`: Each track { id, position (lon, lat), heading?, speed? (meters a second), affiliation, kind, label?, trail?, band?, mark? }.
  - The affiliation is friend, hostile, neutral, unknown or pending. The kind is vessel, aircraft, vehicle, sensor, satellite or other.
  - The mark is circle, square or diamond. It is a small shape at the symbol's upper right in the track's color, with a ring in card as the symbol has. It shows what the track is beyond its kind, such as a square for a vehicle that carries a load. A legend shows it with a swatch of the same shape.
- `trails`: Draws each track's trail.
- `labels`: Draws each track's label beside it.
- `size`: The symbol's size, square. With scale on, this is its size at zoom 6.
- `colors`: Colors that replace the tokens of the affiliations.
- `bands`: Colors by band, such as altitude bands. If a track's band is named, the track is painted in the band's color and not in its affiliation's. For the first eight bands, its trail is too.
- `cluster`: Gathers nearby tracks into counted clusters. The app may give a radius (40) and the deepest zoom that clusters (10).
- `motion`: Moves each track that has a speed and a heading between reports, frame by frame.
  - The track goes along its heading at its speed for at most coast (60 seconds). It settles onto each new report over blend (1 second), easing out.
  - A track drawn behind its report catches up, and one drawn to one side comes across. One drawn ahead waits for its course to reach it, so it never moves back.
  - The app may give both times.
  - Off leaves every track at its reported position.
- `transition`: The time for the glide of a track that motion does not move, from its old position to its new one. It is in milliseconds, and eases out. With 0 the track moves at once. A track turns the short way round.
- `effects`: The light and the scaling beyond the symbols: all on, all off, or each by name. The names are glow, halo, ripple, pulse, fade (the trail fades along its length) and scale (the symbols scale with the zoom).
- `visible`: Draws the layer.
- `interactive`: Tracks respond to the pointer and to presses. A press selects a track as the map's selection.

## Sizes

- symbol: width `24`, height `24`. The size option, at zoom 6 with scale on. The shapes are drawn in a 48 square at twice the pixel.
- label: padX `4`, text `text.2xs`, radius `radius-mini`. 0.75 of the drawn size plus 4 right of the track's point.

## States

- rest: A track is drawn, with its glow.
- hover: The pointer is over the track, and its ring shows.
- selected: The map's selected track. It has a ring and a fill in the selection color inside its breathing halo, and its label is marked.
- appearing: A track that is new to the layer since its start. Its ripple spreads and fades, once.
- coasting: A track with a speed and a heading, between reports. It is drawn on along its heading for at most coast. It then stops where it is until its next report.

## Words

- `friend` (`track.friend`): "Friend"
- `hostile` (`track.hostile`): "Hostile"
- `neutral` (`track.neutral`): "Neutral"
- `unknown` (`track.unknown`): "Unknown"
- `pending` (`track.pending`): "Pending"
- `vessel` (`track.vessel`): "Vessel"
- `aircraft` (`track.aircraft`): "Aircraft"
- `vehicle` (`track.vehicle`): "Vehicle"
- `sensor` (`track.sensor`): "Sensor"
- `satellite` (`track.satellite`): "Satellite"
- `other` (`track.other`): "Other"

## Where each renderer stands

- sokkel-egui, as of bf83556: partial. It gathers clusters on the screen (see `drift`).
  - TrackLayer (sokkel-egui-maps) is a MapLayer kept between frames. It is given the tracks as reported
    (set_tracks), and is given to the map's MapView::show_with.
  - Each track has TrackKind's shape (the glyph's 48-square outlines, a ring round a dot for a sensor).
    The shape is at size (24) times track_scale with effects.scale (0.72 at zoom 3, 1 at 6, 1.25 at 11),
    turned to its heading. It is filled in track-<affiliation> (colors override, bands by name), with a
    1.25 halo in card.
  - Under the shape, in the web's layer order, are five effects. The first is the hostile pulse
    (track-hostile, 3.6 s, radius 0.8 to 2.1 of the size, 0.34 / 0.5 dark times crowd). The next is the
    glow (1.1 of the size, fading from its middle, 0.24 / 0.42 dark times crowd). Then comes the ripple
    of a track new since the layer's start (1.8 s, once). After it is the selected track's halo, which
    breathes over 3.2 s in map-selection. The last is the ring 0.75 of the size (hover 1.25 in foreground
    55% into card at 80%, selected 2 in map-selection over map-selection/18).
  - Trails are 2 wide and fade 0, 0.16, 0.5, 1 along their length at 0.9 (even 0.6 with fade off). The
    head goes on to where the track is drawn.
  - Labels are in text.2xs on card/80, padded 4, radius-mini, 0.75 of the size plus 4 right of the point.
    A label is left out where it would cover another label or another track's symbol. The selected
    track's label is placed first, on card at medium weight with a ring 1 in map-selection.
  - Motion ports plotCourse and courseAt. A track coasts (60 s) along the heading, settles over blend (1
    s) easing out, and holds when it is drawn ahead. Any other track takes transition (0.6 s), the short
    way round. Motion::Off (still) moves nothing, and the halo, ripple and pulse do not move.
  - cluster (radius 40, max zoom 10) gathers tracks into circles of foreground 86% into card, 12/15/18/22
    in radius by count. Their ring is 2 in card or 3 in track-hostile, with the count in text.2xs medium
    in card with tabular figures. A press on one gives its tracks' bounds to take_zoom for
    MapView::zoom_to.
  - A press selects a track as the map's selected one, and a selection made outside stays while the track
    is drawn.
  - The layer is drawn under the map's routes and markers, with labels and counts over them.
  - Each track is placed so that a MapPopup finds it by point_of.
- sokkel-tui, as of fe1be36: built. As proposal c17 reads it and its cells note says: a track is one
  cell with a leader for its heading.
  - The trail is in grid-dot, and labels and clusters are chips. The glow, the halo, the ripple and the
    trail's fade are not drawn, and a pulse is drawn still.
  - Motion between reports is as the cells note reads it (c104), in TrackMotion. The app gives each
    report with its clock's time (report), and draws the tracks where tracks gives them at its now. It
    draws a frame each motion-fast until they rest.
  - A track with a speed and a heading coasts on it for at most a minute (COAST_MS). It settles onto a
    new report over a second (BLEND_MS) and does not go back. Any other track glides over 600 ms (glide,
    the web's transition), on the sphere.
  - The symbol moves a cell for each step, and the leader turns with it. The trail runs on through the
    report when the track is past it.
  - Nothing moves with reduced motion (reduced_motion), and with motion off (moving) every track glides.
- sokkel-gpui, as of e224d77: built. Clusters are gathered on the screen. Each track that is not yet taken
  gathers every other one within the radius, in the order given.

## Cells

The app's clock tells the motion between reports (sokkel-tui's proposal c104). The app gives each report
with its time, and asks where the tracks are drawn at its now. It draws a frame each `motion-fast` until
they rest.

A track with a speed and a heading coasts on it for at most `coast`. It settles onto a new report over
`blend` without going back. Any other track glides over `transition`. Both are calculated on the sphere,
as sokkel-ui's `plotCourse` and `follow` calculate it.

A symbol moves a cell at a time, and its leader turns in its eight ways. When a track has gone past its
report, its trail runs on through that point.

With reduced motion, nothing moves except to its report. The app says that motion is reduced, because a
terminal does not report it. Open: how a terminal app learns that motion is reduced. The glow, the
halo, a ripple and the trail's fade are not drawn (c17). A pulse is drawn still.

In sixteen colors a selected track's ring draws no ground. Its edge shows the selection, and the map
under it can still be read (colorDepth.ansi16.mapWash).
