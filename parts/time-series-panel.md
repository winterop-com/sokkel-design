# Time series panel

A dashboard panel of values over time: lines over a fading or solid area or alone, side by side or
stacked, or in steps; a dashed series as a reference; a threshold scale's steps as dashed lines
across in their colors with their figures; and a legend under the chart as a row or a table of each
series' min, max, mean and current value. It stands in the dashboard panel's frame
([parts/dashboard-panel](dashboard-panel.md)) and draws [parts/chart](chart.md)'s `area`, `line` or
`step` kind. `ThresholdLegend` keys a threshold scale beside it. The structured spec is
[`time-series-panel.json`](time-series-panel.json).

Sources: sokkel-ui `packages/charts/src/dashboard/TimeSeriesPanel.tsx` (`TimeSeriesPanel`,
`SeriesFill`), `dashboard/series.ts` (`PanelSeries`, `PanelWords`, `seriesSpec`, `legendItems`),
`kinds/axes.ts` (`stepMarks`, `fading`), `kinds/categories.ts`, `ChartFrame.tsx`, `ChartLegend.tsx`,
and core `dashboard/ThresholdLegend.tsx` (`ThresholdLegend`, `thresholdBands`, `ThresholdWords`),
`dashboard/thresholds.ts` (`Threshold`, `thresholdColor`, `formatValue`) and
`dashboard/DashboardGrid.tsx` (`SPAN`).

## Where a check reads each value

The chart's height is the default `bodyClassName` (`h-48`) in `TimeSeriesPanel.tsx`; the fills,
the dashed widths and the threshold lines are literals in `kinds/categories.ts` and `kinds/axes.ts`;
`ThresholdLegend`'s sizes and paints are the classes it draws, on the server too; its words are its
private `WORDS`.

## Anatomy

| Piece | What it is |
|---|---|
| frame | parts/dashboard-panel's, spanning `span` of the grid's columns (`half` by default). Its `file` (the export as SVG or PNG) and `fullscreen` are the web's: a renderer that writes no files leaves exporting to the app, and whether an expanded panel's window takes the screen is the app's window's (sokkel-egui's proposal f77) |
| chart | 192 tall by default; `area`, `line` with `fill: 'none'`, `step` with `step` |
| series | A line over an area fading 40 to 4 percent (`gradient`), at 15 percent (`solid`), or none; stacked, solid at 55 |
| reference | A `dashed` series: a dashed line 1.25 wide, no area |
| threshold line | Each threshold after the first, dashed 1 wide across at its value, in its color, its figure at the end |
| legend | `list` (parts/chart's entries), `table` (`legendStats`: min, max, avg, current) or `none` |
| threshold legend | A list (12 swatches rounded `radius-mini` with a 1 wide `foreground/15` inset ring, 16 apart) or a bar (one strip 8 tall, bands 1 apart, values under the joins); `text.xs`; a title at 450; a hatched `muted` swatch for no data |

## Options

`x`, `series` (`{ name, values, color?, stack?, dashed? }`), `fill` (`none`, `gradient`, `solid`),
`stacked`, `step`, `thresholds`, `unit`, `decimals`, `format`, `min`, `max`, `labelEvery`, `legend`
(`list`, `table`, `none`), `legendStats`, `span` (`sixth`, `quarter`, `third`, `half`,
`two-thirds`, `full`), and the frame's own (parts/dashboard-panel). `ThresholdLegend`: `layout`
(`list`, `bar`), `labels`, `title`, `unit`, `decimals`, `format`, `noData`.

## Words

`category` Category, `series` Series, `value` Value (the data view's heads). `ThresholdLegend`:
`below` Below {value}, `range` {from} to {to}, `atLeast` {value} and up, `noData` No data.

## Where the renderers differ from the spec today

- **sokkel-egui:** as of d501ba6, partial. TimeSeriesPanel in the chart frame (title, subtitle,
  info, actions, empty, and loading: after 300 ms the chart dims to half under the sliding bar and
  takes no presses); lines over gradient or solid fills, step (each figure held flat until the next
  time), stacking, dashed references; min and max fixing the value axis, the figures past it cut
  off; thresholds, the scale's steps after the first dashed 1 wide with their figures at their ends;
  a mark as target(ChartTarget), its label and value at its end and the axis reaching it; the legend
  as ChartLegend (a press hides a series, hover or focus emphasizes it), a table with legend_table,
  or none. ThresholdLegend stands in the core (list or bar, labels, noData), drawn by the app beside
  the panel; the frame's menu comes from drawing the panel inside a PanelMenu. Not yet: the frame's
  figure, error with Retry and its technical details, and stale; the table legend's rows hide and
  emphasize nothing (proposal f76); file and fullscreen are the app's, as the frame's options allow
  (proposal f77).
  - **Legend table:** The table is the core DataTable, whose cells are drawn rather than laid out as
    widgets, so its rows show their figures and hide nothing; the list's entries hide and emphasize
    (proposal f76).
  - **Frame:** The panel takes title, subtitle, info, actions, empty and loading; its menu and
    window come from drawing it inside a PanelMenu (expandable). Not drawn: figure, error with Retry
    and technical, stale.
- **sokkel-tui:** built as of 64f4b19: lines in braille, one series' area in blocks, stacked and
  stepped series, dashed references, the legend as a row or a table, as the cells notes here say.

## Marks

`marks` draws lines across at values, such as a target or a limit, beside the thresholds: each
dashed, 1 wide, in its color token (`muted-foreground` by default), its label and value written
short at its end above it; the value axis reaches each where the figures do not (`ChartSpec`
`targets`, `ChartTarget`, in `kinds/axes.ts`). sokkel-egui's mark (b7e1763) draws the same.
