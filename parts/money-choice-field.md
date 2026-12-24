# Money choice field

A sum of money chosen from a few or typed: the sums offered as one [segmented](segmented.md) choice
and Other last, which opens a [money field](money-field.md) under the choices with the focus in it.
The structured spec is [`money-choice-field.json`](money-choice-field.json).

Sources: sokkel-ui `packages/core/src/components/MoneyChoiceField.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| field | text-field's frame around the choices: label, hint, required mark, description, and the help under the choices while Other is not chosen. |
| choices | segmented at md, filling the width: each sum written as money writes it with `trim` (`50 kr`, `$100`), then `words.other`. |
| other | While Other is chosen: a money field 12 under the choices, labeled `words.amount`, holding the value within `min` and `max`, the help under it; focused when Other is pressed. |

## Behavior

The value is in whole minor units either way. Nothing is chosen until a press unless a value is
given; a value none of the sums offered opens Other with it.

## Options

- `value`, `defaultValue`, `onValueChange`; `amounts` (minor units); `currency`, `exponent`, `display`, `locale`; `min`, `max` for the typed sum; `variant` (segmented's); `required`, `disabled`, `placeholder`.

## Words

- `other` (`moneyChoiceField.other`): "Other".
- `amount` (`moneyChoiceField.amount`): "Other amount".

## In cells

The text field's frame (the label row, the description), then parts/segmented at `md` with `fill`,
one row a line and wrapping onto even rows where the field is narrower, each sum written with
`trim`, then `words.other`; the help under the choices while Other is not chosen. With Other chosen
the money field stands under the choices: the 12 px between them is one blank row at regular and
none at compact. Enter or Space on Other moves the focus into the typed field, as the press does;
Tab runs through the options and on into it, Shift+Tab from it back to Other (sokkel-tui's proposal
c66).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of 586f905: built. MoneyChoiceField: the field's label, hint, description and help
  over one Segmented choice at md with fill (and variant), each sum written with trim, then Other
  (words.other); with Other a MoneyField labeled words.amount 12 under the choices, held to min and
  max with the placeholder, the help moving under it, the focus put in it when Other is chosen (a
  press, Enter or Space); a value none of the sums offered opens Other with it; required and
  enabled. Sums as money's (proposal f7).
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c66): the text field's frame, the
  choices as the segmented control at md with fill (c43), each sum written with trim, then Other;
  with Other the money field under the choices, a blank row apart at regular and none at compact,
  labeled words.amount; Enter or Space on Other moving the focus into it, Tab running on into it and
  Shift+Tab back to Other.
- sokkel-gpui, as of 07075b4: built.
