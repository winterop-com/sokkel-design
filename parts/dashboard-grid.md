# Dashboard grid

The grid a dashboard's panels sit in. It has twelve columns, and each panel takes its span's share
of the grid's own width, never the window's, so a dashboard beside a rail or in a side panel lays
out for the room it has. Panels fill the grid in order, a row ending where the next panel would pass
the twelfth column, and every panel in a row stretches to the tallest. A dashboard row
(parts/dashboard-row) and an arranged dashboard (parts/dashboard-arrange) lay their panels in it.
The structured spec is [`dashboard-grid.json`](dashboard-grid.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/DashboardGrid.tsx` (`DashboardGrid`,
`PanelSpan`), `DashboardGrid.shared.ts` (`SPAN`).

## Anatomy

| Piece | What it is |
|---|---|
| grid | Twelve equal columns across the width it is given, its own container |
| cell | A panel's place: its span's columns at the grid's width, in order, stretched to its row's height |

## Options

`dense` packs the panels 6 apart in place of `density.section-gap` (16 regular, 12 compact). A
panel's span is its own option (parts/dashboard-panel's `span`).

## Widths

| The grid's own width | sixth | quarter | third | half | two-thirds | full |
|---|---|---|---|---|---|---|
| From 896 (wide) | 2 | 3 | 4 | 6 | 8 | 12 |
| From 672 (tablet-wide) | 4 | 6 | 12 | 12 | 12 | 12 |
| Below 672 (phone-wide) | 6 | 6 | 12 | 12 | 12 | 12 |

The breakpoints are Tailwind's container sizes, `@4xl` (56rem) and `@2xl` (42rem), read on the
grid, so stat tiles and gauges stand two to a row on a phone.

## States and tokens

| State | Paint |
|---|---|
| rest | none of its own: the gap is `density.section-gap`, or 6 dense |

## Keyboard

- Tab reaches each panel's controls in the grid's order, row by row; the grid takes no focus.

## In cells

Twelve columns of the grid's own width, panels a column apart, a blank row between rows of panels
at regular and none at compact. The spans read the width in columns by index.json's rule: wide from
107 columns (896 px), tablet-wide from 80 (672 px). Until now dashboard-panel's cells note read
them as 122 columns (1024 px) and 76 (640 px), which are not the widths sokkel-ui's container
queries use; the grid's own part now holds them.

## Words

None.

## Where sokkel-egui differs today

Built as of ec8e76b: `DashboardGrid` with `GridCells`, the spans as named from 896 and a sixth a
third from 672 (`PanelSpan::columns`), `section-gap` or 6 dense, each row as tall as its tallest
panel. No difference is left.

## Where sokkel-tui differs today

Partial as of f668d06: `grid` lays the panels by their spans, a column apart, rows a blank row
apart at regular and none at compact. Left:

- **The spans' widths:** wide from 122 columns (1024 px) and tablet-wide from 76 (640 px), where
  the spec reads 107 (896 px) and 80 (672 px).
