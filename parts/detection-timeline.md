# Detection timeline

Where things were seen over a video, as a playback bar marked with them: the spans that call for a look on a lane of their own, a lane per kind of thing, a playhead at the moment shown and the time along the foot; presses seek the player. The structured spec is [`detection-timeline.json`](detection-timeline.json).

Sources: sokkel-ui `packages/core/src/components/DetectionTimeline.tsx`, `packages/core/src/lib/detections.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A grid of two columns, the lanes' names then their tracks, 12 apart across and 4 down, at text.xs. |
| lane | One row: its name (the label, or Alerts at 450 in critical-ink) in muted-foreground cut with an ellipsis, then a track 20 tall on muted/60 rounded by radius-mini. The alerts' lane comes first when any span is an alert; then a lane per label, in the order first seen or as labels gives them. |
| span | A stretch on its lane from its start to its end over the video's length, 4 in from the track's top and bottom, no narrower than 4, rounded by radius-mini at 85 percent: critical on the alerts' lane, else its affiliation's track color, or primary without one. |
| playhead | With time: a line 2 wide in foreground across each track, 2 past its top and bottom, at the moment shown. With onSeek it is a slider of one tab stop, as parts/playback-timeline's playhead is: 12 wide across every lane's track and 2 past them at the moment shown (the start without time), named by the position word, saying the time; a press on a lane focuses it. |
| axis | Under the tracks: about six ticks on a step a reader counts in (1, 2, 5, 10, 15 or 30 seconds, then minutes), each the time at text.2xs in muted-foreground, the first at the start and the last held inside the end. |

## Options

- `spans`: The stretches seen: each with its id, label, affiliation, start, end and whether it is an alert.
- `duration`: How long the video is, in seconds.
- `time`: The playhead, in seconds.
- `onSeek`: Makes spans buttons that seek to their start, a press on a lane seek to that moment, and the playhead a slider the keys move.
- `step` (default `1`): How far an arrow moves the playhead, in seconds; with Shift the arrows move a tick of the axis, and Page Up and Page Down ten steps.
- `labels`: Which labels get lanes, in this order.

## Sizes

- container: gap `12`, text `text.xs`. The gap is across, between a lane's name and its track; the lanes stand 4 apart down, and below md a finger apart (lane's note).
- lane: height `20`, radius `radius-mini`, phoneHitHeight `spacing-finger`. With onSeek, below md each track takes a hit area a finger tall across its width (FINGER_TALL in lib/finger), under its spans, drawn no larger; the lanes stand a finger apart there (each lane's row padded 12 above and below its track, no gap down), so each area meets the next rather than overlapping it.
- playhead: width `2`. 

## States

- rest: The lanes with their spans.
- hover: The pointer over a span that is a button: at full strength.
- focus: Keyboard focus on the playhead: the focus outline around it, across the lanes; on a span: the focus ring around it.

## Keyboard

- Tab: Reaches the playhead, then each span in turn, when the timeline seeks.
- ArrowLeft, ArrowDown (the playhead has focus): Back a step; with Shift, a tick.
- ArrowRight, ArrowUp (the playhead has focus): On a step; with Shift, a tick.
- PageDown, PageUp (the playhead has focus): Back or on ten steps.
- Home (the playhead has focus): To the start.
- End (the playhead has focus): To the end.
- Enter (a span has focus): Seeks to the span's start.

In sokkel-ui (`DetectionTimeline.tsx`) the playhead is a `role="slider"` laid across the lanes' tracks under their presses, with `aria-valuemin` 0, `aria-valuemax` the duration, `aria-valuenow` the time and `aria-valuetext` the time as the axis writes it; it takes the keys as `PlaybackTimeline`'s playhead does (`onKeyDown` there), the step `step` seconds, Shift the axis's tick, ten steps a page, the time held between the start and the end, and a press on a lane focuses it.

## Words

- `timeline` (`detectionTimeline.timeline`): "Detections over time"
- `alerts` (`detectionTimeline.alerts`): "Alerts"
- `seek` (`detectionTimeline.seek`): "Go to {name} at {time}"
- `position` (`detectionTimeline.position`): "Time shown"

## In cells

Focus on the playhead (sokkel-tui's proposal c107) is its column in reverse video in each lane's
row, at the start where no time is given: sokkel-ui's slider takes the time as 0 there, with no
playhead drawn. The status line says `position` and the time shown, the slider's name and its value
as the axis writes it, and a press on a lane puts focus on the playhead, as the web's press does.
Open: where the contract stands a focused playhead with no time given, since `time` names no
default.

## Where each renderer stands

- sokkel-egui, as of 6bfea0d: built. DetectionTimeline: lanes, spans, the playhead and the time
  along the foot. With seekable, the playhead is a slider and the first stop, named words.position
  (Time shown), its value the time: the arrows move it by step (a second by default), Shift by a
  tick, PageUp and PageDown by ten steps, Home and End to the ends; a press on a lane seeks there
  and gives the playhead the focus; then each span, Enter seeking to its start.
- sokkel-tui, as of 6e84d0f (built): Drawn as its cells note says: lanes row on row with the alerts
  first, spans rounded outward, the playhead as scroll-track, the axis. Tab reaches the playhead
  (with seeking, where a lane is drawn), then each span; Enter on a span seeks to its start; a press
  on a lane seeks and puts focus on the playhead. The playhead a slider (proposal c107): the arrows
  step (`step`, a second by default), Shift with an arrow a tick of the axis where the terminal
  reports the Shift, PageUp and PageDown ten steps, Home and End the ends, held inside the video;
  its column in reverse video in each lane's row while it has focus, at the start where no time is
  given; the status line says `words.position` and the time shown (`Time shown: 0:40`). Every span
  at full strength, its hover form, as C10 decides for cells.
- sokkel-gpui, as of 07075b4: built.
