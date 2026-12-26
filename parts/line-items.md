# Line items

Lines of money with their total, as a bill or a receipt lists them. The structured spec is
[`line-items.json`](line-items.json).

Sources: sokkel-ui `packages/core/src/components/LineItems.tsx`, `lib/money.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| list | Two columns in text.sm. The labels take the room, and the sums' column is as wide as the widest sum. The lines are 6 apart, and the columns 16 apart. |
| label | A line's label, which wraps, in the ink of what holds it. Its detail is under it in text.help and muted-foreground. |
| amount | The sum as [money](money.md) writes it, on one line at the column's end, in tabular figures. It is in the ink of what holds it. A negative sum (a credit, a discount) is in good-ink with the minus sign. |
| total | After a rule in border (4 more above than between lines, 10 below): `words.total` or `totalLabel`, and the total. The total is the sum of the lines unless the app gives it. Both are at 500 in the ink of what holds them. |
| note | A line under the list, 6 below it, in text.help and muted-foreground. It says what the total holds. |

## Options

- `items`: `{ id?, label, detail?, amount }`, with the amounts in whole minor units.
- `currency`, `exponent`, `display`, `locale`, as in money.
- `total`: the sum of the lines when it is left out. `null` draws no total. `totalLabel`, `note`,
  `label`.

## Words

- `total` (`lineItems.total`): "Total".

## In cells

There are two columns. The sums' column is at the end of the list, as wide as the widest sum
written, which includes the total. Each sum is against the end of the column, so the sums line up at
their last digit. The labels are in the rest, 2 columns before it. A label wraps in its column. The
detail of a line goes under it, in the help role and `muted-foreground`.

A sum never wraps. If the sums' column would leave the labels under a third of the width, it is cut
to leave them a third. A longer sum is then cut at its end. The 6 px between lines is no row.

Before the total, there is a rule row across the whole width in `border`, with no blank row above or
under it. Then come the total's name and the total, in bold. Their 500 is `text.sm` at the semibold
weight. It is not a role of its own, and in a cell the head and label roles would draw it alike. The
note wraps under the total in the help role. The sum of a credit is in `good-ink` with the minus
sign (sokkel-tui's proposal c67).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of ed5558c: built. LineItems draws two columns in the body text.
  - The sums' column is as wide as the widest sum. The labels wrap in the room that it leaves, 16
    across. A detail is under its label in the help text and muted-foreground.
  - The lines are 6 apart, and a credit is in good-ink with the minus sign.
  - A rule in border is 10 under the last line, and the total is after it at 500, under its label
    (total_label, or words.total). The total is the lines' sum, the one given, or none with
    without_total. The note is 6 under them in the help text and muted-foreground.
  - label names the list for a screen reader. Each line is an item that says its label, detail and
    sum.
  - The sums are as money's (proposals f7 and f8).
- sokkel-tui, as of d7c4a6c: built. It is as its cells note reads it (c67). There are two columns.
  - The sums are against their end, in a column as wide as the widest. The labels and their details
    wrap 2 columns before it. A sum never wraps, but it is cut where the labels would have under a
    third.
  - The total is in bold after a rule row, and the note wraps under it.
  - A credit is in good-ink with the minus sign. The sums are as money writes them (c64).
- sokkel-gpui, as of e224d77: built.
