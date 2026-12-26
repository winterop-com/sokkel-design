# Description list

Facts about one thing as terms and values: a run's state and duration, a service's base address. A missing value is a quiet dash, never a blank.

The pairs have three layouts. Side by side, each term is in a column beside its value, and all pairs share the list's term column. Stacked, each term is over its value. In a row that wraps, the pairs make a strip of facts under a title. With columns 2, the side and stacked pairs are two to a row from md. Size sm fits a narrow inspector. The structured spec is [`description-list.json`](description-list.json).

Sources: sokkel-ui `packages/core/src/components/DescriptionList.tsx (DescriptionList, DescriptionListGroup)`.

## Anatomy

| Piece | What it is |
|---|---|
| list | The pairs: text.sm on 20 lines (sm: text.xs on 16), with the rows 8 apart (sm: 4). |
| term | A fact's term: text.xs in muted-foreground. Side by side, it is in the list's term column, as wide as termWidth. Beside its value (side by side and in a row), it is on the xs line (16), with its baseline on the value's. Thus the row keeps the list's line. |
| value | A fact's value in the list's text. It is in the code face where the fact says code, and in tabular figures where it says numeric. It wraps at any point where it must. A value that is not given is a dash in muted-foreground. |
| wide | A wide fact has the list's full width. Side by side, its value goes under its term. In a two-column stacked list, it spans both columns. |

## Options

- `items`: The facts, in order: { term, value, code?, numeric?, wide? }.
- `layout` (`side`, `stacked`, `row`; `side` by default): side: each term in a column beside its value. stacked: each term over its value. row: the pairs one after the other in a line that wraps.
- `columns` (`1` by default): Two sets the side and stacked pairs two to a row from md (breakpoint-md). Below md, they are one to a row.
- `termWidth` (`"96"` by default): How wide the term column is side by side: a CSS length, or auto. With auto, it is as wide as the longest term (at most 40 percent of the list), so every value starts at one line.
- `size` (`md`, `sm`; `md` by default): sm sets the values at text.xs with smaller gaps, for a narrow inspector.

## Sizes

- side: gap `12`. Between the term column and the values; sm 8. With columns 2, the two pairs are 24 apart from md (sm 16).
- stacked: gap `24`. Between the columns of a two-column list; sm 16. A term and its value are 2 apart.
- row: gap `20`. Between the pairs on a line, with 4 between lines (sm: 16 and 2). A term and its value are 6 apart.
- layout.rowGap: `8`. Between one row of pairs and the next (sm: 4).
- layout.termWidth: `96`. termWidth's default (6rem).
- layout.termMax: `0.4`. With termWidth auto, the term column is as wide as the longest term, but at most this share of the list.

## States and tokens

- rest: The facts as drawn.
- missing: A fact with no value: a dash in muted-foreground.
- term at rest: ink `muted-foreground`, text `text.xs`.
- value at rest: text `text.sm`.
- value at missing: ink `muted-foreground`.

## Keyboard

None of its own.

## Words

None: every word is the app's.

## Where each renderer stands

- sokkel-ui, as of ebd3130: built. Drawn from the spec. Side by side and in a row, a term beside its
  value is on the xs line (16) inside the value's 20, with their baselines lined up. Thus every such row,
  also the row of a code value, is 20 tall, the list's line.
- sokkel-egui, as of 7e9a022: built. Drawn from the spec, with `numeric` through a tabular helper (IBM
  Plex Sans's figures are already one width). A row with a code value is 20 tall, the list's line.
- sokkel-tui, as of 248f24e: built. It follows proposal c11, at `md` and `sm`: every line is one row, and
  columns 2 starts from 90 columns of the list's own width.
- sokkel-gpui, as of e224d77: built.
