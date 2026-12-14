# Money

A sum of money given in whole minor units of its currency, written in the locale with the currency's
decimals and its symbol or code, a negative sum with the minus sign (U+2212), in tabular figures on
one line, so a column of sums lines up: a stat's value, a table's cell, a row's aside. With `was`,
the sum it replaces stands before it struck through, as a price lowered from 90 to 72. The structured
spec is [`money.json`](money.json).

Sources: sokkel-ui `packages/core/src/components/Money.tsx`, `packages/core/src/lib/money.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| sum | The sum as the locale writes it with the currency: `$72.50` and `−$15.00` in en-US, `72,50 kr` in nb-NO, `¥1,250`; tabular figures, never broken across lines, in the ink and text of what holds it. |
| former | With `was`: the sum it replaces, before the sum and 6 apart, struck through in muted-foreground; the sum after it is then in foreground, even in a muted aside. A screen reader hears `words.was` instead of the two figures. |

## Options

- `value`: The sum in whole minor units (7250 is 72.50 NOK).
- `currency`: An ISO 4217 code.
- `was`: The sum this one replaces, in the same minor units.
- `exponent`: The digits after the decimal mark; the currency's own from ISO 4217 when left out (2 for NOK, 0 for JPY, 3 for KWD).
- `display` (`symbol`, `narrowSymbol`, `code`, `name`, `none`; `symbol` by default): How the currency is named.
- `sign` (`auto`, `always`, `exceptZero`; `auto` by default): When the sum carries a sign; `always` writes a change, `+$4.00`.
- `trim`: A whole sum without its decimals, `50 kr` rather than `50,00 kr`.
- `locale`: The locale; the app's when left out.

## Words

- `was` (`money.was`): "Was {was}, now {now}": "Was $90.00, now $72.00".

## Where each renderer stands

- sokkel-ui: built (preview). The sums are written by `formatMoney` in `lib/money` on `Intl.NumberFormat`.
- sokkel-egui, sokkel-tui: not built yet.
