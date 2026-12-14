# Money field

A sum of money typed in and held in whole minor units of its currency: [number-field](number-field.md)
in minor units, written in the locale's marks with the currency's decimals and its symbol or code
where the locale puts it. A sum finer than one minor unit is refused, and a bound is said in its
currency. The structured spec is [`money-field.json`](money-field.json).

Sources: sokkel-ui `packages/core/src/components/MoneyField.tsx`, `NumberField.tsx`, `lib/money.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| field | number-field's field: label, description, help, issue mark; bare, the control alone. |
| control | number-field's frame, with its stepper. |
| input | The sum in major units with exactly the currency's decimals and the locale's marks (`1,250.50` in en-US, `1 250,50` in nb-NO, `1,250` for JPY), tabular figures, the minus sign for a negative sum; the decimal keyboard on a phone while the currency has decimals. |
| mark | The currency's symbol or code before or after the number as the locale writes a sum (`$` before in en-US, `kr` after in nb-NO), muted-foreground, never selected. |

## Options

- `value`, `defaultValue`, `onValueChange`: whole minor units, or null.
- `currency`, `exponent` (the currency's own when left out), `display` (`symbol`, `narrowSymbol`, `code`, `none`), `locale`.
- `min`, `max`, `step`: in minor units; `step` is one whole unit by default.
- number-field's `stepper`, `scrub`, `size`, `placeholder`, `required`, `bare`, `disabled`, `readOnly` and issues.

## Words

number-field's words under its message ids; `under`, `over` and `use` are said with the bound in its
currency ("Enter $500.00 or less"), and `places` with the currency's decimals ("Enter at most 2
decimals").

## Where each renderer stands

- sokkel-ui: built (preview), as NumberField with `places` set to the exponent.
- sokkel-egui, sokkel-tui: not built yet.
