# Money choice field

A field for a sum of money that is chosen from a few or typed. The sums offered are one
[segmented](segmented.md) choice, with Other last. Other opens a [money field](money-field.md) under
the choices, and that field gets the focus. The structured spec is
[`money-choice-field.json`](money-choice-field.json).

Sources: sokkel-ui `packages/core/src/components/MoneyChoiceField.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| field | The frame of text-field around the choices: label, hint, required mark, description, and the help. The help is under the choices while Other is not chosen. |
| choices | segmented at md, which fills the width. Each sum is written as money writes it with `trim` (`50 kr`, `$100`), then comes `words.other`. |
| other | While Other is chosen: a money field 12 under the choices, labeled `words.amount`, with the help under it. It holds the value within `min` and `max`. It gets the focus when Other is pressed. |

## Behavior

The value is in whole minor units in both cases. Nothing is chosen until a press, unless the app
gives a value. If none of the offered sums is the value, Other opens with it.

## Options

- `value`, `defaultValue`, `onValueChange`; `amounts` (minor units); `currency`, `exponent`, `display`, `locale`; `min`, `max` for the typed sum; `variant` (segmented's); `required`, `disabled`, `placeholder`.

## Words

- `other` (`moneyChoiceField.other`): "Other".
- `amount` (`moneyChoiceField.amount`): "Other amount".

## In cells

The frame of the text field (the label row, the description), then parts/segmented at `md` with
`fill`. The choices are one row a line, and wrap onto even rows where the field is narrower. Each
sum is written with `trim`, then comes `words.other`. The help is under the choices while Other is
not chosen.

With Other chosen, the money field is under the choices. The 12 px between them is one blank row at
regular and none at compact. When Enter or Space is pressed on Other, the typed field gets the
focus, as with the press. Tab runs through the options and on into the typed field. Shift+Tab from
that field goes back to Other (sokkel-tui's proposal c66).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of 586f905: built. MoneyChoiceField draws the field's label, hint, description and
  help over one Segmented choice at md with fill (and variant).
  - Each sum is written with trim, then comes Other (words.other).
  - With Other, a MoneyField labeled words.amount is 12 under the choices, held to min and max, with
    the placeholder. The help moves under it. It gets the focus when Other is chosen (a press, Enter
    or Space).
  - If none of the offered sums is the value, Other opens with it.
  - It takes required and enabled. The sums are as money's (proposal f7).
- sokkel-tui, as of d7c4a6c: built. It is as its cells note reads it (c66). It draws the text
  field's frame, and the choices as the segmented control at md with fill (c43).
  - Each sum is written with trim, then comes Other.
  - With Other, the money field, labeled words.amount, is under the choices, a blank row apart at
    regular and none at compact.
  - When Enter or Space is pressed on Other, that field gets the focus. Tab runs on into it, and
    Shift+Tab goes back to Other.
- sokkel-gpui, as of e224d77: built.
