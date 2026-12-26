# Computed field

An answer that a form works out itself and does not ask for. It has its label, with a note that the answer
is worked out, and the value, read only, in the place of an input. Under the value it shows why the answer
is what it is, with the rule in the code face. Until the answers that it reads are given, it shows this in
the value's place.

The field gets no focus for typing, is out of the tab order, and is never counted as unanswered. The label
and help are [parts/text-field](text-field.md)'s. It has no required mark and no issues. The structured
spec is [`computed-field.json`](computed-field.json).

Sources: sokkel-ui `packages/core/src/components/ComputedField.tsx` (`ComputedField`,
`ComputedFieldProps`, `ComputedFieldWords`, `COMPUTED_FIELD_WORDS`), `Field.tsx` and
`ui/input.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| field | parts/text-field's frame: label, description, help |
| hint | `words.computed` beside the label, as parts/text-field's hint: `text.help` in `muted-foreground` |
| control | parts/text-field's input, read only, `tabIndex` -1, on `muted`. It shows the value and, after a space, its unit, or `words.pending` as its placeholder |
| whyIcon | A 14 calculator before the why, with 6 between them, level with the first line of the why |
| why | The help: why the answer is what it is, `text.help` in `muted-foreground` |
| formula | With `formula`: the rule as the app writes it, on a line of its own in the code face, `text.xs` |

## Options

`value` (written as it is shown, or null until the form can work it out), `unit`, `why` (required),
`formula`, `description`, `numeric` (off; tabular figures), `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | `muted` ground, `input` edge, `foreground`; the cursor does not change from the arrow |
| pending | `words.pending` as the placeholder, in `muted-foreground` |
| focus (any) | A press on the field or its label focuses it, but Tab does not stop at it: `ring` edge and a 1px `ring` ring |

## Keyboard

- Tab passes it by: the value is out of the tab order, because the user types nothing in it.

## Words

`pending` Worked out once the answers it reads are given, `computed` worked out.

## In cells

The control is one row on `muted`'s flat ground with `edge-start` and `edge-end`. It shows the value and
its unit, or the pending words in `muted-foreground`. It is never a Tab stop, so it draws no focus bars.
The why is under it, after the calculator icon, and the formula is on a line of its own.

## Where each renderer stands

- sokkel-egui, as of ff63c38: built. It is drawn from the spec. The words for worked out are the label's
  hint. The value with its unit is read only on muted and out of the tab order. It has the pending
  placeholder, the calculator and the why, and the formula in the code face. As of ff63c38, numeric sets
  the value in tabular figures.
- sokkel-tui, as of f137bfe: built. As its cells note says.
- sokkel-gpui, as of e224d77: built.
