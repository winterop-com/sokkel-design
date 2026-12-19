# Switch field

An on/off setting: its label and the switch at the row's end. The whole row is the label, so a
press anywhere on it turns the switch. What it does, where the label alone does not say, is a help
mark beside the label whose words show on hover or focus, rather than a line under it; a short note
such as `default` can follow the label. A reason turns the switch off and says why in a line under
the label, where it is read without hovering. The switch itself is the one every part draws, bare
where a row of properties or a toolbar names it, at `md` or `sm`. The structured spec is
[`switch-field.json`](switch-field.json).

It is not [parts/text-field](text-field.md)'s frame: the label stands beside the switch in one
pressable row, and there is no help line, issue mark or required mark (open questions, decision 16).
A schema form says a boolean's issues with a mark after the field ([parts/schema-form](schema-form.md)).

Sources: sokkel-ui `SwitchField.tsx`, `ui/switch.tsx` (the bare `Switch`), `lib/issue-edge.ts`;
stories `Primitives/Inputs/Switch field` and `Primitives/Inputs/Switch`. sokkel-egui
`crates/core/src/widgets/fields.rs` (`SwitchField`) and `switch.rs` (`Switch`); sokkel-tui
`crates/core/src/switch.rs` (`Switch`, `SwitchField`).

## Anatomy

| Piece | What it is |
|---|---|
| row | The field, the whole of it its label: the words at its start, the switch at its end, at least 16 apart, centered down; at least `density.control` tall |
| words | The label line, then the reason under it |
| labelLine | The label, then the note and the help mark, 6 apart; a long label breaks within its room and the note and mark wrap under it, never under the switch |
| label | `text.sm`; the switch's accessible name |
| note | With `note`: `text.xs` in `faint` |
| help | With `explain` and no reason: a round button 16 square, a `circle-help` icon 14 in `faint` (`muted-foreground` under the pointer); [parts/tooltip](tooltip.md) says the words on hover and keyboard focus |
| reason | With `reason`: a line under the label, `text.help` in `muted-foreground`, in place of the help mark; the switch's description |
| switch | The track: `spacing-switch-width` by `spacing-switch-height` (the `-sm` ones at sm), `radius-control`, a clear 1px edge; `primary` on, `input` off; its hit area 12 across and 8 down past it |
| thumb | 16 square (12 at sm), `radius-thumb`, at the track's start while off, moved its width less 2 while on |

## Options

`label`, `explain`, `note`, `reason`, `checked` (with `defaultChecked` and `onCheckedChange`),
`disabled`; and the bare switch's `size` (`sm`, `md`; the field draws `md`).

- `reason` disables the switch (out of the tab order) and says why on a line under the label, read
  without hovering, as the switch's description; the help mark is not drawn.
- `disabled` fades the switch alone at `disabled-opacity`, out of the tab order; the label keeps
  its ink, and the row's cursor is not-allowed.

## Sizes

| | Value |
|---|---|
| Row | at least `density.control`; 16 between words and switch; `text.sm` |
| Label line | 6 between label, note and help mark |
| Help | 16 square, icon 14 |
| Switch | `spacing-switch-width` by `spacing-switch-height` (32 by 18.4); sm `-sm` (24 by 14); `radius-control`; hit area 12 by 8 past it |
| Thumb | 16 (12 at sm), `radius-thumb`; it travels 14 (10 at sm) |

## States and tokens

| State | Paint |
|---|---|
| rest | Track `input` (`input/80` in dark); thumb `background` (`foreground` in dark) |
| checked | Track `primary`; thumb `background` (`primary-foreground` in dark) |
| hover | Help mark: `muted-foreground` |
| focus (keyboard) | The switch, or the help mark: the focus outline in `ring`, `focus-ring-width` wide, `focus-ring-offset` off |
| disabled | Switch at `disabled-opacity`, out of the tab order, cursor not-allowed over the row |
| invalid | A bare switch a form marks invalid: `critical/80` edge; with focus `critical` and the invalid ring |

## Keyboard

- Tab reaches the help mark when there is one, then the switch; a disabled switch is passed over.
- Space or Enter on the switch turns it.
- A press anywhere on the row turns it, unless disabled; a press on the help mark does not.

## Words

None: every word is the app's.

## In cells

One row: the label in the body role, wrapping where it does not fit before the switch, the note a
column after it in `faint`, the switch at the row's end; a press anywhere on the row turns it. The
help mark has no cells of its own: the status line says `explain` while the switch has focus. A
reason is on the rows under the label in `muted-foreground`, and the status line says it too. The
track is `spacing-switch-width` in columns (4, 3 at sm), every cell on `primary` while on and `input`
while off (dark's `input/80` drawn whole); the thumb a `status-dot` in its ink at the track's first
column while off and its last while on; without color the dot and `rule`, reverse video while on;
focus `focus-ring-start` and `focus-ring-end` either side; disabled the track on `muted` and the dot
in `faint` (sixteen colors: as without color, in `faint`). From sokkel-tui's proposal c46, as
[parts/schema-form](schema-form.md)'s cells first read the switch.

## Renderer-specific

- **sokkel-ui:** `SwitchField` takes an `id`, from which the label's `htmlFor`, the switch's
  `aria-labelledby` and the reason's id are made. The switch is Base UI's, a span with role switch
  and a hidden input; it takes `aria-invalid` and `readOnly`. The help mark is a button inside the
  label, so a press on it does not turn the switch.

## Where the renderers differ from the spec today

- sokkel-egui, as of ec8e76b: partial. `SwitchField` and `Switch` draw the row, the label, the help
  mark, the track and thumb in both schemes and sizes, and `enabled(false)`. It takes no note and no
  reason; its help mark is not a Tab stop and its words show on hover alone; the label does not wrap;
  `enabled(false)` dims the label too; the switch says itself a checkbox; a bare switch senses its
  track alone.
- sokkel-tui, as of f668d06: partial. As its cells read it, but the label and the reason are one row
  each, cut with an ellipsis, the note left out where it does not fit, and a shut field's label is in
  `muted-foreground`.
