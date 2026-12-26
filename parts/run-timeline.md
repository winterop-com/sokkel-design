# Run timeline

Jobs and their runs along one time axis. Each job is a lane, with its name and a detail line at the
start. Its runs are at the times when they occurred. Each run is a mark in the color of its state.
If the run has an end, it is a bar as long as the run took.

Runs still to come are hollow, and a line at the current time goes across every lane. A legend names
the states. It is over a ruler of ticks that fit the width, on the clock of the time zone.

A press on the name of a lane, or anywhere in its track, selects the lane. With `onShift`, a drag
moves the upcoming runs of the selected lane sideways as one. They snap, and a card at the pointer
shows how far they move. The arrow keys move them from the keyboard. The runs stay where they are
until the app moves them. The structured spec is [`run-timeline.json`](run-timeline.json).

Sources: sokkel-ui `packages/core/src/components/RunTimeline.tsx` (`RunTimeline`,
`RUN_TIMELINE_WORDS`, `timelineTicks`, `formatShift`), `run-timeline-drag.tsx` (`ShiftDragArea`,
`ShiftDrag`, the drag layer), `DragDrop.tsx` (the drag engine, its card and its press rules),
`Dot.tsx` (the legend's dots) and `StatusProvider.tsx` (each state's color and label).

## Anatomy

| Piece | What it is |
|---|---|
| box | The whole timeline on `card`, edged in `border`, `radius-surface`, `text.body`. It fills the width of its container |
| legend | A strip over the ruler, with an entry for each state that the runs show, and Scheduled when a run is upcoming. While the selected lane can be shifted, the hint is at its end (from 640 wide) |
| axis | The ruler, 32 tall: the names' column, which is empty, then the labels of the ticks |
| tick, gridLine | The label of a tick, and its line down every lane. The label is the day at the zone's midnight or for a step of a day, else the time on a 24-hour clock |
| nowLine, nowLabel | The line of the current time and its `Now` tab on the ruler, in capitals |
| lane | The row of a job, with a rule under it. The selected lane is on `accent`. A total lane has a rule over it in `border-strong` |
| name | The name and detail, 192 wide (112 below 640), padded 12 by 8. It has a 2 wide start edge, which the selected lane draws in `primary`. It is a button when `onSelect` is given |
| track | The rest of the lane, at least 48 tall. A press in the track of another lane selects that lane |
| run | A mark 4 wide or a bar, 16 tall, `radius-mini`, in the color of its state; hollow while upcoming |
| ghost | During a drag, the place of each carried run before the drag, dashed |
| handle | The upcoming runs of the selected lane as one thing to drag, and a tab stop. It is a dashed `primary/50` box on `primary/5`, with a grip at its start. It goes from now to 8 past the last upcoming run, 4 in from the top and bottom of the track |
| card | While a pointer drags: `Shift +2h` on the card of the drag engine, 12 right of and below the pointer |

## Options

`lanes` (`{ id, name, label?, detail?, runs, total? }`) with `runs` (`{ id, at, end?, status? }`);
`from`, `to` and `now`; `selected` and `onSelect`; `onShift` (`{ lane, by }` in ms) and `snap` (by
default, a quarter of the step of the ticks); `legend` (the states to name, or `false`); `timeZone`
and `locale`.

## Sizes

| | Value |
|---|---|
| legend | 12 across, 8 down, 16 between entries (4 between wrapped lines), `text.help`; each entry has an 8 dot 6 before its label |
| axis | 32 tall. The ticks are at the finest step that leaves at least 64 px for each tick. The labels stay 40 px from the Now tab and out of the outer 2 percent |
| name | 192 wide (112 below 640), 12 by 8 |
| track | at least 48 tall |
| run | 16 tall, 4 wide as a mark |
| nowLabel | 4 across, `text.2xs` at 500, a 16 line |
| handle | 4 from the top and bottom of the track, 8 past the last run; grip 14 |
| card | 8 by 4, `text.help` in the code face |

No size changes with density.

## States and tokens

| State | Paint |
|---|---|
| rest | box `card` / `border`; legend ink `muted-foreground` over a `border` rule; ticks `muted-foreground` `text.2xs`; grid lines `border`; now line and tab `primary`, the ink of the tab `primary-foreground` |
| hover | the name of another lane on `muted`, its track on `muted/50`; the handle on `primary/10` |
| focus (keyboard) | the name of a lane or the handle: the focus outline of the frame in `ring`, `focus-ring-width`, drawn `focus-ring-offset` inside |
| selected | the lane on `accent`, the start edge of its name `primary`. When the pointer is over the name, it keeps `accent` |
| total | a rule over it in `border-strong`, the name in the body face at 500 |
| upcoming | a hollow run, edged in `muted-foreground` |
| dragging | the carried runs and the handle are where the shift puts them, never before now. A dashed `border-strong` ghost is at the place of each one |
| narrow | below 640, the names' column is 112 and the hint is left out |

The color of a run is the color of its state in the status map (`status-succeeded`, `status-failed`,
...). An app can change this color at run time with its `StatusProvider`. The color is not a spec
paint (principle 20).

## Keyboard

- Tab moves to the name of each lane. The handle of the selected lane comes after its name.
- Enter or Space on a name selects the lane.
- On the handle, Left and Right shift the upcoming runs by one snap. With Shift, they shift them by
  the step of a tick. If a shift would put the first upcoming run at or before now, it does nothing.
- Escape during a pointer drag puts the runs back.

## Words

`now` Now, `scheduled` Scheduled, `hint` Drag the selected job's upcoming runs to shift them,
`upcoming` Upcoming runs of {lane}, `by` Shift {amount}, `shifted` Upcoming runs of {lane} shifted
{amount}. An amount has a sign, and is in days, hours and minutes (`+2h`, `-1d 6h`, `+0m`).

## Renderer-specific

- **sokkel-ui:** a ResizeObserver measures the axis (640 until it is measured).
  - The drag uses the one drag engine of the library. The layer of the engine is fetched the first
    time that a timeline with `onShift` is drawn. A mouse or pen drags after 4 px, and a touch after
    a 300 ms hold.
  - A screen reader reads the shift.
  - The day and the time of a run are written apart. They are joined by the mark that the locale's
    short date and time use (`dateTimeWriter`): Nov 17, 14:00 in every browser.

## Where sokkel-egui differs today

As of d501ba6, built from this spec. These were added later (to d501ba6):

On the handle, Left and Right shift the upcoming runs by one snap, and with Shift by the step of a
tick. A shift that would put the first upcoming run at or before now does nothing. The handle keeps
the arrows, so they do not move egui's focus. A touch must hold for 300 ms without movement before
it drags. If a touch moves first, there is no drag. Escape during a drag puts the runs back.

## Cells

In sixteen colors, the selected lane draws no wash. Its start edge shows the selection, so its runs
keep the colors of their states (colorDepth.ansi16.stateWash).

## Where sokkel-gpui differs today

As of e224d77: built.

- A finger drags immediately, because gpui has no drag after a hold.
