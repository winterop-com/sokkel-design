# Bar gauge

A dashboard panel that shows readings as bars against one scale from `min` to `max`. Each reading
has a row: its name, a track that is filled as far as the reading, and its figure. The bar and the
figure take the color that the thresholds give the reading (the load of workers, the failure rates
of jobs). `gradient` fades each bar in from the track, and `basic` fills it flat.

The part is in the frame of the dashboard panel ([parts/dashboard-panel](dashboard-panel.md)). It
draws no chart, so it has no export and no data view. The structured spec is
[`bar-gauge.json`](bar-gauge.json).

Sources: sokkel-ui `packages/charts/src/dashboard/BarGauge.tsx` (`BarGauge`, `GaugeBar`),
`dashboard/series.shared.ts` (`valueWriter`), `stats.ts` (`shareOn`), `ChartFrame.tsx`, and core
`dashboard/thresholds.ts` (`thresholdColor`, `tokenVar`) and `dashboard/DashboardGrid.shared.ts`
(`SPAN`).

## Anatomy

| Piece | What it is |
|---|---|
| frame | The frame of parts/dashboard-panel, which spans `span` (`third` by default). Its body is as tall as the rows |
| list | The rows, 6 apart, 4 over and under |
| row | Three columns 8 apart at `text.xs`: the name (at most 96), the track, the figure |
| name | The code face, `muted-foreground`, cut short |
| track | A meter 16 tall on `muted`, corners 0.4 of the radius, named by the reading |
| bar | Its length is the share of the reading on the scale from `min` to `max`. `basic` is flat in the row's color. `gradient` goes from that color at 30 percent to the full color |
| figure | At least 40 wide, right-aligned, in the code face at 450, with tabular figures, in the row's color. If there is no reading, it is the dash |

## Options

`bars` (`{ name, value }`), `min` (0), `max` (100), `thresholds`, `color` (`chart-2`), `unit`,
`decimals`, `format`, `mode` (`gradient`, `basic`), `span`, and the frame's own (`frame` in the JSON): `title`,
`subtitle`, `info`, `actions`, `menu`, `loading`, `empty`, `error` with `technical` and `onRetry`,
`stale`, `fullscreen`, `expanded` with `onExpandedChange`, `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | the name `muted-foreground`, the track `muted`, the bar and the figure in the row's color (`chart-2` by default) |
| noData | the dash for the figure, in the first step's color; an empty track |

The row's color is the app's token at run time. The paints show the default, `chart-2`.

## Keyboard

None of its own. The keys are those of the frame (parts/dashboard-panel).

## Words

None of its own. The words are those of the frame.

## In cells

Each reading is one row, with no blank rows between them (C36, 7). The name is in
`muted-foreground`, cut at 11 columns, and a column follows it. The track is in the track paint of
the meter. The bar is in the left blocks of `bar-levels`, in the step color of the reading. The
figure is after it in that color, at least 5 columns wide.

`gradient` and `basic` both draw flat, because a cell does not mix (principle 20). If there is no
figure, the row shows the missing glyph over an empty track.

## Where the renderers differ from the spec today

See `renderers` and `drift` in [`bar-gauge.json`](bar-gauge.json).
