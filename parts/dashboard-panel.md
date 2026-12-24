# Dashboard panel

The frame every dashboard panel shares. It is a box on the card ground. Its head holds the title, a
quiet subtitle such as the range the panel covers, a stale mark, the app's actions and the panel's
own tools: expand, the panel menu, and an arranged grid's grip and size. The content comes next,
padded or flush, then an optional foot. The panel spans part of a twelve-column grid, measured by
the grid's own width. A chart panel and a time series panel stand in it. A stat tile
(parts/stat-panel) draws a smaller head of its own on the same states. The structured spec is
[`dashboard-panel.json`](dashboard-panel.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/DashboardGrid.tsx` (`DashboardPanel`,
`DashboardGrid`, `SPAN`, `PanelFailure`, `StaleMark`, `PANEL_STATE_WORDS`), `panel-tools.tsx`
(`PanelToolsProvider`, `PanelTools`), `Loading.tsx` (`LoadingOverlay`), `Problem.tsx`,
`WindowedPane.tsx`; the charts package's `ChartPanel` and `TimeSeriesPanel` stand in it.

## Anatomy

| Piece | What it is |
|---|---|
| panel | `card`, a 1px `border-strong` edge, `radius-surface`, clipping; its span's columns of the grid |
| head | At least 40 tall, 12 across, 6 down, 8 between pieces, a 1px `border` rule under it |
| title | `text.sm` at 450, cut short; the subtitle 8 after it on its baseline |
| subtitle | `text.xs`, `muted-foreground` |
| stale | A 12 clock and since when, `text.xs`, `warning-ink` |
| tools | At the head's end, 8 apart: expand, the menu's button, an arranged grid's tools (grip, configure, size, remove) |
| tool | A `density.control-sm` square, `radius-md`, its icon `muted-foreground` (expand 14, the menu 16) |
| menu | parts/dropdown-menu, at the tool's end, 176 wide |
| body | 16 in all round unless flush or empty |
| loading bar | After 300 ms, a bar over the body, the content at half strength |
| empty | `words.empty`, centered, `text.sm`, `muted-foreground`, 16 across and 32 down |
| failure | What failed, the raw message folded away, Retry (outline, sm): parts/page-state's secondary failure, unframed |
| foot | 12 across, 6 down, a `border` rule over it, `text.xs`, `muted-foreground` |

## Options

`title`, `subtitle`, `span` (`sixth`, `quarter`, `third` by default, `half`, `two-thirds`, `full`),
`actions`, `menu`, `expandable` (with `expanded` and `onExpandedChange`), `fullscreen`, `loading`,
`empty`, `error` (with `technical` and `onRetry`), `stale`, `flush`, `footer`, `words`.

`fullscreen` is the web's: where the window is the app's (a native window), whether an expanded
panel takes the screen is the app's (sokkel-egui's proposal f77).

A span follows the grid's own width, never the window's. Wide, a span takes its named share of the
twelve columns. Tablet-wide, a sixth takes a third, a quarter half, and the rest the row. Phone-wide,
every span takes the row except a sixth and a quarter, which take half.

## States and tokens

| State | Paint |
|---|---|
| rest | the head over the content |
| hover | a tool on `hover`, its icon `foreground` |
| focus (keyboard) | a tool: the frame's focus outline in `ring` |
| loading | the body at 0.5 under the bar after 300 ms |
| empty | `words.empty` in the content's place |
| failed | the failure and Retry in the content's place; no stale mark |
| stale | the content kept, the stale mark in the head |
| expanded | the content in a full-screen dialog |

Loading, empty, failed and stale stay apart, so no reader takes a failure for no data
(principle 11).

## Keyboard

- Tab reaches the head's actions and tools, then the content.
- Enter or Space on expand opens the full-screen dialog.
- Enter, Space or ArrowDown on the menu's button opens the menu, which then takes parts/dropdown-menu's keys.
- With an arranged grid, on the grip: the arrows move the panel a place (Left and Up earlier, Right
  and Down later), said as `dashboardArrange.moved`; Enter or Space picks it up to carry by the
  arrows, and puts it down.
- With an arranged grid, Enter, Space or ArrowDown on the size tool opens the size menu.
- Escape closes the menu or the dialog, and focus goes back to what opened it.

## In cells

The cells note in `dashboard-panel.json` reads the box, the head, its tools, the body and the foot.
An arranged grid's tools, from sokkel-tui's proposal c35 (open questions, C35):

- **The tools:** after expand and the menu's button, each a three-column tool a column apart: the
  grip (`grip-vertical`), with `onConfigure` configure (`settings`), the size tool
  (`stretch-horizontal`) and remove (`x`), in `muted-foreground`, each named in the status line on
  focus; remove in button's destructive-hover paint under the pointer only. None in the expanded
  dialog.
- **The grip's keys:** the arrows move the panel a place, as on the web, and `,` and `.` too (the
  cell rule); Enter and Space do nothing, each move already a place; the status line says the move.
  A press and a drag carry the panel live, taking another's place as it passes, no drop line, no
  copy, no dashed outline.
- **The size menu:** a dropdown menu's popup of the offered widths as radio rows, the panel's own
  chosen, under the tool and lined up with its end.
- **A narrow head:** under 15 columns and a column for the title group, the stale mark, the actions
  and the tools take a second row (the stale mark at its start, the tools at its end), the rule
  under both; still too narrow, the panel's own tools give way before the arranged grid's.

## Words

`expand` Expand, `menu` Panel actions, `empty` No data for this range., `failed` This panel could
not load., `retry` Retry, `stale` Not up to date. The panel's own words object is private.
`PANEL_STATE_WORDS` (`failed`, `retry`, `stale`) is exported.

## Where sokkel-egui differs today

Built as of 9bb6d83: DashboardPanel draws the frame, the head with title and subtitle, a PanelFigure
beside the title (dropping under it when the two do not fit), actions, expand and the panel menu
(PanelMenu, PanelWindow), an arranged grid's tools, a padded or flush body, the foot and the spans;
loading (dimmed with a sliding bar after 300 ms), empty, failed with Retry and technical details,
and the stale mark with `since`. No difference is left.

## Where sokkel-tui differs today

As of 83a2c31, built. As proposal c4 reads it, with the app's actions, the panel menu's own items,
the expanded dialog, the tool keys and stops, and its words by message id (c14). An arranged grid's
tools as its cells note reads them (C35): after expand and the menu's button the grip
(grip-vertical), configure where the app gives onConfigure (settings), the size tool
(stretch-horizontal, ASCII =) and remove (x), each three columns, a Tab stop and named in the status
line on focus, muted-foreground at rest, the tool's hover paint under the pointer and remove on
button's destructive-hover paint there; the grip moving the panel a place on the arrows and on , and
., dashboardArrange.moved said until the next key, Enter and Space doing nothing on it, a press and
drag carrying the panel live over the others; the size menu a dropdown of the widths the grid
offers, the panel's own chosen, lined up at the tool's end; a narrow head giving the stale mark, the
actions and the tools a second row, the panel's own tools left out first; none of them in the
expanded dialog.

## Where sokkel-gpui differs today

As of 07075b4: partial.

- A move said: gpui has no live region: the words stand on an element of the status role, which a
  screen reader does not say by itself.
