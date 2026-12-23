# Chart

The look every chart kind shares. A chart takes rows, a `kind` that says how to draw them and the
fields to read, and draws in the theme it sits in: quiet axes, grid lines across the value axis,
series in the theme's categorical order, a tooltip on the popover's look, dashed lines at a scale's
steps and at marked categories, and a legend beside it that hides and emphasizes series. Bar, line
and area add no pieces of their own beyond this spec, so their options are here; the gauge's dial
is [parts/gauge-panel](gauge-panel.md)'s and the heatmap's cells and scale
[parts/heatmap-panel](heatmap-panel.md)'s; the other kinds are listed, not specified one by one
yet. The frame around a chart (title, menu, export, expand,
data view, loading, empty, failed) is [parts/dashboard-panel](dashboard-panel.md). The structured
spec is [`chart.json`](chart.json).

Sources: sokkel-ui `packages/charts/src/look.ts` (`readLook`, `SERIES_ORDER`, `tooltipMarkup`),
`theme.ts` (`chartTheme`), `Chart.tsx`, `ChartLegend.tsx`, `legend-table.tsx`, `kinds/spec.ts`
(`withStatuses`, `ChartWords`), `kinds/axes.ts` (`stepMarks`, `categoryMarks`), `kinds/index.ts`
(`KINDS`), core `lib/status.ts` (`STATUS_CSS`), and `docs/charts.md`.

## Where a check reads each value

ECharts takes no classes, so a renderer and a test read the chart's look where sokkel-ui writes it:

- **Colors ECharts draws:** `look.ts` `readLook` names each token it resolves (`muted:
  token('muted-foreground')`, `border: token('border')`, `grid: mix('var(--border)', 65)`,
  `popover: token('popover')`, `faint: token('faint')`), and `theme.ts` `chartTheme` says where each
  is drawn (`axisLabel.color: look.muted`, `axisLine.lineStyle.color: look.border`,
  `splitLine.lineStyle.color: look.grid`).
- **Lengths ECharts draws:** literals in `theme.ts` (`grid` 4/10/10/4, `lineStyle.width: 1.5`,
  `symbolSize: 5` and `7`, `barMaxWidth: 28`, `legend.itemWidth: 10`, `itemGap: 14`, the pie's
  `borderWidth: 2`) and the size tokens `readLook` reads (`chart-text-size`, `chart-text-size-small`,
  `chart-stat-size`, `chart-stat-size-small`).
- **The palette:** `SERIES_ORDER` in `look.ts`.
- **The tooltip:** the class string in `tooltipMarkup` (`look.shared.ts`), the popup's look (`lib/popup`'s classes, which the charts package cannot import, written out); ECharts' own container is bare (transparent, no edge, no pad, no shadow) and sits on `layer-popover` (`theme.ts`), so the markup is the one box.
- **The legend:** the classes `ChartLegend` draws, on the server too.

## Anatomy

| Piece | What it is |
|---|---|
| plot | Fills its box, no ground of its own; the grid keeps 4 at the start and foot, 10 at the end and top |
| axis line | The category or time axis' line, 1 wide in `border`; a value axis draws none; no ticks |
| axis label | `chart-text-size`, `muted-foreground`; a value axis hides overlapping labels; an axis name `chart-text-size-small` |
| grid line | Across at each value step, 1 wide, `border` 65 percent into `card` (oklab); the steps never closer than `minStep` |
| series | In order: the spec's `colors`, its `palette`, the theme's order `chart-2`, `chart-3`, `chart-4`, `kind-teal`, `kind-pink`, `kind-green`, `kind-blue`, `chart-5`. A line 1.5 wide, points 5 on hover; an area fading 40 to 4 percent of `card`; bars at most 28 wide, corners 0.4 of the radius; points 7 at 85 percent |
| reference | A dashed series, 1.25 wide, no area |
| lone point | A figure with none before or after it on a line, which has nothing to join it to: a dot 5 across in the series' color, always shown, in every kind that draws a line |
| step line | A scale's steps after the first, dashed across in their color (`muted-foreground` by default), the figure at the end in `chart-text-size-small` |
| mark line | A mark, dashed down at its category, its label at the top |
| axis pointer | A dashed `muted-foreground` line, or a 14 percent shade behind bars |
| tooltip | every popup's look: `popover`, a 1px `border-strong` edge, `radius-surface`, `elevation-pop`, on `layer-popover`, 10 by 6, `text.xs`; the category at 450; rows of a 10 swatch, the name in `muted-foreground`, the figure in the code face at 450 |
| legend | A wrapping row of entries 4 apart, or a list table of min, max, avg and current |
| legend entry | A button 24 tall (a finger below md), 6 across, `radius-md`, `text.xs` in `muted-foreground`; a 10 swatch rounded `radius-mini` |
| missing | Left out of a tooltip; written `—` where a figure is written |
| candleRise, candleFall | The candlestick's mark: a body from open to close, 60 percent of the band and at most 14 wide, edged 1 wide, and a wick 1 wide from low to high; a rise (closing at or above its open) in `good`, a fall in `critical` |
| ohlcBar | `ohlc.style` `bars`: a line 1.5 wide from low to high, a tick left at the open and right at the close, each 30 percent of the band and at most 7 long |
| volumeRise, volumeFall | `ohlc.volume`: a bar per category in a panel under the candles, a quarter of the height, in its candle's color 45 percent into `card` (oklab) |
| average | A moving average of the closes, a line 1.25 wide with no points but a lone one, in its series color |

