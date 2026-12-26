# Dashboard panel

The frame that every dashboard panel shares. It is a box on the card ground. Its head holds the
title, a quiet subtitle, a stale mark, the app's actions and the panel's own tools. The subtitle can
be the range that the panel covers. The tools are expand, the panel menu, and the grip and size of
an arranged grid. The content is under the head, padded or flush, and an optional foot is last.

The panel spans part of a twelve-column grid, measured by the grid's own width. A chart panel and a
time series panel are drawn in this frame. A stat tile (parts/stat-panel) draws a smaller head of
its own on the same states. The structured spec is [`dashboard-panel.json`](dashboard-panel.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/DashboardGrid.tsx` (`DashboardPanel`,
`DashboardGrid`, `SPAN`, `PanelFailure`, `StaleMark`, `PANEL_STATE_WORDS`), `panel-tools.tsx`
(`PanelToolsProvider`, `PanelTools`), `Loading.tsx` (`LoadingOverlay`), `Problem.tsx`,
`WindowedPane.tsx`; the charts package's `ChartPanel` and `TimeSeriesPanel` stand in it.

## Anatomy

| Piece | What it is |
|---|---|
| panel | `card`, a 1px `border-strong` edge, `radius-surface`. The panel clips its content, and takes the columns of its span in the grid |
| head | At least 40 tall, 12 across, 6 down, 8 between pieces, a 1px `border` rule under it |
| title | `text.sm` at 450, cut short. The subtitle is 8 after it, on its baseline |
| subtitle | `text.xs`, `muted-foreground` |
| stale | A 12 clock and since when, `text.xs`, `warning-ink` |
| tools | At the head's end, 8 apart: expand, the menu's button, an arranged grid's tools (grip, configure, size, remove) |
| tool | A `density.control-sm` square, `radius-md`, its icon `muted-foreground` (expand 14, the menu 16) |
| menu | parts/dropdown-menu, at the tool's end, 176 wide |
| body | 16 in all round unless flush or empty |
| loading bar | After 300 ms, a bar over the body, the content at half strength |
| empty | `words.empty`, centered, `text.sm`, `muted-foreground`, 16 across and 32 down |
| failure | What failed, the raw message folded away, and Retry (outline, sm). It is the secondary failure of parts/page-state, without a frame |
| foot | 12 across, 6 down, a `border` rule over it, `text.xs`, `muted-foreground` |

## Options

`title`, `subtitle`, `span` (`sixth`, `quarter`, `third` by default, `half`, `two-thirds`, `full`),
`actions`, `menu`, `expandable` (with `expanded` and `onExpandedChange`), `fullscreen`, `loading`,
`empty`, `error` (with `technical` and `onRetry`), `stale`, `flush`, `footer`, `words`.

`figure` is a headline figure in the head beside the title. It has `value`, `unit`, `change`, `direction`
(`up`, `down`, `flat`), `good` and `compared`. It is 8 after a title, and 16 after a subtitle, so that the two
do not read as one phrase. If it does not fit on the title's line, it goes under the title.

`fullscreen` is for the web. Where the window belongs to the app (a native window), the app decides
whether an expanded panel takes the screen (sokkel-egui's proposal f77).

A span follows the grid's own width, never the window's:

- In a wide grid, a span takes its named share of the twelve columns.
- In a grid as wide as a tablet, a sixth takes a third, a quarter takes half, and the others take
  the row.
- In a grid as wide as a phone, a sixth and a quarter take half, and every other span takes the row.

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

Loading, empty, failed and stale look different, so no reader thinks that a failure is no data
(principle 11).

## Keyboard

- Tab reaches the head's actions and tools, then the content.
- Enter or Space on expand opens the full-screen dialog.
- Enter, Space or ArrowDown on the menu's button opens the menu. The menu then takes the keys of
  parts/dropdown-menu.
- With an arranged grid, on the grip: the arrows move the panel a place (Left and Up earlier, Right
  and Down later). Each move is said as `dashboardArrange.moved`. Enter or Space picks the panel up,
  so that the arrows carry it, and puts it down.
- With an arranged grid, Enter, Space or ArrowDown on the size tool opens the size menu.
- Escape closes the menu or the dialog, and what opened it gets the focus again.

## In cells

The cells note in `dashboard-panel.json` gives the reading of the box, the head, its tools, the body
and the foot. The tools of an arranged grid come from sokkel-tui's proposal c35 (open questions,
C35):

- **The tools:** they are after expand and the menu's button, each a tool of three columns, a column
  apart. They are the grip (`grip-vertical`), with `onConfigure` configure (`settings`), the size
  tool (`stretch-horizontal`) and remove (`x`). They are in `muted-foreground`, and the status line
  names each one on focus. Remove is in button's destructive-hover paint only while the pointer is
  over it. The expanded dialog has none of these tools.
- **The grip's keys:** the arrows move the panel a place, as on the web, and so do `,` and `.` (the
  cell rule). Enter and Space do nothing, because each move is already a place. The status line says
  the move. A press and a drag carry the panel live, and it takes the place of another panel as it
  passes. There is no drop line, no copy and no dashed outline.
- **The size menu:** the popup of a dropdown menu, with the offered widths as radio rows and the
  panel's own width chosen. It is under the tool, lined up with the tool's end.
- **A narrow head:** the title group needs 15 columns, and a column after it. If the head does not have
  this room beside the stale mark, the actions and the tools, these take a second row. The stale mark is at the start of that row, the tools
  are at its end, and the rule is under both rows. If there is still no room, the panel's own tools
  are left out before those of the arranged grid.

## Words

`expand` Expand, `menu` Panel actions, `empty` No data for this range., `failed` This panel could
not load., `retry` Retry, `stale` Not up to date. The panel's own words object is private.
`PANEL_STATE_WORDS` (`failed`, `retry`, `stale`) is exported.

## Where sokkel-egui differs today

Partial as of 9b53aef. A figure is 8 after a subtitle, where the spec says 16. sokkel-egui is
deprecated, so this stays.

As of 9bb6d83, DashboardPanel draws the frame, a padded or flush body, the foot and the spans. The
head has the title and subtitle, and a PanelFigure beside the title. It also has actions, expand,
the panel menu (PanelMenu, PanelWindow) and the tools of an arranged grid. The PanelFigure moves
under the title when the two do not fit.

It draws the state loading (dimmed, with a sliding bar after 300 ms) and the state empty. It also
draws failed with Retry and technical details, and the stale mark with `since`.

## Where sokkel-tui differs today

As of 83a2c31, built. The panel is as proposal c4 reads it. It has the app's actions, the panel
menu's own items, the expanded dialog, and the tool keys and stops. Its words are by message id
(c14).

The tools of an arranged grid are as its cells note reads them (C35). After expand and the menu's
button come the grip (grip-vertical), configure where the app gives onConfigure (settings), the size
tool (stretch-horizontal, ASCII =) and remove (x). Each is three columns and a Tab stop, and the
status line names it on focus. At rest they are muted-foreground. While the pointer is over a tool,
it is in the tool's hover paint, and remove is in button's destructive-hover paint.

The grip moves the panel a place on the arrows and on , and . (comma and period). The status line
says dashboardArrange.moved until the next key. Enter and Space do nothing on the grip. A press and
a drag carry the panel live over the others.

The size menu is a dropdown of the widths that the grid offers, with the panel's own chosen, lined
up at the tool's end. In a narrow head, the stale mark, the actions and the tools take a second row,
and the panel's own tools are left out first. The expanded dialog has none of these tools.

## Where sokkel-gpui differs today

As of 9faeada: built.
