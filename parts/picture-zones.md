# Picture zones

The parts of a picture that a finder watches, drawn over it. Regions are tinted shapes and tripwires are lines, each in its tone and with its name. A viewer picks a zone, changes its shape by its corners, or draws a new one point by point. The structured spec is [`picture-zones.json`](picture-zones.json).

Sources: sokkel-ui `packages/core/src/components/PictureZones.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A layer over the picture, which takes no presses itself. Inside a video player's picture, it moves with the view. |
| region | A closed shape through its points (in shares of the picture), filled in its tone at 12 percent and stroked 2 wide in it. When picked, it is filled at 25 percent and stroked 3 wide. |
| line | A line through its points, 2 wide in its tone, dashed 6 on and 4 off. When picked, it is solid and 3 wide. |
| name | The zone's name over its first point, 4 above it: text.2xs 450 in terminal-foreground on terminal/80, padded 4 across, rounded by radius-mini. With onSelect, and while nothing is drawn, the names are the options of a list with one tab stop. This is a listbox named by the zones word, and each option is chosen while its zone is picked. The tab stop is on the zone that the arrows last reached, else the picked one, else the first. A press on a name picks as a press on its zone does. |
| handle | With onZonesChange, on each corner of the picked zone: a dot 12 across in terminal-foreground, with a ring 2 wide in terminal. It is centered on the corner. |
| draw | With draw: a layer over the whole picture that takes presses, with a crosshair pointer. The hint is at its bottom start (as the name's chip). Each added point is a dot 8 across in primary. The path so far is dashed 4 on and 3 off in primary. The layer also has the cursor. |
| cursor | With draw: a ring 16 across, 2 wide in primary, with a ring 2 wide outside it in terminal. It is centered on the point that Enter places. It is in the middle of the picture at the start. The arrows move it, and it goes to each point that a press adds. |

## Options

- `zones`: Each zone: its id, name, kind (region or line), points and tone.
- `selected`: The picked zone.
- `onSelect`: Makes it possible to press each zone. A press picks the zone, or clears the pick if the zone is picked. The zones' names become a list with one tab stop: the arrows move between them and Enter picks, as in a list's rows.
- `onZonesChange`: Tells the app the zones after a corner moves. It makes the picked zone's corners handles, to drag or to move with the arrow keys.
- `draw` (`region`, `line`): Draws a new zone of this kind, point by point: by presses, or by Enter at the cursor that the arrows move.
- `onDrawn`: Called with a drawn zone's points when it has enough: three for a region, two for a line.
- `onDrawCancel`: Called when the drawing is canceled.

## Sizes

- handle: width `12`, height `12`, phoneHitArea `spacing-finger`. Below md, a finger-square hit area is centered on the handle (FINGER_AREA in lib/finger), and the handle is not drawn larger. The corners are where the zone puts them. If two corners are closer than a finger, their areas cross, and the one that is drawn later takes the press.
- name: padX `4`, radius `radius-mini`. text.2xs at weight 450, as its paint gives.
- cursor: width `16`, height `16`. 

## States

- rest: Each zone in its tone.
- selected: The picked zone: heavier, and its handles show with onZonesChange.
- drawing: A new zone is being drawn: presses, or Enter at the cursor, add points.
- focus: Keyboard focus on a zone's name, a handle or the drawing layer. The focus outline is in ring, focus-ring-width wide. It is focus-ring-offset outside a name or a handle, and focus-ring-offset inside the drawing layer, which fills the picture. (sokkel-ui: `outline-offset-focus` on a name and a handle, `outline-offset-focus-inset` on the drawing layer, `PictureZones.tsx`.)

## Keyboard

- Tab: Reaches the zones' list (with onSelect), each handle of the picked zone in turn, or the drawing layer.
- ArrowDown, ArrowRight, ArrowUp, ArrowLeft (the zones' list has focus): Moves to the next zone's name (ArrowDown, ArrowRight) or the one before (ArrowUp, ArrowLeft). The order is the order in which the zones are given, and the move stops at the ends.
- Home, End (the zones' list has focus): Moves to the first or the last zone's name.
- Enter, Space (the zones' list has focus): Picks the zone, or clears the pick if the zone is picked, as a press does.
- ArrowLeft, ArrowRight, ArrowUp, ArrowDown (a handle has focus): Moves the corner a hundredth of the picture; with Shift, five.
- ArrowLeft, ArrowRight, ArrowUp, ArrowDown (drawing): Moves the cursor a hundredth of the picture; with Shift, five. A screen reader reads the cursor's place.
- Enter (drawing): Places a point at the cursor, and a screen reader reads it. If the cursor is on the last point, Enter finishes the zone, as a double press does.
- Escape (drawing): Cancels the zone that is being drawn.

In sokkel-ui (`PictureZones.tsx`), the names are `role="option"` in a `role="listbox"` named by the zones
word. They have a roving tab stop, as the asset grid's tiles have. The arrows, Home and End move the
focus, and Enter and Space call `onSelect` as a press on the zone does.

During a drawing, the layer keeps a cursor (`MIDDLE` at the start, moved by `NUDGE`, five times with
Shift). A press adds its point and moves the cursor onto it, so Enter after presses finishes as before.
Enter adds the cursor's point. If the last point is already there, Enter finishes the zone. A polite live
region gives the cursor's place and each placed point, as the clip timeline does for its moves.

## Words

- `zones` (`pictureZones.zones`): "Zones"
- `point` (`pictureZones.point`): "Point {place} of {zone}"
- `drawing` (`pictureZones.drawing`): "Click or press Enter to add points. Enter on the last point finishes"
- `cursor` (`pictureZones.cursor`): "Cursor at {across}% across, {down}% down", each in whole percent of the picture
- `placed` (`pictureZones.placed`): "Point {place} placed"

## In cells

This section comes from sokkel-tui's proposal c107. With `onSelect`, the names are one stop. It is on the
zone that the arrows last reached, else the picked one, else the first, as sokkel-ui's one tab stop is. The
arrows move along the zones in the given order and stop at the ends. Home and End go to the first and the
last. Enter or Space picks the zone or clears the pick.

Keyboard focus on a name is `focus-ring-start` and `focus-ring-end` in the focus ring's flat color. They
are in the columns beside its chip, which are the columns that the names keep apart. Without color, the
chip is in reverse video. If there is no room for a name, it is not drawn and shows no focus, but the
status line still shows it.

During a drawing, the status line shows the hint's words until the cursor moves or a point is placed.
Then it shows `cursor` and `placed`, where the web's live region says them.

Two questions are open. Is that the focused name's look? Is the focused name placed first so that it is
always drawn? sokkel-ui draws every name, with the ring round the focused one's chip.

## Where each renderer stands

- sokkel-egui, as of 6bfea0d: built.
  - PictureZones draws the zones over the app's picture in their tones with their names.
  - The names are a list (with onSelect) with one Tab stop: the focused name, or the picked one, or the
    first. The arrows move along the list and stop at the ends. Home and End go to the first and the last.
    Enter or Space picks the zone or clears the pick.
  - During a drawing, the layer is an application named by words.drawing. The arrows move a cursor, which
    has a ring, by a hundredth of the picture (Shift, five), and its place is announced (words.cursor).
    Enter places a point at the cursor and announces it (words.placed). On the zone's last point, Enter
    finishes the zone. Escape cancels it. A polite live region makes these announcements.
- sokkel-tui, as of 6c966a1: built. It follows its cells note (c28).
  - Regions and lines are over the app's picture. They are stepped through cells in the box's across and
    down and glyphs.json's line-rising and line-falling, in the tone's edge
    (picture-zones.<tone>.rest.container). When picked, they are in the heavy box's across and down. A line
    is dashed two cells of three.
  - A region's fill is its tone's flat ground, rest.container at rest and selected.container when picked.
    The fill is drawn only where no picture is drawn, and not in sixteen colors.
  - Each name is a one-row chip above its first point, and no line crosses it.
  - The picked zone has handles (one cell, status-dot on terminal). Tab reaches them, and an arrow moves
    one to the next cell's middle or a hundredth. The larger step is five hundredths or the fifth cell's
    middle. It is on Shift with an arrow where the terminal reports it, and on PageUp, PageDown, Home and
    End. A press and a drag move a handle too.
  - A zone is drawn point by point, with the hint and the ring round the layer. A press on the last point's
    cell or Enter finishes it. Presses pick a zone. The keys follow proposal c107.
  - With `selects` (`onSelect`), while nothing is drawn, the names are a list with one tab stop before the
    handles. The stop is on the zone that the arrows last reached, else the picked one, else the first. The
    arrows move along the zones in the given order and stop at the ends. Home and End go to the first and
    the last. Enter or Space picks the zone or clears the pick.
  - A focused name has focus-ring-start and focus-ring-end in the focus ring's flat color in the columns
    beside its chip. Without color, the chip is in reverse video. A name that is not drawn, because there
    is no room, has no focus mark. The status line shows `words.zones` and the zone's name.
  - The drawing cursor is a cell in reverse video, in the middle cell at the start. An arrow moves it a
    cell (five with Shift, or PageUp, PageDown, Home and End; a hundredth before the picture is drawn). It
    stays inside the picture and goes to each point that a press adds. Enter places a point at its cell's
    middle, and finishes on the last point's cell.
  - The status line shows the hint's words at first. Then it shows `words.cursor` as the cursor moves and
    `words.placed` when Enter places a point.
  - As of 6c966a1, if draw is not the one that the state last met, the drawing starts again, as sokkel-ui's
    does. The points drawn so far are set aside, and the cursor goes back to the middle cell.
  - The part does not ask for the crosshair pointer (no OSC 22). It is on the video sheet.
- sokkel-gpui, as of e224d77: built.
