# Time series panel

A dashboard panel that shows values over time. It can draw:

- lines alone, or over a fading or solid area, side by side or stacked, or in steps
- a dashed series as a reference
- the steps of a threshold scale, as dashed lines across in their colors with their figures
- a legend under the chart, as a row or as a table of each series' min, max, mean and current value.

It is in the frame of the dashboard panel ([parts/dashboard-panel](dashboard-panel.md)), and draws
the `area`, `line` or `step` kind of [parts/chart](chart.md). `ThresholdLegend` is the key of a
threshold scale, beside it. The structured spec is
[`time-series-panel.json`](time-series-panel.json).

Sources: sokkel-ui `packages/charts/src/dashboard/TimeSeriesPanel.tsx` (`TimeSeriesPanel`,
`SeriesFill`), `dashboard/series.ts` (`PanelSeries`, `PanelWords`, `seriesSpec`, `legendItems`),
`kinds/axes.ts` (`stepMarks`, `fading`), `kinds/categories.ts`, `ChartFrame.tsx`, `ChartLegend.tsx`,
and core `dashboard/ThresholdLegend.tsx` (`ThresholdLegend`, `thresholdBands`, `ThresholdWords`),
`dashboard/thresholds.ts` (`Threshold`, `thresholdColor`, `formatValue`) and
`dashboard/DashboardGrid.tsx` (`SPAN`).

## Where a check reads each value

A check reads each value here:

- The chart's height is the default `bodyClassName` (`h-48`) in `TimeSeriesPanel.tsx`.
- The fills, the dashed widths and the threshold lines are literals in `kinds/categories.ts` and
  `kinds/axes.ts`.
- The sizes and paints of `ThresholdLegend` are the classes that it draws, also on the server. Its
  words are its private `WORDS`.

## Anatomy

| Piece | What it is |
|---|---|
| frame | The frame of parts/dashboard-panel, which spans `span` of the grid's columns (`half` by default). Its `file` (the export as SVG or PNG) and `fullscreen` are for the web. A renderer that writes no files leaves the export to the app. The window belongs to the app, so the app decides whether the window of an expanded panel takes the screen (sokkel-egui's proposal f77) |
| chart | 192 tall by default; `area`, `line` with `fill: 'none'`, `step` with `step` |
| series | A line over an area that fades from 40 to 4 percent (`gradient`), over an area at 15 percent (`solid`), or alone. Stacked, solid is at 55 |
| reference | A `dashed` series: a dashed line 1.25 wide, with no area |
| lone point | A figure with a null or the edge on both sides. It is a dot, as `lonePoint` in [parts/chart](chart.md), so a series with one figure still shows |
| threshold line | Each threshold after the first: a dashed line 1 wide across at its value, in its color, with its figure at the end |
| legend | `list` (parts/chart's entries), `table` (`legendStats`: min, max, avg, current) or `none` |
| threshold legend | A list or a bar, in `text.xs`, with a title at 450. The list has swatches of 12, rounded `radius-mini` with a 1 wide `foreground/15` inset ring, 16 apart. The bar is one strip 8 tall, with bands 1 apart and values under the joins. No data is a hatched `muted` swatch |

## Options

`x`, `series` (`{ name, values, color?, stack?, dashed? }`), `fill` (`none`, `gradient`, `solid`),
`stacked`, `step`, `thresholds`, `unit`, `decimals`, `format`, `min`, `max`, `labelEvery`, `legend`
(`list`, `table`, `none`), `legendStats`, `span` (`sixth`, `quarter`, `third`, `half`, `two-thirds`,
`full`), and the frame's own (`frame` in the JSON, see parts/dashboard-panel).

`decimals` is the number of places that each figure is written with. The value axis never ticks
closer than one step of the last place, with or without `format`, as `minStep` in
[parts/chart](chart.md). That step is 1 for 0 places, so a panel of counts ticks at whole figures.

The first and the last label of the axis are fully inside the chart, also with `labelEvery`. A
renderer moves such a label in, or makes the plot smaller.

`ThresholdLegend`: `layout` (`list`, `bar`), `labels`, `title`, `unit`, `decimals`, `format`,
`noData`. In the JSON, `layout` is `thresholdLayout` and `labels` is `thresholdLabels`.

## Words

`category` Category, `series` Series, `value` Value (the data view's heads). `ThresholdLegend`:
`below` Below {value}, `range` {from} to {to}, `atLeast` {value} and up, `noData` No data.

## Where the renderers differ from the spec today

- **sokkel-egui:** as of d355ad9, built. TimeSeriesPanel is in the chart frame.
  - The frame has title, subtitle, info, actions, figure, stale, the failed state with its technical
    details and Retry, empty and loading. It has the data view (data, default_data, and view, which
    the app keeps).
  - The panel draws lines over gradient or solid fills, step, stacking, dashed references, min and
    max, thresholds and a target.
  - The legend is ChartLegend, a table whose names hide and emphasize their series, or none.
    ThresholdLegend is in the core.
  - file and fullscreen are the app's, as the frame's options allow (proposal f77).
- **decimals' least step:** every renderer has built it. As of 5cfbc94 (its PR 1158), sokkel-ui has
  it. As of d355ad9 (its PR 142, `TimeSeriesPanel::decimals` through `min_step_of`), sokkel-egui has
  it. As of e0a6987 (its PR 130), sokkel-tui has it. A panel of counts with `decimals` 0 ticks at
  whole figures.
- **sokkel-tui:** built as of e0a6987. It draws lines in braille, the area of one series in blocks,
  stacked and stepped series, and dashed references. The legend is a row or a table, as the cells
  notes here say.

## Marks

`marks` draws lines across at values, such as a target or a limit, beside the thresholds. Each line
is dashed, 1 wide, in its color token (`muted-foreground` by default). Its label and its value,
written short, are at its end, above it. The value axis reaches each mark, also where the figures do
not (`ChartSpec` `targets`, `ChartTarget`, in `kinds/axes.ts`). sokkel-egui's mark (b7e1763) draws
the same.
