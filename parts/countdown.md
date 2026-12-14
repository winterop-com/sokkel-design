# Countdown

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

The time left before a deadline: a bar (or a small ring) that empties by itself from `start` to `end`,
and the time left as a clock writes it (`0:42`, `9:05`, `1:02:03`), in the critical tone for its last
`critical` seconds, and quiet once the time is up, when it says so and calls `onExpire` once. The app
gives the two moments and keeps no clock of its own. The structured spec is [`countdown.json`](countdown.json).

Sources: sokkel-ui `packages/core/src/components/Countdown.tsx`, `Countdown.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | `bar`: the label and the time on one row (12 apart), then the bar, 6 below. `ring`: one line, 8 apart. |
| label | `text.sm` in `muted-foreground`, one line. |
| time | Whole seconds left, rounded up, as a clock writes them: `text.sm` at 500, tabular; `critical-ink` in the last `critical` seconds; `words.ended` in `muted-foreground` once the time is up. |
| track | `bar`: 4 tall, fully rounded, in `muted`; `ring`: a circle 16 square, stroke 2, in `muted`. |
| fill | The share left: `primary`, `critical` near the end. A progressbar, 0 to 100, its value text `words.left` or `words.ended`. |

## Options

- `start`, `end`: moments (a date, milliseconds or an ISO 8601 instant).
- `now`: draws it at that moment; without it, it keeps time itself until the end.
- `critical` (10 seconds), `label`, `shape` (`bar`, `ring`), `onExpire` (once).

## States

- rest (time left), critical (the last `critical` seconds), ended (the time is up).

## Words

- `left` (`countdown.left`): "{remaining} left", the bar's value text.
- `ended` (`countdown.ended`): "Time is up".

## Where each renderer stands

- sokkel-ui: built (preview), its own clock reading the time every 250 ms until the end.
- sokkel-egui, sokkel-tui: not built yet.
