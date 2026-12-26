# Vector field

Two, three or four numbers in one row, as an inspector shows a position, a rotation or a scale. Each axis is a number field behind a tag in its axis color, and a sideways drag on the tag scrubs the number. The structured spec is [`vector-field.json`](vector-field.json).

Sources: sokkel-ui `packages/core/src/components/VectorField.tsx`, `packages/core/src/components/VectorField.shared.ts`, `packages/core/src/hooks/use-scrub.ts`, `packages/core/src/hooks/use-scrub.shared.ts`, `packages/core/src/components/NumberField.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A group that the label names. It is a grid of as many equal columns as axes, 4 apart, and fills its container's width. Below breakpoint-md the axes wrap (see Breakpoints). |
| tag | Before each axis's field, as tall as it: a block 16 wide (28 below breakpoint-md) in the axis's color (axis-x, axis-y, axis-z, axis-w). Its start corners are rounded by radius-control. The axis's letter is centered in it, in text.2xs semibold in the code face, in on-fill. It is the axis's scrub handle: the cursor is a sideways arrow, and the page still scrolls up and down under a finger. It is hidden from a screen reader, which reads each field's own name. |
| field | The axis's number: a number field (parts/text-field's frame) drawn bare at the vector's size. Its start edge is squared and has no border against the tag. The label and the axis's word name it (Position X). For the first axis, its input's id is the vector's id. For the others it is the id with -y, -z or -w. |

## Options

- `value`: One number for each axis.
- `defaultValue`: The numbers at the start when value is not given. They are zeros by default.
- `onValueChange`: Called with every axis's number each time one changes, when it is typed, stepped or scrubbed.
- `axes` (`xy`, `xyz`, `xyzw`), `xyz` by default: Two, three or four axes.
- `step`, `0.1` by default: How far an arrow key moves an axis, and how far a drag on its tag moves it for each pixel. With Shift, it is a tenth of a step on the tag, and ten steps on the keys.
- `precision`: How many decimals each number is written with. If it is not given, a number is as typed.
- `size` (`xs`, `sm`, `md`), `md` by default: The fields' height and text: md in a form, and sm and xs in a dense row such as a property row.
- `disabled`, `false` by default: Nothing can be changed. The fields are disabled, and the tags fade to disabled-opacity and do not scrub.
- `readOnly`, `false` by default: The numbers can be read and copied, but not changed. The tags do not scrub.

## Sizes

- xs: height `density.control-xs`, text `text.xs`. 
- sm: height `density.control-sm`, text `text.xs`. 
- md: height `density.control`, text `text.sm`. 

## Layout

- gap: `4`
- tagWidth: `16`
- scrubSlop: `3`
- phoneTagWidth: `28`. The tag's width below breakpoint-md. It is wide enough to drag with a finger.

## Breakpoints

phone, below breakpoint-md (phone 360, 390, 430; foldable 344):

- The axes wrap so that each has room for its number. Two axes stay side by side, three are one under another, and four are two by two.
- Each tag is 28 wide.
- From breakpoint-md the axes are in one row as above.

## States

- rest: Each axis's number is behind its tag.
- scrubbing: The reader drags a tag. Each pixel sideways moves that axis a step, or a tenth of a step with Shift. The drag starts when the pointer has moved 3 pixels.
- emptied: The text of an axis is emptied. Its number is kept, and is written again when the reader leaves the field.
- disabled: Nothing can be changed. The fields are disabled, and the tags are faded and do not scrub.

## Paints

- x at rest: ground `axis-x`, ink `on-fill`.
- y at rest: ground `axis-y`, ink `on-fill`.
- z at rest: ground `axis-z`, ink `on-fill`.
- w at rest: ground `axis-w`, ink `on-fill`.

## Keyboard

- ArrowUp, ArrowDown (an axis's field has focus): Steps the axis up or down by step, or by ten steps with Shift.
- PageUp, PageDown (an axis's field has focus): Steps the axis up or down ten steps.
- Tab: Moves from one axis's field to the next.

## Words

- `x` (`vectorField.x`): "X"
- `y` (`vectorField.y`): "Y"
- `z` (`vectorField.z`): "Z"
- `w` (`vectorField.w`): "W"

## In cells

The axes share the width, a column apart. Each is a tag 3 columns wide on its axis's ground, because one
letter centers only in an odd width. After the tag is a bare parts/number-field with no start edge.
Below 10 columns for each axis, the axes wrap as on the phone, because a part in a terminal does not
know the breakpoint. The tag scrubs its axis a step for each column, as the number field's label does
(proposal c44).

## Where each renderer stands

- sokkel-egui, as of 9bd58c9: built. VectorField draws two, three or four axes, each behind a tag in its axis color that scrubs it. It has the sizes, disabled and read-only, and each axis has a name for the screen reader. Below breakpoint-md the axes wrap (two side by side, three one under another, four two by two) behind tags 28 wide.
- sokkel-tui, as of fb4d3f3: built. VectorField has 2 to 4 axes behind their tags, which wrap below 10
  columns for each axis. Tab moves between axes, a tag scrubs, and an emptied axis keeps its number. It
  has precision, read only and disabled.
- sokkel-gpui, as of e224d77: built.
