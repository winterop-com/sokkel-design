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
| handle | With onChange, on each corner of the picked zone: a dot 12 across in terminal-foreground ringed 2 wide in terminal, centered on the corner. |
| draw | With draw: a layer over the whole picture taking presses, a crosshair pointer, the hint at its bottom start (as the name's chip), each point added a dot 8 across in primary, and the path so far dashed 4 on and 3 off in primary. |

## Options

- `zones`: Each zone: its id, name, kind (region or line), points and tone.
- `selected`: The zone picked.
- `onSelect`: Makes each zone pressable: a press picks it, or lets the picked one go.
- `onChange`: Makes the picked zone's corners handles to drag or move with the arrow keys.
- `draw` (`region`, `line`): Draws a new zone of this kind, point by point.
- `onDrawn`: Called with a drawn zone's points once it has enough: three for a region, two for a line.
- `onDrawCancel`: Called when drawing is given up.

## Sizes

- handle: width `12`, height `12`. 
- name: padX `4`, radius `radius-mini`. text.2xs at weight 450, as its paint says.

## States

- rest: Each zone in its tone.
- selected: The zone picked: heavier, its handles shown with onChange.
- drawing: A new zone being drawn: presses add points.
- focus: Keyboard focus on a handle or the drawing layer: the focus ring.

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
- sokkel-tui, as of ba9edff: built, drawn as proposal c28 reads it, which the cells note now holds
  (open questions, C28), with three differences. A region's fill is read from the key the paints
  no longer hold, so a warning or critical region has none and a picked one keeps the rest fill,
  where the cells take its tone's flat ground at rest and picked. No key takes the larger step
  (Shift with an arrow, PageUp, PageDown, Home and End), since the part reads no Shift on an arrow
  and binds none of the four. Its diagonals and heavier lines are drawn by hand in glyphs.json's
  forms, not read from it.
