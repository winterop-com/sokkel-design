# Detection timeline

A timeline of where things were seen over a video, as a playback bar that is marked with them. The spans that need a look are on a lane of their own, and each kind of thing has a lane. A playhead is at the moment shown, and the time is along the foot. Presses seek the player. The structured spec is [`detection-timeline.json`](detection-timeline.json).

Sources: sokkel-ui `packages/core/src/components/DetectionTimeline.tsx`, `packages/core/src/lib/detections.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A grid of two columns, the names of the lanes and then their tracks. They are 12 apart across and 4 down, at text.xs. |
| lane | One row: a name, then a track. The name is the label, in muted-foreground, or Alerts at 450 in critical-ink, cut with an ellipsis. The track is 20 tall on muted/60, rounded by radius-mini. The alerts' lane comes first when any span is an alert. Then each label has a lane, in the order first seen or as labels gives them. |
| span | A stretch on its lane from its start to its end over the video's length. It is 4 in from the track's top and bottom, no narrower than 4, rounded by radius-mini, at 85 percent. It is critical on the alerts' lane. On other lanes it has its affiliation's track color, or primary without one. |
| playhead | With time: a line 2 wide in foreground across each track, 2 past its top and bottom, at the moment shown. With onSeek it is a slider of one tab stop, as the playhead of parts/playback-timeline is. It is 12 wide across every lane's track and 2 past them, at the moment shown (the start without time). It is named by the position word, and a screen reader reads the time. A press on a lane gives it the focus. |
| axis | Under the tracks: about six ticks on a step that a reader counts in (1, 2, 5, 10, 15 or 30 seconds, then minutes). Each tick is the time at text.2xs in muted-foreground. The first is at the start, and the last is held inside the end. |

## Options

- `spans`: The stretches seen. Each has its id, label, affiliation, start and end, and says whether
  it is an alert.
- `duration`: How long the video is, in seconds.
- `time`: The playhead, in seconds.
- `onSeek`: Makes each span a button that seeks to its start. A press on a lane then seeks to that moment, and the playhead is a slider that the keys move.
- `step` (default `1`): How far an arrow moves the playhead, in seconds. With Shift, the arrows move it a tick of the axis. Page Up and Page Down move it ten steps.
- `labels`: Which labels get lanes, in this order.

## Sizes

- container: gap `12`, text `text.xs`. The gap is across, between a lane's name and its track. The lanes are 4 apart down. Below md they are spacing-finger apart (lane's note).
- lane: height `20`, radius `radius-mini`, phoneHitHeight `spacing-finger`. With onSeek, below md, each track has a touch target spacing-finger tall across its width (FINGER_TALL in lib/finger), under its spans. The track is not drawn larger. The lanes are spacing-finger apart there: the row of each lane is padded 12 above and below its track, with no gap down. Thus each touch target meets the next one and does not overlap it.
- playhead: width `2`. 

## States

- rest: The lanes with their spans.
- hover: The pointer is over a span that is a button: at full strength.
- focus: Keyboard focus is on the playhead: the focus outline is around it, across the lanes. On a
  span: the focus ring is around it.

## Keyboard

- Tab: Reaches the playhead, then each span in turn, when the timeline seeks.
- ArrowLeft, ArrowDown (the playhead has focus): Moves back a step. With Shift, a tick.
- ArrowRight, ArrowUp (the playhead has focus): Moves on a step. With Shift, a tick.
- PageDown, PageUp (the playhead has focus): Moves back or on ten steps.
- Home (the playhead has focus): To the start.
- End (the playhead has focus): To the end.
- Enter (a span has focus): Seeks to the span's start.

In sokkel-ui (`DetectionTimeline.tsx`), the playhead is a `role="slider"`. It is laid across the lanes' tracks, under their presses. It has `aria-valuemin` 0, `aria-valuemax` the duration, `aria-valuenow` the time, and `aria-valuetext` the time as the axis writes it.

It takes the keys as `PlaybackTimeline`'s playhead does (`onKeyDown` there). An arrow moves it by `step` seconds, Shift by the axis's tick, and a page key by ten steps. The time is held between the start and the end. A press on a lane gives the playhead the focus.

## Words

- `timeline` (`detectionTimeline.timeline`): "Detections over time"
- `alerts` (`detectionTimeline.alerts`): "Alerts"
- `seek` (`detectionTimeline.seek`): "Go to {name} at {time}"
- `position` (`detectionTimeline.position`): "Time shown"

## In cells

Focus on the playhead (sokkel-tui's proposal c107) is its column in reverse video in the row of each
lane. If no time is given, that column is at the start: sokkel-ui's slider takes the time as 0
there, with no playhead drawn. The status line says `position` and the time shown: the name of the
slider, and its value as the axis writes it. A press on a lane gives the playhead the focus, as the
web's press does. One question is open: where the contract puts a focused playhead with no time
given, because `time` names no default.

## Where each renderer stands

- sokkel-egui, as of 6bfea0d: built. DetectionTimeline draws the lanes, the spans, the playhead and
  the time along the foot.
  - With seekable, the playhead is a slider and the first stop. It is named words.position (Time
    shown), and its value is the time. The arrows move it by step (a second by default), Shift by a
    tick, and PageUp and PageDown by ten steps. Home and End move it to the ends.
  - A press on a lane seeks there and gives the playhead the focus.
  - Each span is a stop after the playhead, and Enter seeks to its start.
- sokkel-tui, as of 6e84d0f (built): Drawn as its cells note says.
  - The lanes are row on row with the alerts first, the spans are rounded outward, the playhead is
    scroll-track, and the axis is drawn.
  - Tab reaches the playhead (with seeking, where a lane is drawn), then each span. Enter on a span
    seeks to its start. A press on a lane seeks and gives the playhead the focus.
  - The playhead is a slider (proposal c107), held inside the video. The arrows step (`step`, a
    second by default), and PageUp and PageDown move ten steps. Shift with an arrow moves a tick of
    the axis where the terminal reports the Shift. Home and End move to the ends.
  - While the playhead has focus, its column is in reverse video in the row of each lane, at the
    start where no time is given. The status line says `words.position` and the time shown
    (`Time shown: 0:40`).
  - Every span is at full strength, its hover form, as C10 decides for cells.
- sokkel-gpui, as of e224d77: built.
