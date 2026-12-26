# Axis gizmo

The axes of a 3D viewport, turned as its camera is turned. X, Y and Z are in their axis colors, with their letters. The opposite ends are faint. The nearer ends are drawn over the farther ends, on a round face. A press on an end looks down that axis (Right, Left, Top, Bottom, Front, Back). The view's name is under the gizmo, and it is Perspective while the camera is off the axes.

Inside a scene-canvas, the gizmo follows the canvas's camera and turns it. Elsewhere, it keeps the view itself or follows view. In sokkel-ui it is AxisGizmo, in the scene add-on. The structured spec is [`axis-gizmo.json`](axis-gizmo.json).

Sources: sokkel-ui `packages/scene/src/AxisGizmo.tsx`, `packages/scene/src/AxisGizmo.shared.ts`, `src/stories/scene/AxisGizmo.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| face | A disc 70 across in its own units (74 with its margin), drawn at the size's width. It is in popover at 70 percent with a 1px edge in border. A group named by the label word. |
| axis | From the center to each positive end's circle, 72 percent of the way: a 2 wide line in the axis's color. |
| end | Each positive end, 26 out from the center as the camera sees it. It is a circle of radius 7.5 in the axis's color with a 1px popover edge. Its letter (X, Y, Z) is centered, in on-fill at text.2xs, 500. A button named by its view's word. |
| opposite | Each negative end: a circle of radius 5 in the axis's color at 40 percent, without a letter. It is at 70 percent on hover. A button named by its view's word. |
| label | Under the face, 4 below: the view's word in muted-foreground at text.2xs. Its ground is popover at 90 percent with a 1px border edge, corners radius-mini, 6 in at its sides. A polite live region. Hidden with hideLabel. |

## Options

- `view` (`persp`, `top`, `bottom`, `front`, `back`, `right`, `left`): The view that is named under the gizmo. The app keeps it, with onViewChange. Inside a scene-canvas and without this option, it is the canvas's view.
- `defaultView` (`persp`, `top`, `bottom`, `front`, `back`, `right`, `left`), default `"persp"`: The view at the start, when view is not given and the gizmo is outside a scene-canvas.
- `onViewChange`: Tells the app the view of the end that was pressed.
- `orientation`: The camera's turn, a quaternion [x, y, z, w], which turns the axes.
  - Inside a scene-canvas and without this option, it is the turn of the canvas's camera.
  - Elsewhere, it is the turn of the view. This is a camera that is along that view's direction from its target and looks at the target. The world's up is its up.
  - The directions are persp (0.6, 0.45, 0.66), right (1, 0, 0), left (-1, 0, 0) and top (0, 1, 0.001). The others are bottom (0, -1, 0.001), front (0, 0, 1) and back (0, 0, -1). Top and bottom lean very slightly toward the front, so that up stays defined (sokkel-ui's VIEW_DIRECTIONS and lookOrientation, packages/scene/src/AxisGizmo.shared.ts).
- `hideLabel`, default `false`: Hides the view's name under the face.
- `size` (`sm`, `md`), default `"md"`: The face's width: 56 or 72.

## Sizes

- sm: width `56`. The face's width. The label keeps its size.
- md: width `72`.

Layout: reach `26`, labelGap `4`.

## States

- rest: The axes as the camera sees them.
- hover: The pointer is over an end: a positive end is brighter, a negative end is at 70 percent.
- focus: Keyboard focus is on an end: the focus outline is around it.

## Paints

- face at rest: ground `popover/70`, edge `border`.
- end at rest: ground `axis-x`, ink `on-fill`, text `text.2xs`, weight `500`. X in axis-x, Y in axis-y, Z in axis-z.
- end at focus: ring `ring` focus-ring-width wide.
- opposite at rest: ground `axis-x`, opacity `0.4`. In its axis's color, as the end.
- opposite at hover: opacity `0.7`.
- label at rest: ground `popover/90`, edge `border`, ink `muted-foreground`, text `text.2xs`, radius `radius-mini`.

## Keyboard

- Tab: Moves through the six ends, the farthest first.
- Enter, Space (an end has focus): Looks down the focused end's axis.
- Click: Looks down the pressed end's axis.

## Words

`label` View axes (`axisGizmo.label`), `persp` Perspective (`axisGizmo.persp`), `top` Top (`axisGizmo.top`), `bottom` Bottom (`axisGizmo.bottom`), `front` Front (`axisGizmo.front`), `back` Back (`axisGizmo.back`), `right` Right (`axisGizmo.right`), `left` Left (`axisGizmo.left`).

## In cells

The face is a disc that is square by the cell's shape, `md` 9 columns by 5 rows and `sm` 7 by 4. It is on the
face's flat `popover`, and the ends of each row are cut as a disc's are.

An end is one cell, `reach` out as the camera sees it. A positive end is its letter in `on-fill` on its
axis color (bold without color). A negative end is `status-dot-hollow` in its axis color, and
`status-dot` under the pointer. The ends are drawn farthest first, so the nearest end gets a shared cell.

An axis is the cells from the middle toward its positive end, in its color. It is `rule` across, the
box's down, and `line-rising` and `line-falling` on a slant.

The label is the row under the face, in the help role, with `edge-start` and `edge-end` in `border`.
The gizmo becomes as wide as the label. Tab moves through the ends, the farthest first, with
`focus-ring-start` and `focus-ring-end` beside the focused end. The status line shows the view's word.
When a press is released on an end, the gizmo looks down its axis, as the web's click on its button does
(proposal c88). A renderer without a camera turns the gizmo by the view's direction (proposal c55).

## In sokkel-ui only

- Drawn as SVG. The ends are SVG groups with role button. The inverse of the camera's quaternion turns the axes. It is calculated without three.js (gizmoEnds), so the gizmo loads no engine.
- Inside a scene-canvas, it reads the camera's turn through a subscription. Thus the canvas's React tree is not drawn again when the camera moves.

## Where each renderer stands

- sokkel-egui, as of cc609fb: built. AxisGizmo is in the add-on crate sokkel-egui-scene. The six ends are
  drawn farthest first on a popover face. The positive ends have their letters in on-fill on their axis
  color. Each end is a button that looks down its axis, and Tab reaches the ends farthest first. The
  view's name is under the gizmo.
- sokkel-tui, as of 9a69666: built.
  - It has the spec's projection on a disc of cells, the ends and axis lines, the view's word under it, and
    hover. Tab moves farthest first. Enter, Space or a press that is released on an end looks down its axis.
  - One thing is its own (c88): A drag of the face turns the camera as an orbit does. The camera turns 15
    degrees a column across and 30 a row up and down, and stops before the poles. The turn is counted from the
    turn at the press. The part gives the turn to the app (GizmoEvent::Turn), and the app gives it back as
    orientation with the view persp.
- sokkel-gpui, as of e224d77: built.
