# Money field

A sum of money that a user types in, kept in whole minor units of its currency. It is
[number-field](number-field.md) in minor units. The sum is written in the locale's marks, with the
currency's decimals and its symbol or code where the locale puts it. The field refuses a sum finer than
one minor unit, and gives a bound in its currency. The structured spec is
[`money-field.json`](money-field.json).

Sources: sokkel-ui `packages/core/src/components/MoneyField.tsx`, `NumberField.tsx`, `lib/money.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| field | number-field's field: label, description, help, issue mark. When bare, only the control. |
| control | number-field's frame, with its stepper. |
| input | The sum in major units, with exactly the currency's decimals and the locale's marks (`1,250.50` in en-US, `1 250,50` in nb-NO, `1,250` for JPY). It is in tabular figures, with the minus sign for a negative sum. On a phone, it uses the decimal keyboard while the currency has decimals, where the platform lets a renderer ask for one (sokkel-egui's proposal f9). |
| mark | The currency's symbol or code, before or after the number as the locale writes a sum (`$` before in en-US, `kr` after in nb-NO). It is muted-foreground and never selected. |

## Options

- `value`, `defaultValue`, `onValueChange`: whole minor units, or null (for none, or for text that does not read as a sum).
- `currency`, `exponent` (the currency's own when left out), `display` (`symbol`, `narrowSymbol`, `code`, `none`), `locale`.
- `min`, `max`, `step`: in minor units. `step` is one whole unit by default.
- number-field's `stepper`, `scrub`, `size`, `placeholder`, `required`, `bare`, `disabled`, `readOnly` and `issues`.

## Words

number-field's words under its message ids. `under`, `over` and `use` have the bound in its currency
("Enter $500.00 or less"), and `places` has the currency's decimals ("Enter at most 2 decimals").

## In cells

This is parts/number-field's control in cells, one row at every size. The stepper is a column each at its
end, and `Use {bound}` is on Enter at the issue mark. The currency's mark is its prefix or suffix where
the locale puts it, a column from the number, in `muted-foreground`. A negative sum has the minus sign, a
hyphen in ASCII.

The typed text reads in the locale's marks (parts/money's cells). These are its decimal mark, its group
mark between groups of three, any space for a spaced group, a minus or a hyphen. For a sum finer than
one minor unit, the issue is `numberField.places` (`numberField.whole` without decimals). A bound is
written as money writes it (`Enter $500.00 or less`, `Use $500.00`) (sokkel-tui's proposal c65).

## Where each renderer stands

- sokkel-ui: built, as NumberField with `places` set to the exponent.
- sokkel-egui, as of ff63c38: built. MoneyField is parts/number-field's NumberField in major units, with
  places at the currency's exponent.
  - Its value, min, max and step are in minor units (the step is one whole unit by default).
  - The value is written and read in the locale's marks in tabular figures. The currency's mark is its
    prefix or suffix where the locale puts it (display name is drawn as symbol).
  - For a sum finer than one minor unit, the issue is numberField.places (numberField.whole for a
    currency without decimals), and the sum is not accepted. A bound is shown and offered as money writes
    it.
  - It has stepper, scrub, size, placeholder, required, bare, enabled, read_only, hint, description,
    help, error and issues.
  - Sums are as money's (proposal f7). A phone shows its text keyboard, because egui cannot ask for the
    decimal one (proposal f9).
  - As of ff63c38, it has reason and issues_below as parts/number-field does.
- sokkel-tui, as of d7c4a6c: built. It follows parts/number-field in cells (c43), in minor units (c65).
  - The currency's mark is the prefix or suffix where the locale puts it, in mark's paint, a column from
    the number. The minus sign is - in ASCII.
  - The typed text is read in the locale's marks. For a sum finer than one minor unit, the issue is
    numberField.places (numberField.whole for a currency without decimals). A bound has its currency.
    Both come from the number field's places and bound words.
  - The locale is as money's (c64).
- sokkel-gpui, as of e224d77: built.
