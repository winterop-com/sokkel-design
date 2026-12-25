# Playback timeline

A time to look back at, such as a map's tracks an hour ago: an axis with day and hour ticks on the zone's clock, the live edge marked, a strip of activity as bars over it, and a playhead to drag or move with the keys. Play moves the time on, Step back and Step forward move it by a step, and Live returns to now; a drag or step that reaches the live edge, or ends within 8 of it, returns to live too. Its axis is the run timeline's (parts/run-timeline). The structured spec is [`playback-timeline.json`](playback-timeline.json).

Sources: sokkel-ui `packages/core/src/components/PlaybackTimeline.tsx`, `packages/core/src/components/time-axis.tsx`, `packages/core/src/lib/time-axis.ts`, `packages/core/src/lib/dates.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A column on card with a border edge, rounded by radius-surface, in card-foreground. |
| bar | Over a border rule, padded 8 across and 4 down: Step back, Play or Pause, Step forward as ghost icon buttons (sm), 4 apart; the readout in the code face at text.help, Live in good-ink while live, the time shown (Nov 20, 12:30:00) otherwise; the Live button at the end, small, a dot before it (good and pulsing while live, faint otherwise), ghost and pressed while live, outline otherwise. |
| strip | 32 tall, on muted at half strength, rounded by radius-mini, padded 12 across inside the box, 8 below the bar: the ticks' lines in border, the live edge's line in primary, the activity as one bar per bin 80 percent of its width, as tall as its count of the tallest, in primary at 55 percent up to the time shown and muted-foreground at 30 after it; past the live edge a hatch in border. |
| ticks | Under the strip, 32 tall, as the run timeline's axis: labels in the code face at text.2xs in muted-foreground, a day's name at the zone's midnight and the time otherwise; the live edge's chip, Live, on primary. |
| playhead | A line 2 wide down the strip at the time shown, with a knob 10 across at its top edged 2 in card: foreground while playing back, good while live. |
| readout | The time shown, or Live, beside the controls, in the code face. |
| barPlayed | An activity bar at or before the playhead, in its full ink. |
| barAhead | An activity bar after the playhead, quieter, the time not yet played back. |
| liveChip | The chip at the live edge, Live while the playhead is there. |

## Options

- `from`: Where the axis starts.
- `to`: Where it ends.
- `live`: The live edge; to by default.
- `value`: The time shown, or null while live.
- `onValueChange`: Hears the time a scrub, step or play moves to, or null on returning to live.
- `playing`: Whether it plays.
- `rate`: How many times real time playing runs.
- `step`: How far a step moves, in ms.
- `activity`: Counts in bins of one size from from to to.
- `label`: What is played back, naming the playhead.

## States

- live: At the live edge: the readout says Live, Play and Step forward are shut.
- back: Played back: the readout says the time, the bars after it quieter.
- playing: The time moves on at rate; at the live edge it stops and returns to live.
- focus: Keyboard focus on the playhead: the focus outline around it.
- rest: The timeline drawn.

## Keyboard

- ArrowLeft, ArrowDown (the playhead has focus): Back a step; with Shift, a tick.
- ArrowRight, ArrowUp (the playhead has focus): On a step; with Shift, a tick; at the live edge, live.
- PageDown, PageUp (the playhead has focus): Back or on ten steps.
- Home (the playhead has focus): To the axis's start.
- End (the playhead has focus): Back to live.

## Words

- `live` (`playbackTimeline.live`): "Live"
- `goLive` (`playbackTimeline.goLive`): "Back to live"
- `play` (`playbackTimeline.play`): "Play"
- `pause` (`playbackTimeline.pause`): "Pause"
- `stepBack` (`playbackTimeline.stepBack`): "Step back"
- `stepForward` (`playbackTimeline.stepForward`): "Step forward"
- `position` (`playbackTimeline.position`): "Time shown"

## Where each renderer stands

- sokkel-egui, as of cc609fb: built. PlaybackTimeline after sokkel-ui's: a box on card edged in
  border, rounded by radius-surface; the bar over a border rule, padded 8 across and 4 down, holds
  Step back, Play or Pause and Step forward as ghost IconButtons at sm 4 apart (Play and Step
  forward shut while live), the readout in the code face at text.help (Live in good-ink, else the
  time shown as Nov 20, 12:30:00 in foreground) and at its end the small Live button with a 6 dot
  before it (good and breathing with the live pulse while live, faint otherwise), ghost and pressed
  while live, outline with the Back to live tooltip otherwise. Under it, 12 in and 8 down, the run
  timeline's axis from the shared time_axis module: a 32 strip on muted/50 rounded by radius-mini
  with the ticks' lines in border, one bar per bin 80 percent of its width as tall as its count of
  the tallest (primary/55 up to the time shown, muted-foreground/30 after), a hatch in border past
  the live edge and its line in primary; then a 32 row of the ticks' labels in the code face at
  text.2xs in muted-foreground (the day at the clock's midnight, else HH:MM, on the clock of the
  zone given, PlaybackTimeline::zone, a change of its offset inside the axis followed, the day in
  PlaybackTimelineWords::months and day) and the LIVE chip on
  primary, pinned inside the axis at either end. The playhead is a 2 line down the strip with a 10
  knob at its top edged 2 in card, foreground or good while live; it is a slider named by label (or
  Time shown) in the tab order, and a press or drag on the axis moves it and focuses it, letting go
  within 8 of the live edge returns to live. With focus: ArrowLeft/ArrowDown and ArrowRight/ArrowUp
  a step (a tick with Shift), PageDown/PageUp ten steps, Home the start, End live; the focus outline
  in ring shows under the keyboard, not after a press. Playing moves the time on every 250 ms at
  rate and stops at the live edge, returning to live. The time is the app's (value, None while live)
  and the response says where it moved and whether playing changed; playing is held by the timeline
  unless the app gives it.
- sokkel-tui, as of 8de9263: built. As proposal c17 reads it: seven rows in a box, the strip two
  rows of spark-levels; the zone is an offset from UTC. Shift with an arrow moves the playhead a
  tick's step where the terminal reports it; PageUp, PageDown, Home and End are the spec's own (ten
  steps, the start, live), so by the cell rule the tick is Shift with the arrow alone.
- sokkel-gpui, as of e224d77: built.
