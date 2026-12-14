# Vector field

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

Two, three or four numbers in one row, as an inspector writes a position, a rotation or a scale: each axis a number field behind a tag in its axis color, which a drag sideways scrubs. The structured spec is [`vector-field.json`](vector-field.json).

Sources: sokkel-ui `packages/core/src/components/VectorField.tsx`, `packages/core/src/components/VectorField.shared.ts`, `packages/core/src/hooks/use-scrub.ts`, `packages/core/src/hooks/use-scrub.shared.ts`, `packages/core/src/components/NumberField.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A group named by the label: a grid of as many equal columns as axes, 4 apart, filling its container's width. Below breakpoint-md the axes wrap (see Breakpoints). |
| tag | Before each axis's field, as tall as it: a block 16 wide (28 below breakpoint-md) in the axis's color (axis-x, axis-y, axis-z, axis-w), its start corners rounded by radius-control, the axis's letter centered in text.2xs semibold in the code face, in on-fill. It is the axis's scrub handle: the cursor a sideways arrow, the page still scrolling up and down under a finger. Hidden from a screen reader, which hears each field's own name. |
| field | The axis's number, a number field (parts/text-field's frame) drawn bare at the vector's size, its start edge squared and without a border against the tag. Named by the label and the axis's word (Position X), its input's id the vector's id for the first axis and the id with -y, -z or -w for the others. |

## Options

- `value`: One number for each axis.
- `defaultValue`: The numbers it starts with when value is not given; zeros by default.
- `onValueChange`: Called with every axis's number each time one changes, typed, stepped or scrubbed.
- `axes` (`xy`, `xyz`, `xyzw`), `xyz` by default: Two, three or four axes.
- `step`, `0.1` by default: How far an arrow key moves an axis, and a drag on its tag a pixel; a tenth of it with Shift on the tag, ten with Shift on the keys.
- `precision`: How many decimals each number is written with; as typed when not given.
- `size` (`xs`, `sm`, `md`), `md` by default: The fields' height and text: md in a form, sm and xs in a dense row such as a property row's.
- `disabled`, `false` by default: Nothing can be changed: the fields are disabled and the tags fade to disabled-opacity and no longer scrub.
- `readOnly`, `false` by default: The numbers can be read and copied, not changed; the tags do not scrub.

## Sizes

- xs: height `density.control-xs`, text `text.xs`. 
- sm: height `density.control-sm`, text `text.xs`. 
- md: height `density.control`, text `text.sm`. 

## Layout

- gap: `4`
- tagWidth: `16`
- scrubSlop: `3`
- phoneTagWidth: `28`. The tag's width below breakpoint-md, wide enough to drag with a finger.

## Breakpoints

phone, below breakpoint-md (phone 360, 390, 430; foldable 344):

- The axes wrap so each has room for its number: two axes stay side by side, three stand one under another, four stand two by two.
- Each tag is 28 wide.
- From breakpoint-md the axes stand in one row as above.

## States

- rest: Each axis's number behind its tag.
- scrubbing: A drag on a tag under way: each pixel sideways moves that axis a step, a tenth of one with Shift; it starts once the pointer has moved 3 pixels.
- emptied: An axis's text emptied: its number is kept, and written again once the field is left.
- disabled: Nothing can be changed: the fields are disabled, the tags faded and no longer scrubbing.

## Paints

- x at rest: ground `axis-x`, ink `on-fill`.
- y at rest: ground `axis-y`, ink `on-fill`.
- z at rest: ground `axis-z`, ink `on-fill`.
- w at rest: ground `axis-w`, ink `on-fill`.

## Keyboard

- ArrowUp, ArrowDown (an axis's field has focus): Steps the axis up or down by step; ten steps with Shift.
- PageUp, PageDown (an axis's field has focus): Steps the axis up or down ten steps.
- Tab: Moves from one axis's field to the next.

## Words

- `x` (`vectorField.x`): "X"
- `y` (`vectorField.y`): "Y"
- `z` (`vectorField.z`): "Z"
- `w` (`vectorField.w`): "W"

## In cells

The axes share the width a column apart, each a tag 3 columns wide (one letter centers only in an odd
width) on its axis's ground, then a bare parts/number-field with no start edge. Below 10 columns an
axis the axes wrap as the phone's do, since a part in a terminal does not know the breakpoint. The tag
scrubs its axis a step a column, as the number field's label does (proposal c44).

## Where each renderer stands

- sokkel-egui, as of 9bd58c9: built. VectorField draws two, three or four axes, each behind a tag in its axis color that scrubs it, the sizes, disabled and read-only, and each axis named for the screen reader. Below breakpoint-md the axes wrap (two side by side, three one under another, four two by two) behind tags 28 wide.
- sokkel-tui, as of fb4d3f3: built. VectorField: 2 to 4 axes behind their tags, wrapping below 10
  columns an axis, Tab between axes, tag scrub, an emptied axis keeps its number, precision, read
  only, disabled.