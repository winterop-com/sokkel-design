# Switch field

An on/off setting, with its label and the switch at the end of the row. The whole row is the label, so a
press anywhere on it turns the switch. If the label alone does not tell what the switch does, a help mark
is beside the label. Its words show on hover or focus, not on a line under the label. A short note such as
`default` can come after the label. A reason disables the switch and says why in a line under the label,
where the reader sees it without hover.

The switch itself is the one that every part draws. It is drawn bare, at `md` or `sm`, where a row of
properties or a toolbar names it. The structured spec is [`switch-field.json`](switch-field.json).

It is not [parts/text-field](text-field.md)'s frame. The label is beside the switch in one row that can be
pressed. There is no help line, issue mark or required mark (open questions, decision 16). A schema
form shows a boolean's issues with a mark after the field ([parts/schema-form](schema-form.md)).

Sources: sokkel-ui `SwitchField.tsx`, `ui/switch.tsx` (the bare `Switch`), `lib/issue-edge.ts`;
stories `Primitives/Inputs/Switch field` and `Primitives/Inputs/Switch`. sokkel-egui
`crates/core/src/widgets/fields.rs` (`SwitchField`) and `switch.rs` (`Switch`); sokkel-tui
`crates/core/src/switch.rs` (`Switch`, `SwitchField`).

## Anatomy

| Piece | What it is |
|---|---|
| row | The field. The whole of it is its label: the words at its start and the switch at its end, at least 16 apart, centered down. It is at least `density.control` tall |
| words | The label line, then the reason under it |
| labelLine | The label, then the note and the help mark, 6 apart. A long label breaks within its room, and the note and mark wrap under it, never under the switch |
| label | `text.sm`. It is the switch's accessible name |
| note | With `note`: `text.xs` in `faint` |
| help | With `explain` and no reason: a round button 16 square. Its icon is a `circle-help` 14 in `faint` (`muted-foreground` under the pointer). [parts/tooltip](tooltip.md) shows the words on hover and keyboard focus |
| reason | With `reason`: a line under the label, `text.help` in `muted-foreground`, in place of the help mark. It is the switch's description |
| switch | The track: `spacing-switch-width` by `spacing-switch-height` (the `-sm` ones at sm), `radius-control`, a clear 1px edge. It is `primary` on and `input` off. Its touch target goes 12 across and 8 down past it |
| thumb | 16 square (12 at sm), `radius-thumb`. It is at the track's start while off, and is moved its width less 2 while on |

## Options

`label`, `explain`, `note`, `reason`, `checked` (with `defaultChecked` and `onCheckedChange`),
`disabled`; and the bare switch's `size` (`sm`, `md`; the field draws `md`).

- `reason` disables the switch (out of the tab order). It says why on a line under the label, which the
  reader sees without hover. The line is the switch's description, and the help mark is not drawn.
- `disabled` fades only the switch, at `disabled-opacity`, and takes it out of the tab order. The label
  keeps its ink, and the row's cursor is not-allowed.

## Sizes

| | Value |
|---|---|
| Row | at least `density.control`; 16 between words and switch; `text.sm` |
| Label line | 6 between label, note and help mark |
| Help | 16 square, icon 14 |
| Switch | `spacing-switch-width` by `spacing-switch-height` (32 by 18.4); sm `-sm` (24 by 14); `radius-control`; touch target 12 by 8 past it |
| Thumb | 16 (12 at sm), `radius-thumb`. It moves 14 (10 at sm) |

## States and tokens

| State | Paint |
|---|---|
| rest | Track `input` (`input/80` in dark); thumb `background` (`foreground` in dark) |
| checked | Track `primary`; thumb `background` (`primary-foreground` in dark) |
| hover | Help mark: `muted-foreground` |
| focus (keyboard) | The switch, or the help mark: the focus outline in `ring`, `focus-ring-width` wide, `focus-ring-offset` off |
| disabled | Switch at `disabled-opacity`, out of the tab order, cursor not-allowed over the row |
| invalid | A bare switch that a form marks invalid: `critical/80` edge. With the focus, `critical` and the invalid ring |

## Keyboard

- Tab reaches the help mark when there is one, then the switch. It does not stop at a disabled switch.
- Space or Enter on the switch turns it.
- A press anywhere on the row turns the switch, unless it is disabled. A press on the help mark does not.

## Words

None: the app gives every word.

## In cells

One row. The label is in the body role, and wraps if it does not fit before the switch. The note is a
column after it in `faint`, and the switch is at the row's end. A press anywhere on the row turns the
switch. The help mark has no cells of its own: the status line shows `explain` while the switch has the
focus. A reason is on the rows under the label in `muted-foreground`, and the status line shows it too.

The track is `spacing-switch-width` in columns (4, 3 at sm). Every cell is on `primary` while on and on
`input` while off (dark's `input/80` drawn whole). The thumb is a `status-dot` in its ink, at the track's
first column while off and its last while on. The focus is `focus-ring-start` and `focus-ring-end` on
either side. Without color, the track is the dot and `rule`, in reverse video while on. Disabled, the
track is on `muted` and the dot is in `faint` (sixteen colors: as without color, in `faint`).

This is from sokkel-tui's proposal c46, as the cells of [parts/schema-form](schema-form.md) first read the
switch.

## Renderer-specific

- **sokkel-ui:** `SwitchField` takes an `id`. The label's `htmlFor`, the switch's `aria-labelledby` and
  the reason's id are made from it. The switch is Base UI's, a span with role switch and a hidden input,
  and takes `aria-invalid` and `readOnly`. The help mark is a button inside the label, so a press on it
  does not turn the switch.

## Where the renderers differ from the spec today

- sokkel-egui, as of ed5558c: built. `SwitchField` and `Switch`, which a screen reader reads as a
  switch.
- sokkel-tui, as of b0432de: built. It is as its cells read it, and a long label and the reason wrap.

## Where sokkel-gpui differs today

As of e224d77: built.
