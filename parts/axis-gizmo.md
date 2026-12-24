# Axis gizmo

The axes of a 3D viewport, turned as its camera is: X, Y and Z in their axis colors with their letters, the opposite ends faint, the nearer drawn over the farther, on a round face. Pressing an end looks down that axis (Right, Left, Top, Bottom, Front, Back), and the view's name stands under the gizmo, Perspective while the camera is off the axes. Inside a scene-canvas it follows the canvas's camera and turns it; elsewhere it holds the view itself or follows view. sokkel-ui's AxisGizmo, in the scene add-on. The structured spec is [`axis-gizmo.json`](axis-gizmo.json).

Sources: sokkel-ui `packages/scene/src/AxisGizmo.tsx`, `packages/scene/src/AxisGizmo.shared.ts`, `src/stories/scene/AxisGizmo.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| face | A disc 70 across in its own units (74 with its margin), drawn at the size's width: popover at 70 percent with a 1px edge in border. A group named by the label word. |
| axis | From the center to each positive end's circle, 72 percent of the way: a 2 wide line in the axis's color. |
| end | Each positive end 26 out from the center as the camera sees it: a circle of radius 7.5 in the axis's color with a 1px popover edge, its letter (X, Y, Z) in on-fill at text.2xs, 500, centered. A button named by its view's word. |
| opposite | Each negative end: a circle of radius 5 in the axis's color at 40 percent, no letter; 70 percent on hover. A button named by its view's word. |
| label | Under the face, 4 below: the view's word in muted-foreground at text.2xs on popover at 90 percent with a 1px border edge, corners radius-mini, 6 in at its sides. A polite live region. Hidden with hideLabel. |

## Options

- `view` (`persp`, `top`, `bottom`, `front`, `back`, `right`, `left`): The view named under it, held from outside with onViewChange. Inside a scene-canvas and without it, the canvas's view.
- `defaultView` (`persp`, `top`, `bottom`, `front`, `back`, `right`, `left`), default `"persp"`: The view at the start when view is not given and it stands outside a scene-canvas.
- `onViewChange`: Hears the view an end was pressed for.
- `orientation`: The camera's turn, a quaternion [x, y, z, w], which turns the axes. Inside a scene-canvas and without it, the canvas's camera; elsewhere the turn of the view: a camera standing along that view's direction from its target and looking at it, the world's up as its up. persp (0.6, 0.45, 0.66), right (1, 0, 0), left (-1, 0, 0), top (0, 1, 0.001), bottom (0, -1, 0.001), front (0, 0, 1), back (0, 0, -1): top and bottom lean a hair toward the front, so up stays defined (sokkel-ui's VIEW_DIRECTIONS and lookOrientation, packages/scene/src/AxisGizmo.shared.ts).
- `hideLabel`, default `false`: Hides the view's name under the face.
- `size` (`sm`, `md`), default `"md"`: The face's width: 56 or 72.

## Sizes

- sm: width `56`. The face's width; the label keeps its size.
- md: width `72`.

Layout: reach `26`, labelGap `4`.

## States

- rest: The axes as the camera sees them.
- hover: The pointer over an end: a positive end brighter, a negative one at 70 percent.
- focus: Keyboard focus on an end: the focus outline around it.

## Paints

- face at rest: ground `popover/70`, edge `border`.
- end at rest: ground `axis-x`, ink `on-fill`, text `text.2xs`, weight `500`. X in axis-x, Y in axis-y, Z in axis-z.
- end at focus: ring `ring` focus-ring-width wide.
- opposite at rest: ground `axis-x`, opacity `0.4`. In its axis's color, as the end.
- opposite at hover: opacity `0.7`.
- label at rest: ground `popover/90`, edge `border`, ink `muted-foreground`, text `text.2xs`, radius `radius-mini`.

## Keyboard

- Tab: Moves through the six ends, farthest first.
- Enter, Space (an end has focus): Looks down the focused end's axis.
- Click: Looks down the pressed end's axis.

## Words

`label` View axes (`axisGizmo.label`), `persp` Perspective (`axisGizmo.persp`), `top` Top (`axisGizmo.top`), `bottom` Bottom (`axisGizmo.bottom`), `front` Front (`axisGizmo.front`), `back` Back (`axisGizmo.back`), `right` Right (`axisGizmo.right`), `left` Left (`axisGizmo.left`).

## In cells

A disc square by the cell's shape, `md` 9 columns by 5 rows and `sm` 7 by 4, on the face's flat
`popover`, each row's ends cut as a disc's. An end is one cell `reach` out as the camera sees it: a
positive end its letter in `on-fill` on its axis color (bold without color), a negative end
`status-dot-hollow` in its axis color, `status-dot` under the pointer; farthest first, so the
nearest wins a shared cell. An axis is the cells from the middle toward its positive end in its
color: `rule` across, the box's down, `line-rising` and `line-falling` on a slant. The label is the
row under the face in the help role with `edge-start` and `edge-end` in `border`; the gizmo widens
to it. Tab moves through the ends farthest first, with `focus-ring-start` and `focus-ring-end`
beside the focused one; the status line says the view's word. A press let go on an end looks down
its axis, the web's click on its button (proposal c88). A renderer with no camera turns it by
the view's direction (proposal c55).

## In sokkel-ui only

- Drawn as SVG; the ends are SVG groups with role button. The axes are turned by the inverse of the camera's quaternion, worked out without three.js (gizmoEnds), so the gizmo loads no engine.
- Inside a scene-canvas it reads the camera's turn through a subscription, so the canvas's React tree is not drawn again as the camera moves.

## Where each renderer stands

- sokkel-egui, as of cc609fb: built. AxisGizmo in the add-on crate sokkel-egui-scene: the six ends
  drawn farthest first on a popover face, the positive ends lettered in on-fill on their axis color,
  each end a button that looks down its axis, reached by Tab farthest first, and the view's name
  under it.
- sokkel-tui, as of 9a69666: built. The spec's projection on a disc of cells, the ends and axis
  lines, the view's word under it, Tab farthest first, Enter, Space or a press let go on an end
  looks down its axis, hover. Its own (c88): the face dragged turns the camera as an orbit does, 15
  degrees a column across and 30 a row up and down, short of the poles, counted from the turn the
  press found and handed out (GizmoEvent::Turn) for the app to give back as orientation with the
  view persp.
- sokkel-gpui, as of 07075b4: partial. The view said as it changes: gpui has no live region: the
  words stand on an element of the status role, which a screen reader does not say by itself.
