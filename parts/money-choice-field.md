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

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
