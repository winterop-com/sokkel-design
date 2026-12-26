# Refresh control

The control that refreshes a dashboard. It shows when the dashboard last refreshed, then one group
with a border. The group has:

- a button that refreshes now, and turns during the refresh
- a pause that stops automatic refreshes and keeps the interval
- a menu that sets how often the dashboard refreshes by itself.

The structured spec is [`refresh-control.json`](refresh-control.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/TimeRange.tsx` (`RefreshControl`,
`RefreshWords`), `TimeRange.shared.ts` (`REFRESH_INTERVALS`, `REFRESH_WORDS`, `refreshInterval`),
`hooks/use-refresh.ts` (`useRefresh`).

## Anatomy

| Piece | What it is |
|---|---|
| control | The updated words, then the group, 8 apart |
| updated | `text.xs`, `muted-foreground`; hidden below sm (640) |
| group | A 1px `border` edge at `radius-control` round ghost sm buttons |
| refresh | refresh-cw alone, named `words.refresh`. It turns while refreshing |
| pause | With `onPausedChange` and an interval set: pause or play, with a `border` rule before it. It is pressed while paused |
| interval | Named `words.every`: Off, or the interval (10s, 5m) in tabular figures, with a chevron in `muted-foreground`. It is padded 8 across, with a `border` rule before it. It is `muted-foreground` while paused |
| menu | parts/dropdown-menu at the button's end, 144 wide, with the intervals as radio items. A choice closes it |

## Options

`onRefresh`, `refreshing`, `interval` (seconds, 0 never), `onIntervalChange`, `intervals` (0, 10,
30, 60 and 300 by default), `paused` with `onPausedChange`, `updated`, `words`.

`useRefresh(run, { interval, paused })` runs the app's refresh on the interval and pause that the
control sets. It runs one refresh at a time, and never while the page is hidden. If a refresh
became due while the page was hidden, it runs at once when the page shows again. It gives
`refresh`, `refreshing` and `updated`.

## States and tokens

| State | Paint |
|---|---|
| rest | the updated words and the group in `border` |
| hover, focus | parts/button ghost's |
| refreshing | The refresh icon turns, also with reduced motion, as every spinner does |
| paused | play, the pause pressed, the interval in `muted-foreground` |
| open | the interval menu |

## Keyboard

- Tab reaches refresh, then the pause if it is shown, then the interval.
- Enter or Space on refresh refreshes now. On the pause, it pauses or resumes.
- Enter, Space or ArrowDown on the interval opens the menu (parts/dropdown-menu's keys).

## In cells

There is no cells reading yet. It waits for sokkel-tui's proposal.

## Words

`refresh` Refresh, `every` Refresh every, `off` Off, `pause` Pause, `resume` Resume, `seconds`
{value}s and `minutes` {value}m, the two forms of `refresh.seconds` by its unit.

## Where sokkel-egui differs today

Partial as of ec8e76b: `RefreshControl` draws the updated words, the group, the pause and the menu.
These are left:

- **Refreshing:** there is no `refreshing`, so the icon does not move.
- **The interval's words:** they are written in the code, not from `RefreshWords`.

## Where sokkel-tui differs today

Missing as of f668d06: no refresh control.

## Where sokkel-gpui differs today

As of e224d77: built.

- If no part of a window can be seen, it does not refresh by itself. A refresh that became due runs
  when the window is seen again.
