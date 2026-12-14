# Transform space

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

The switch between world and local axes for a viewport's handles: one button that says which is in use, World with a globe or Local with a box, and switches to the other when pressed; drawn pressed while local. Inside a scene-canvas and without value it shows and sets the canvas's space; elsewhere it holds the space itself or follows value. sokkel-ui's TransformSpace, in the scene add-on, on the core's toggle. The structured spec is [`transform-space.json`](transform-space.json).

Sources: sokkel-ui `packages/scene/src/TransformSpace.tsx`, `packages/scene/src/TransformSpace.shared.ts`, `packages/core/src/components/ui/toggle.tsx`, `src/stories/scene/TransformTools.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| button | A toggle: the icon (a globe for world, a box for local) and the space's word after it, 4 apart, 10 in at its sides; pressed while local. |
| tooltip | On hover and focus: the label word, opening into the viewport. |

## Options

- `value` (`world`, `local`): The axes the handles use, held from outside with onValueChange. Inside a scene-canvas and without it, the canvas's.
- `defaultValue` (`world`, `local`), default `"world"`: The space at the start when value is not given and it stands outside a scene-canvas.
- `onValueChange`: Hears the space switched by a press.
- `size` (`sm`, `md`), default `"sm"`: The button's step: a small control's height or a control's.

## Sizes

- sm: height `density.control-sm`, padX `10`, gap `4`, icon `14`, text `text.xs`, phoneMinHeight `spacing-finger`.
- md: height `density.control`, padX `10`, gap `4`, icon `16`, text `text.sm`, phoneMinHeight `spacing-finger`.

## States

- rest: World.
- hover: The pointer over it.
- pressed: Local.
- focus: Keyboard focus.

## Paints

- button at rest: ground `none`, ink `foreground`, weight `500`, radius `radius-control`.
- button at hover: ground `hover`.
- button at pressed: ground `muted`.
- button at focus: ring `ring` focus-ring-width wide.

## Keyboard

- Enter, Space (it has focus): Switches to the other space.
- Click: Switches to the other space.

## Words

`label` Space (`transformSpace.label`), `world` World (`transformSpace.world`), `local` Local (`transformSpace.local`).

## In cells

One row: a column each side, the icon (`globe` for world, `box` for local), a column, the word in
the help role at `sm` and the body role at `md`. Pressed (local) is its flat `muted`, bold without
color; focus as a transform tool's. The status line says the label and the space's word (proposal
c51).

## Where each renderer stands

- sokkel-egui: As of 512295a: no such part.
- sokkel-tui, as of edede76: partial. World or Local button, in the scene crate. Not yet: the icons
  from glyphs.json (proposal c51).