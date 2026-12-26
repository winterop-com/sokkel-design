# Status wall

A wall of data sources for a screen across a room. Each tile is one source. It has the source's name under a quiet caption, its status as a word with a dot, and one large figure with its unit. It also has a line of detail (more with detailLines) and its freshness. Its readings over time are faint along the foot.

The status colors the tile's edge and a glow under it. It is good while up, and warning while degraded. It is critical with a slow pulse while down. It has no color and a hollow dot while unknown.

The wall fills each row with as many tiles as fit (at most columns) and wraps. It never scrolls sideways. With fill, the given tiles share a row that has room for more. The structured spec is [`status-wall.json`](status-wall.json).

Sources: sokkel-ui `packages/core/src/components/StatusWall.tsx`, `packages/core/src/components/Dot.tsx`, `packages/core/src/components/Chip.tsx`, `packages/core/src/components/Freshness.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| wall | A grid of tiles, 12 apart. It has as many equal columns as fit with no tile narrower than the wall's tile size (160, 224 or 288). It has one column where the room is narrower than that. The tiles of a row are as tall as the tallest. It is a group named by label. |
| tile | A column, 8 apart, on card with an edge, rounded by radius-surface, padded 12, in card-foreground. With onSelect or href, the whole tile is one control under its pieces. |
| edge | Known statuses: the tile's edge is the status color mixed 45 percent into border. A rule 2 thick in the status color goes along the top inside the edge. Unknown: a dashed border-strong edge and no rule. |
| glow | Known statuses: a wash 64 tall from the tile's top, in the status color at 10 percent (up) or 18 percent (degraded, down). It fades down to nothing. While down, it pulses with the live pulse. There is none while unknown. |
| head | The caption, text.xs in muted-foreground, cut to one line, with the flag at the line's end, 8 apart. Under it, 2 below, are the icon (16) and the name, text.label, 6 apart, with the name cut to one line. |
| caption | The tile's caption at the head's top: text.xs in muted-foreground, cut to one line. |
| name | The source's name under the caption, beside its icon: text.label, cut to one line. |
| flag | With flag: an outline chip (parts/chip) at the end of the caption's line, such as Simulated. |
| status | A dot 10 across in the status color and the status's word, text.label in the status's ink, 6 apart. Unknown: the dot is hollow, with an edge in faint. Down: the dot pulses with the live pulse. |
| figure | With value or unit: the value at text.statistic in tabular figures, cut to one line, and its unit at text.sm in muted-foreground. They are on one baseline, 6 apart. |
| value | The figure's value: text.statistic in tabular figures, cut to one line. |
| unit | The figure's unit after its value, on one baseline: text.sm in muted-foreground. |
| detail | With detail: at text.help in muted-foreground, at most detailLines lines (one by default), the last cut with an ellipsis. |
| foot | With updatedAt: the freshness (parts/freshness) at the end of a line pushed to the tile's foot. |
| series | With series: the readings as a line across the tile's whole width, 32 tall, flush with its foot and sides. The values are spaced evenly, with the lowest 1 above the foot and the highest 1 below the top. They are inset by 1 so the stroke is never cut. The line is 1.5 thick in the status color at 70 percent, over an area in that color at 12 percent. Equal values, or only one, are a level line through the middle. |

## Options

- `label`: The wall: what it shows, for a screen reader.
- `tile` (`sm`, `md`, `lg`): The wall: the smallest width of a tile, 160, 224 or 288.
- `fill`: The wall: the given tiles share the row, where a few in a wide room would leave empty places at its end.
- `columns`: The wall: at most this many tiles in a row, each at least its share of the row less the gaps. There are fewer if there is no room.
- `name`: The tile: the source's name.
- `status` (`up`, `degraded`, `down`, `unknown`): The tile: how the source is doing.
- `caption`: The tile: a quiet line over the name, such as the source's kind.
- `icon`: The tile: drawn before the name.
- `value`: The tile's one figure, such as its latency.
- `unit`: The figure's unit.
- `detail`: The tile: a line under the figure, such as why it is degraded.
- `detailLines`: The tile: how many lines the detail may have before it is cut with an ellipsis, 1 by default. With 2, a long or translated detail wraps onto a second line.
- `series`: The tile: readings over time, oldest first, drawn along its foot.
- `seriesLabel`: What the series shows, for a screen reader. Without it, the series is decoration.
- `flag`: The tile: a small chip at the head's end, such as Simulated.
- `updatedAt`: The tile: when the last reading came from the source, in milliseconds since the epoch, or none for never. The freshness is drawn only with it.
- `now`: The moment from which the freshness counts. Without it, the shared clock.
- `selected`: Draws the tile as chosen.
- `onSelect`: Makes the whole tile one button.
- `href`: Makes the whole tile one link.

## Sizes

- wall: gap `12`. 
- tile: padX `12`, padY `12`, gap `8`, radius `radius-surface`. 
- head: gap `2`, icon `16`, text `text.label`. 
- status: gap `6`, icon `10`, text `text.label`. 
- figure: gap `6`, text `text.statistic`. 
- series: height `32`. 

## States

- rest: The tile as drawn.
- up: The source answers: good.
- degraded: The source answers badly: warning.
- down: The source does not answer: critical, and its dot and glow pulse.
- unknown: Not known yet: no color, a dashed edge and a hollow dot.
- hover: The pointer is over a tile that is a control: the tile has a wash.
- selected: The chosen tile: its edge and ring are in primary.
- focus: Keyboard focus on the tile: the focus outline around it.

## Keyboard

- Tab: Reaches each tile that is a control, in the wall's order.
- Enter (a tile has focus): Calls onSelect, or follows href.
- Space (a tile with onSelect has focus): Calls onSelect.

## Words

- `up` (`statusWall.up`): "Up"
- `degraded` (`statusWall.degraded`): "Degraded"
- `down` (`statusWall.down`): "Down"
- `unknown` (`statusWall.unknown`): "Unknown"

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. StatusWall has StatusTile, as sokkel-ui draws them. The down dot and
  glow pulse with the shared live pulse, and do not move with reduced motion (the app's or the system's).
  A tile is a button with selectable/selected or a link with href. Enter and Space press a button, but
  only Enter follows a link. fill and columns are status_wall_columns (sokkel-ui's statusWallColumns). A
  tile's detail_lines is detailLines, and the detail is cut with an ellipsis past them.
- sokkel-tui, as of e996bdf: built. It follows proposal c15.
  - The glow is under the head's rows, and the series is one row of spark-levels.
  - Unknown is a plain box in border-strong (no dashed side). The flag is an outline chip. The down
    pulse is drawn still (principle 21).
  - A short row keeps its empty places.
  - fill shares the row among the given tiles.
  - columns puts a cap on a row, with fewer where it is narrow.
  - detailLines shows the detail on up to that many rows, and the last is cut with the ellipsis
    (StatusTile::detail_lines, height_at).
- sokkel-gpui, as of e224d77: built.
