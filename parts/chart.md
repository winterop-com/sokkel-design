# Chart

The look that every chart kind shares. A chart takes rows, a `kind` that says how to draw them, and
the fields to read. It draws in the theme that it sits in:

- quiet axes
- grid lines across the value axis
- series in the categorical order of the theme
- a tooltip with the look of the popover
- dashed lines at the steps of a scale and at marked categories
- a legend beside it that hides and emphasizes series.

Bar, line and area add no pieces of their own to this spec, so their options are here. The dial of
the gauge is in [parts/gauge-panel](gauge-panel.md). The cells and the scale of the heatmap are in
[parts/heatmap-panel](heatmap-panel.md). The other kinds are in a list below, but they do not have a
spec of their own yet. The frame around a chart (title, menu, export, expand, data view, loading,
empty, failed) is [parts/dashboard-panel](dashboard-panel.md). The structured spec is
[`chart.json`](chart.json).

Sources: sokkel-ui `packages/charts/src/look.ts` (`readLook`, `SERIES_ORDER`, `tooltipMarkup`),
`theme.ts` (`chartTheme`), `Chart.tsx`, `ChartLegend.tsx`, `legend-table.tsx`, `kinds/spec.ts`
(`withStatuses`, `ChartWords`), `kinds/axes.ts` (`stepMarks`, `categoryMarks`), `kinds/index.ts`
(`KINDS`), core `lib/status.ts` (`STATUS_CSS`), and `docs/charts.md`.

## Where a check reads each value

ECharts takes no classes. Thus a renderer and a test read the look of the chart where sokkel-ui
writes it:

- **Colors ECharts draws:** `readLook` in `look.ts` names each token that it resolves
  (`muted: token('muted-foreground')`, `border: token('border')`, `grid: mix('var(--border)', 65)`,
  `popover: token('popover')`, `faint: token('faint')`). `chartTheme` in `theme.ts` says where each
  one is drawn (`axisLabel.color: look.muted`, `axisLine.lineStyle.color: look.border`,
  `splitLine.lineStyle.color: look.grid`).
- **Lengths ECharts draws:** literals in `theme.ts` (`grid` 4/10/10/4, `lineStyle.width: 1.5`,
  `symbolSize: 5` and `7`, `barMaxWidth: 28`, `legend.itemWidth: 10`, `itemGap: 14`, the pie's
  `borderWidth: 2`). The others are the size tokens that `readLook` reads (`chart-text-size`,
  `chart-text-size-small`, `chart-stat-size`, `chart-stat-size-small`).
- **The palette:** `SERIES_ORDER` in `look.ts`.
- **The tooltip:** the class string in `tooltipMarkup` (`look.shared.ts`). It is the popup's look, written out, because the charts package cannot import the classes of `lib/popup`. ECharts' own container is bare (transparent, no edge, no pad, no shadow) and sits on `layer-popover` (`theme.ts`), so the markup is the one box.
- **The legend:** the classes that `ChartLegend` draws, also on the server.

## Anatomy

