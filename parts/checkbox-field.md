# Checkbox field

A checkbox with its label beside it. If the label alone does not say enough, a line is under it. The
whole row is the label, so a press anywhere on it ticks the box. The box itself is the checkbox that
every part draws. It is bare where a row or a cell names it.

- A dot in a kind color can come before the label. It is for toggles that each stand for a
  colored thing, such as a calendar.
- The label can be quiet in one state. For such a toggle, it is quiet while unticked. For a step
  that is done, it is quiet and struck through while ticked.
- The critical tone frames the row, for an acknowledgement that a destructive step waits for.
- A reason shuts the box and says why, as a shut button does.
- A titled list groups the fields.

The structured spec is [`checkbox-field.json`](checkbox-field.json).

It does not use the frame of [parts/text-field](text-field.md). The label is beside the box in
one pressable row, not over a control. There is no help line, issue mark or required mark (open
questions, decision 16).

Sources: sokkel-ui `CheckboxField.tsx` (`CheckboxField`, `CheckboxList`), `ui/checkbox-look.tsx`
(`PlainCheckbox`, `CheckboxMarks`) and `ui/checkbox-look.shared.ts` (`CHECKBOX`,
`CHECKBOX_INDICATOR`), `ui/checkbox.tsx` (the bare `Checkbox`), `lib/kind.ts`; stories
`Primitives/Inputs/Checkbox field` and `Primitives/Inputs/Checkbox`. sokkel-egui
`crates/core/src/widgets/choice.rs` (`Checkbox` with `field()`, `checkbox_list`).

## Anatomy

| Piece | What it is |
|---|---|
| list | With `CheckboxList`: the fields one under the other, 2 apart, under its title. It is a group named by the title |
| title | The list's title, `text.sm` at 450, 6 above the first field |
| row | The field. The whole of it is its label: the box, then the words, 10 apart, at their top. It is padded 8 across and 6 down, with `radius-control`, and is as wide as its room. It has a `hover` wash under the pointer unless it is shut or critical |
| box | 16 square, `radius-sm`, with a 1px edge. It is filled and shows its mark while ticked or indeterminate. It is 2 under the row's top, level with the label's first line. Its hit area reaches 12 past it across and 8 down and up |
| mark | A check while ticked, a dash while indeterminate, 14 across, in the box's ink |
| words | The label over the description |
| label | `text.sm` on lines 20 tall, which wrap. With `quiet`, it is quiet in one state |
| dot | With `dot`: 10 across, round, in the kind color, before the label's words, 8 before them |
| description | With `description`: a line under the label, `text.xs` in `muted-foreground` |
| tooltip | With `reason`: [parts/tooltip](tooltip.md) over the row, on hover, on keyboard focus on the box and on a tap |

## Options

`label`, `description`, `checked` (with `defaultChecked` and `onCheckedChange`), `indeterminate`,
`tone` (`plain`, `critical`), `dot` (a kind color: blue, green, jade, pink, teal, violet), `quiet`
(`checked`, `unchecked`), `disabled`, `reason`; `listLabel`, `CheckboxList`'s title.

- `tone` critical frames the row on `critical/4` with a `critical/30` edge, padded 12 across and 10
  down, with no hover wash. It is for an acknowledgement that a destructive step waits for.
- `quiet` unchecked sets the label in `muted-foreground` while unticked (a calendar that is
  hidden while off). `quiet` checked sets it so while ticked and strikes it through (a step that
  is done).
- `disabled` fades the row once at `disabled-opacity`. Its box fades with it and does not fade a
  second time. The box is out of the tab order, and the cursor is not-allowed.
- `reason` shuts the box, which then looks the same as a disabled one. But the box stays in the tab
  order (`aria-disabled`), and a press does nothing. It shows the reason in a tooltip on hover,
  keyboard focus and a tap. The reason is also the box's description, as with the reason of
  [parts/button](button.md).

## Sizes

| | Value |
|---|---|
| List | 2 between fields; the title 6 over the first |
| Row | 8 across, 6 down, 10 between box and words, `radius-control`, `text.sm`. Critical is 12 by 10 |
| Box | 16 square, `radius-sm`, its mark 14. It is 2 under the words' top. Its hit area is 12 across and 8 down past it |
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
| shut | Row at `disabled-opacity`, cursor not-allowed, no hover. The box is still a stop |
| invalid | A bare box that a form marks invalid: `critical/80` edge. With focus, `critical` and the invalid ring |
| critical tone | Row: `critical/4` ground, `critical/30` edge |

## Keyboard

- Tab reaches the box, and a shut box too. It passes over a disabled box.
- Space or Enter on the box ticks or unticks it, unless shut.
- A press anywhere on the row ticks or unticks it, unless shut or disabled.

## Words

None: the app gives every word.

## In cells

The row is the box, a column, then the label, which wraps. The description is under the label in
`muted-foreground` in the help role. The box is one column:

- `checkbox-on` in `primary` while ticked
- `checkbox-mixed` in `primary` while indeterminate
- `checkbox-off` in `muted-foreground` otherwise.

Focus is `focus-ring-start` and `focus-ring-end` on either side. A dot is `status-dot` in its kind
color and a column before the label. Quiet is `muted-foreground`, crossed out with quiet checked if
the terminal draws it. Under the pointer, the row is on hover's flat ground. The critical tone is a
box in `critical/30`'s flat edge on `critical/4`'s flat ground.

If the field is disabled or shut, the box and words are in `faint`. A shut box is still a stop, and
the status line shows its reason.

## Renderer-specific

- **sokkel-ui:** the field's box is `PlainCheckbox`, a native button with role checkbox. Thus a
  form of these loads none of Base UI's checkbox. The bare `Checkbox` is Base UI's in the same
  look and takes `aria-invalid`. The dot is painted from `var(--kind-<dot>)`. `CheckboxList` is a
  fieldset, and its legend is its title.

## Where the renderers differ from the spec today

- sokkel-egui, as of ed5558c: built. `Checkbox` with `field()`, and `checkbox_list` for the list.
- sokkel-tui, as of 4ecc77c: built, in cells.

## Where sokkel-gpui differs today

As of e224d77: built.
