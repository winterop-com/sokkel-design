# Track layer

Moving things on a map: each track a symbol for its kind turned to its heading, in its affiliation's color, ringed in the card color over a soft glow, its label beside it and its trail behind it fading into the past. A track with a speed and a heading keeps moving between reports and settles onto each new one; any other glides to where it is. The selected track is ringed in the selection color inside a halo that breathes, a new track appears in a ripple and a hostile one pulses. With motion reduced nothing moves but to where it was reported. Dense tracks may gather into counted clusters. The structured spec is [`track-layer.json`](track-layer.json).

Sources: sokkel-ui `packages/maps/src/TrackLayer.tsx`, `packages/maps/src/layer.ts (useRenderedPoints)`.

## Anatomy

| Piece | What it is |
|---|---|
| symbol | One per track, the size option square (24 by default), pointing north at a heading of 0 and turned clockwise by the heading with the map: a hull with a pointed bow for a vessel, a notched arrowhead for an aircraft, a box with a point on its front for a vehicle, a ring round a dot for a sensor (not turned), a body with a pointed nose between two solar panels for a satellite, a triangle for any other. Filled in the affiliation's color (or its band's) with a 1.25 halo in card. With scale on it is drawn at 0.72 of the size at zoom 3 and further out, the size at zoom 6 and 1.25 of it at zoom 11 and closer in, straight between; everything measured from the size below follows it. |
| glow | Under each symbol, a soft circle in the symbol's color fading from its middle, fainter on a light map and the more tracks there are, so a crowded map stays calm. |
| trail | The track's past positions, oldest first, as one 2 wide line that fades along its length from nothing at its oldest end to the color at its newest; then its head, a 2 wide line in the color on from the newest position to where the track is drawn, which moves with the track while the trail stays. With fade off, both are even. In the affiliation's color, or the band's for the first eight bands. |
| label | The track's label 0.75 of the drawn size plus 4 right of its point, centered on it: text.2xs on card at 80 percent, padded 4 across, rounded by radius-mini. A label that would cover another label or another track's symbol is left out, in the order the tracks are given; the selected track's never is, and is placed first. |
| ring | Under the symbol, a circle 0.75 of the size in radius: none at rest; a 1.25 line in foreground mixed 55 percent into card at 80 percent under the pointer; for the selected track a 2 line in map-selection over a fill of map-selection at 18 percent, and its label at 450 weight on card, ringed 1 in map-selection. |
| halo | Around the selected track, under its ring: a soft circle in map-selection that breathes, growing and fading over 3.2 seconds and back. Still, at its smallest, with motion reduced. |
| ripple | Where a track first appears after the layer's own start: a ring in its color spreading out and fading over 1.8 seconds, once. None with motion reduced, nor while the page is hidden. |
| pulse | Under each hostile track, below its glow: a soft circle in track-hostile that swells and fades every 3.6 seconds, fainter on a light map and the more tracks there are. None with motion reduced. |
| cluster | With cluster on, nearby tracks gather into a circle of their count: foreground mixed 86 percent into card, 12 across the radius under 10 tracks, 15 to 50, 18 to 150, 22 beyond, ringed 2 in card, or 3 in track-hostile when it holds a hostile track; the count in text.2xs at 450 in card, in tabular figures. A press zooms to where it falls apart. |

## Options

- `tracks`: Each track { id, position (lon, lat), heading?, speed? (meters a second), affiliation, kind, label?, trail?, band?, mark? }. The affiliation is friend, hostile, neutral, unknown or pending; the kind vessel, aircraft, vehicle, sensor, satellite or other. The mark is circle, square or diamond: a small shape at the symbol's upper right in the track's color, ringed in card as the symbol is, for what the track is beyond its kind, such as a square for a vehicle carrying a load; a legend keys it with a swatch of the same shape.
- `trails`: Draws each track's trail.
- `labels`: Writes each track's label beside it.
- `size`: The symbol's size, square; its size at zoom 6 with scale on.
- `colors`: Colors for the affiliations in place of their tokens.
- `bands`: Colors by band, such as altitude bands: a track whose band is named is painted in the band's color in place of its affiliation's, its trail too for the first eight bands.
- `cluster`: Gathers nearby tracks into counted clusters; a radius (40) and the deepest zoom that clusters (10) may be given.
- `motion`: Moves each track that has a speed and a heading on along its heading at its speed between reports, frame by frame, for at most coast (60 seconds), and settles it onto each new report over blend (1 second), easing out: a track drawn behind its report catches up, one drawn to one side comes across, and one drawn ahead waits for its course to reach it, so it never moves back. Both times may be given. Off leaves every track where it was reported.
- `transition`: How long a track that is not moved on glides from where it was to where it is, in milliseconds, easing out; 0 moves it at once. A track turns the short way round.
- `effects`: The light and the scaling beyond the symbols, all on, all off, or each by name: glow, halo, ripple, pulse, fade (the trail fading along its length) and scale (the symbols scaling with the zoom).
- `visible`: Draws the layer.
- `interactive`: Tracks answer the pointer and presses; a press selects one as the map's selection.