| Piece | What it is |
|---|---|
| plot | Fills its box and has no ground of its own. The grid keeps 4 at the start and foot, and 10 at the end and top |
| axis line | The line of the category axis or the time axis, 1 wide in `border`. A value axis draws no line. There are no ticks |
| axis label | `chart-text-size`, `muted-foreground`. No label passes an end of the chart: a renderer moves the label in, or makes the plot smaller. A value axis hides labels that overlap. An axis name is in `chart-text-size-small` |
| grid line | Across at each value step, 1 wide, `border` 65 percent into `card` (oklab). The steps are never closer than `minStep` |
| series | A series takes its color from the spec's `colors`. Without one, it takes the next color of the `palette`, or of the theme's order: `chart-2`, `chart-3`, `chart-4`, `kind-teal`, `kind-pink`, `kind-green`, `kind-blue`, `chart-5`. A line is 1.5 wide, with points of 5 on hover. An area fades from 40 to 4 percent of `card`. Bars are at most 28 wide, with corners 0.4 of the radius. Points are 7 at 85 percent |
| reference | A dashed series, 1.25 wide, no area |
| lone point | A figure on a line with none before it and none after it, so there is nothing to join it to. It is a dot 5 across in the series' color. It always shows, in every kind that draws a line |
| step line | The steps of a scale after the first, dashed across in their color (`muted-foreground` by default). The figure is at the end in `chart-text-size-small` |
| mark line | A mark: a dashed line down at its category, with its label at the top |
| axis pointer | A dashed `muted-foreground` line, or a 14 percent shade behind bars |
| tooltip | The look of every popup: `popover`, a 1px `border-strong` edge, `radius-surface`, `elevation-pop`, on `layer-popover`, 10 by 6, `text.xs`. The category is at 450. Each row has a swatch of 10, the name in `muted-foreground`, and the figure in the code face at 450 |
| legend | A wrapping row of entries 4 apart, or a list table of min, max, avg and current |
| legend entry | A button 24 tall (as tall as a touch target below md), padded 6 across, `radius-md`, `text.xs` in `muted-foreground`. It has a swatch of 10, rounded `radius-mini` |
| missing | Left out of a tooltip. Where a figure is written, it is `—` |
| candleRise, candleFall | The mark of the candlestick. A body goes from open to close, 60 percent of the band and at most 14 wide, with an edge 1 wide. A wick 1 wide goes from low to high. A rise (which closes at or above its open) is in `good`, and a fall in `critical` |
| ohlcBar | `ohlc.style` `bars`: a line 1.5 wide from low to high. A tick goes left at the open and right at the close. Each tick is 30 percent of the band and at most 7 long |
| volumeRise, volumeFall | `ohlc.volume`: one bar for each category, in a panel under the candles that is a quarter of the height. Each bar is in its candle's color, 45 percent into `card` (oklab) |
| average | A moving average of the closes: a line 1.25 wide in its series color. It has no points, except a lone point |

## Options

`kind` (the 28 kinds that `KINDS` holds), `label`, `rows` and the fields that a kind reads (`fields` in the JSON), with `fieldNames`, `palette` (the theme's order by default), `colors` (a token for each name, `name/45` with an alpha), `statuses` (`true`: each run state in `status-<state>`; or an app's `StatusMap`), `steps`, `marks`, `targets`, `onPress`, `format` with `unit`, `minStep`, `hidden`, `hovered` and `words`.

`marks` are dashed lines down at categories. The linked kind and the candlestick draw each mark through every panel. Its one label is over the first panel, after the name of that panel, and it stays inside the chart. A mark that is not in view is not drawn.

`onPress` gives the category that the user presses, as `{ index, category }`. It is for the kinds that draw along categories. `index` is the place among all categories, also those that a zoom leaves out of view. A press counts anywhere in the plot. A drag that moves the part in view is not a press. The app keeps the category, and gives it back in `marks` to show it.

`targets` are dashed lines across at values, with their label and value at the end. The value axis reaches each one.

`minStep` is the least step between the ticks and the grid lines of the value axis. It is kept where charts share one scale. It is 1 for counts, so whole figures from 0 to 1 tick at 0 and 1, never at 0.2 and 0.4. In a two-axis chart, `axes.left` and `axes.right` each take their own, or the spec's where they set none. sokkel-ui sets ECharts' `minInterval`. Where charts share a scale, it sets the least step of `niceExtent` in `scales.ts`.

`hidden` and `hovered` are state. A renderer may keep them with the spec or beside it, as long as the frame or the app's legend keeps them. An emphasis that the legend answers may show a pass later (sokkel-egui's proposal f75).

In `words`, a word that the app gives has priority over the catalog's. A word that is still at its English default is read from the catalog (principle 24, f87).

The candlestick reads `ohlc` (`{ open, high, low, close, volume?, style? }`, `style` `candles` or `bars`) and `averages` (spans, `[5, 20]`). With the linked kind it also reads `zoom` (`[from, to]` in percent, or the first and last category in view). On the web, a finger that drags across the chart still scrolls the page. A native renderer gives a drag to one widget, so it gives this drag to the chart. It may draw the slider's handles as its own grips (f78).

## States and tokens

