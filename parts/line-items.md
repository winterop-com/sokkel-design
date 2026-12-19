# Line items

Lines of money with their total, as a bill or a receipt lists them. The structured spec is
[`line-items.json`](line-items.json).

Sources: sokkel-ui `packages/core/src/components/LineItems.tsx`, `lib/money.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| list | Two columns: the labels take the room, the sums are as wide as the widest; 6 between lines, 16 across; text.sm. |
| label | A line's label, wrapping, in the ink of what holds it, its detail under it in text.help and muted-foreground. |
| amount | The sum as [money](money.md) writes it, at the column's end in tabular figures on one line; in the ink of what holds it, a negative sum (a credit, a discount) in good-ink with the minus sign. |
| total | After a rule in border (4 more above than between lines, 10 below): `words.total` or `totalLabel`, and the total, the lines' sum unless given, both at 500 in the ink of what holds it. |
| note | A line under the list, 6 below it, text.help in muted-foreground: what the total holds. |

## Options

- `items`: `{ id?, label, detail?, amount }`, amounts in whole minor units.
- `currency`, `exponent`, `display`, `locale`, as money's.
- `total`: the lines' sum when left out; `null` draws no total. `totalLabel`, `note`, `label`.

## Words

- `total` (`lineItems.total`): "Total".

## In cells

Two columns: the sums' column as wide as the widest sum written (the total's too) at the list's end,
each sum against its end so the sums line up at their last digit, the labels in the rest 2 columns
before it. A label wraps in its column and a line's detail goes under it, in the help role and
`muted-foreground`. A sum never wraps: where the sums' column would leave the labels under a third
of the width it is cut to leave them a third, and a longer sum is cut at its end. The 6 px between
lines is no row. The total: a rule row across the whole width in `border`, with no blank row above
or under it, then the total's name and the total, bold: its 500 is `text.sm` at the semibold weight,
no role of its own, and in a cell the head and label roles would draw it alike. The note wraps under
it in the help role. A credit's sum is in `good-ink` with the minus sign (sokkel-tui's proposal
c67).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of 586f905: partial. LineItems: two columns in the body text, the labels wrapping in
  the room the sums' column (as wide as the widest) leaves 16 across, a detail under a label in the
  help text and muted-foreground, lines 6 apart, a credit in good-ink with the minus sign; after a
  rule in border 10 under the last line, the total (the lines' sum, the one given, or none with
  without_total) under its label (total_label, or words.total) at 500; the note 6 under them in the
  help text and muted-foreground; a list named by label for a screen reader, each line an item
  saying its label, detail and sum. Sums as money's (proposals f7 and f8).
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c67): two columns, the sums against
  their end in a column as wide as the widest, the labels and their details wrapping 2 columns
  before it, a sum never wrapped but cut where the labels would have under a third; the total after
  a rule row, bold; the note wrapping under it; a credit in good-ink with the minus sign. Sums as
  money writes them (c64).

## Drift

- sokkel-egui, the lines' ink: the spec draws the labels, the sums and the total in the ink of what
  holds them, as money's sum; as of ec8e76b sokkel-egui draws them in `foreground` whatever ink the
  ui around them holds.
