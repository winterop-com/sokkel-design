# Slider field

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A number chosen on a slider, its value written out in figures beside it or, with editable, in a number box that can be typed in; stacked under its name, or inline in a row that names it. The structured spec is [`slider-field.json`](slider-field.json).

Sources: sokkel-ui `packages/core/src/components/SliderField.tsx`, `packages/core/src/components/ui/slider.tsx`, `packages/core/src/components/NumberField.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | Stacked by default: a line with the name and the value, 8 above the slider, and the help 8 under it. Inline: the slider and the value in one row filling its container's width, 12 apart (8 with editable), the name only said to a screen reader. |
| name | Stacked only: the setting's name in text.sm medium, a label naming the slider. |
| slider | The slider (Base UI's): a track 4 tall in muted, rounded full, filled in primary up to the thumb; the thumb a dot 12 across in on-shade, edged 1 in ring. Inline it takes the rest of the row and never less than 80. |
| value | The value written by format with the unit after it, in text.xs tabular figures in the code face, in muted-foreground; inline 64 wide, aligned to the end. |
| box | With editable, in the value's place: a number field drawn bare at the field's size (parts/number-field), 96 wide at md and 64 at sm and xs, with the unit as its suffix, named by the setting's name. What is typed moves the slider; a number past a bound is taken as the bound. |
| help | Stacked only, with help: a sentence under the slider in text.xs muted-foreground, which describes the slider. |

## Options

- `value`: The number, with onValueChange, called with every value dragged, stepped or typed.
- `min`, `0` by default: The slider's start.
- `max`: The slider's end.
- `step`, `1` by default: The slider's steps, and the number box's.
- `unit`: Written after the value: ms, px; the number box's suffix with editable.
- `format`: How the value is written, such as to one decimal; with editable it writes a plain number, which the box reads back.
- `help`: A sentence under the slider, stacked only.
- `inline`, `false` by default: The value beside the slider, the name dropped, which a settings row or a property row already says; the row fills its container's width.
- `editable`, `false` by default: The value is a number box that can be typed in, beside the slider.
- `size` (`xs`, `sm`, `md`), `md` by default: The number box's size with editable: md in a form, sm and xs in a dense row such as an inspector's.

## Sizes

- track: height `4`, note `Fully round (rounded-full).`. 
- thumb: width `12`, height `12`. 
- box-md: width `96`, height `density.control`. 
- box-sm: width `64`, height `density.control-sm`. 
- box-xs: width `64`, height `density.control-xs`. 

## Layout

- stackGap: `8`
- inlineGap: `12`
- editableGap: `8`
- valueWidth: `64`
- sliderMinWidth: `80`

## States

- rest: The value on the slider and written beside it.
- focus: Keyboard focus on the thumb: its outline.

## Paints

- slider at rest: ground `muted`, note `The track, fully round, filled in primary up to the thumb.`.
- value at rest: ink `muted-foreground`.

## Keyboard

- ArrowLeft, ArrowRight, ArrowUp, ArrowDown (the thumb has focus): Moves the value a step down or up.
- PageUp, PageDown (the thumb has focus): Moves the value ten steps up or down.
- Home, End (the thumb has focus): Moves the value to min or max.
- ArrowUp, ArrowDown (the number box has focus): Steps the value by step, ten steps with Shift, as parts/number-field does.
- Tab: Focuses the thumb, then the number box with editable.

## In cells

Stacked: the name and the value on one row, the slider's row under it, the help under that. Inline,
one row: the slider, a column, then the value right aligned in 8 columns, or with `editable` the box
(11 columns at md, 8 at sm and xs); the slider at least 10 columns. The track keeps a column at each
end for the thumb's focus ring: `rule-heavy` in `primary` up to the thumb and `rule` after it in the
slider's ground, the thumb `status-dot` in `ring`. Focus is the ring glyphs either side of the thumb;
disabled draws all three in `faint` (proposal c44).

## Where each renderer stands

- sokkel-egui, as of 7532ea1: built. SliderField draws the stacked and the inline forms with unit, format and help, editable (a number box for the value) and the sizes; inline, the slider fills its row; the slider's arrows, Page Up, Page Down, Home and End.
- sokkel-tui, as of fb4d3f3: built. SliderField: stacked and inline, the value or an editable box,
  track and thumb, keys, press and drag on the track, unit and format, sizes, disabled.