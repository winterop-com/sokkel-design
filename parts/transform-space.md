# Transform space

The switch between world and local axes for a viewport's handles. It is one button that shows which axes are in use: World with a globe, or Local with a box. A press switches to the other. It is drawn pressed while local.

Inside a scene-canvas and without value, it shows and sets the canvas's space. Elsewhere, it keeps the space itself or follows value.

This is sokkel-ui's TransformSpace, in the scene add-on, on the core's toggle. The structured spec is [`transform-space.json`](transform-space.json).

Sources: sokkel-ui `packages/scene/src/TransformSpace.tsx`, `packages/scene/src/TransformSpace.shared.ts`, `packages/core/src/components/ui/toggle.tsx`, `src/stories/scene/TransformTools.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| button | A toggle: the icon (a globe for world, a box for local) and the space's word after it, 4 apart, 10 in at its sides. It is pressed while local. |
| tooltip | On hover and focus: the label word. It opens into the viewport. |

## Options

- `value` (`world`, `local`): The axes that the handles use, kept by the app with onValueChange. Inside a scene-canvas and without value, it is the canvas's.
- `defaultValue` (`world`, `local`), default `"world"`: The space at the start, when value is not given and the button is outside a scene-canvas.
- `onValueChange`: Tells the app when a press switches the space.
- `size` (`sm`, `md`), default `"sm"`: The button's step: a small control's height or a control's.

## Sizes

- sm: height `density.control-sm`, padX `10`, gap `4`, icon `14`, text `text.xs`, phoneMinHeight `spacing-finger`.
- md: height `density.control`, padX `10`, gap `4`, icon `16`, text `text.sm`, phoneMinHeight `spacing-finger`.

## States

- rest: World.
- hover: The pointer is over it.
- pressed: Local.
- focus: Keyboard focus.

## Paints

- button at rest: ground `none`, ink `inherit`, weight `450`, radius `radius-control`. The bar's ink, popover-foreground in a viewport-overlay's bar.
- button at hover: ground `hover`.
- button at pressed: ground `muted`.
- button at focus: ring `ring` focus-ring-width wide.

## Keyboard

- Enter, Space (it has focus): Switches to the other space.
- Click: Switches to the other space.

## Words

`label` Space (`transformSpace.label`), `world` World (`transformSpace.world`), `local` Local (`transformSpace.local`).

## In cells

The button is one row: a column each side, the icon (`globe` for world, `box` for local), a column, and
the word. The word is in the help role at `sm` and the body role at `md`. Pressed (local) is its flat
`muted`, bold without color. Focus is as a transform tool's. The status line shows the label and the
space's word (proposal c51).

## Where each renderer stands

- sokkel-egui, as of f2f85ae: built. TransformSpace is in the add-on crate sokkel-egui-scene. It is one
  toggle with the globe and World, or the box and Local (pressed, muted). A click, Enter or Space changes
  it, and its tooltip names it. It has the sm and md sizes, value, defaultValue and onValueChange. When it
  is drawn over a SceneCanvas, it has the canvas's space.
- sokkel-tui, as of e996bdf: built. It is a World or Local button, in the scene crate.
- sokkel-gpui, as of e224d77: built.
