# Viewport overlay

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

Floating pieces pinned to a corner or the middle of an edge of the box they stand in, a scene-canvas's children or any positioned box: a tool bar, the axis gizmo, a view bar. They keep two spacing steps from the edges and never take more room than the box less that inset. With bar they are drawn as one floating bar on the popover's ground, a toolbar when it has a label. Pieces in it open their tooltips into the viewport, away from the edge, and run the way the bar runs. sokkel-ui's ViewportOverlay, in the scene add-on. The structured spec is [`viewport-overlay.json`](viewport-overlay.json).

Sources: sokkel-ui `packages/scene/src/ViewportOverlay.tsx`, `packages/scene/src/ViewportOverlay.shared.ts`, `src/stories/scene/ViewportOverlay.stories.tsx`, `src/stories/scene/SceneCanvas.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| overlay | The pieces' box, absolutely placed: a corner 8 from both its edges; the middle of an edge 8 from that edge and centered along it. At most the box's width and height less 16. In a corner or on a side edge its pieces run down it, on the top or bottom edge across, wrapping; they line up with the edge they stand at (start on the left, end on the right, centered otherwise). |
| bar | With bar: a frame around the pieces, 2 in and 2 between, corners radius-control, a 1px edge in border on popover at 95 percent, with the surface shadow. Without bar the pieces stand bare, 6 apart. |

## Options

- `placement` (`top-left`, `top`, `top-right`, `right`, `bottom-right`, `bottom`, `bottom-left`, `left`), default `"top-left"`: The corner or the edge's middle it is pinned to.
- `bar`, default `false`: Draws a floating bar around its pieces.
- `orientation` (`horizontal`, `vertical`): The way its pieces run; down a corner or a side edge and across the top or bottom edge by default.
- `label`: What the bar is called; a bar with a label is a toolbar, its orientation said.

Layout: inset `8`, barPad `2`, bareGap `6`.

## States

- rest: Pinned where placement says.

## Paints

- bar at rest: ground `popover/95`, edge `border`, ink `popover-foreground`, radius `radius-control`.

## Keyboard

- Tab: Moves through the pieces in the order they are given; the overlay itself takes no focus.

## Words

None of its own: the bar's label and its pieces are the app's.

## In sokkel-ui only

- The placement is worked out by placeViewportOverlay into inline top, right, bottom, left and translate, with the inset as calc(var(--spacing) * 2), so nothing is measured.
- Its pieces read the side facing into the viewport (inward) and the way the bar runs through useViewportOverlay, for their tooltips and their orientation.
- Inside a scene-canvas the overlays stand in a layer that takes no pointer events, so only the overlays themselves take presses.

## Where each renderer stands

- sokkel-egui: As of 512295a: no such part; the bars are ordinary widgets over a paint callback there.
- sokkel-tui: As of c0c1668: no such part.
