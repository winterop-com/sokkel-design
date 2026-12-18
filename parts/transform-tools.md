# Transform tools

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

The tool bar of a 3D viewport: select, move, rotate, scale and rect as icon buttons, one pressed. Each is named in a tooltip with the key that picks it in a scene-canvas (Q, W, E, R). tools offers fewer. Inside a scene-canvas and without value it shows and sets the canvas's own tool, so the keys and the bar agree; elsewhere it holds the tool itself or follows value. sokkel-ui's TransformTools, in the scene add-on, on the core's toggle group. The structured spec is [`transform-tools.json`](transform-tools.json).

Sources: sokkel-ui `packages/scene/src/TransformTools.tsx`, `packages/scene/src/TransformTools.shared.ts`, `packages/core/src/components/ui/toggle-group.tsx`, `src/stories/scene/TransformTools.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| group | The buttons in a toggle group named by the label word, 2 apart, down by default or the way its viewport-overlay runs. |
| tool | One tool: its icon at 14 (16 at md), at least square at a size's control height, 10 in at its sides; pressed, washed in primary at 15 percent with its icon in primary-ink. Named by its word. |
| tooltip | On hover and focus: the tool's word and its key in a kbd (none for rect), opening into the viewport (to the right of a bar down the left, and so on). |

## Options

- `value` (`select`, `move`, `rotate`, `scale`, `rect`): The tool in use, held from outside with onValueChange. Inside a scene-canvas and without it, the canvas's tool.
- `defaultValue` (`select`, `move`, `rotate`, `scale`, `rect`), default `"move"`: The tool at the start when value is not given and it stands outside a scene-canvas.
- `onValueChange`: Hears the tool picked by a press.
- `tools`: The tools offered, in this order; all five by default.
- `orientation` (`horizontal`, `vertical`): The way the buttons run; the bar's way inside a viewport-overlay, else down.
- `size` (`sm`, `md`), default `"sm"`: The buttons' step: a small control's height or a control's.

## Sizes

- sm: height `density.control-sm`, minWidth `density.control-sm`, padX `10`, icon `14`, phoneMinHeight `spacing-finger`, phoneMinWidth `spacing-finger`. Each button at least square.
- md: height `density.control`, minWidth `density.control`, padX `10`, icon `16`, phoneMinHeight `spacing-finger`, phoneMinWidth `spacing-finger`.

Layout: gap `2`.

## States

- rest: A tool not in use.
- hover: The pointer over a tool.
- pressed: The tool in use.
- focus: Keyboard focus on a tool.

## Paints

- tool at rest: ground `none`, ink `foreground`, radius `radius-control`.
- tool at hover: ground `hover`, ink `foreground`.
- tool at pressed: ground `primary/15`, ink `primary-ink`.
- tool at focus: ring `ring` focus-ring-width wide.

## Keyboard

- Tab: Reaches the pressed tool; Tab again leaves the group.
- ArrowDown, ArrowRight (a tool has focus): Moves focus to the next tool, wrapping.
- ArrowUp, ArrowLeft (a tool has focus): Moves focus to the tool before, wrapping.
- Enter, Space (a tool has focus): Picks the focused tool.
- Click: Picks the tool; pressing the tool in use keeps it.

## Words

`label` Tools (`transformTools.label`), `select` Select (`transformTools.select`), `move` Move (`transformTools.move`), `rotate` Rotate (`transformTools.rotate`), `scale` Scale (`transformTools.scale`), `rect` Rect (`transformTools.rect`).

## In cells

A tool is three columns on one row: a column each side and its icon (`mouse-pointer-2`, `move`,
`rotate-3d`, `scaling`, `square-dashed`). Pressed is its flat `primary/15` with `primary-ink`, bold
without color. Down the bar a tool a row with none between; across, a column between. Focus is
`focus-ring-start` and `focus-ring-end` outside the tool. The status line says a tool's word and its
key. A renderer without a scene canvas holds the tool in the app, Q, W, E and R matched by the
character typed (proposal c51).

## In sokkel-ui only

- Base UI's toggle group with one value; a press on the pressed tool does not unpress it.
- The keys Q, W, E and R belong to the scene-canvas, which this bar follows; the bar shows them in its tooltips.

## Where each renderer stands

- sokkel-egui, as of 6bfea0d: built. TransformTools is in the add-on crate sokkel-egui-scene: the
  five tools (select, move, rotate, scale, box) as Lucide icon toggles in a column or a row
  (orientation), the pressed one in primary at 15 percent with the primary ink, a tooltip naming
  each with its key (Q, W, E, R) in a key cap, tools to give fewer, the sm and md sizes
  (finger-sized on a phone), value, defaultValue and onValueChange, and the canvas's tool when drawn
  over a SceneCanvas. One Tab stop, the focused tool or else the pressed one; the arrows move the
  focus along it, wrapping, Enter or Space picks.
- sokkel-tui, as of 3c101e9: built. In the scene crate: three-column toggles down or across, keys Q
  W E R.