## Options

`kind` (the 28 kinds `KINDS` holds), `label`, `rows` and the fields a kind reads with `fieldNames`,
`palette` (the theme's order by default), `colors` (a token per name, `name/45` with an alpha),
`statuses` (`true`: each run state in `status-<state>`; or an app's `StatusMap`), `steps`, `marks`, `targets` (lines across at values, dashed, their label and value at the end, the value axis reaching each),
`format` with `unit`, `minStep` (the least step between the value axis' ticks and grid lines, kept
where charts share one scale: 1 for counts, so whole figures from 0 to 1 tick at 0 and 1, never at
0.2 and 0.4; a two-axis chart's `axes.left` and `axes.right` each take their own, the spec's where
they set none; sokkel-ui sets ECharts' `minInterval`, and `niceExtent`'s least step in `scales.ts`
where charts share a scale), `hidden` and `hovered` (state a renderer may hold with the spec or beside it,
as long as the frame or the app's legend keeps them; an emphasis the legend answers may show a pass
later: sokkel-egui's proposal f75), `words` (a word the app gives stands over the catalog's, one left
at its English default read from the catalog: principle 24, f87). The candlestick reads `ohlc` (`{ open, high, low,
close, volume?, style? }`, `style` `candles` or `bars`) and `averages` (spans, `[5, 20]`), and with
the linked kind `zoom` (`[from, to]` in percent or the first and last category in view). On the web
a finger dragged across the chart still scrolls the page; a native renderer, which gives a drag to
one widget, gives it to the chart, and may draw the slider's handles as its own grips (f78).

## States and tokens

| State | Paint |
|---|---|
| hover | the axis pointer and the tooltip; a series emphasized, its points shown; a legend entry on `hover` in `foreground` |
| blurred | the other series: a line at 20 percent, an area at 4, a bar or point at 25; the marks a kind draws itself (a waterfall's bars, a bullet's target tick, OHLC bars) among them, not at ECharts' 10 |
| focus (keyboard) | a legend entry: the focus outline in `ring`, drawn inside it |
| hidden | the series not drawn; its entry at `disabled-opacity` (resolved as `legendItem`'s `faded.hidden`), label struck through, swatch hollow; ECharts' own legend in `faint` |

## Keyboard

- Tab moves between the legend's entries.
- Enter or Space hides or shows an entry's series; focus emphasizes it.

## Words

The chart's (`ChartWords`, private in `kinds/spec.ts`): `count` Count, `total` Total, `rise` Rise,
`fall` Fall, `change` Change, `low` Low, `lower` Lower quartile, `median` Median, `upper` Upper
quartile, `high` High, `outlier` Outlier, `ofFirst` of first, `target` Target, `observed` Observed,
`all` All, `to` to, `open` Open, `close` Close, `average` Average (a moving average's name before its span,
`Average 5`). The legend's (`LegendWords`, private in `ChartLegend.tsx`): `series` Series,
`min` Min, `max` Max, `avg` Avg, `current` Current.

## Kinds

bar, line, area, donut, pie, heatmap, scatter, histogram, boxplot, waterfall, funnel, bullet, radar,
rose, gauge, rings, dual, treemap, sunburst, sankey, calendar, parallel, stream, step, range, fan,
linked, candlestick. Each reads the look above; what each draws of its own is for later rounds
(open-questions.md), save bar, line and area (nothing of their own, below), the gauge
([parts/gauge-panel](gauge-panel.md)), the heatmap ([parts/heatmap-panel](heatmap-panel.md)) and
the candlestick, below.

### Bar, line and area

The chart family's second stage (open questions, the chart family, staged). These kinds add no
pieces of their own: they draw the `series`, axes, grid, step and mark lines, tooltip and legend
above, and read these options (`kinds/categories.ts` `bar`, `lines`):

- **`stack`** (`stacked`, `percent`) and **`stacks`**: bars and areas on each other, or as shares
  of each category's total, the value axis then 0 to 100 in quarters and the figures in percent.
- **Bar:** `horizontal` (bars lying, the categories down the start from the top); `gap` (`tight`
  for a histogram's bars, 6 percent of a band apart and up to 400 wide; stacked bars stand 24
  percent apart); `baseline` (a bar of zero a line 1 tall). Each bar, or each stack, is rounded at
  its far end alone (`markCorner`), and stacked bars are parted by a 1 wide edge in `card`.
- **Line and area:** `fill` (`solid`, the color at 15 percent over the card, 55 stacked;
  `gradient`, fading from 40 to 4 percent, 55 to 30 stacked; `none`), `smooth`, `fit` (the value
  axis fitted to the figures) and `dashed` (a reference, 1.25 wide, no area).
- **All three:** `quiet`, no value axis and no grid lines, the categories in the code face.

Their panels: [parts/time-series-panel](time-series-panel.md) draws `area`, `line` and `step`;
`BarPanel` waits for stage 4. In cells, `percent`, `stacks`, `gap`, `quiet`, `baseline`, `smooth`
and a line's `fit` have no reading yet. Specimens: Charts/Bars/Stacked and Quiet,
Charts/Area/Stacked.

A renderer that paints the kinds itself, from the numbers ECharts lays them out by, may draw a half
dial smaller where its box is less than about twice as wide as it is tall, so it keeps within its
sides (sokkel-egui's proposal f82); overlap a sankey's bands by half a point, so no hairline of the
card shows between them (f83); place a time axis' dates by time and write its labels as the rows
give them, as many as fit (f85); and draw `smooth` as ECharts' smoothing or as a monotone cubic,
which never passes above or below the figures it joins (f86). A sunburst's names are not left out
where they do not fit: a slice of 18 degrees or more is named along its ring, as ECharts'
`minAngle`. A calendar's cells stretch to the room, as ECharts lays out the web's `cellSize`
`['auto', 'auto']`.

### Candlestick

Prices or readings over time as open, high, low and close (`kinds/candlestick.ts`,
`kinds/legend-candles.ts`). A candle per category of `x`; several rows of one category make one
candle (the first open, the last close, the highest high, the lowest low, the summed volume). A
rise closes at or above its open and takes `good`, a fall `critical`, as a waterfall's rises and
falls; `colors` names others for the words Rise and Fall. The value axis fits the figures in view.
`ohlc.volume` adds a panel under the candles, a quarter of the height, on the same category axis,
named over its axis, its bars in their candle's color 45 percent into `card`. `averages` draws a
line per span, named `Average 5`, in the palette's order. `zoom` adds the linked kind's zoom: a
slider under the last panel, a drag or a pinch, moving both panels. The legend lists Rise, Fall and
each average, each hiding its series. The tooltip writes Open, High, Low and Close by `format` and
the first `unit`, each average, and the volume with the second `unit`.

## In cells

The cells note in `chart.json` reads each kind a cell can hold, from sokkel-tui's proposals c4, c14
and c36 (open questions, C36):

- **Lines, areas and steps:** braille, as parts/time-series-panel's cells.
- **Bars up:** a band of columns a category, a fifth left between, bars at most 3 columns in
  `spark-levels`' eighths from the zero line, grouped a column apart, stacked sharing the bar.
- **Bars along:** the categories at the start, right-aligned in `muted-foreground`, the axis line
  down after them, a row a bar in `bar-levels`' left eighths, the value figures under the plot,
  `grid-dot` and steps down.
- **A part cell:** the part-block over the ground beyond it; where a bar starts inside a cell, the
  ground below as the block's ink over the bar's color. In sixteen colors that cell is reverse video
  with the bar's index as ink, so the eighths stay; in ASCII ends are whole cells.
- **Without color:** each series a shade by its order (`shades`, darkest first), its legend swatch
  too; the first, `█`, keeps its eighths at a free end, the others end on whole cells.
- **Waterfall:** bars at most 5 columns, rises `good`, falls `critical`, the total `chart-2`, joined
  by `dashed-across` in `muted-foreground`.
- **Gauge and heatmap:** as [parts/gauge-panel](gauge-panel.md)'s and
  [parts/heatmap-panel](heatmap-panel.md)'s cells say.
- **Donut and pie:** a bar of the slices in `bar-levels`, the donut's total over it, the legend with
  figures under it.
- **Funnel:** a row a stage, a centered bar of whole blocks, its figure and share of the first after;
  every stage in `chart-2` or its own.
- **The legend:** a hidden entry in `legendItem`'s faded ink with `swatch-hollow`.
- **Said in the status line:** a waterfall's change and total, a slice's share, a stage's share of
  the first; a heatmap's cell as parts/heatmap-panel says.
- **Scatter** (c98): points two by two braille dots on two value axes, the later group over the
  earlier in a shared cell; a point's size said, not drawn.
- **Histogram** (c98): bins cut as `binsFor` cuts them, bars up a bin a band, filling it; groups
  side by side; the bins' edges as labels.
- **Box plot** (c98): the box in the lightest shade (`:` in ASCII), the median `rule-heavy`,
  whiskers the box's `down` capped by its tees, outliers `status-dot-hollow`; along, the same on a
  row.
- **Bullet** (c99): bands as shades darkest first from the scale's start, the figure in
  `bar-levels`, the target the heavy box's `down` in `foreground`; up, a strip at most 5 columns.
- **Range, fan and stream** (c100): a range's band in the lightest shade with its middle a line
  through it on the panel's ground; a fan's bands deepening inward, the median bridged from the
  history, the truth in `foreground`; a stream stacked in eighths about the middle.
- **Dual, linked and candlestick** (c101): the end's figures after the plot without a grid; a linked
  panel's name in a row over it and its own axis; a candle one column, its wick the box's `down` and
  its body in eighths, the volume a panel of a quarter in its candle's flat tone.
- **Zoom** (c101): linked's and the candlestick's window as a slider of two thumbs in a row under
  the last panel: the axis in `rule`, the window `rule-heavy` in `primary`, each end a `status-dot`
  in `ring` and a Tab stop after the legend. The arrows move the end with focus a category, PageUp
  and PageDown the window whole by its own width, Home and End the end to the axis's first or last
  category; where the terminal reports the pointer, a drag on an end, on the window or across a
  panel, and Ctrl and the wheel. The status line says the window (`Mon to Fri`, `words.to`); the app
  holds the window the chart hands it. The web's zoom answers the pointer alone; in cells the keys
  are its way.
- **Calendar:** a heatmap of days in `shades`' four glyphs in `colors.value`'s token (`chart-2`),
  the week from Monday. One month as a wall calendar: the weekdays' letters over seven columns, a
  day four columns (its date in two, then two of its shade), weeks down, 34 columns. More months run
  their weeks across: seven rows, the letters before them, the months' short names over them, a day
  two columns (one where the weeks do not all fit at two); no lines between months. A day with no
  figure is `missing`; the day under the pointer is said (`2026-03-04  runs 12`).
- **Left out:** radar, rose, rings, sunburst, treemap, sankey and parallel at a panel's size.

sokkel-ui's `BarGauge`, a dashboard panel that draws no chart, is [parts/bar-gauge](bar-gauge.md).

## Where the renderers differ from the spec today

- **sokkel-ui:** ECharts on its canvas renderer, its parts loaded as an option first uses them;
  colors resolved from the theme to hex by `useChartLook`, again when the theme changes; a server
  draws the box alone.
- **sokkel-egui:** draws charts with its painter. As of d355ad9, built. The look drawn with the
  painter, and all 28 kinds as ChartKinds from rows: bar, line, area, pie, donut, heatmap, scatter,
  histogram, boxplot, waterfall, funnel, bullet, step, range, fan, stream, dual, linked,
  candlestick, radar, rose, gauge, rings, treemap, sunburst, sankey, calendar and parallel, on
  shared axes (axis.rs) with a second value axis lined up with the first. statuses in the status
  colors; steps dashed across with their figures (a bullet's bands, a gauge's colors); targets and
  marks dashed with their labels, the value axis reaching each target; dashed; palette, and colors
  with an alpha; format and unit; field_names; words over the English defaults, each word left in
  English read from the installed catalog (ChartWords::resolved). hidden and hovered on ChartSpec: a
  hidden series, slice, band or stage left out with the others keeping their colors and the axes
  fitting the rest; an emphasized one drawn whole and the others blurred as blurred says (a line at
  20 percent, an area at 4, a bar or mark at 25, the waterfall's bars and the bullet's target ticks
  among them). The tooltip one popup on the popover's look, at least 144 wide, the title at the
  medium weight, swatches 10 square rounded radius-mini, the figures in the code face at 450; the
  axis pointer a dashed muted line over lines and a muted band at 14 percent behind bars.
  ChartLegend made of buttons: a press, Enter or Space hides an entry, struck through with a hollow
  swatch; hover or focus emphasizes it; each kind lists what the web's lists, nothing for a heatmap,
  box plot, gauge or calendar. The linked and candlestick kinds zoom by the slider under the last
  panel, a drag, a pinch or Ctrl and the wheel, opening on zoom; ohlc with its volume panel, and
  averages. The zoom's drag is the chart's and its handles grips 8 wide (f78), a half dial keeps
  within its box (f82), a sankey's bands overlap by half a point (f83), a stream's dates are placed
  by time (f85) and smooth is a monotone cubic (f86), as Kinds and Options allow. label names the
  chart, one AccessKit image node (a panel's chart that names none by the panel's title); a sunburst
  names every slice of 18 degrees or more along its ring; a calendar's cells stretch to the room, as
  the web's do.
- sokkel-tui, as of e0a6987: built. The time series panel's lines and areas, stacked and stepped
  series, the legend hiding series, marks and targets, the tooltip said in the status line, on the
  chart paints (c14). The other kinds as the cells note reads them (C36), in ChartPanel: bars up and
  along, grouped and stacked, in spark-levels and bar-levels eighths (ASCII whole cells, # from
  half), a bar starting inside a cell in the ground's block over its color and in sixteen colors
  reverse video with the bar's index as ink; without color each series a shade by its order from the
  darkest, the first keeping its eighths at a free end; a waterfall at most 5 columns, rises good,
  falls critical, the total chart-2, its steps joined by dashed-across; a gauge on the stat tile's
  meter; a heatmap in shades' four glyphs on one token, the first token's two shades then whole
  blocks on several, showScale, missing cells; a donut and a pie as a bar of their slices (the
  donut's total over it); a funnel in chart-2; BarGauge a row a reading. A hidden legend entry in
  chart.base.hidden.legendItem's faded.hidden ink with swatch-hollow, its name struck. As the cells
  note reads them (c98 to c101): a scatter's points two by two dots on two value axes, its size
  said; a histogram's bins cut as binsFor cuts them, a band whole each; a box plot up and along in
  the lightest shade with the median heavy, whiskers capped by the box's tees, outliers hollow; a
  bullet's bands as shades, the bar in eighths and the target a heavy tick; a range in the lightest
  shade with its middle through it; a fan's bands deepening inward, its median bridged from the
  history and the truth in foreground; a stream stacked in eighths about the middle; a two-axis
  chart, the end's figures without a grid; linked panels each with its name row, its own axis and
  weight, a hanging one from its top; a candlestick in one column a category, OHLC bars, the volume
  panel and the moving averages, the fall a shade of its own without color. The zoom's window as the
  app gives it (ChartPanel::zoom, ChartZoom, in percent or by its first and last category): linked
  panels and the candlestick drawn and said for the categories in view alone, each value axis
  fitting them, the moving averages read from the closes before the window too. As the cells note
  reads them with the pin at dc8852e: the zoom's slider of two thumbs in a row under the last
  panel's categories, the axis in rule, the window rule-heavy in primary, each end a status-dot in
  ring, each a Tab stop with the focus ring beside it (ChartPanel::zoom_focus, ZoomEnd; reverse
  video without color); the arrows moving the end with focus a category, PageUp and PageDown the
  window by its width, Home and End to the axis's ends (ChartPanel::zoom_key); the pointer where the
  terminal reports it, a drag on an end, on the window or across a panel and Ctrl with the wheel
  (ChartPanel::zoom_pointer, ZoomGrab); each answering with a window (ChartZoom::Window) the app
  holds, said in the status line (ChartPanel::say_window, Mon to Fri, words.to). The calendar
  (ChartKind::Calendar): a heatmap of days in shades' four glyphs in colors.value's token, a day
  with no figure missing; one month a wall calendar of 34 columns, a day its date then two columns
  of its shade; more months running their weeks across in seven rows, a day two columns, one where
  the weeks do not all fit; the day under the pointer said in the status line. Its own: the
  weekdays' and months' names are sokkel-tui's words (ChartWords::weekdays, months), English unless
  the app gives its locale's, where the web's come from its locale library. Not drawn: the kinds the
  cells note does not read at a panel's size.

`minStep` is built by every renderer: sokkel-ui as of 5cfbc94 (its PR 1158), sokkel-egui as of
d355ad9 (its PR 142: `ChartSpec::min_step` on every value axis a spec draws, linked panels sharing
one scale too, and `ChartAxis::min_step` for each axis of a two-axis chart) and sokkel-tui as of
e0a6987 (its PR 130: `ChartPanel::min_step` and `right_min_step`; where neither is set, the least
step is one step of the last place `decimals` writes, as a terminal axis writes its figures to
`decimals`). Counts from 0 to 1 tick at 0 and 1 in all three.
