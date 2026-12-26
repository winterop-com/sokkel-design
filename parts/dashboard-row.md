# Dashboard row

A group of a dashboard's panels under a heading, such as Overview or Latency, that can be collapsed.
The head has a toggle, a rule that goes to the end, and the app's actions. The toggle is a chevron,
the title and, while the row is collapsed, how many panels it has. Under the head, the panels are in
a grid of their own (parts/dashboard-grid), dense unless the app sets it otherwise. The structured
spec is [`dashboard-row.json`](dashboard-row.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/DashboardRow.tsx` (`DashboardRow`,
`DashboardRowWords`), `DashboardRow.shared.ts` (`DASHBOARD_ROW_WORDS`), `ui/collapsible.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| row | The head over the grid, 6 apart |
| head | 28 tall, 8 between the toggle, the rule and the actions |
| toggle | A button: chevron, title and count 4 apart, 6 padding at its end, `radius-md`, `text.sm` at 450 |
| chevron | 16, `muted-foreground`. It points down while open. While collapsed, it is turned a quarter to point at the title |
| title | Cut at the end |
| count | While collapsed: `words.panels`, 4 after the title, `text.xs` at 400, `muted-foreground` |
| rule | 1 tall in `border`, across the room that is left |
| actions | The app's controls at the head's end |
| grid | parts/dashboard-grid, dense by default. It is gone while collapsed |

## Options

`title`, `count`, `open` (with `defaultOpen`, true, and `onOpenChange`), `dense` (true by default),
`actions`, `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | open: the head over the grid |
| hover | the toggle's ink `foreground` |
| focus (keyboard) | the toggle: the focus outline in `ring`, `focus-ring-width`, no offset |
| collapsed | the grid is gone, the chevron is turned, the count shows |

## Keyboard

- Tab reaches the toggle, the actions, then the panels while the row is open.
- Enter or Space on the toggle opens or collapses the row.

## In cells

This contract has no cells note for the part yet. sokkel-tui draws it as its proposal c122 gives.

## Words

`panels` 1 panel, 3 panels (`dashboardRow.panels`, whose ICU message names its count `n`).

## Where sokkel-egui differs today

Built as of 4f501a1: `DashboardRow`. The chevron turns at once, with no turning motion. See
`renderers` in [`dashboard-row.json`](dashboard-row.json).

## Where sokkel-tui differs today

Built as of 61a05d1: read in cells as its proposal c122 gives. See `renderers` in
[`dashboard-row.json`](dashboard-row.json).
