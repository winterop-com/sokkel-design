# Slider field

A number that a person chooses on a slider. Its value is written in figures beside it. With editable, the value is in a number box that a person can type in. The field is stacked under its name, or inline in a row that names it. The structured spec is [`slider-field.json`](slider-field.json).

Sources: sokkel-ui `packages/core/src/components/SliderField.tsx`, `packages/core/src/components/ui/slider.tsx`, `packages/core/src/components/NumberField.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | Stacked by default: a line with the name and the value, 8 above the slider, and the help 8 under it. Inline: the slider and the value in one row that fills its container's width, 12 apart (8 with editable). Only a screen reader reads the name then. |
| name | Stacked only: the setting's name in text.sm medium. It is a label that names the slider. |
| slider | The slider (Base UI's). The track is 4 tall in muted, rounded full, filled in primary up to the thumb. The thumb is a dot 12 across in on-shade, edged 1 in ring. Inline, the slider takes the rest of the row and is never less than 80. |
| value | The value as format writes it, with the unit after it, in text.xs tabular figures in the code face, in muted-foreground. Inline, it is 64 wide and aligned to the end. |
| box | With editable, in the value's place: a number field drawn bare at the field's size (parts/number-field), named by the setting's name. It is 96 wide at md and 64 at sm and xs, with the unit as its suffix. A typed number moves the slider. A number past a bound is taken as the bound. |
| help | Stacked only, with help: a sentence under the slider in text.xs muted-foreground. It describes the slider. |

## Options

- `value`: The number, with onValueChange, which is called with every value that is dragged, stepped or typed.
- `min`, `0` by default: The slider's start.
- `max`: The slider's end.
- `step`, `1` by default: The steps of the slider and of the number box.
- `unit`: Written after the value: ms, px. With editable, it is the number box's suffix.
- `format`: How the value is written, such as to one decimal. With editable, it writes a plain number, which the box reads back.
- `help`: A sentence under the slider, stacked only.
- `inline`, `false` by default: The value is beside the slider. The name is not drawn, because a settings row or a property row already shows it. The row fills its container's width.
- `editable`, `false` by default: The value is a number box beside the slider that a person can type in.
- `size` (`xs`, `sm`, `md`), `md` by default: The number box's size with editable. Use md in a form, and sm and xs in a dense row such as an inspector's.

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

- rest: The value is on the slider and is written beside it.
- focus: Keyboard focus on the thumb: its outline.

## Paints

- slider at rest: ground `muted`, note `The track, fully round, filled in primary up to the thumb.`.
- value at rest: ink `muted-foreground`.

## Keyboard

- ArrowLeft, ArrowRight, ArrowUp, ArrowDown (the thumb has focus): Moves the value a step down or up.
- PageUp, PageDown (the thumb has focus): Moves the value ten steps up or down.
- Home, End (the thumb has focus): Moves the value to min or max.
- ArrowUp, ArrowDown (the number box has focus): Steps the value by step, or ten steps with Shift, as parts/number-field does.
- Tab: Gives the focus to the thumb, then to the number box with editable.

For a screen reader, the thumb has the name of the setting.

## In cells

Stacked: the name and the value are on one row, the slider's row is under it, and the help is under
that. Inline, there is one row: the slider, a column, then the value aligned to the right in 8
columns. With `editable`, the box is in the value's place (11 columns at md, 8 at sm and xs). The
slider is at least 10 columns.

The track keeps a column at each end for the thumb's focus ring. It is `rule-heavy` in `primary` up
to the thumb and `rule` after it in the slider's ground. The thumb is `status-dot` in `ring`. Focus
is the ring glyphs on either side of the thumb. When disabled, all three are in `faint` (proposal
c44).

## Where each renderer stands

- sokkel-egui, as of 7532ea1: built. SliderField draws the stacked and the inline forms with unit, format and help, editable (a number box for the value) and the sizes. Inline, the slider fills its row. The slider has the arrows, Page Up, Page Down, Home and End.
- sokkel-tui, as of fb4d3f3: built. SliderField has stacked and inline, the value or an editable
  box, track and thumb, and keys. It also has press and drag on the track, unit and format, sizes,
  and disabled.
- sokkel-gpui, as of e224d77: built.
