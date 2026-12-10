# Picture zones

The parts of a picture a finder watches, drawn over it: regions as tinted shapes and tripwires as lines, each in its tone and named; a viewer picks one, reshapes it by its corners, or draws a new one point by point. The structured spec is [`picture-zones.json`](picture-zones.json).

Sources: sokkel-ui `packages/core/src/components/PictureZones.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A layer over the picture, taking no presses itself; inside a video player's picture it moves with the view. |
| region | A closed shape through its points (in shares of the picture), filled in its tone at 12 percent and stroked 2 wide in it; picked, filled at 25 percent and stroked 3 wide. |
| line | A line through its points, 2 wide in its tone, dashed 6 on and 4 off; picked, solid and 3 wide. |
| name | The zone's name over its first point, 4 above it: text.2xs 450 in terminal-foreground on terminal/80, padded 4 across, rounded by radius-mini. |
| handle | With onZonesChange, on each corner of the picked zone: a dot 12 across in terminal-foreground ringed 2 wide in terminal, centered on the corner. |
| draw | With draw: a layer over the whole picture taking presses, a crosshair pointer, the hint at its bottom start (as the name's chip), each point added a dot 8 across in primary, and the path so far dashed 4 on and 3 off in primary. |

## Options

- `zones`: Each zone: its id, name, kind (region or line), points and tone.
- `selected`: The zone picked.
- `onSelect`: Makes each zone pressable: a press picks it, or lets the picked one go.
- `onZonesChange`: Hears the zones with a corner moved, and makes the picked zone's corners handles to drag or move with the arrow keys.
- `draw` (`region`, `line`): Draws a new zone of this kind, point by point.
- `onDrawn`: Called with a drawn zone's points once it has enough: three for a region, two for a line.
- `onDrawCancel`: Called when drawing is given up.

## Sizes

- handle: width `12`, height `12`, phoneHitArea `spacing-finger`. Below md a finger-square hit area centered on the handle (FINGER_AREA in lib/finger), drawn no larger. The corners stand where the zone puts them, so where two stand closer than a finger their areas cross and the one drawn later takes the press.
- name: padX `4`, radius `radius-mini`. text.2xs at weight 450, as its paint says.

## States

- rest: Each zone in its tone.
- selected: The zone picked: heavier, its handles shown with onZonesChange.
- drawing: A new zone being drawn: presses add points.
- focus: Keyboard focus on a handle or the drawing layer: the focus outline in ring, focus-ring-width wide, focus-ring-offset outside a handle and inside the drawing layer, which fills the picture. (sokkel-ui: `outline-offset-focus` on a handle, `outline-offset-focus-inset` on the drawing layer, `PictureZones.tsx`.)

## Keyboard

- Tab: Reaches each handle of the picked zone in turn, or the drawing layer.
- ArrowLeft, ArrowRight, ArrowUp, ArrowDown (a handle has focus): Moves the corner a hundredth of the picture; with Shift, five.
- Enter (drawing): Finishes the zone being drawn.
- Escape (drawing): Gives up the zone being drawn.

## Words

- `zones` (`pictureZones.zones`): "Zones"
- `point` (`pictureZones.point`): "Point {place} of {zone}"
- `drawing` (`pictureZones.drawing`): "Click to add points, then press Enter to finish"

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-tui, as of 8de9263: built. As its cells note says (c28): regions and lines over the app's
  picture stepped through cells in the box's across and down and glyphs.json's line-rising and
  line-falling, in the tone's edge (picture-zones.<tone>.rest.container), picked in the heavy box's
  across and down, a line dashed two cells of three; a region's fill its tone's flat ground,
  rest.container at rest and selected.container picked, only where no picture is drawn and not in
  sixteen colors; each name a one-row chip above its first point that no line crosses; the picked
  zone's handles (one cell, status-dot on terminal), Tab, an arrow to the next cell's middle or a
  hundredth, the larger step (five hundredths or the fifth cell's middle) on Shift with an arrow
  where the terminal reports it and on PageUp, PageDown, Home and End, a press and a drag; drawing
  point by point with the hint and the ring round the layer, a press on the last point's cell or
  Enter finishing; presses picking a zone. The crosshair pointer is not asked for (no OSC 22). On
  the video sheet.