| State | Paint |
|---|---|
| hover | the axis pointer and the tooltip. A series is emphasized, and its points show. A legend entry is on `hover` in `foreground` |
| blurred | the other series: a line at 20 percent, an area at 4, a bar or point at 25. This includes the marks that a kind draws itself (the bars of a waterfall, the target tick of a bullet, OHLC bars). They are not at ECharts' 10 |
| focus (keyboard) | a legend entry: the focus outline in `ring`, drawn inside it |
| hidden | the series is not drawn. Its entry is at `disabled-opacity` (resolved as `legendItem`'s `faded.hidden`), with its label struck through and its swatch hollow. ECharts' own legend is in `faint` |

## Keyboard

- Tab moves between the legend's entries.
- Enter or Space hides or shows the series of an entry. Focus emphasizes that series.
- With `onPress`, Enter or Space on the chart presses the category that the arrow keys went to.

## Words

The words of the chart (`ChartWords`, private in `kinds/spec.ts`): `count` Count, `total` Total,
`rise` Rise, `fall` Fall, `change` Change, `low` Low, `lower` Lower quartile, `median` Median,
`upper` Upper quartile, `high` High, `outlier` Outlier, `ofFirst` of first, `target` Target,
`observed` Observed, `all` All, `to` to, `open` Open, `close` Close, `average` Average (the name of
a moving average before its span, `Average 5`). The words of the legend (`LegendWords`, private in
`ChartLegend.tsx`): `series` Series, `min` Min, `max` Max, `avg` Avg, `current` Current.

## Kinds

bar, line, area, donut, pie, heatmap, scatter, histogram, boxplot, waterfall, funnel, bullet, radar,
rose, gauge, rings, dual, treemap, sunburst, sankey, calendar, parallel, stream, step, range, fan,
linked, candlestick.

Each kind reads the look above. What each kind draws of its own is for later rounds
(open-questions.md), with these exceptions:

- bar, line and area, which draw nothing of their own (below)
- the gauge ([parts/gauge-panel](gauge-panel.md))
- the heatmap ([parts/heatmap-panel](heatmap-panel.md))
- the candlestick (below).

### Bar, line and area

This is the second stage of the chart family (open questions, the chart family, staged). These kinds
add no pieces of their own. They draw the `series`, axes, grid, step and mark lines, tooltip and
legend above. They read these options (`kinds/categories.ts` `bar`, `lines`):

- **`stack`** (`stacked`, `percent`) and **`stacks`**: bars and areas are on each other, or are
  shares of the total of each category. For shares, the value axis is 0 to 100 in quarters and the
  figures are in percent.
- **Bar:** `horizontal` draws the bars along, with the categories down the start from the top. `gap`
  is `tight` for the bars of a histogram, 6 percent of a band apart and up to 400 wide. Stacked bars
  are 24 percent apart. `baseline` draws a bar of zero as a line 1 tall. Each bar, or each stack, is
  rounded at its far end only (`markCorner`). An edge 1 wide in `card` divides stacked bars.
- **Line and area:** `fill` is `solid`, `gradient` or `none`. `solid` is the color at 15 percent
  over the card, 55 stacked. `gradient` fades from 40 to 4 percent, 55 to 30 stacked. `smooth` is an
  option too. `fit` fits the value axis to the figures. `dashed` is a reference, 1.25 wide, with no
  area.
- **All three:** `quiet` draws no value axis and no grid lines, and the categories are in the code
  face.

[parts/time-series-panel](time-series-panel.md) is the panel that draws `area`, `line` and `step`.
`BarPanel` waits for stage 4. In cells, `percent`, `stacks`, `gap`, `quiet`, `baseline`, `smooth`
and a line's `fit` have no reading yet. The specimens are Charts/Bars/Stacked and Quiet, and
Charts/Area/Stacked.

Some renderers paint the kinds themselves, from the numbers that ECharts uses to lay them out. Such
a renderer may do these things:

- It may draw a half dial smaller where its box is less than about twice as wide as it is tall. Thus
  the dial keeps within its sides (sokkel-egui's proposal f82).
- It may overlap the bands of a sankey by half a point, so that no hairline of the card shows
  between them (f83).
- It may place the dates of a time axis by time. It then writes the labels as the rows give them, as
  many as fit (f85).
- It may draw `smooth` as ECharts' smoothing or as a monotone cubic. A monotone cubic never passes
  above or below the figures that it joins (f86).

The names of a sunburst are not left out where they do not fit. A slice of 18 degrees or more is
named along its ring, as with ECharts' `minAngle`. The cells of a calendar stretch to the room, as
ECharts lays out the web's `cellSize` `['auto', 'auto']`.

### Candlestick

Prices or readings over time as open, high, low and close (`kinds/candlestick.ts`,
`kinds/legend-candles.ts`). Each category of `x` has one candle. Several rows of one category make
one candle (the first open, the last close, the highest high, the lowest low, the summed volume).

A rise closes at or above its open and takes `good`. A fall takes `critical`. These are the colors
of a waterfall's rises and falls. `colors` can name others for the words Rise and Fall. The value
axis fits the figures in view.

`ohlc.volume` adds a panel under the candles, a quarter of the height, on the same category axis.
The panel has its name over its axis. Its bars are in their candle's color, 45 percent into `card`.
`averages` draws one line for each span, named `Average 5`, in the palette's order. `zoom` adds the
zoom of the linked kind: a slider under the last panel, a drag or a pinch, which moves both panels.

The legend lists Rise, Fall and each average, and each entry hides its series. The tooltip writes
Open, High, Low and Close by `format` and the first `unit`. It also writes each average, and the
volume with the second `unit`.

## In cells

The cells note in `chart.json` gives the reading of each kind that a cell can hold. It comes from
sokkel-tui's proposals c4, c14 and c36 (open questions, C36):

- **Lines, areas and steps:** braille, as in the cells of parts/time-series-panel.
- **Bars up:** each category has a band of columns, with a fifth left between bands. Bars are at
  most 3 columns, in the eighths of `spark-levels` from the zero line. Grouped bars are a column
  apart, and stacked series share the bar.
- **Bars along:** the categories are at the start, right-aligned in `muted-foreground`, with the
  axis line down after them. Each bar has a row, in the left eighths of `bar-levels`. The value
  figures are under the plot, and `grid-dot` and the steps go down.
- **A part cell:** the part-block is over the ground beyond it. Where a bar starts inside a cell,
  the ground below is the ink of the block over the bar's color. In sixteen colors that cell is
  reverse video with the bar's index as ink, so the eighths stay. In ASCII, ends are whole cells.
- **Without color:** each series is a shade by its order (`shades`, darkest first), and so is its
  legend swatch. The first, `█`, keeps its eighths at a free end. The others end on whole cells.
- **Waterfall:** bars are at most 5 columns. Rises are `good`, falls `critical` and the total
  `chart-2`. `dashed-across` in `muted-foreground` joins them.
- **Gauge and heatmap:** as the cells of [parts/gauge-panel](gauge-panel.md) and
  [parts/heatmap-panel](heatmap-panel.md) say.
- **Donut and pie:** a bar of the slices in `bar-levels`. The donut's total is over it, and the
  legend with figures is under it.
- **Funnel:** each stage has a row: a centered bar of whole blocks, then its figure and its share of
  the first. Every stage is in `chart-2` or its own color.
- **The legend:** a hidden entry is in the faded ink of `legendItem`, with `swatch-hollow`.
- **Said in the status line:** the change and the total of a waterfall, the share of a slice, and a
  stage's share of the first. For a cell of a heatmap, see parts/heatmap-panel.
- **Scatter** (c98): each point is two by two braille dots on two value axes. In a shared cell, the
  later group is over the earlier one. The status line says the size of a point, and the size is not
  drawn.
- **Histogram** (c98): the bins are cut as `binsFor` cuts them. The bars go up, with one band for
  each bin, and each bar fills its band. Groups are side by side. The labels are the edges of the
  bins.
- **Box plot** (c98): the box is in the lightest shade (`:` in ASCII) and the median is
  `rule-heavy`. The whiskers are the box's `down`, capped by its tees, and outliers are
  `status-dot-hollow`. Along, the plot is the same on a row.
- **Bullet** (c99): the bands are shades, darkest first from the start of the scale. The figure is
  in `bar-levels`, and the target is the heavy box's `down` in `foreground`. Up, it is a strip of at
  most 5 columns.
- **Range, fan and stream** (c100): the band of a range is in the lightest shade. Its middle is a
  line through it on the panel's ground. The bands of a fan become deeper inward. The median is
  bridged from the history, and the truth is in `foreground`. A stream is stacked in eighths about
  the middle.
- **Dual, linked and candlestick** (c101): the figures of the end axis are after the plot, without a
  grid. A linked panel has its name in a row over it, and its own axis. A candle is one column, with
  its wick the box's `down` and its body in eighths. The volume is a panel of a quarter, in its
  candle's flat tone.
- **Zoom** (c101): the window of the linked kind and of the candlestick is a slider of two thumbs,
  in a row under the last panel. The axis is in `rule` and the window is `rule-heavy` in `primary`.
  - Each end is a `status-dot` in `ring`, and a Tab stop after the legend. The arrows move the end
    that has focus by a category. PageUp and PageDown move the whole window by its own width. Home
    and End move the end to the first or last category of the axis.
  - Where the terminal reports the pointer, a drag on an end, on the window or across a panel also
    works. Ctrl and the wheel also work there.
  - The status line says the window (`Mon to Fri`, `words.to`). The app keeps the window that the
    chart gives it.
  - The web's zoom answers only the pointer. In cells, the keys are the way to zoom.
- **Calendar:** a heatmap of days in the four glyphs of `shades`, in the token of `colors.value`
  (`chart-2`), with the week from Monday.
  - One month is a wall calendar of 34 columns, with the weeks down and the letters of the weekdays
    over seven columns. There, a day is four columns (its date in two, then two of its shade).
  - More months run their weeks across in seven rows, with the letters before them and the short
    names of the months over them. There, a day is two columns (one where the weeks do not all fit
    at two), and there are no lines between months.
  - A day with no figure is `missing`. The status line says the day under the pointer
    (`2026-03-04  runs 12`).
- **Left out:** radar, rose, rings, sunburst, treemap, sankey and parallel at a panel's size.

sokkel-ui's `BarGauge` is a dashboard panel that draws no chart. It is in
[parts/bar-gauge](bar-gauge.md).

## Where the renderers differ from the spec today

- **sokkel-ui:** it uses ECharts on its canvas renderer, and loads the parts of ECharts when an
  option first uses them. `useChartLook` resolves the colors from the theme to hex, and does this
  again when the theme changes. A server draws only the box.
- **sokkel-egui:** draws charts with its painter. Partial as of ec8e76b8; see `drift` in
  [`chart.json`](chart.json) for what is left.
  - It draws the look with the painter, and all 28 kinds as ChartKinds from rows. The kinds are bar,
    line, area, pie, donut, heatmap, scatter, histogram, boxplot, waterfall, funnel, bullet, step,
    range, fan, stream, dual, linked, candlestick, radar, rose, gauge, rings, treemap, sunburst,
    sankey, calendar and parallel. They are on shared axes (axis.rs), with a second value axis lined
    up with the first.
  - statuses are in the status colors. steps are dashed across with their figures (the bands of a
    bullet, the colors of a gauge). targets and marks are dashed with their labels, and the value
    axis reaches each target.
  - These options are drawn too: dashed; palette, and colors with an alpha; format and unit;
    field_names. words are over the English defaults, and each word left in English is read from the
    installed catalog (ChartWords::resolved).
  - hidden and hovered are on ChartSpec. A hidden series, slice, band or stage is left out. The
    others keep their colors, and the axes fit the rest.
  - An emphasized series is drawn whole, and the others are blurred as blurred says. A line is at 20
    percent, an area at 4, and a bar or mark at 25. The waterfall's bars and the bullet's target
    ticks are at 25 too.
  - The tooltip is one popup with the look of the popover, at least 144 wide. Its title is at the
    medium weight, its swatches are 10 square rounded radius-mini, and its figures are in the code
    face at 450. The axis pointer is a dashed muted line over lines, and a muted band at 14 percent
    behind bars.
  - ChartLegend is made of buttons. A press, Enter or Space hides an entry, which is then struck
    through with a hollow swatch. Hover or focus emphasizes it. Each kind lists what the web's
    lists: nothing for a heatmap, box plot, gauge or calendar.
  - The linked and candlestick kinds zoom by the slider under the last panel, a drag, a pinch or
    Ctrl and the wheel. They open on zoom. ohlc with its volume panel is drawn, and averages. The
    zoom's drag belongs to the chart, and its handles are grips 8 wide (f78).
  - A half dial keeps within its box (f82), and the bands of a sankey overlap by half a point (f83).
    The dates of a stream are placed by time (f85), and smooth is a monotone cubic (f86), as Kinds
    and Options allow.
  - label names the chart, which is one AccessKit image node. If a panel's chart gives no name, the
    title of the panel names it.
  - A sunburst names every slice of 18 degrees or more along its ring. The cells of a calendar
    stretch to the room, as the web's do.
- sokkel-tui, as of 86b0984: partial. A lone point on a dashed line is not always plotted (see
  `drift`).
  - It draws the lines and areas of the time series panel, and stacked and stepped series. It draws the
    legend that hides series, and marks and targets. All of these are on the chart paints (c14). The
    status line says the tooltip.
  - ChartPanel draws the other kinds as the cells note reads them (C36).
  - Bars go up and along, grouped and stacked, in the eighths of spark-levels and bar-levels (in ASCII
    whole cells, # from half). A bar that starts inside a cell is in the ground's block over its color.
    In sixteen colors it is reverse video with the bar's index as ink. Without color, each series is a
    shade by its order from the darkest, and the first keeps its eighths at a free end.
  - A waterfall is at most 5 columns, with rises good, falls critical and the total chart-2, and
    dashed-across joins its steps. A gauge is on the meter of the stat tile.
  - A heatmap is in the four glyphs of shades on one token. On several tokens, it is the first token's
    two shades, then whole blocks. It has showScale and missing cells.
  - A donut and a pie are a bar of their slices (with the donut's total over it), and a funnel is in
    chart-2. BarGauge has one row for each reading.
  - A hidden legend entry is in the faded.hidden ink of chart.base.hidden.legendItem with
    swatch-hollow, and its name is struck.
  - The next kinds are also as the cells note reads them (c98 to c101).
  - The points of a scatter are two by two dots on two value axes, and the status line says their size.
    The bins of a histogram are cut as binsFor cuts them, each a whole band.
  - A box plot goes up and along in the lightest shade. Its median is heavy, its whiskers are capped by
    the box's tees, and its outliers are hollow.
  - The bands of a bullet are shades, with the bar in eighths and the target a heavy tick. A range is
    in the lightest shade with its middle through it. The bands of a fan become deeper inward, with its
    median bridged from the history and the truth in foreground.
  - A stream is stacked in eighths about the middle. A two-axis chart has the figures of the end axis
    without a grid. Linked panels each have a name row, an axis and a weight of their own, and a
    hanging one is drawn from its top.
  - A candlestick is one column for each category, with OHLC bars, the volume panel and the moving
    averages. Without color, the fall is a shade of its own.
  - The app gives the window of the zoom (ChartPanel::zoom, ChartZoom, in percent or by its first and
    last category). Linked panels and the candlestick are then drawn and said for the categories in
    view only, and each value axis fits them. The moving averages also read the closes before the
    window.
  - The zoom's slider is as the cells note reads it with the pin at dc8852e. It has two thumbs, in a
    row under the categories of the last panel, with the axis in rule and the window rule-heavy in
    primary. Each end is a status-dot in ring, and a Tab stop with the focus ring beside it
    (ChartPanel::zoom_focus, ZoomEnd; reverse video without color). The arrows move the end that has
    focus by a category. PageUp and PageDown move the window by its width, and Home and End move the
    end to the ends of the axis (ChartPanel::zoom_key).
  - Where the terminal reports the pointer, a drag works on an end, on the window or across a panel.
    Ctrl with the wheel works there too (ChartPanel::zoom_pointer, ZoomGrab). Each of these answers
    with a window (ChartZoom::Window) that the app keeps. The status line says it
    (ChartPanel::say_window, Mon to Fri, words.to).
  - The calendar (ChartKind::Calendar) is a heatmap of days in the four glyphs of shades, in the token
    of colors.value. A day with no figure is missing. One month is a wall calendar of 34 columns, where
    a day is its date, then two columns of its shade. More months run their weeks across in seven rows,
    where a day is two columns, or one where the weeks do not all fit. The status line says the day
    under the pointer.
  - One difference is its own: the names of the weekdays and months are sokkel-tui's words
    (ChartWords::weekdays, months). They are English unless the app gives the names of its locale, and
    the web's come from its locale library.
  - It does not draw the kinds that the cells note does not read at a panel's size.

Every renderer has built `minStep`:

- sokkel-ui as of 5cfbc94 (its PR 1158)
- sokkel-egui as of d355ad9 (its PR 142): `ChartSpec::min_step` on every value axis that a spec
  draws. This includes linked panels that share one scale. `ChartAxis::min_step` is for each axis of
  a two-axis chart.
- sokkel-tui as of e0a6987 (its PR 130): `ChartPanel::min_step` and `right_min_step`. Where neither
  is set, the least step is one step of the last place that `decimals` writes. The reason is that a
  terminal axis writes its figures to `decimals`.

Counts from 0 to 1 tick at 0 and 1 in all three.
