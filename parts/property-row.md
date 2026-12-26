# Property row

A compact row of an inspector. The name of a property is in a label column, and its control fills the rest. The group of the rows sets the width of the label column, so every control starts at the same line. The structured spec is [`property-row.json`](property-row.json).

Sources: sokkel-ui `packages/core/src/components/PropertyRow.tsx`, `packages/core/src/components/PropertyRow.shared.ts`, `packages/core/src/components/property-row-scrub.ts`, `packages/core/src/hooks/use-scrub.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| group | PropertyGroup: the rows, stacked 4 apart. It sets the width of the label column (labelWidth, in steps of the spacing scale, 24 by default, so 96) as a CSS variable. Every row inside it reads the variable, nested or not. |
| row | A grid of two columns 8 apart, with its items centered. The label column has the group's width (96 alone), and the control column takes the rest, never less than nothing. The row is at least as tall as a control of its size. Below breakpoint-md, a sm row sets its items at the start. Its label is a finger tall, and its control is centered in a column at least a finger tall. Thus a control one line tall (a switch, a check box, a small number field, a select) is centered on the label's line. A taller control (a vector field's stacked axes, a text area) keeps the label beside its first line. |
| label | The property's name in text.xs, muted-foreground, on one line, cut with an ellipsis. It is a label element that names the control by htmlFor. Without htmlFor, it is plain text beside a group of controls. |
| control | What the app gives, in a row of its own with the items centered, as wide as the column allows. It can be a number field, a vector field, a slider field, a check box or a select. |

## Options

- `label`: The property's name.
- `htmlFor`: The id of the control that the label names. Without it, the label is text beside a group of controls.
- `size` (`xs`, `sm`), `sm` by default: The row's least height: that of a small control, or of an extra small one for a denser inspector.
- `labelWidth`, `24` by default: On PropertyGroup: the label column's width for every row in it, in steps of the spacing scale (24 is 6rem).
- `scrub`, `false` by default: The label is the field's scrub handle.
  - A sideways drag on it changes the number, within the field's bounds: a step for each pixel, and a tenth of a step with Shift. The tags of parts/vector-field scrub the same way.
  - The cursor is a sideways arrow. The label has a dotted underline in faint at 60 percent, and its ink is the foreground under the pointer.
  - A NumberField with scrub that is drawn bare in the row sets this.

## Sizes

- xs: height `density.control-xs`, gap `8`, text `text.xs`. 
- sm: height `density.control-sm`, gap `8`, text `text.xs`. 

## Layout

- labelWidth: `96`
- groupGap: `4`
- scrubSlop: `3`

## Breakpoints

phone, below breakpoint-md (phone 360, 390, 430; foldable 344):

- A sm row's items are at its start. Its label is a finger tall (spacing-finger), with its text centered in it.
- A sm row's control column is at least a finger tall, with its control centered in it. A control one line tall (a switch, a check box, a small number field, a select) is centered on the label's line. Thus the label is never lower than the control.
- A control taller than a finger (a vector field's stacked axes, a text area) is at the top of the column. Thus its label stays beside its first line.
- A xs row does not change.

## States

- rest: The name is beside its control.
- scrub: A scrubbing number field is in the row, and its label is a handle.
- hover: The pointer is over the label of a scrubbing row.
- scrubbing: The reader drags the label. Each pixel sideways moves the number a step, or a tenth of a step with Shift. The drag starts when the pointer has moved 3 pixels, so a click still focuses the control. The click that ends a drag does nothing.

## Paints

- label at rest: ink `muted-foreground`.
- label at scrub+hover: ink `foreground`.

## In cells

There is no row between rows. The label column is `labelWidth`'s steps in columns by the rule (24, 96
px, is 11). There is a column before the control. The label is in the help role and `muted-foreground`,
cut with an ellipsis.

Scrub underlines the label with the cell's plain underline, because a dotted one at 60 percent has no
cell form. Under the pointer the label is in `foreground`. The status line shows the hint (proposal
c45).

## Where each renderer stands

- sokkel-egui, as of f53d164: built.
  - PropertyGroup and PropertyRow draw the label column (its width in steps of 4), sm and xs rows, and controls lined up after the label.
  - A drag on the label scrubs a bare NumberField in the row, and its underline is dotted.
  - A press on the label focuses the control: a bare NumberField or a VectorField's first axis in the row, or the widget that label_for names. The press that ends a scrub never does this.
  - Below breakpoint-md, a sm row's items are at its start. Its label is a finger tall, and its control is centered in a column at least a finger tall. A one-line control (a switch, a number, a select) is on the label's line. A taller one (a vector field's stacked axes) has the label by its first line.
- sokkel-tui, as of fb4d3f3: built. PropertyGroup and PropertyRow have the shared label column, the label
  cut with an ellipsis, the required star and the scrub handle. A press on the label focuses the control.
  The hint is in the status line.
- sokkel-gpui, as of e224d77: built.