## Sizes

- symbol: width `24`, height `24`. The size option, at zoom 6 with scale on; the shapes are drawn in a 48 square at twice the pixel.
- label: padX `4`, text `text.2xs`, radius `radius-mini`. 0.75 of the drawn size plus 4 right of the track's point.

## States

- rest: A track drawn, glowing.
- hover: The pointer is over the track: its ring shows.
- selected: The map's selected track: ringed and filled in the selection color inside its breathing halo, its label marked.
- appearing: A track new to the layer since its start: its ripple spreads and fades, once.
- coasting: A track with a speed and a heading between reports: drawn on along its heading, for at most coast, then stopped where it got to until its next report.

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

- sokkel-egui, as of bf83556: built. TrackLayer (sokkel-egui-maps), a MapLayer kept between frames,
  handed the tracks as reported (set_tracks) and the map's MapView::show_with: each track
  TrackKind's shape (the glyph's 48-square outlines, a ring round a dot for a sensor) at size (24)
  times track_scale with effects.scale (0.72 at zoom 3, 1 at 6, 1.25 at 11), turned to its heading,
  filled in track-<affiliation> (colors override, bands by name) with a 1.25 halo in card; under it,
  in the web's layer order, the hostile pulse (track-hostile, 3.6 s, radius 0.8 to 2.1 of the size,
  0.34 / 0.5 dark times crowd), the glow (1.1 of the size, fading from its middle, 0.24 / 0.42 dark
  times crowd), the ripple of a track new since the layer's start (1.8 s, once), the selected
  track's halo breathing over 3.2 s in map-selection, and the ring 0.75 of the size (hover 1.25 in
  foreground 55% into card at 80%, selected 2 in map-selection over map-selection/18). Trails 2 wide
  fading 0, 0.16, 0.5, 1 along their length at 0.9 (even 0.6 with fade off), the head on to where
  the track is drawn. Labels in text.2xs on card/80, padded 4, radius-mini, 0.75 of the size plus 4
  right of the point, left out where they would cover another label or another track's symbol, the
  selected one's first, on card at medium weight ringed 1 in map-selection. Motion ports plotCourse
  and courseAt: coast (60 s) along the heading, settle over blend (1 s) easing out, hold when drawn
  ahead, transition (0.6 s) for any other, the short way round; Motion::Off (still) moves nothing
  and stills the halo, ripple and pulse. cluster (radius 40, max zoom 10) gathers tracks into
  circles of foreground 86% into card, 12/15/18/22 across by count, ringed 2 in card or 3 in
  track-hostile, the count in text.2xs medium in card with tabular figures; a press hands its
  tracks' bounds to take_zoom for MapView::zoom_to. A press selects a track as the map's selected,
  and a selection made outside stays while the track is drawn. Drawn under the map's routes and
  markers, labels and counts over them, each track placed so a MapPopup finds it by point_of.
- sokkel-tui, as of fe1be36: built. As proposal c17 reads it and its cells note says: a track one
  cell with a leader for its heading, the trail in grid-dot, labels and clusters as chips; glow,
  halo, ripple and the trail's fade not drawn, a pulse still. Motion between reports as the cells
  note reads it (c104), in TrackMotion: the app hands each report with its clock's time (report) and
  draws the tracks where tracks gives them at its now, a frame each motion-fast until resting; a
  track with a speed and a heading coasting on it for at most a minute (COAST_MS) and settling onto
  a new report over a second (BLEND_MS) without going back, any other gliding over 600 ms (glide,
  the web's transition), on the sphere; the symbol a cell a step, the leader turning with it, the
  trail running on through the report once past it; nothing moving with motion reduced
  (reduced_motion), and motion off (moving) gliding every track.
- sokkel-gpui, as of 07075b4: built. Clusters are gathered on the screen, each track not yet taken
  with every other within the radius, in the order given.

## Cells

Motion between reports (sokkel-tui's proposal c104) is told by the app's clock: the app hands each
report with its time and asks where the tracks are drawn at its now, drawing a frame each
`motion-fast` until they rest. A track with a speed and a heading coasts on it for at most `coast`
and settles onto a new report over `blend` without going back; any other glides over `transition`;
both reckoned on the sphere as sokkel-ui's `plotCourse` and `follow` reckon it. A symbol moves a
cell at a time, its leader turning in its eight ways, and once a track has gone past its report its
trail runs on through that point. With motion reduced, which the app says since a terminal reports
none, nothing moves but to its report. Open: how a terminal app learns that motion is reduced. Glow,
halo, a ripple and the trail's fade are not drawn (c17); a pulse is drawn still.

In sixteen colors a selected track's ring draws no ground: its edge carries the choice, and the map
under it stays read (colorDepth.ansi16.mapWash).
