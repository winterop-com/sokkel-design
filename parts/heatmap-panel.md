# Heatmap panel

A dashboard panel of a heatmap: a value for each pair of x and y categories, such as runs per hour
and duration, as a grid of cells each shaded by its figure from the card toward a scale's color,
with the scale beside the grid. The scale names one color token, shaded from the card to it, or
several, stepped through. It stands in the dashboard panel's frame
([parts/dashboard-panel](dashboard-panel.md)) and draws [parts/chart](chart.md)'s `heatmap` kind,
whose cells and scale are specified here for a chart of that kind too. The structured spec is
[`heatmap-panel.json`](heatmap-panel.json).

Sources: sokkel-ui `packages/charts/src/dashboard/HeatmapPanel.tsx` (`HeatmapPanel`, `HeatCell`),
`kinds/categories.ts` (`heatmap`, `scaleColors`), `dashboard/series.shared.ts` (`heatmapRows`,
`PANEL_CHART_WORDS`), `dashboard/series.ts` (`usePanelFields`), `theme.ts`, `look.shared.ts`
(`ramp`), `ChartFrame.tsx`, and core `dashboard/DashboardGrid.shared.ts` (`SPAN`).

## Where a check reads each value

The cells' edge, the scale's sizes and the grid's room are literals in `kinds/categories.ts`
(`heatmap`'s `itemStyle`, `emphasis` and `visualMap`); the one-token scale is `look.ramp(scale, 7)`
and its shares the formula in `look.shared.ts`; the panel's default scale and height are
`HeatmapPanel`'s defaults (`scale = 'warning'`, `bodyClassName = 'h-48'`).

## Anatomy

| Piece | What it is |
|---|---|
| frame | parts/dashboard-panel's, spanning `span` (`half` by default), with its data view |
| chart | 192 tall by default; parts/chart's grid, 44 at the end where the scale stands |
| cell | A pair's figure: x along, y down (the first of y at the bottom, or the top with `firstRow`); edged 1 in `card`, corners 0.4 of the radius; its ground its figure's place from `min` (0) to the largest figure between the scale's colors |
| scale | With `showScale`: a bar 8 by 100 at the end, low at the foot; the high figure over it and the low under it, 4 off, in `chart-text-size` and `muted-foreground` |
| tooltip | parts/chart's: the category and the row (`08:00, 20-30s`), then `Value` and the figure, no swatch |
| missing | A pair with no figure draws no cell |

The scale: one token is shaded from the card in seven steps, the token mixed into `card` at 12, 27,
41, 56, 71, 85 and 100 percent (oklab); several are the first at 10 and 45 percent into `card`, the
first, then each after it. A cell's ground runs between them by its figure, as ECharts' continuous
visual map does, so only its ends are resolved paints.

## Options

`x`, `y`, `firstRow` (`bottom`, `top`), `cells` (`[x, y, value]`; several for one pair are
summed), `unit`, `decimals`, `format`, `scale` (`warning` by default), `labelEvery`, `showScale`
(on by default), `span`, `bodyClassName`, and the frame's own: `title`, `subtitle`, `figure`,
`info`, `actions`, `menu`, `loading`, `empty`, `error` with `technical` and `onRetry`, `stale`,
`file`, `fullscreen`, `expanded` with `onExpandedChange`, the data view's `data`, `defaultView`,
`view` and `onViewChange`, `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | the lowest level, `warning` 12 percent into `card`, edged in `card`; the scale's figures `muted-foreground` |
| highest | the scale's last color, `warning` |
| hover | the cell's edge `foreground`, with the tooltip |

## Keyboard

None of its own; the frame's (parts/dashboard-panel).

## Words

`chart` Heatmap (`panelChart.heatmap`), the chart's name where the title is not text; `category`
Category, `series` Series and `value` Value, the data view's heads and the tooltip's measure.

## In cells

A row a series, its name before it; a band of columns a category, a column apart where the band is
3 or wider; the category axis under it (C36, 8). A one-token scale draws its levels in `shades`'
four glyphs in that token, lightest lowest; a scale of several tokens draws the first token's two
mixes as `░` and `▒` and each token after as a whole block. `showScale` adds a row under the axis:
the low figure, each level, the high figure. A missing cell is the missing glyph. The cell under the
pointer is said in the status line (`08, Mon  12`).

## Where the renderers differ from the spec today

See `renderers` and `drift` in [`heatmap-panel.json`](heatmap-panel.json).
