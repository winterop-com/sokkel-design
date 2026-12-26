# Gauge panel

A dashboard panel of one reading on a dial from `min` to `max`. A thick arc fills to the reading, in
the color of the threshold step that the reading reaches. The colors of the steps are a thin band outside
the arc. The figure is in the middle, in the step's color, with an optional word under it.

The panel is in the dashboard panel's frame ([parts/dashboard-panel](dashboard-panel.md)) and draws
[parts/chart](chart.md)'s `gauge` kind. This page also specifies the kind's other dial shapes (`ring`,
`half`, `bands`, `needle`), for a chart of kind `gauge`. The structured spec is
[`gauge-panel.json`](gauge-panel.json).

Sources: sokkel-ui `packages/charts/src/dashboard/GaugePanel.tsx` (`GaugePanel`),
`kinds/gauge.ts` (`dial`, `GEOMETRY`, `PLACES`, `dialSplits`, `gaugeFigure`),
`dashboard/series.shared.ts` (`panelFormat`, `PANEL_CHART_WORDS`), `theme.ts`, `look.shared.ts`,
`ChartFrame.tsx`, and core `dashboard/thresholds.ts` and `dashboard/DashboardGrid.shared.ts`
(`SPAN`).

## Where a check reads each value

ECharts takes no classes. Thus a check reads the values from these places:

- The dial's lengths, angles and places are the literals in `kinds/gauge.ts` (`GEOMETRY`, `PLACES`, the
  series' `axisLine`, `progress`, `pointer`, `splitLine`, `axisTick` and `axisLabel`).
- Its colors are the chart look's fields that it names (`look.grid`, `look.muted`, the tone).
- The body's height is `GaugePanel`'s `bodyClassName` (`h-32 max-md:h-28`).

## Anatomy

| Piece | What it is |
|---|---|
| frame | parts/dashboard-panel's, spanning `span` (`sixth` by default). When the grid is narrower than 672, every span below `full` takes half the row. No data view |
| dial | 128 tall (112 below md); an arc from 215 degrees round to -35, its center 60 percent down the box. Radii are shares of half the box's shorter side |
| band | The thresholds, 3 wide, radius 98 percent, each step in its color. Without thresholds, it is one band in `color` |
| track | The arc, 14 wide, radius 88 percent, in the chart's grid color (`border` 65 percent into `card`) |
| progress | The arc filled from `min` to the reading in its step's color |
| figure | `chart-stat-size` (`chart-stat-size-small` when small) at the semibold weight, in the step's color, 2 percent of the radius under the center. If there is no reading, it is the dash |
| label | `label` under it at 46 percent of the radius, `chart-text-size`, `muted-foreground` |

## Dial shapes

`dial` on a chart of kind `gauge` (`GaugePanel` draws `arc`):

| Shape | What it draws |
|---|---|
| `arc` | The open arc above |
| `ring` | A full circle from the top, clockwise, centered. The figure is on the center (8 percent over it with a label), and the label is at 30 percent |
| `half` | A half circle from 180 to 0 degrees, centered 92 percent down, radii 176 and 160 percent, the arc 12 wide. It is for a row of stat tiles |
| `bands` | The colors of the steps are the thick arc itself. Inside it is a triangle 16 percent of the radius long and 14 wide, its tip 58 percent out. The triangle points at the reading, in the reading's color |
| `needle` | The steps are the thin band at 88 percent. There are ticks at round splits (10 long, 2 wide, `muted-foreground`), with four minor ticks between (5 long, 1 wide, `faint`). The figure of each split is 20 inside in `chart-text-size-small`. The needle is 66 percent long and 5 wide in `foreground`, over an anchor 12 across in `card` edged 2 in `foreground`. The figure is at 58 percent and the label at 84 |

## Options

`value`, `min` (0), `max` (100), `thresholds`, `color` (`chart-2`), `unit`, `decimals`,
`format`, `label`, `span`, `bodyClassName`, and the frame's own (`frame` in the JSON): `title`, `info`, `actions`,
`menu`, `loading`, `error` with `technical` and `onRetry`, `stale`, `file`, `fullscreen`,
`expanded` with `onExpandedChange`, `words`. A chart of kind `gauge` reads `dial` and `small` too.

## States and tokens

| State | Paint |
|---|---|
| rest | the track in the chart's grid color, the progress and the figure in the step's color (`chart-2` by default), the label `muted-foreground` |
| noData | the dash in the first step's color, the arc empty |

The reading's color is the app's token at run time, as in a stat tile (parts/stat-panel). The
paints show the default, `chart-2`.

## Keyboard

None of its own; the frame's (parts/dashboard-panel).

## Words

`chart` Gauge (`panelChart.gauge`): the chart's name where the title is not text.

## In cells

There is no dial: an arc a few dots wide has no room for its figure at a panel's size (C36, 6). From the
top, the panel has these pieces:

- the figure in the statistic role in its step's color, with its unit
- the label in `muted-foreground`
- a blank row
- the stat tile's meter: its track of `rule-heavy` filled to the figure, the steps as a row of `rule`,
  and the scale's ends.

If the body has no room for all of them, the blank row is left out first, then the label, the band and the
ends. If there is no figure, the missing glyph is over an empty track.

## Where the renderers differ from the spec today

See `renderers` and `drift` in [`gauge-panel.json`](gauge-panel.json).
