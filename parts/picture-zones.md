# Picture zones

The parts of a picture a finder watches, drawn over it: regions as tinted shapes and tripwires as lines, each in its tone and named; a viewer picks one, reshapes it by its corners, or draws a new one point by point. The structured spec is [`picture-zones.json`](picture-zones.json).

Sources: sokkel-ui `packages/core/src/components/PictureZones.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A layer over the picture, taking no presses itself; inside a video player's picture it moves with the view. |
| region | A closed shape through its points (in shares of the picture), filled in its tone at 12 percent and stroked 2 wide in it; picked, filled at 25 percent and stroked 3 wide. |
| line | A line through its points, 2 wide in its tone, dashed 6 on and 4 off; picked, solid and 3 wide. |
| name | The zone's name over its first point, 4 above it: text.2xs 450 in terminal-foreground on terminal/80, padded 4 across, rounded by radius-mini. With onSelect, and while nothing is drawn, the names are the options of a list of one tab stop (a listbox named by the zones word, each option chosen while its zone is picked), the tab stop on the zone the arrows last reached, else the picked one, else the first; a press on a name picks as a press on its zone does. |
| handle | With onZonesChange, on each corner of the picked zone: a dot 12 across in terminal-foreground ringed 2 wide in terminal, centered on the corner. |
| draw | With draw: a layer over the whole picture taking presses, a crosshair pointer, the hint at its bottom start (as the name's chip), each point added a dot 8 across in primary, the path so far dashed 4 on and 3 off in primary, and the cursor. |
| cursor | With draw: a ring 16 across, 2 wide in primary and ringed 2 wide outside in terminal, centered on the point Enter places: in the middle of the picture at the start, moved by the arrows, and standing on each point a press adds. |

## Options

- `zones`: Each zone: its id, name, kind (region or line), points and tone.
- `selected`: The zone picked.
- `onSelect`: Makes each zone pressable: a press picks it, or lets the picked one go. The zones' names become a list of one tab stop: the arrows move between them and Enter picks, as a list's rows.
- `onZonesChange`: Hears the zones with a corner moved, and makes the picked zone's corners handles to drag or move with the arrow keys.
- `draw` (`region`, `line`): Draws a new zone of this kind, point by point: by presses, or by Enter at the cursor the arrows move.
- `onDrawn`: Called with a drawn zone's points once it has enough: three for a region, two for a line.
- `onDrawCancel`: Called when drawing is given up.

## Sizes

- handle: width `12`, height `12`, phoneHitArea `spacing-finger`. Below md a finger-square hit area centered on the handle (FINGER_AREA in lib/finger), drawn no larger. The corners stand where the zone puts them, so where two stand closer than a finger their areas cross and the one drawn later takes the press.
- name: padX `4`, radius `radius-mini`. text.2xs at weight 450, as its paint says.
- cursor: width `16`, height `16`. 

## States

- rest: Each zone in its tone.
- selected: The zone picked: heavier, its handles shown with onZonesChange.
- drawing: A new zone being drawn: presses, or Enter at the cursor, add points.
- focus: Keyboard focus on a zone's name, a handle or the drawing layer: the focus outline in ring, focus-ring-width wide, focus-ring-offset outside a name or a handle and inside the drawing layer, which fills the picture. (sokkel-ui: `outline-offset-focus` on a name and a handle, `outline-offset-focus-inset` on the drawing layer, `PictureZones.tsx`.)

## Keyboard

- Tab: Reaches the zones' list (with onSelect), each handle of the picked zone in turn, or the drawing layer.
- ArrowDown, ArrowRight, ArrowUp, ArrowLeft (the zones' list has focus): Moves to the next zone's name (ArrowDown, ArrowRight) or the one before (ArrowUp, ArrowLeft), in the order the zones are given, stopping at the ends.
- Home, End (the zones' list has focus): Moves to the first or the last zone's name.
- Enter, Space (the zones' list has focus): Picks the zone, or lets the picked one go, as a press does.
- ArrowLeft, ArrowRight, ArrowUp, ArrowDown (a handle has focus): Moves the corner a hundredth of the picture; with Shift, five.
- ArrowLeft, ArrowRight, ArrowUp, ArrowDown (drawing): Moves the cursor a hundredth of the picture; with Shift, five. The cursor's place is said.
- Enter (drawing): Places a point at the cursor, and says it; where the last point stands, finishes the zone, as a double press does.
- Escape (drawing): Gives up the zone being drawn.

In sokkel-ui (`PictureZones.tsx`) the names are `role="option"` in a `role="listbox"` named by the zones word, with a roving tab stop as the asset grid's tiles have: the arrows and Home and End move the focus, Enter and Space call `onSelect` as a press on the zone does. While drawing, the layer keeps a cursor (`MIDDLE` at the start, moved by `NUDGE`, five times with Shift); a press adds its point and moves the cursor onto it, so Enter after presses finishes as before. Enter adds the cursor's point unless the last point stands there, which finishes; the cursor's place and each point placed are said in a polite live region, as the clip timeline says its moves.

## Words

- `zones` (`pictureZones.zones`): "Zones"
- `point` (`pictureZones.point`): "Point {place} of {zone}"
- `drawing` (`pictureZones.drawing`): "Click or press Enter to add points; Enter on the last point finishes"
- `cursor` (`pictureZones.cursor`): "Cursor at {across}% across, {down}% down", each in whole percent of the picture
- `placed` (`pictureZones.placed`): "Point {place} placed"

## In cells

From sokkel-tui's proposal c107. With `onSelect` the names are one stop, on the zone the arrows last
reached, else the picked one, else the first, as sokkel-ui's one tab stop stands; the arrows move
along the zones in the order given, stopping at the ends, Home and End to the first and the last,
Enter or Space picks or lets go. Keyboard focus on a name is `focus-ring-start` and `focus-ring-end`
in the focus ring's flat color in the columns beside its chip, the columns the names keep apart, the
chip in reverse video without color; a name left out for want of room shows no focus, and the status
line still says it. While drawing, the status line says the hint's words until the cursor moves or a
point is placed, then `cursor` and `placed`, where the web's live region says them. Open: whether
that is the focused name's look, and whether the focused name is placed first so it is never left
out; sokkel-ui draws every name, the ring round the focused one's chip.

## Where each renderer stands

- sokkel-egui, as of 6bfea0d: built. PictureZones: the zones over the app's picture in their tones
  with their names. The names are a list (with onSelect) of one Tab stop, the focused name or the
  picked one or the first, the arrows moving along it and stopping at the ends, Home and End to the
  first and the last, Enter or Space picking or letting go. While drawing, the layer is an
  application named by words.drawing; the arrows move a cursor ringed in the picture a hundredth of
  it (Shift, five), its place said (words.cursor); Enter places a point at it and says so
  (words.placed), or finishes the zone on its last point; Escape gives it up; said in a polite live
  region.
- sokkel-tui, as of 6c966a1: built. As its cells note says (c28): regions and lines over the app's
  picture stepped through cells in the box's across and down and glyphs.json's line-rising and
  line-falling, in the tone's edge (picture-zones.<tone>.rest.container), picked in the heavy box's
  across and down, a line dashed two cells of three; a region's fill its tone's flat ground,
  rest.container at rest and selected.container picked, only where no picture is drawn and not in
  sixteen colors; each name a one-row chip above its first point that no line crosses; the picked
  zone's handles (one cell, status-dot on terminal), Tab, an arrow to the next cell's middle or a
  hundredth, the larger step (five hundredths or the fifth cell's middle) on Shift with an arrow
  where the terminal reports it and on PageUp, PageDown, Home and End, a press and a drag; drawing
  point by point with the hint and the ring round the layer, a press on the last point's cell or
  Enter finishing; presses picking a zone. As proposal c107 reads the keys: with `selects`
  (`onSelect`), while not drawing, the names a list of one tab stop before the handles, on the zone
  the arrows last reached, else the picked one, else the first; the arrows move along the zones in
  the order given, stopping at the ends, Home and End to the first and the last, Enter or Space
  picking or letting go; a focused name focus-ring-start and focus-ring-end in the focus ring's flat
  color in the columns beside its chip, the chip in reverse video without color, none on a name left
  out for want of room; the status line says `words.zones` and the zone's name. The drawing cursor a
  cell in reverse video, in the middle cell at the start, moved a cell by an arrow (five with Shift,
  or PageUp, PageDown, Home and End; a hundredth before the picture is drawn), kept inside the
  picture, standing on each point a press adds; Enter placing a point at its cell's middle, and on
  the last point's cell finishing; the status line says `words.cursor` as it moves and
  `words.placed` as Enter places a point, the hint's words until then. As of 6c966a1, a draw other
  than the one the state last met starts the drawing afresh, as sokkel-ui's does: the points drawn
  so far set aside and the cursor back in the middle cell. The crosshair pointer is not asked for
  (no OSC 22). On the video sheet.
- sokkel-gpui, as of 07075b4: partial. The cursor said: gpui has no live region: the words stand on
  an element of the status role, which a screen reader does not say by itself.
