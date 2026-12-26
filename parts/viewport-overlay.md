# Viewport overlay

Floating pieces pinned to a corner or the middle of an edge of the box that they are in. They go in a scene-canvas's children or in any positioned box. The pieces can be a tool bar, the axis gizmo or a view bar. They keep two spacing steps from the edges and never take more room than the box less that inset.

With bar, they are drawn as one floating bar on the popover's ground, which is a toolbar when it has a label. Pieces in it open their tooltips into the viewport, away from the edge, and run the way that the bar runs. This is sokkel-ui's ViewportOverlay, in the scene add-on. The structured spec is [`viewport-overlay.json`](viewport-overlay.json).

Sources: sokkel-ui `packages/scene/src/ViewportOverlay.tsx`, `packages/scene/src/ViewportOverlay.shared.ts`, `src/stories/scene/ViewportOverlay.stories.tsx`, `src/stories/scene/SceneCanvas.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| overlay | The pieces' box, absolutely placed. In a corner, it is 8 from both the corner's edges. In the middle of an edge, it is 8 from that edge and centered along it. It is at most the box's width and height less 16. In a corner or on a side edge, its pieces run down. On the top or bottom edge, they run across and wrap. They are aligned with the edge that they are at (start on the left, end on the right, centered otherwise). |
| bar | With bar: a frame around the pieces, 2 in and 2 between, corners radius-control. It has a 1px edge in border on popover at 95 percent, with the surface shadow. Without bar, the pieces have no frame and are 6 apart. |

## Options

- `placement` (`top-left`, `top`, `top-right`, `right`, `bottom-right`, `bottom`, `bottom-left`, `left`), default `"top-left"`: The corner or the middle of an edge that it is pinned to.
- `bar`, default `false`: Draws a floating bar around its pieces.
- `orientation` (`horizontal`, `vertical`): The way that its pieces run. By default, they run down in a corner or on a side edge, and across on the top or bottom edge.
- `label`: The bar's name. A bar with a label is a toolbar, and a screen reader reads its orientation.

Layout: inset `8`, barPad `2`, bareGap `6`.

## States

- rest: Pinned where placement says.

## Paints

- bar at rest: ground `popover/95`, edge `border`, ink `popover-foreground`, radius `radius-control`.

## Keyboard

- Tab: Moves through the pieces in the order in which they are given. The overlay itself does not get the focus.

## Words

None of its own: the bar's label and its pieces are the app's.

## In cells

The overlay is a column in from the box's start and end edges. It is no row from its top and foot (8 px
is under half a row). Thus a corner's overlay is in the box's first or last row.

Pieces run down in a corner and on a side edge, and across on the top and the foot. They wrap onto more
rows where the room is narrower. They are aligned with their edge (start on the left, end on the right,
centered on the top and the foot). Without bar, the pieces are a column apart across and no row apart
down.

The bar is a box in the box glyphs (rounded where `radius-control` is above 0) in `border`, on the flat
`popover`. Inside each side, it has a column of padding, which holds a piece's focus ring, and it has no
padding row. Its pieces are no row apart down it and a column apart across. The shadow has no cell form.
The label, which names the toolbar for a screen reader, is not drawn (proposal c54).

## In sokkel-ui only

- placeViewportOverlay works out the placement as inline top, right, bottom, left and translate, with the inset as calc(var(--spacing) * 2), so nothing is measured.
- For their tooltips and their orientation, its pieces read two things through useViewportOverlay. They are the side that faces into the viewport (inward) and the way that the bar runs.
- Inside a scene-canvas, the overlays are in a layer that takes no pointer events, so only the overlays themselves take presses.

## Where each renderer stands

- sokkel-egui, as of f2f85ae: built. ViewportOverlay is in the add-on crate sokkel-egui-scene.
  - It is pinned at any of the eight placements, 8 in from the edges. Its size is measured on a first pass,
    and it is placed after that.
  - It is bare, or a floating bar (popover at 95 percent, the border, the control radius and the surface
    shadow).
  - Its pieces are across or down (orientation; down the left and right edges by default).
  - A label makes it a toolbar for screen readers. Tab reaches its pieces in the order given, and the overlay
    itself takes no focus.
  - The tooltips of the pieces open away from its edge.
- sokkel-tui, as of e996bdf: built. It has the 8 placements, down or across, wrapping, aligned with the
  edge. The pieces are without a bar, or in a floating bar with a rounded edge on popover.
- sokkel-gpui, as of e224d77: built.
