# Bar gauge

A dashboard panel of readings as bars against one scale from `min` to `max`, a row a reading: its
name, a track filled as far as the reading, and its figure. The bar and the figure take the color
the thresholds give the reading (workers' load, jobs' failure rates). `gradient` fades each bar in
from the track; `basic` fills it flat. It stands in the dashboard panel's frame
([parts/dashboard-panel](dashboard-panel.md)) and draws no chart, so it has no export and no data
view. The structured spec is [`bar-gauge.json`](bar-gauge.json).

Sources: sokkel-ui `packages/charts/src/dashboard/BarGauge.tsx` (`BarGauge`, `GaugeBar`),
`dashboard/series.shared.ts` (`valueWriter`), `stats.ts` (`shareOn`), `ChartFrame.tsx`, and core
`dashboard/thresholds.ts` (`thresholdColor`, `tokenVar`) and `dashboard/DashboardGrid.shared.ts`
(`SPAN`).

## Anatomy

| Piece | What it is |
|---|---|
| frame | parts/dashboard-panel's, spanning `span` (`third` by default), its body as tall as the rows |
| list | The rows, 6 apart, 4 over and under |
| row | Three columns 8 apart at `text.xs`: the name (at most 96), the track, the figure |
| name | The code face, `muted-foreground`, cut short |
| track | A meter 16 tall on `muted`, corners 0.4 of the radius, named by the reading |
| bar | As far as the reading's share of `min` to `max`; `basic` flat in the row's color, `gradient` from it at 30 percent to it |
| figure | At least 40 wide, right-aligned, the code face at 450, tabular, in the row's color; the dash for no reading |

## Options

`bars` (`{ name, value }`), `min` (0), `max` (100), `thresholds`, `color` (`chart-2`), `unit`,
`decimals`, `format`, `mode` (`gradient`, `basic`), `span`, and the frame's own: `title`,
`subtitle`, `info`, `actions`, `menu`, `loading`, `empty`, `error` with `technical` and `onRetry`,
`stale`, `fullscreen`, `expanded` with `onExpandedChange`, `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | the name `muted-foreground`, the track `muted`, the bar and the figure in the row's color (`chart-2` by default) |
| noData | the dash for the figure, in the first step's color; an empty track |

The row's color is the app's token at run time; the paints show the default, `chart-2`.

## Keyboard

None of its own; the frame's (parts/dashboard-panel).

## Words

None of its own; the frame's.

## In cells

A row a reading, no blank rows between (C36, 7): the name in `muted-foreground` cut at 11 columns, a
column, the track in the meter's track paint, the bar in `bar-levels`' left blocks in the reading's
step color, then the figure in that color, 5 columns at least. `gradient` and `basic` both draw
flat, since a cell does not mix (principle 20). No figure is the missing glyph over an empty track.

## Where the renderers differ from the spec today

See `renderers` and `drift` in [`bar-gauge.json`](bar-gauge.json).
