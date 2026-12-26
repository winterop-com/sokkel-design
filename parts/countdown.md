# Countdown

The time that is left before a deadline. A bar (or a small ring) empties by itself from `start` to `end`.
The time left is written as a clock writes it (`0:42`, `9:05`, `1:02:03`). It is in the critical tone for
its last `critical` seconds.

When the time is up, the part becomes quiet, says that the time is up, and
calls `onExpire` once. The app gives the two moments and keeps no clock of its own. The structured spec
is [`countdown.json`](countdown.json).

Sources: sokkel-ui `packages/core/src/components/Countdown.tsx`, `Countdown.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | `bar`: the label and the time on one row (12 apart), then the bar, 6 below. `ring`: one line, 8 apart. |
| label | `text.sm` in `muted-foreground`, one line. |
| time | Whole seconds left, rounded up, as a clock writes them: `text.sm` at 450, tabular. It is `critical-ink` in the last `critical` seconds. When the time is up, it is `words.ended` in `muted-foreground`. |
| track | `bar`: 4 tall, fully rounded, in `muted`; `ring`: a circle 16 square, stroke 2, in `muted`. |
| fill | The share left: `primary`, `critical` near the end. A progressbar, 0 to 100, its value text `words.left` or `words.ended`. |

## Options

- `start`, `end`: instants (absolute time). A renderer reads them, and `now`, in the time format of its platform. On the web, this is a Date, milliseconds since the epoch or an ISO 8601 instant. In egui, it is milliseconds since the epoch (sokkel-egui's proposal f15).
- `now`: an instant. The part is drawn at that instant. Without it, the part keeps time itself until the end.
- `critical` (10 seconds), `label`, `shape` (`bar`, `ring`), `onExpire` (once).

## States

- rest (time left), critical (the last `critical` seconds), ended (the time is up).

## Words

- `left` (`countdown.left`): "{remaining} left", the bar's value text.
- `ended` (`countdown.ended`): "Time is up".

## In cells

`bar` is two rows, without a blank row between them. On the first row, the label is at the start, in the
body role in `muted-foreground`, and is cut if there is no room. The time is at the end, at least one
column after the label. The bar is the second row, drawn as the meter's track. It is `rule-heavy` in the
fill's ground as far as the share left, and in `muted` after it (the light `rule` without color). When
the time is up, all of it is track.

`ring` is one row: the ring in one cell, a column, the label (cut if there is no room), a column, the
time. The ring is one glyph of `ring-levels` by the share left (none, a quarter, a half, three quarters,
all), in the fill's ground. A share above none shows at least a quarter, and a share below all shows at
most three quarters. In sixteen colors, the partial rings are marks and keep their index.

The time is the body role (450 is not bold in a cell). A terminal has no progressbar role, so the app
shows the value text in the status line. A renderer in cells keeps no clock: the app gives `now` in each
frame from its tick. `onExpire` is called once for each end (sokkel-tui's proposal c71).

## Where each renderer stands

- sokkel-ui: built (preview). Its own clock reads the time every 250 ms until the end.
- sokkel-egui, as of 586f905: built. Countdown has the two shapes.
  - In bar, the label (text.sm in muted-foreground, cut) is at the start and the time is at the row's end. The
    track is 6 under them, 4 tall in muted and fully rounded, with the fill from the start by the share left.
  - In ring, a 16 ring of stroke 2 in muted has its fill around it from the top. Then come the label and the
    time, 8 apart.
  - The time is whole seconds, rounded up, as a clock writes it, at 450 in tabular figures. For the last
    critical seconds (10), the time is in critical-ink and the fill in critical. When the time is up, the time
    is words.ended in muted-foreground.
  - For a screen reader, it is a progress indicator from 0 to 100. Its value is words.left with the time, or
    words.ended.
  - Moments are milliseconds since the epoch. Without now, the part reads the clock and asks to be drawn every
    250 ms until the end.
  - expired is its form of onExpire, once for each end (proposal f15).
- sokkel-tui, as of fe1be36: built. Countdown follows its cells note (c71).
  - bar is two rows, the label and the time over the meter's track.
  - ring is one row, with the ring in one cell by the share left.
  - The time is in the body role, and in critical-ink in the last critical seconds. When the time is up,
    the time is words.ended and the bar is all track.
  - The part keeps no clock: the app gives now in each frame from its tick. expired() returns true once
    for each end (onExpire).
  - The ring's glyphs are glyphs.json's ring-levels.
- sokkel-gpui, as of e224d77: built.
