# Heatmap panel

A dashboard panel that shows a heatmap: a value for each pair of x and y categories, such as runs per
hour and duration. It is a grid of cells, and the figure of each cell shades it from the card toward the
color of a scale. The scale is beside the grid. It names one color token, shaded from the card to it, or
several tokens that it steps through. The panel is in the dashboard panel's frame
([parts/dashboard-panel](dashboard-panel.md)) and draws the `heatmap` kind of [parts/chart](chart.md).
The cells and the scale are specified here for a chart of that kind too.

The structured spec is [`heatmap-panel.json`](heatmap-panel.json).

Sources: sokkel-ui `packages/charts/src/dashboard/HeatmapPanel.tsx` (`HeatmapPanel`, `HeatCell`),
`kinds/categories.ts` (`heatmap`, `scaleColors`), `dashboard/series.shared.ts` (`heatmapRows`,
`PANEL_CHART_WORDS`), `dashboard/series.ts` (`usePanelFields`), `theme.ts`, `look.shared.ts`
(`ramp`), `ChartFrame.tsx`, and core `dashboard/DashboardGrid.shared.ts` (`SPAN`).

## Where a check reads each value

The cells' edge, the scale's sizes and the grid's room are literals in `kinds/categories.ts`
(`heatmap`'s `itemStyle`, `emphasis` and `visualMap`). The one-token scale is `look.ramp(scale, 7)`,
and its shares are the formula in `look.shared.ts`. The default scale and height of the panel are
`HeatmapPanel`'s defaults (`scale = 'warning'`, `bodyClassName = 'h-48'`).

## Anatomy

| Piece | What it is |
|---|---|
| frame | The frame of parts/dashboard-panel, with its data view. It spans `span` (`half` by default) |
| chart | 192 tall by default. It is the grid of parts/chart, with 44 at the end for the scale |
| cell | The figure of a pair: x along, y down (the first of y at the bottom, or at the top with `firstRow`). It has an edge 1 wide in `card`, and corners 0.4 of the radius. Its ground is the place of its figure from `min` (0) to the largest figure, between the colors of the scale |
| scale | With `showScale`: a bar 8 by 100 at the end, with low at the foot. The high figure is over it and the low figure is under it, 4 off, in `chart-text-size` and `muted-foreground` |
| tooltip | The tooltip of parts/chart: the category and the row (`08:00, 20-30s`), then `Value` and the figure, with no swatch |
| missing | A pair with no figure draws no cell |

The scale: one token is shaded from the card in seven steps. The token is mixed into `card` at 12, 27,
41, 56, 71, 85 and 100 percent (oklab). Several tokens are the first at 10 and 45 percent into `card`,
the first, then each one after it. The ground of a cell runs between them by its figure, as the
continuous visual map of ECharts does. Thus only the ends are resolved paints.

## Options

`x`, `y`, `firstRow` (`bottom`, `top`), `cells` (`[x, y, value]`; if one pair has several, they are
summed), `unit`, `decimals`, `format`, `scale` (`warning` by default), `labelEvery`, `showScale`
(on by default), `span` and `bodyClassName`.

It also has the options of the frame (`frame` in the JSON): `title`, `subtitle`, `figure`, `info`, `actions`, `menu`,
`loading`, `empty`, `error` with `technical` and `onRetry`, `stale`, `file`, `fullscreen`, `expanded`
with `onExpandedChange`, the data view's `data`, `defaultView`, `view` and `onViewChange`, and `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | the lowest level, `warning` 12 percent into `card`, with an edge in `card`. The figures of the scale are in `muted-foreground` |
| highest | the scale's last color, `warning` |
| hover | the cell's edge `foreground`, with the tooltip |

## Keyboard

None of its own. The frame has its keys (parts/dashboard-panel).

## Words

`chart` Heatmap (`panelChart.heatmap`) is the name of the chart where the title is not text. `category`
Category, `series` Series and `value` Value are the heads of the data view and the tooltip's measure.

## In cells

Each series is a row, with its name before it. Each category is a band of columns, a column apart where
the band is 3 or wider. The category axis is under it (C36, 8). A one-token scale draws its levels in
`shades`' four glyphs in that token, with the lightest as the lowest. A scale of several tokens draws the
first token's two mixes as `░` and `▒`, and each token after as a whole block.

`showScale` adds a row under the axis: the low figure, each level, the high figure. A missing cell is the
missing glyph. The status line shows the cell under the pointer (`08, Mon  12`).

## Where the renderers differ from the spec today

See `renderers` and `drift` in [`heatmap-panel.json`](heatmap-panel.json).
