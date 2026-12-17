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

- `start`, `end`: instants (absolute time); a renderer reads them, and `now`, as its platform holds time, a Date, milliseconds since the epoch or an ISO 8601 instant on the web, and milliseconds since the epoch in egui (sokkel-egui's proposal f15).
- `now`: an instant; draws it at that instant; without it, it keeps time itself until the end.
- `critical` (10 seconds), `label`, `shape` (`bar`, `ring`), `onExpire` (once).

## States

- rest (time left), critical (the last `critical` seconds), ended (the time is up).

## Words

- `left` (`countdown.left`): "{remaining} left", the bar's value text.
- `ended` (`countdown.ended`): "Time is up".

## In cells

`bar` is two rows with no blank row between: the label in the body role in `muted-foreground` at the
start, cut, and the time at the end a column at least after it; then the bar as the meter's track,
`rule-heavy` in the fill's ground as far as the share left and in `muted` past it (the light `rule`
without color); ended, all track. `ring` is one row: the ring in one cell, a column, the label cut,
a column, the time. The ring is one glyph of `ring-levels` by the share left (none, a quarter, a
half, three quarters, all) in the fill's ground, a share above none a quarter at least and one below
all three quarters at most; in sixteen colors the partial rings are marks and keep their index. The
time is the body role (500 is not bold in a cell). A terminal has no progressbar role: the value
text is the app's to say in the status line. A renderer in cells keeps no clock: the app gives `now`
each frame from its tick, and `onExpire` is heard once for each end (sokkel-tui's proposal c71).

## Where each renderer stands

- sokkel-ui: built (preview), its own clock reading the time every 250 ms until the end.
- sokkel-egui, as of 586f905: built. Countdown: bar, the label (text.sm in muted-foreground, cut)
  and the time at the row's end, then the track 4 tall in muted 6 under them with the fill from the
  start by the share left, fully rounded; ring, a 16 ring of stroke 2 in muted with the fill going
  round from the top, then the label and the time 8 apart; the time whole seconds rounded up as a
  clock writes it at 500 in tabular figures, in critical-ink with the fill in critical for the last
  critical seconds (10), words.ended in muted-foreground once over; a progress indicator from 0 to
  100 for a screen reader, its value words.left with the time or words.ended. Moments are
  milliseconds since the epoch; without now it reads the clock and asks to be drawn every 250 ms
  until the end; expired answers onExpire, once for each end (proposal f15).
- sokkel-tui, as of fe1be36: built. As its cells note reads it (c71): bar, two rows, the label and
  the time over the meter's track; ring, one row, the ring one cell by the share left; the time in
  the body role, critical-ink in the last critical seconds, words.ended once over, the bar then all
  track. The part keeps no clock: the app gives now each frame from its tick, and expired() answers
  true once for each end (onExpire). The ring's glyphs are glyphs.json's ring-levels.
