# Dashboard row

A collapsible group of a dashboard's panels under a heading, such as Overview or Latency. The head
is a toggle (a chevron, the title and, while collapsed, how many panels the row holds), a rule
running to the end, and the app's actions. Under it the panels stand in a grid of their own
(parts/dashboard-grid), dense unless asked otherwise. The structured spec is
[`dashboard-row.json`](dashboard-row.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/DashboardRow.tsx` (`DashboardRow`,
`DashboardRowWords`), `DashboardRow.shared.ts` (`DASHBOARD_ROW_WORDS`), `ui/collapsible.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| row | The head over the grid, 6 apart |
| head | 28 tall, 8 between the toggle, the rule and the actions |
| toggle | A button: chevron, title and count 4 apart, 6 padding at its end, `radius-md`, `text.sm` at 450 |
| chevron | 16, `muted-foreground`; down while open, turned a quarter to point at the title while collapsed |
| title | Cut short at the end |
| count | While collapsed: `words.panels`, 4 after the title, `text.xs` at 400, `muted-foreground` |
| rule | 1 tall in `border`, filling the room |
| actions | The app's controls at the head's end |
| grid | parts/dashboard-grid, dense by default; gone while collapsed |

## Options

`title`, `count`, `open` (with `defaultOpen`, true, and `onOpenChange`), `dense` (true by default),
`actions`, `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | open: the head over the grid |
| hover | the toggle's ink `foreground` |
| focus (keyboard) | the toggle: the focus outline in `ring`, `focus-ring-width`, no offset |
| collapsed | the grid gone, the chevron turned, the count shown |

## Keyboard

- Tab reaches the toggle, the actions, then the panels while the row is open.
- Enter or Space on the toggle opens or collapses the row.

## In cells

No cells reading yet; it waits for sokkel-tui's proposal.

## Words

`panels` 1 panel, 3 panels (`dashboardRow.panels`, whose ICU message names its count `n`).

## Where sokkel-egui differs today

Built as of 4f501a1: `DashboardRow`; the chevron turns at once, with no turning motion. See
`renderers` in [`dashboard-row.json`](dashboard-row.json).

## Where sokkel-tui differs today

Built as of 61a05d1: read in cells as its proposal c122 says. See `renderers` in
[`dashboard-row.json`](dashboard-row.json).
