# Transform tools

The tool bar of a 3D viewport: select, move, rotate, scale and rect as icon buttons, with one pressed. A tooltip names each with the key that picks it in a scene-canvas (Q, W, E, R). With tools, it offers fewer. Inside a scene-canvas and without value, it shows and sets the canvas's own tool, so the keys and the bar agree. Elsewhere, it keeps the tool itself or follows value.

This is sokkel-ui's TransformTools, in the scene add-on, on the core's toggle group. The structured spec is [`transform-tools.json`](transform-tools.json).

Sources: sokkel-ui `packages/scene/src/TransformTools.tsx`, `packages/scene/src/TransformTools.shared.ts`, `packages/core/src/components/ui/toggle-group.tsx`, `src/stories/scene/TransformTools.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| group | The buttons in a toggle group named by the label word, 2 apart. They run down by default, or in the direction of the viewport-overlay that they are in. |
| tool | One tool: its icon at 14 (16 at md), at least square at a size's control height, 10 in at its sides. When pressed, it has a wash in primary at 15 percent, with its icon in primary-ink. It is named by its word. |
| tooltip | On hover and focus: the tool's word and its key in a kbd (none for rect). It opens into the viewport (to the right of a bar down the left, and so on). |

## Options

- `value` (`select`, `move`, `rotate`, `scale`, `rect`): The tool in use, kept by the app with onValueChange. Inside a scene-canvas and without value, it is the canvas's tool.
- `defaultValue` (`select`, `move`, `rotate`, `scale`, `rect`), default `"move"`: The tool at the start, when value is not given and the bar is outside a scene-canvas.
- `onValueChange`: Tells the app the tool that a press picks.
- `tools`: The tools that the bar offers, in this order. By default, all five.
- `orientation` (`horizontal`, `vertical`): The direction in which the buttons run. Inside a viewport-overlay, it is the bar's direction, else down.
- `size` (`sm`, `md`), default `"sm"`: The buttons' step: a small control's height or a control's.

## Sizes

- sm: height `density.control-sm`, minWidth `density.control-sm`, padX `10`, icon `14`, phoneMinHeight `spacing-finger`, phoneMinWidth `spacing-finger`. Each button is at least square.
- md: height `density.control`, minWidth `density.control`, padX `10`, icon `16`, phoneMinHeight `spacing-finger`, phoneMinWidth `spacing-finger`.

Layout: gap `2`.

## States

- rest: A tool not in use.
- hover: The pointer is over a tool.
- pressed: The tool in use.
- focus: Keyboard focus on a tool.

## Paints

- tool at rest: ground `none`, ink `inherit`, radius `radius-control`. The bar's ink, popover-foreground in a viewport-overlay's bar.
- tool at hover: ground `hover`, ink `foreground`.
- tool at pressed: ground `primary/15`, ink `primary-ink`.
- tool at focus: ring `ring` focus-ring-width wide.

## Keyboard

- Tab: Reaches the pressed tool. A second Tab leaves the group.
- ArrowDown, ArrowRight (a tool has focus): Moves the focus to the next tool, and wraps.
- ArrowUp, ArrowLeft (a tool has focus): Moves the focus to the tool before, and wraps.
- Enter, Space (a tool has focus): Picks the focused tool.
- Click: Picks the tool. A press on the tool in use keeps it.

## Words

`label` Tools (`transformTools.label`), `select` Select (`transformTools.select`), `move` Move (`transformTools.move`), `rotate` Rotate (`transformTools.rotate`), `scale` Scale (`transformTools.scale`), `rect` Rect (`transformTools.rect`).

## In cells

A tool is three columns on one row: a column each side and its icon (`mouse-pointer-2`, `move`,
`rotate-3d`, `scaling`, `square-dashed`). Pressed is its flat `primary/15` with `primary-ink`, bold
without color. Down the bar, each tool is a row, with no row between. Across, there is a column between.
Focus is `focus-ring-start` and `focus-ring-end` outside the tool. The status line shows a tool's word
and its key.

In a renderer without a scene canvas, the app keeps the tool. Q, W, E and R are matched by the typed
character (proposal c51).

## In sokkel-ui only

- Base UI's toggle group with one value. A press on the pressed tool does not clear it.
- The keys Q, W, E and R belong to the scene-canvas, which this bar follows. The bar shows them in its tooltips.

## Where each renderer stands

- sokkel-egui, as of 6bfea0d: built. TransformTools is in the add-on crate sokkel-egui-scene.
  - It has the five tools (select, move, rotate, scale, box) as Lucide icon toggles in a column or a row
    (orientation). The pressed one is in primary at 15 percent with the primary ink. A tooltip names each
    with its key (Q, W, E, R) in a key cap.
  - It has tools to give fewer, the sm and md sizes (touch targets on a phone), value, defaultValue and
    onValueChange.
  - When it is drawn over a SceneCanvas, it has the canvas's tool.
  - It is one Tab stop: the focused tool, or else the pressed one. The arrows move the focus along it and
    wrap. Enter or Space picks.
- sokkel-tui, as of e996bdf: built. In the scene crate: three-column toggles down or across, with keys Q
  W E R.
- sokkel-gpui, as of e224d77: built.
