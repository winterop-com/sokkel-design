# Dashboard grid

The grid that holds the panels of a dashboard. It has twelve columns, and each panel takes its span's
share of the grid's own width, never of the window's. Thus a dashboard beside a rail or in a side panel
uses the room that it has. Panels fill the grid in order, and a row ends where the next panel would pass
the twelfth column. Every panel in a row stretches to the tallest. A dashboard row
(parts/dashboard-row) and an arranged dashboard (parts/dashboard-arrange) put their panels in it.
The structured spec is [`dashboard-grid.json`](dashboard-grid.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/DashboardGrid.tsx` (`DashboardGrid`,
`PanelSpan`), `DashboardGrid.shared.ts` (`SPAN`).

## Anatomy

| Piece | What it is |
|---|---|
| grid | Twelve equal columns across the width that it is given. It is its own container |
| cell | The place of a panel: its span's columns at the grid's width, in order, stretched to the height of its row |

## Options

`dense` packs the panels 6 apart, not `density.section-gap` apart (16 regular, 12 compact). The span of
a panel is the panel's own option (parts/dashboard-panel's `span`).

## Widths

| The grid's own width | sixth | quarter | third | half | two-thirds | full |
|---|---|---|---|---|---|---|
| From 896 (wide) | 2 | 3 | 4 | 6 | 8 | 12 |
| From 672 (tablet-wide) | 4 | 6 | 12 | 12 | 12 | 12 |
| Below 672 (phone-wide) | 6 | 6 | 12 | 12 | 12 | 12 |

The breakpoints are Tailwind's container sizes, `@4xl` (56rem) and `@2xl` (42rem), read on the
grid. Thus stat tiles and gauges are two to a row on a phone.

## States and tokens

| State | Paint |
|---|---|
| rest | none of its own. The gap is `density.section-gap`, or 6 dense |

## Keyboard

- Tab reaches the controls of each panel in the grid's order, row by row. The grid itself never gets the focus.

## In cells

Twelve columns of the grid's own width, with panels a column apart. Between rows of panels there is a
blank row at regular and none at compact. The spans read the width in columns by the rule of index.json:
wide from 107 columns (896 px), tablet-wide from 80 (672 px). Until now, the cells note of
dashboard-panel read them as 122 columns (1024 px) and 76 (640 px). Those are not the widths that the
container queries of sokkel-ui use. The grid's own part now gives the widths.

## Words

None.

## Where sokkel-egui differs today

Built as of ec8e76b: `DashboardGrid` with `GridCells`. The spans are as named from 896, and a sixth is a
third from 672 (`PanelSpan::columns`). The gap is `section-gap`, or 6 dense, and each row is as tall as
its tallest panel. No difference is left.

## Where sokkel-tui differs today

Partial as of f668d06: `grid` places the panels by their spans, a column apart. Its rows are a blank row
apart at regular and none at compact. Left:

- **The spans' widths:** wide from 122 columns (1024 px) and tablet-wide from 76 (640 px), where
  the spec reads 107 (896 px) and 80 (672 px).
