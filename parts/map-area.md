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

- Enter (drawing, and the map has focus): Draws an area in the middle of the view: a box half the view's shorter side across, or a circle reaching a quarter of it.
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

## Where each renderer stands

- sokkel-egui: As of 9bb6d83: no such part.
- sokkel-tui: As of 3c101e9: no such part.
