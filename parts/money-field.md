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
| input | The sum in major units with exactly the currency's decimals and the locale's marks (`1,250.50` in en-US, `1 250,50` in nb-NO, `1,250` for JPY), tabular figures, the minus sign for a negative sum; the decimal keyboard on a phone while the currency has decimals, where the platform lets a renderer ask for one (sokkel-egui's proposal f9). |
| mark | The currency's symbol or code before or after the number as the locale writes a sum (`$` before in en-US, `kr` after in nb-NO), muted-foreground, never selected. |

## Options

- `value`, `defaultValue`, `onValueChange`: whole minor units, or null (for none, or for text that does not read).
- `currency`, `exponent` (the currency's own when left out), `display` (`symbol`, `narrowSymbol`, `code`, `none`), `locale`.
- `min`, `max`, `step`: in minor units; `step` is one whole unit by default.
- number-field's `stepper`, `scrub`, `size`, `placeholder`, `required`, `bare`, `disabled`, `readOnly` and issues.

## Words

number-field's words under its message ids; `under`, `over` and `use` are said with the bound in its
currency ("Enter $500.00 or less"), and `places` with the currency's decimals ("Enter at most 2
decimals").

## In cells

parts/number-field's control in cells, one row at every size, the stepper a column each at its end
and `Use {bound}` on Enter at the issue mark. The currency's mark is its prefix or suffix where the
locale puts it, a column from the number, in `muted-foreground`; a negative sum takes the minus
sign, a hyphen in ASCII. What is typed reads in the locale's marks (parts/money's cells): its
decimal mark, its group mark between groups of three, any space for a spaced group, a minus or a
hyphen. A sum finer than one minor unit is said with `numberField.places` (`numberField.whole`
without decimals), and a bound as money writes it (`Enter $500.00 or less`, `Use $500.00`)
(sokkel-tui's proposal c65).

## Where each renderer stands

- sokkel-ui: built, as NumberField with `places` set to the exponent.
- sokkel-egui, as of ff63c38: built. MoneyField: parts/number-field's NumberField in major units
  with places at the currency's exponent, its value, min, max and step in minor units (the step one
  whole unit by default), written and read in the locale's marks in tabular figures, the currency's
  mark its prefix or suffix where the locale puts it (display name drawn as symbol); a sum finer
  than one minor unit said with numberField.places (numberField.whole for a currency without
  decimals) and not taken; a bound said and offered as money writes it; stepper, scrub, size,
  placeholder, required, bare, enabled, read_only, hint, description, help, error and issues. Sums
  as money's (proposal f7). A phone shows its text keyboard: egui cannot ask for the decimal one
  (proposal f9). As of ff63c38 it takes reason and issues_below as parts/number-field does.
- sokkel-tui, as of d7c4a6c: built. As parts/number-field in cells (c43) in minor units (c65): the
  currency's mark the prefix or suffix where the locale puts it, in mark's paint, a column from the
  number; the minus sign, - in ASCII; what is typed read in the locale's marks; a sum finer than one
  minor unit said with numberField.places (numberField.whole for a currency without decimals) and a
  bound with its currency, from the number field's places and bound words. The locale as money's
  (c64).
- sokkel-gpui, as of e224d77: built.
