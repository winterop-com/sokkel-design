# Stat panel

One reading as a dashboard tile. It has a small title, and the value in large type with its unit. It can
also draw a faint trend behind the value, and a change against an earlier period in its tone. It can
have a note, and a meter toward a target.

A threshold scale, or a fixed color token, picks the reading's color. That color inks the value or fills
the whole tile. For a null value, the tile shows that there is no data. The tile shares the dashboard
panel's states (parts/dashboard-panel). The structured spec is [`stat-panel.json`](stat-panel.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/StatPanel.tsx` (`StatPanel`,
`TargetMeter`, `SparkArea`), `thresholds.ts` (`Threshold`, `thresholdColor`, `formatValue`,
`tokenVar`), `ThresholdLegend.tsx` (the key to the same scale), `DashboardGrid.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| tile | At least 112 tall (144 with a target), `radius-surface`, a `border-strong` edge on `card` (the dashboard panel's). When filled, it has the tone as a gradient in `on-fill` |
| spark | The trend as a faint area across the foot, 45 percent of the height (a quarter with a target) |
| head | At least 28 tall, 10 across, 4 over, 4 between: title, change, info, menu, grid tools |
| title | `text.xs` at 450, `muted-foreground`, two lines at most |
| delta | An arrow (14) and the change in `text.xs` at 450, then what the change is against; `good-ink`, `critical-ink` or `muted-foreground` |
| tool | 20 square, `radius-md`, `muted-foreground`: info (12) and the menu (14) |
| value | `text.statistic`, tabular. The unit is 4 after it, at `text.sm` and 450. No data is in `text.detail-title`, `muted-foreground` |
| note | `text.xs`, `muted-foreground` |
| meter | Under the value, 8 below it and 12 over the foot, at most 192 wide |
| track | 6 tall, `radius-mini`, on `muted` (`on-fill` at 25 percent when filled), filled as far as the reading |
| tick | 2 wide at the target, 4 over and under the track, `foreground` (`on-fill` when filled) |
| target label | `Target 99.5%`: `text.xs`, the figure in the code face, `muted-foreground` |
| failure | What failed, at `text.xs` in `critical-ink`, then Retry |
| cover | With `href` or `onSelect`: the whole tile as one link or button |

## Options

`title`, `value`, `unit`, `decimals`, `format`, `thresholds`, `color`, `colorMode` (`value` by
default, `background`, `none`), `sparkline`, `delta`, `compared`, `good`, `target`, `targetRange`,
`note`, `info`, `menu`, `href`, `onSelect`, `span` (`sixth` by default), `loading`, `error` with
`onRetry`, `stale`, `words`.

`direction` (`up`, `down` or `flat`) is the direction of the change, for its arrow. Without it, the arrow is
down when `delta` starts with a minus, else up.

A threshold scale is `[{ value?, color }]`. From each step's value up, a reading takes the step's color
token. The first step covers everything below the second. The meter places the reading and the target
between `targetRange`, or between 0 and the larger of the two.

## States and tokens

| State | Paint |
|---|---|
| rest | `card`, `border-strong`, `card-foreground`; the meter's track `muted` (`on-fill` at 25 percent when filled) |
| hover | a tile that is a link: `hover` and a `foreground/25` edge; a tool's icon `foreground` |
| focus (keyboard) | the cover: the focus outline in `ring`, inside the edge; a tool: the outline in `ring`, `focus-ring-offset` off, as on the dashboard panel's tools |
| inked | the value, its unit and trend in the reading's color (run time) |
| filled | the tile in the reading's color, no edge, inks `on-fill` (90 percent for the quieter ones) |
| good / bad | the change in `good-ink` / `critical-ink` |
| noData | No data in `text.detail-title`, `muted-foreground`; no unit, trend, change or meter |
| loading | parts/dashboard-panel's |
| failed | the failure and Retry in the value's place |
| stale | the stale mark under the value |

## Keyboard

- Tab reaches the cover, then info, the menu and the grid's tools.
- Enter follows the link. Enter or Space presses the button.
- Enter, Space or ArrowDown opens the menu. Escape closes it.

## Words

`noData` No data, `info` About this panel, `menu` Panel actions, `loading` Loading, `target` Target,
`failed`, `retry` and `stale` as parts/dashboard-panel's. The tile's words object is private. `format`
writes the value, else `formatValue` does, in en-US (`3,526`, `99.3`).

## Where sokkel-egui differs today

As of d501ba6, built. The tile is 112 (144 with a target). It has thresholds and color, colorMode, and the
sparkline behind 45 percent of the tile, or a quarter with a target. The delta has its arrow by direction
or the minus rule, in the good and critical inks. The tile also has compared, info, the value with format
or decimals, unit, note, and no data.

The target meter has words.target. Its track is muted, on-fill at 25 percent when filled, and its tick is
in the foreground. The tile has loading, failed with Retry, and stale.

The title is on up to two lines, broken between words. The second line is cut short, and the whole text
shows on hover. The change shares the title's line while both fit whole. Else it goes under the title, and
the tile grows by that line.

href (opened with the context's open_url) or selected(&mut bool) makes the whole tile one link or button.
It is one stop named "title: figure", with a ring inside its edge. Its hover ground and edge are from
stat-panel.base.hover.tile. menu(items, &mut Option<usize>) draws the actions button after the title. The
button is its own stop, opens by a press or Arrow down, and is named by words.menu.

The filled ground is as the contrast round draws it. In light, it goes from the tone's ink to 80 percent
of it over the foreground, at 70 percent of the way. In dark, it goes from 45 to 34 percent of the tone
over the background.

sokkel-tui, as of e996bdf: built. It draws the tile in cells, as the cells notes here give it (proposal c4).
The arrow is by direction: arrow-right when flat, else down for a leading - or U+2212. Sometimes the title and
the change with compared do not fit whole on one row. Then the change is on a second row under the title
(proposal c41).

## Where sokkel-gpui differs today

As of e224d77: built.

- A stale mark on a filled tile is in the tile's own ink.
