# Refresh control

Refreshing a dashboard. It shows when the dashboard last refreshed, then one bordered group: a
button that refreshes now and turns while it does, a pause that holds refreshing by itself without
losing the interval, and a menu choosing how often it refreshes by itself. The structured spec is
[`refresh-control.json`](refresh-control.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/TimeRange.tsx` (`RefreshControl`,
`RefreshWords`), `TimeRange.shared.ts` (`REFRESH_INTERVALS`, `REFRESH_WORDS`, `refreshInterval`),
`hooks/use-refresh.ts` (`useRefresh`).

## Anatomy

| Piece | What it is |
|---|---|
| control | The updated words, then the group, 8 apart |
| updated | `text.xs`, `muted-foreground`; hidden below sm (640) |
| group | A 1px `border` edge at `radius-control` round ghost sm buttons |
| refresh | refresh-cw alone, named `words.refresh`; turns while refreshing |
| pause | With `onPausedChange` and an interval set: pause or play, a `border` rule before it, pressed while paused |
| interval | Named `words.every`: Off, or the interval (10s, 5m) in tabular figures, a chevron in `muted-foreground`, 8 across, a `border` rule before it; `muted-foreground` while paused |
| menu | parts/dropdown-menu at the button's end, 144 wide, the intervals as radio items; a choice closes it |

## Options

`onRefresh`, `refreshing`, `interval` (seconds, 0 never), `onIntervalChange`, `intervals` (0, 10,
30, 60 and 300 by default), `paused` with `onPausedChange`, `updated`, `words`.

`useRefresh(run, { interval, paused })` runs the app's refresh on the interval and pause the
control sets: one at a time, never while the page is hidden, at once when the page shows again if
one fell due, and gives `refresh`, `refreshing` and `updated`.

## States and tokens

| State | Paint |
|---|---|
| rest | the updated words and the group in `border` |
| hover, focus | parts/button ghost's |
| refreshing | the refresh icon turns, also with motion reduced, as every spinner does |
| paused | play, the pause pressed, the interval in `muted-foreground` |
| open | the interval menu |

## Keyboard

- Tab reaches refresh, the pause where shown, then the interval.
- Enter or Space on refresh refreshes now; on the pause, holds or resumes.
- Enter, Space or ArrowDown on the interval opens the menu (parts/dropdown-menu's keys).

## In cells

No cells reading yet; it waits for sokkel-tui's proposal.

## Words

`refresh` Refresh, `every` Refresh every, `off` Off, `pause` Pause, `resume` Resume, `seconds`
{value}s and `minutes` {value}m, the two forms of `refresh.seconds` by its unit.

## Where sokkel-egui differs today

Partial as of ec8e76b: `RefreshControl` draws the updated words, the group, the pause and the menu.
Left:

- **Refreshing:** no `refreshing`, so the icon stands still.
- **The interval's words:** written in the code, not from `RefreshWords`.

## Where sokkel-tui differs today

Missing as of f668d06: no refresh control.

## Where sokkel-gpui differs today

As of 07075b4: partial.

- A hidden window: it refreshes on its interval in a hidden window too, as gpui does not tell a
  window that it is hidden.
