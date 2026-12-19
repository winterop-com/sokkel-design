# Gauge panel

A dashboard panel of one reading on a dial from `min` to `max`. A thick arc fills to the reading in
the color of the threshold step it reaches, the steps' colors run as a thin band outside it, and
the figure is written in the middle in that color, with an optional word under it. It stands in the
dashboard panel's frame ([parts/dashboard-panel](dashboard-panel.md)) and draws
[parts/chart](chart.md)'s `gauge` kind. The kind's other dial shapes (`ring`, `half`, `bands`,
`needle`) are specified here too, for a chart of kind `gauge`. The structured spec is
[`gauge-panel.json`](gauge-panel.json).

Sources: sokkel-ui `packages/charts/src/dashboard/GaugePanel.tsx` (`GaugePanel`),
`kinds/gauge.ts` (`dial`, `GEOMETRY`, `PLACES`, `dialSplits`, `gaugeFigure`),
`dashboard/series.shared.ts` (`panelFormat`, `PANEL_CHART_WORDS`), `theme.ts`, `look.shared.ts`,
`ChartFrame.tsx`, and core `dashboard/thresholds.ts` and `dashboard/DashboardGrid.shared.ts`
(`SPAN`).

## Where a check reads each value

ECharts takes no classes, so the dial's lengths, angles and places are the literals in
`kinds/gauge.ts` (`GEOMETRY`, `PLACES`, the series' `axisLine`, `progress`, `pointer`,
`splitLine`, `axisTick` and `axisLabel`), its colors the chart look's fields it names (`look.grid`,
`look.muted`, the tone), and the body's height `GaugePanel`'s `bodyClassName` (`h-32 max-md:h-28`).

## Anatomy

| Piece | What it is |
|---|---|
| frame | parts/dashboard-panel's, spanning `span` (`sixth` by default); under a grid 672 wide every span short of `full` takes half the row. No data view |
| dial | 128 tall (112 below md); an arc from 215 degrees round to -35, its center 60 percent down the box; radii are shares of half the box's shorter side |
| band | The thresholds, 3 wide, radius 98 percent, each step in its color; one band in `color` without thresholds |
| track | The arc, 14 wide, radius 88 percent, in the chart's grid color (`border` 65 percent into `card`) |
| progress | The arc filled from `min` to the reading in its step's color |
| figure | `chart-stat-size` (`chart-stat-size-small` when small) at the semibold weight, in the step's color, 2 percent of the radius under the center; the dash for no reading |
| label | `label` under it at 46 percent of the radius, `chart-text-size`, `muted-foreground` |

## Dial shapes

`dial` on a chart of kind `gauge` (`GaugePanel` draws `arc`):

| Shape | What it draws |
|---|---|
| `arc` | The open arc above |
| `ring` | A full circle from the top, clockwise, centered; the figure on the center (8 percent over it with a label), the label at 30 percent |
| `half` | A half circle from 180 to 0 degrees, centered 92 percent down, radii 176 and 160 percent, the arc 12 wide; for a row of stat tiles |
| `bands` | The steps' colors as the thick arc itself; a triangle 16 percent of the radius long and 14 wide inside it, its tip 58 percent out, pointing at the reading in its color |
| `needle` | The steps as the thin band at 88 percent; ticks at round splits (10 long, 2 wide, `muted-foreground`), four minor ticks between (5 long, 1 wide, `faint`), each split's figure 20 inside in `chart-text-size-small`; a needle 66 percent long and 5 wide in `foreground` over an anchor 12 across in `card` edged 2 in `foreground`; the figure at 58 percent and the label at 84 |

## Options

`value`, `min` (0), `max` (100), `thresholds`, `color` (`chart-2`), `unit`, `decimals`,
`format`, `label`, `span`, `bodyClassName`, and the frame's own: `title`, `info`, `actions`,
`menu`, `loading`, `error` with `technical` and `onRetry`, `stale`, `file`, `fullscreen`,
`expanded` with `onExpandedChange`, `words`. A chart of kind `gauge` reads `dial` and `small` too.

## States and tokens

| State | Paint |
|---|---|
| rest | the track in the chart's grid color, the progress and the figure in the step's color (`chart-2` by default), the label `muted-foreground` |
| noData | the dash in the first step's color, the arc empty |

The reading's color is the app's token at run time, as a stat tile's is (parts/stat-panel); the
paints show the default, `chart-2`.

## Keyboard

None of its own; the frame's (parts/dashboard-panel).

## Words

`chart` Gauge (`panelChart.gauge`): the chart's name where the title is not text.

## In cells

No dial: an arc a few dots wide has no room for its figure at a panel's size (C36, 6). From the top:
the figure in the statistic role in its step's color with its unit, the label in
`muted-foreground`, a blank row, then the stat tile's meter: its track of `rule-heavy` filled to the
figure, the steps as a row of `rule`, the scale's ends. Where the body is short the blank row goes
first, then the label, the band and the ends. No figure is the missing glyph over an empty track.

## Where the renderers differ from the spec today

See `renderers` and `drift` in [`gauge-panel.json`](gauge-panel.json).
