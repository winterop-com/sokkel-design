# Checkbox field

A checkbox with its label beside it and, where the label alone does not say enough, a line under
it. The whole row is the label, so a press anywhere on it ticks the box. A dot in a kind color can
lead the label, for toggles that each stand for a colored thing such as a calendar, and the label
can be quiet in one state: while unticked for such a toggle, while ticked and struck through for a
step that is done. The critical tone frames the row for an acknowledgement a destructive step waits
on. A reason shuts the box and says why, as a shut button does. A titled list groups the fields.
The box itself is the checkbox every part draws, bare where a row or a cell names it. The structured
spec is [`checkbox-field.json`](checkbox-field.json).

It is not [parts/text-field](text-field.md)'s frame: the label stands beside the box in one
pressable row, not over a control, and there is no help line, issue mark or required mark (open
questions, decision 16).

Sources: sokkel-ui `CheckboxField.tsx` (`CheckboxField`, `CheckboxList`), `ui/checkbox-look.tsx`
(`PlainCheckbox`, `CheckboxMarks`) and `ui/checkbox-look.shared.ts` (`CHECKBOX`,
`CHECKBOX_INDICATOR`), `ui/checkbox.tsx` (the bare `Checkbox`), `lib/kind.ts`; stories
`Primitives/Inputs/Checkbox field` and `Primitives/Inputs/Checkbox`. sokkel-egui
`crates/core/src/widgets/choice.rs` (`Checkbox` with `field()`, `checkbox_list`).

## Anatomy

| Piece | What it is |
|---|---|
| list | With `CheckboxList`: the fields one under the other, 2 apart, under its title; a group named by the title |
| title | The list's title, `text.sm` at 450, 6 above the first field |
| row | The field, the whole of it its label: the box, then the words, 10 apart, at their top; padded 8 across and 6 down, `radius-control`, as wide as its room; washed `hover` under the pointer unless shut or critical |
| box | 16 square, `radius-sm`, a 1px edge; filled with its mark while ticked or indeterminate; 2 under the row's top, level with the label's first line. Its hit area reaches 12 past it across and 8 down and up |
| mark | A check while ticked, a dash while indeterminate, 14 across, in the box's ink |
| words | The label over the description |
| label | `text.sm` on lines 20 tall, wrapping; quiet in one state with `quiet` |
| dot | With `dot`: 10 across, round, in the kind color, before the label's words, 8 before them |
| description | With `description`: a line under the label, `text.xs` in `muted-foreground` |
| tooltip | With `reason`: [parts/tooltip](tooltip.md) over the row, on hover, keyboard focus on the box and a tap |

## Options

`label`, `description`, `checked` (with `defaultChecked` and `onCheckedChange`), `indeterminate`,
`tone` (`plain`, `critical`), `dot` (a kind color: blue, green, jade, pink, teal, violet), `quiet`
(`checked`, `unchecked`), `disabled`, `reason`; `listLabel`, `CheckboxList`'s title.

- `tone` critical frames the row on `critical/4` with a `critical/30` edge, padded 12 across and 10
  down, with no hover wash: an acknowledgement a destructive step waits on.
- `quiet` unchecked sets the label in `muted-foreground` while unticked (a calendar hidden while
  off); `quiet` checked sets it so while ticked and strikes it through (a step that is done).
- `disabled` fades the row once at `disabled-opacity`, its box with it and not again, out of the
  tab order, the cursor not-allowed.
- `reason` shuts the box the same way to the eye, but it stays in the tab order (`aria-disabled`),
  a press doing nothing, and says the reason in a tooltip on hover, keyboard focus and a tap, and as
  the box's description, as [parts/button](button.md)'s reason does.

## Sizes

| | Value |
|---|---|
| List | 2 between fields; the title 6 over the first |
| Row | 8 across, 6 down, 10 between box and words, `radius-control`, `text.sm`; critical 12 by 10 |
| Box | 16 square, `radius-sm`, its mark 14; 2 under the words' top; hit area 12 across and 8 down past it |
| Dot | 10 square, round, 8 before the label |
| Description | `text.xs` |

## States and tokens

| State | Paint |
|---|---|
| rest | Box: no ground (`input/30` in dark), `input` edge. Row: no ground or edge |
| hover | Row: `hover` ground, unless shut or critical |
| focus (keyboard) | Box: the focus outline in `ring`, `focus-ring-width` wide, `focus-ring-offset` off |
| checked | Box: `primary` ground and edge, the check in `primary-foreground` |
| indeterminate | Box: as checked, a dash for its mark |
| quiet | Label: `muted-foreground`, struck through with quiet checked |
| disabled | Row at `disabled-opacity`, cursor not-allowed, box out of the tab order |
| shut | Row at `disabled-opacity`, cursor not-allowed, no hover; the box still a stop |
| invalid | A bare box a form marks invalid: `critical/80` edge; with focus `critical` and the invalid ring |
| critical tone | Row: `critical/4` ground, `critical/30` edge |

## Keyboard

- Tab reaches the box, a shut one too; a disabled box is passed over.
- Space or Enter on the box ticks or unticks it, unless shut.
- A press anywhere on the row ticks or unticks it, unless shut or disabled.

## Words

None: every word is the app's.

## In cells

The row is the box, a column, then the label, which wraps; the description under it in
`muted-foreground` in the help role. The box is one column: `checkbox-on` in `primary` while ticked,
`checkbox-mixed` in `primary` while indeterminate, `checkbox-off` in `muted-foreground` otherwise;
focus is `focus-ring-start` and `focus-ring-end` either side. A dot is `status-dot` in its kind color
and a column before the label. Quiet is `muted-foreground`, crossed out with quiet checked where the
terminal draws it. Under the pointer the row is on hover's flat ground; the critical tone a box in
`critical/30`'s flat edge on `critical/4`'s flat ground. Disabled or shut, the box and words are in
`faint`; a shut box stays a stop and the status line says its reason.

## Renderer-specific

- **sokkel-ui:** the field's box is `PlainCheckbox`, a native button with role checkbox, so a form
  of these loads none of Base UI's checkbox; the bare `Checkbox` is Base UI's in the same look and
  takes `aria-invalid`. The dot is painted from `var(--kind-<dot>)`. `CheckboxList` is a fieldset
  whose legend is its title.

## Where the renderers differ from the spec today

- sokkel-egui, as of ec8e76b: partial. `Checkbox` with `field()` draws the row, the box, the label,
  `indeterminate`, `quiet_checked`, hover and `enabled(false)`; `checkbox_list` the list's title.
  It has no description, critical tone, kind dot (its `mark` paints a 16 square of the app's), quiet
  unchecked or reason; its list's boxes are 0 apart, and a box without `field()` senses no more than
  itself and its label.
- sokkel-tui, as of f668d06: missing.
