# Map area

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A tool to draw an area on a map and then adjust it by hand, in the selection's ink: a box dragged out corner to corner, or a circle dragged out from its center, then handles that move its edges, move it whole or set its radius, by pointer, touch and keyboard. The area is handed to the app as its outline's positions and its bounding box. The structured spec is [`map-area.json`](map-area.json).

Sources: sokkel-ui `packages/maps/src/MapArea.tsx`, `packages/maps/src/MapArea.shared.ts`, `packages/maps/src/control.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| button | One of the map's buttons (control-sm square, outline, card ground, a dashed square for a box or a dashed circle for a circle), in a corner, the top right under the map's own by default; pressed while drawing: an accent ground and a primary edge. Its tooltip, words.draw, opens away from its corner. |
| area | The area on the map: its inside washed in map-selection at 12 percent, its edge 2 wide in map-selection over a 4 wide casing in card at 80 percent. While a drag draws it, it follows the pointer. |
| handle | A small button over the map at each place the area is adjusted from, 14 square with a 2 edge in map-selection on card and the surface's elevation: a box's four corners (radius-mini) and its middle (round); a circle's center and the point on its edge due east of it (both round). The pointer over one shows the way it moves the area. Named by words.northwest, northeast, southeast, southwest, move and radius. |

## Options

- `area`: The area drawn, when the app holds it, or nothing: { shape, bounds (west, south, east, north), positions (the outline, closed), center, radius (a circle's, in meters) }.
- `defaultArea`: The area it opens on, when it holds the area itself.
- `onAreaChange`: Called with the area each time one is drawn or adjusted, and with nothing when it is cleared.
- `shape` (`box`, `circle`): What a new area is drawn as: a box corner to corner, or a circle out from its center.
- `active`: Whether the map is drawing a new area, when the app holds it.
- `defaultActive`: Whether it opens drawing.
- `onActiveChange`: Called with whether it is drawing, at the button, when an area is drawn, and on Escape.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where its button stands.
- `button`: Draws its button; off for an app that starts drawing from its own toolbar.

## Sizes

- button: height `density.control-sm`, width `density.control-sm`, radius `radius-control`, radiusMax `12`. 
- handle: height `14`, width `14`, radius `radius-mini`. 

## States

- rest: No area is drawn: only the button.
- drawing: Presses on the map draw a new area rather than select, the map holds still under a drag, and the pointer is a crosshair.
- drawn: An area is drawn, with its handles over it.
- adjusting: A handle is held: the area follows it, and is handed to the app when it is let go of.
- hover: The pointer is over the button.

## Keyboard

- Enter (drawing, and the map has focus, or nothing has where the map takes none: sokkel-egui's proposal f10): Draws an area in the middle of the view: a box half the view's shorter side across, or a circle reaching a quarter of it.
- Escape (drawing): Stops drawing.
- ArrowLeft, ArrowRight, ArrowUp, ArrowDown (a handle has focus): Moves the handle 4 pixels on the screen that way, 24 with Shift, adjusting the area.
- Delete, Backspace (a handle has focus): Clears the area.

## Words

- `draw` (`mapArea.draw`): "Draw an area"
- `northwest` (`mapArea.northwest`): "Northwest corner"
- `northeast` (`mapArea.northeast`): "Northeast corner"
- `southeast` (`mapArea.southeast`): "Southeast corner"
- `southwest` (`mapArea.southwest`): "Southwest corner"
- `move` (`mapArea.move`): "Move the area"
- `radius` (`mapArea.radius`): "Radius"

## In cells

Its button is a map button, `square-dashed` for a box and `circle-dashed` for a circle, pressed
while drawing on `map-area.drawing.button`; `drawing` is among the states
`colorDepth.ansi16.reverse` lists, so in sixteen colors the pressed button reads as the ruler's `on`
does, and without color it reads as a shown layer toggle. The area's edge is a heavy line in
`map-selection`: a box with the heavy box's corners and sides, a circle its 64 steps stepped through
cells; the 4 px casing is a blend and is not drawn. The inside takes the area's flat ground in
24-bit and 256 colors and none in sixteen or without color (`mapWash`). A handle is one cell on
`card` in its edge's ink, a box's corners `swatch` and the rest `status-dot`, hidden while drawing;
focus is the ring's glyphs beside it. A handle moves a cell a press of an arrow, the larger step
three columns and two rows (Shift with an arrow, PageUp, PageDown, Home and End); Delete or
Backspace clears the area. A drag draws once it leaves the cell it pressed. The pointer's shape over
a handle is the terminal's (sokkel-tui's proposal c76).

## Where each renderer stands

- sokkel-egui, as of 586f905: built. MapArea, kept by the app between frames: its button
  (square-dashed for a box, circle-dashed for a circle) among the map's control buttons, the top
  right by default, pressed while drawing, named and tooltipped words.draw, left out with
  button(false); active and area are fields an app holding them sets, default_active and
  default_area start them, and MapAreaResponse's toggled and changed are onActiveChange and
  onAreaChange. While drawing, a drag on the map draws a box corner to corner or a circle out from
  its center once it has gone 4, the map holding still (from the frame after drawing turns on,
  proposal f11) and the pointer a crosshair; drawing an area ends drawing; Enter draws one in the
  middle of the view and Escape stops, heard while no control has the keyboard, since the map takes
  no focus (proposal f10). The area washed in map-selection at 12 percent, its edge 2 in
  map-selection over a 4 casing in card at 80 percent, a circle 64 steps; the handles 14 square on
  card with a 2 edge in map-selection and elevation-surface (a box's corners radius-mini, the rest
  round), named by the words, hidden while drawing, the pointer's shape showing how each moves; a
  drag on one hands the area over when let go of; a focused one moves 4 a press of an arrow (24 with
  Shift), and Delete or Backspace clears the area.
- sokkel-tui, as of d7c4a6c: partial. As its cells note reads it (c76): the button a map button with
  square-dashed or a dashed circle (its own ◌, ASCII o, the forms glyphs.json gives circle-dashed
  since c76), pressed while drawing; the edge a heavy line in map-selection, a box in the heavy box
  glyphs and a circle's 64 steps through cells, no casing; the inside's flat ground but in sixteen
  colors and without color; the handles swatch and status-dot, focus the ring's glyphs beside them;
  a cell an arrow's step, three columns and two rows the larger; Enter in the middle; a drag once it
  leaves its cell. Not yet: in sixteen colors the drawing button in reverse video; its state is
  carried by its primary edge alone.
