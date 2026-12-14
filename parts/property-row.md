# Property row

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A compact row of an inspector: a property's name in a label column whose width the rows' group sets, so every control starts at the same line, and its control filling the rest. The structured spec is [`property-row.json`](property-row.json).

Sources: sokkel-ui `packages/core/src/components/PropertyRow.tsx`, `packages/core/src/components/PropertyRow.shared.ts`, `packages/core/src/components/property-row-scrub.ts`, `packages/core/src/hooks/use-scrub.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| group | PropertyGroup: the rows stacked 4 apart. It sets the label column's width (labelWidth, in steps of the spacing scale, 24 by default, so 96) as a CSS variable, which every row inside it reads, nested or not. |
| row | A grid of two columns 8 apart, its items centered: the label column at the group's width (96 alone), and the control column taking the rest, never less than nothing. At least as tall as a control of its size. Below breakpoint-md a sm row sets its items at the start, its label a finger tall and its control centered in a column at least a finger tall, so a control one line tall (a switch, a check box, a small number field, a select) is centered on the label's line and a taller one (a vector field's stacked axes, a text area) keeps the label beside its first line. |
| label | The property's name in text.xs, muted-foreground, on one line, cut short with an ellipsis. A label element naming the control by htmlFor, or plain text beside a group of controls without it. |
| control | What the app gives, in a row of its own items centered, as wide as the column allows: a number field, a vector field, a slider field, a check box, a select. |

## Options

- `label`: The property's name.
- `htmlFor`: The control's id, which the label names; without it the label is text beside a group of controls.
- `size` (`xs`, `sm`), `sm` by default: The row's least height: a small control's, or an extra small one's for a denser inspector.
- `labelWidth`, `24` by default: On PropertyGroup: the label column's width for every row in it, in steps of the spacing scale (24 is 6rem).
- `scrub`, `false` by default: The label is the field's scrub handle: a drag sideways on it changes the number, a step a pixel and a tenth of one with Shift, within the field's bounds (parts/vector-field's tags scrub the same way). The cursor is a sideways arrow, and the label is underlined dotted in faint at 60 percent, its ink the foreground under the pointer. Set by a NumberField with scrub drawn bare in the row.

## Sizes

- xs: height `density.control-xs`, gap `8`, text `text.xs`. 
- sm: height `density.control-sm`, gap `8`, text `text.xs`. 

## Layout

- labelWidth: `96`
- groupGap: `4`
- scrubSlop: `3`

## Breakpoints

phone, below breakpoint-md (phone 360, 390, 430; foldable 344):

- A sm row's items stand at its start and its label is a finger tall (spacing-finger), its text centered in it.
- A sm row's control column is at least a finger tall, its control centered in it: a control one line tall (a switch, a check box, a small number field, a select) is centered on the label's line, so the label never sits lower than the control.
- A control taller than a finger (a vector field's stacked axes, a text area) stands at the column's top, so its label stays beside its first line.
- A xs row is unchanged.

## States

- rest: The name beside its control.
- scrub: A scrubbing number field is in the row: its label is a handle.
- hover: The pointer over a scrubbing row's label.
- scrubbing: A drag on the label under way: each pixel sideways moves the number a step, a tenth with Shift; it starts once the pointer has moved 3 pixels, so a click still focuses the control, and the click that ends a drag does nothing.

## Paints

- label at rest: ink `muted-foreground`.
- label at scrub+hover: ink `foreground`.

## In cells

No row between rows. The label column is `labelWidth`'s steps in columns by the rule (24, 96 px, is
11), a column before the control; the label in the help role and `muted-foreground`, cut with the
ellipsis. Scrub underlines the label with the cell's plain underline (a dotted one at 60 percent has
no cell form) and inks it `foreground` under the pointer; the hint is said in the status line
(proposal c45).

## Where each renderer stands

- sokkel-egui, as of f53d164: built. PropertyGroup and PropertyRow draw the label column (its width in steps of 4), sm and xs rows, controls lined up after the label, a drag on the label that scrubs a bare NumberField in the row, its underline dotted, and a press on the label that focuses the control (a bare NumberField or a VectorField's first axis in the row, or the widget label_for names), never the press that ends a scrub. Below breakpoint-md a sm row's items stand at its start, its label a finger tall and its control centered in a column at least a finger tall: a one-line control (a switch, a number, a select) on the label's line, a taller one (a vector field's stacked axes) with the label by its first line.
- sokkel-tui, as of fb4d3f3: built. PropertyGroup and PropertyRow: shared label column, label cut
  with ellipsis, required star, scrub handle, press on label focuses the control, hint in the status
  line.