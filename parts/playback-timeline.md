# Playback timeline

A control to look back in time, such as at a map's tracks an hour ago. It has an axis with day and hour ticks on the zone's clock, and the live edge is marked. A strip of activity is over the axis, as bars.

The reader drags the playhead or moves it with the keys. Play moves the time on, Step back and Step forward move it by a step, and Live returns to now. A drag or step that reaches the live edge, or ends within 8 of it, also returns to live. Its axis is the axis of the run timeline (parts/run-timeline). The structured spec is [`playback-timeline.json`](playback-timeline.json).

Sources: sokkel-ui `packages/core/src/components/PlaybackTimeline.tsx`, `packages/core/src/components/time-axis.tsx`, `packages/core/src/lib/time-axis.ts`, `packages/core/src/lib/dates.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A column on card with a border edge, rounded by radius-surface, in card-foreground. |
| bar | Over a border rule, padded 8 across and 4 down. First are Step back, Play or Pause, and Step forward as ghost icon buttons (sm), 4 apart. Then comes the readout in the code face at text.help: Live in good-ink while live, and the time shown (Nov 20, 12:30:00) otherwise. The Live button is at the end. It is small, with a dot before it (good and pulsing while live, faint otherwise). It is ghost and pressed while live, and outline otherwise. |
| strip | 32 tall, on muted at half strength, rounded by radius-mini, padded 12 across inside the box, 8 below the bar. The lines of the ticks are in border, and the line of the live edge is in primary. The activity is one bar for each bin, 80 percent of the bin's width. Its height is its count as a share of the tallest bar's count. A bar is in primary at 55 percent up to the time shown, and in muted-foreground at 30 after it. Past the live edge there is a hatch in border. |
| ticks | Under the strip, 32 tall, as the axis of the run timeline. The labels are in the code face at text.2xs in muted-foreground: the name of the day at the zone's midnight, and the time otherwise. The live edge has a chip, Live, on primary. |
| playhead | A line 2 wide down the strip at the time shown. It has a knob 10 across at its top, with an edge 2 wide in card. It is foreground while playing back, and good while live. |
| readout | The time shown, or Live. It is beside the controls, in the code face. |
| barPlayed | An activity bar at or before the playhead, in its full ink. |
| barAhead | An activity bar after the playhead. It is quieter, because its time is not yet played back. |
| liveChip | The chip at the live edge. It is Live while the playhead is there. |

## Options

- `from`: The start of the axis.
- `to`: The end of the axis.
- `live`: The live edge. It is to by default.
- `value`: The time shown, or null while live.
- `onValueChange`: Called with the time that a scrub, a step or play moves to, or with null on the return to live.
- `playing`: Whether it plays.
- `rate`: How many times real time the time moves while playing.
- `step`: How far a step moves, in ms.
- `activity`: Counts in bins of one size, from the from time to the to time.
- `label`: What is played back. It names the playhead.

## States

- live: At the live edge. The readout shows Live, and Play and Step forward are disabled.
- back: The time is played back. The readout shows the time, and the bars after it are quieter.
- playing: The time moves on at rate. At the live edge it stops and returns to live.
- focus: Keyboard focus is on the playhead. The focus outline is around it.
- rest: The timeline is drawn.

## Keyboard

- ArrowLeft, ArrowDown (the playhead has focus): Goes back a step, or a tick with Shift.
- ArrowRight, ArrowUp (the playhead has focus): Goes on a step, or a tick with Shift. At the live edge, it returns to live.
- PageDown, PageUp (the playhead has focus): Goes back or on ten steps.
- Home (the playhead has focus): Goes to the start of the axis.
- End (the playhead has focus): Returns to live.

## Words

- `live` (`playbackTimeline.live`): "Live"
- `goLive` (`playbackTimeline.goLive`): "Back to live"
- `play` (`playbackTimeline.play`): "Play"
- `pause` (`playbackTimeline.pause`): "Pause"
- `stepBack` (`playbackTimeline.stepBack`): "Step back"
- `stepForward` (`playbackTimeline.stepForward`): "Step forward"
- `position` (`playbackTimeline.position`): "Time shown"

## Where each renderer stands

- sokkel-egui, as of cc609fb: built.
  - PlaybackTimeline is as sokkel-ui's. It is a box on card with an edge in border, rounded by
    radius-surface.
  - The bar is over a border rule, padded 8 across and 4 down. It has Step back, Play or Pause, and Step
    forward as ghost IconButtons at sm, 4 apart (Play and Step forward are disabled while live).
  - The readout is in the code face at text.help (Live in good-ink, else the time shown as Nov 20,
    12:30:00 in foreground).
  - At the end is the small Live button with a 6 dot before it (good and breathing with the live pulse
    while live, faint otherwise). The button is ghost and pressed while live, and outline with the Back
    to live tooltip otherwise.
  - Under the bar, 12 in and 8 down, is the run timeline's axis from the shared time_axis module. The
    strip is 32, on muted/50, rounded by radius-mini, with the lines of the ticks in border.
  - The strip has one bar for each bin, 80 percent of the bin's width. A bar's height is its count as a
    share of the tallest bar's count. A bar is primary/55 up to the time shown and muted-foreground/30
    after it.
  - Past the live edge there is a hatch in border, and the edge's line is in primary.
  - Then comes a 32 row of the ticks' labels in the code face at text.2xs in muted-foreground. A label
    is the day at the clock's midnight, else HH:MM. The clock is that of the zone given
    (PlaybackTimeline::zone), and it follows a change of the zone's offset inside the axis. The day is
    in PlaybackTimelineWords::months and day.
  - The LIVE chip is on primary, and is pinned inside the axis at either end.
  - The playhead is a 2 line down the strip with a 10 knob at its top, with a 2 edge in card. It is
    foreground, or good while live. It is a slider in the tab order, and label (or Time shown) names it.
    A press or drag on the axis moves it and gives it the focus. If the reader releases it within 8 of
    the live edge, it returns to live.
  - With the focus, ArrowLeft/ArrowDown and ArrowRight/ArrowUp move a step (a tick with Shift), and
    PageDown/PageUp ten steps. Home goes to the start and End to live. The focus outline in ring shows
    under the keyboard, not after a press.
  - Playing moves the time on every 250 ms at rate. At the live edge it stops and returns to live.
  - The app keeps the time (value, None while live). The response tells where the time moved and whether
    playing changed. The timeline holds the playing state unless the app gives it.
- sokkel-tui, as of 8de9263: built. As proposal c17 reads it: seven rows in a box, with the strip as two
  rows of spark-levels. The zone is an offset from UTC. Shift with an arrow moves the playhead a tick's
  step where the terminal reports it. PageUp, PageDown, Home and End are the spec's own (ten steps, the
  start, live). Thus, by the cell rule, the tick is Shift with the arrow alone.
- sokkel-gpui, as of e224d77: built.
