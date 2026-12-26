# Map area

A tool to draw an area on a map and then adjust it by hand, in the selection's ink. The reader drags out a box corner to corner, or a circle from its center. Handles then move its edges, move it whole or set its radius, by pointer, touch and keyboard. The app gets the area as the positions of its outline and its bounding box. The structured spec is [`map-area.json`](map-area.json).

Sources: sokkel-ui `packages/maps/src/MapArea.tsx`, `packages/maps/src/MapArea.shared.ts`, `packages/maps/src/control.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| button | One of the map's buttons (control-sm square, outline, card ground, a dashed square for a box or a dashed circle for a circle). It is in a corner, by default the top right under the map's own buttons. While drawing, it is pressed: an accent ground and a primary edge. Its tooltip, words.draw, opens away from its corner. |
| area | The area on the map. Its inside is washed in map-selection at 12 percent. Its edge is 2 wide in map-selection, over a 4 wide casing in card at 80 percent. While a drag draws it, it follows the pointer. |
| handle | A small button over the map at each place from which the area is adjusted. It is 14 square, on card, with a 2 edge in map-selection and the surface's elevation. A box has its four corners (radius-mini) and its middle (round). A circle has its center and the point on its edge due east of it (both round). When the pointer is over a handle, the pointer shows how the handle moves the area. The words northwest, northeast, southeast, southwest, move and radius name the handles. |

## Options

- `area`: The area drawn, when the app keeps it, or nothing: { shape, bounds (west, south, east, north), positions (the outline, closed), center, radius (a circle's, in meters) }.
- `defaultArea`: The area that the tool opens with, when the tool keeps the area itself.
- `onAreaChange`: Called with the area each time one is drawn or adjusted, and with nothing when the area is cleared.
- `shape` (`box`, `circle`): The shape of a new area: a box corner to corner, or a circle from its center.
- `active`: Whether the map is drawing a new area, when the app keeps this.
- `defaultActive`: Whether the tool opens in the drawing state.
- `onActiveChange`: Called with whether the tool is drawing: at the button, when an area is drawn, and on Escape.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): The corner of its button.
- `button`: Draws its button. Set it off for an app that starts to draw from its own toolbar.

## Sizes

- button: height `density.control-sm`, width `density.control-sm`, radius `radius-control`, radiusMax `12`. 
- handle: height `14`, width `14`, radius `radius-mini`. 

## States

- rest: No area is drawn. Only the button shows.
- drawing: Presses on the map draw a new area and do not select. The map does not move under a drag, and the pointer is a crosshair.
- drawn: An area is drawn, with its handles over it.
- adjusting: A handle is held. The area follows it, and the app gets the area when the handle is released.
- hover: The pointer is over the button.

## Keyboard

- Enter (drawing, and the map has focus, or nothing has where the map takes none: sokkel-egui's proposal f10): Draws an area in the middle of the view. A box is half the shorter side of the view across, and a circle reaches a quarter of it.
- Escape (drawing): Stops drawing.
- ArrowLeft, ArrowRight, ArrowUp, ArrowDown (a handle has focus): Moves the handle 4 pixels on the screen in that direction, or 24 with Shift. This adjusts the area.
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

Its button is a map button, `square-dashed` for a box and `circle-dashed` for a circle. While drawing, it
is pressed on `map-area.drawing.button`. `drawing` is among the states that `colorDepth.ansi16.reverse`
lists. Thus in sixteen colors the pressed button looks as the ruler's `on` does, and without color it
looks as a shown layer toggle.

The edge of the area is a heavy line in `map-selection`. A box has the heavy box's corners and sides, and
a circle has its 64 steps stepped through cells. The 4 px casing is a blend and is not drawn. The inside
takes the area's flat ground in 24-bit and 256 colors, and none in sixteen or without color (`mapWash`).

A handle is one cell on `card` in its edge's ink. A box's corners are `swatch` and the others are
`status-dot`. Handles are hidden while drawing, and the focus is the ring's glyphs beside the handle. A
press of an arrow moves a handle one cell. The larger step is three columns and two rows (Shift with an
arrow, PageUp, PageDown, Home and End).

Delete or Backspace clears the area. A drag draws when it leaves the cell that was pressed. The terminal
decides the shape of the pointer over a handle (sokkel-tui's proposal c76).

## Where each renderer stands

- sokkel-egui, as of 586f905: built. The app keeps MapArea between frames.
  - Its button (square-dashed for a box, circle-dashed for a circle) is among the map's control buttons,
    by default at the top right. It is pressed while drawing, and words.draw is its name and tooltip.
    With button(false) it is left out.
  - An app that keeps active and area sets those fields. default_active and default_area start them, and
    the toggled and changed of MapAreaResponse are onActiveChange and onAreaChange.
  - While drawing, a drag on the map draws a box corner to corner or a circle from its center, when it
    has gone 4. The map does not move (from the frame after drawing turns on, proposal f11), and the
    pointer is a crosshair. When an area is drawn, drawing ends.
  - Enter draws one in the middle of the view and Escape stops. These keys work while no control has the
    keyboard, because the map never gets the focus (proposal f10).
  - The area is washed in map-selection at 12 percent. Its edge is 2 in map-selection over a 4 casing in
    card at 80 percent, and a circle has 64 steps.
  - The handles are 14 square on card with a 2 edge in map-selection and elevation-surface (a box's
    corners radius-mini, the others round). The words name them, and they are hidden while drawing. The
    shape of the pointer shows how each one moves.
  - After a drag on a handle, the app gets the area when the handle is released. A handle with the focus
    moves 4 for each press of an arrow (24 with Shift), and Delete or Backspace clears the area.
- sokkel-tui, as of fe1be36: built. It is as its cells note reads it (c76).
  - The button is a map button with square-dashed or circle-dashed, pressed while drawing. Its drawing
    ground is in reverse video in sixteen colors.
  - The edge is a heavy line in map-selection: a box in the heavy box glyphs, and a circle's 64 steps
    through cells, with no casing.
  - The inside has its flat ground, but not in sixteen colors and not without color.
  - The handles are swatch and status-dot, and the focus is the ring's glyphs beside them. An arrow
    moves a handle a cell, and the larger step is three columns and two rows.
  - Enter draws in the middle. A drag draws when it leaves its cell.
- sokkel-gpui, as of e224d77: built. The map is a small one of the crate's own (Web Mercator, raster
  tiles or outlines), because gpui has no map engine. A box goes the shorter way round the earth, so none
  is wider than half of the earth.
