# Line items

Lines of money with their total, as a bill or a receipt lists them. The structured spec is
[`line-items.json`](line-items.json).

Sources: sokkel-ui `packages/core/src/components/LineItems.tsx`, `lib/money.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| list | Two columns: the labels take the room, the sums are as wide as the widest; 6 between lines, 16 across; text.sm. |
| label | A line's label, wrapping, its detail under it in text.help and muted-foreground. |
| amount | The sum as [money](money.md) writes it, at the column's end in tabular figures on one line; a negative sum (a credit, a discount) in good-ink with the minus sign. |
| total | After a rule in border (4 more above than between lines, 10 below): `words.total` or `totalLabel`, and the total, the lines' sum unless given, both at 600. |
| note | A line under the list, 6 below it, text.help in muted-foreground: what the total holds. |

## Options

- `items`: `{ id?, label, detail?, amount }`, amounts in whole minor units.
- `currency`, `exponent`, `display`, `locale`, as money's.
- `total`: the lines' sum when left out; `null` draws no total. `totalLabel`, `note`, `label`.

## Words

- `total` (`lineItems.total`): "Total".

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
