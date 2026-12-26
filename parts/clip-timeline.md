# Clip timeline

The multi-track timeline of a video editor. Each track is a row, under a ruler of timecode that fits the
zoom. The track's header is at the start of the row, and its lane is after it. The header has the kind's
icon and the track's name. With `onTrackChange`, it also has toggles to mute or hide the track and to lock
it.

Clips are blocks in their color with their label. An audio clip draws its waveform, and a title is dashed.
The chosen clips have an outline. A press or a drag on the ruler moves the playhead, which is a line
across every track.

With `onClipsChange`, a drag moves a clip along its track or onto another track of the same kind. A drag
of either end trims the clip. Both drags snap, and a card at the pointer shows the new start or length. A
clip never lands on another clip. With `onDrop`, a thing from another part of the same drag area can land
on a track that takes it.

The lanes scroll both ways. The ruler stays at the top, the headers stay at the start, and the playhead's
timecode stays over both. The structured spec is [`clip-timeline.json`](clip-timeline.json).

Sources: sokkel-ui `packages/core/src/components/ClipTimeline.tsx` (`ClipTimeline`,
`CLIP_TIMELINE_WORDS`, `clipFitZoom`, `clipTickStep`, `placeClip`, `snapTime`, `formatTimecode`),
`clip-timeline-drag.tsx` (`ClipDragArea`, `ClipDrag`, `ClipLane`), `DragDrop.tsx`, `IconButton.tsx`
(the toggles) and `lib/kind.ts` (the kind colors).

## Anatomy

| Piece | What it is |
|---|---|
| box | On `card`, with an edge in `border`, `radius-surface`, `text.body`. One scroller inside holds the headers and the lanes |
| corner | Over the headers, level with the ruler: the playhead as `HH:MM:SS:FF` in the code face |
| headers | The headers' column, 176 wide (112 below 640), with a rule at its end, pinned at the start |
| trackHeader | 56 tall: the kind's icon (14) and the name in `text.badge`. Under them are the toggles: parts/button's ghost icon buttons, square at `xs` |
| ruler | 32 tall, pinned at the top. It has labeled ticks (`border-strong` rules, timecode in `text.2xs`) and minor ticks at fifths (6 tall, drawn while they are at least 8 px apart). It also has the playhead's line and knob (12 by 16) |
| lane | 56 tall, with a rule under it; a locked track's lane is on `muted/50` |
| clip | Inset 4 from the lane's top and bottom, at least 2 wide, `radius-control`, with its color's wash, edge and ink. A title is dashed and has a T. The label is 8 in and 4 down, in `text.badge` on a 16 line |
| waveform | An audio clip's loudness for its part of the source, mirrored, in the clip's ink at 60 percent |
| grip | 8 wide at each end of a clip that can change; under the pointer, the clip's ink at 25 percent |
| landing | Where a drag would put the clip or the thing: a dashed 2 wide outline. It is `primary` (with a `primary/10` wash for a thing from outside), or `destructive` where it would cover another clip |
| snapLine | A `ring` line where an edge snapped |
| card | `Start 00:00:04:00` or `Length 00:00:05:15` on the drag engine's card, 12 right of and below the pointer |

## Options

`tracks` (`{ id, name, kind, muted?, locked?, hidden? }`, kind `video`, `audio` or `title`) and `clips`
(`{ id, track, start, duration, inPoint?, sourceDuration?, label, color?, waveform? }`). A clip's color is
one of `blue`, `green`, `jade`, `pink`, `teal`, `violet`; without it, the track's kind gives the color.
`duration`, `playhead` and `onPlayheadChange`; `selected` and `onSelectedChange`; `onClipsChange`,
`onSplit`, `onDelete`; `onDrop`, `accepts` and `dropDuration`; `onTrackChange`; `zoom`, `onZoomChange` and
`onFitChange`; `fps` (30); `snap` (on).

**Zoom.** Without `zoom`, the timeline uses the fit: the length fits the lanes' width. The fit is never
tighter than 16 px a second, or than the length fitted to 960 px when that is tighter still. Past that
limit, the lanes scroll sideways. Cmd or Ctrl with the wheel, or a pinch, zooms around the pointer between
0.05 and 600 px a second, never under half the fit. The steps for the labeled ticks are 1, 2, 5 and 10
frames, then 1 s to 1 h. The ticks use the first step that is at least 88 px wide.

**Snapping and placing.** A dragged edge snaps to the playhead, another clip's edge or 0 within 8 px, else
to a frame. A moved clip never lands on another. If the user lets go of a clip on another clip, it goes
beside that clip. It goes to the nearest free place there, when one is within its own length. Else it goes
back.

A trim never passes the source's ends or a neighbor. A locked track's clips do not move, and the track
takes nothing from outside.

## States and tokens

| State | Paint |
|---|---|
| rest | box, corner, headers and ruler on `card`, rules `border`; ticks `border-strong`, labels `muted-foreground`; minor ticks `border`; playhead `primary` |
| clip colors | `kind-<color>/25` wash, `kind-<color>/60` edge, `kind-<color>-ink` ink |
| focus (keyboard) | a clip or the knob: the frame's focus outline in `ring`, `focus-ring-width`, `focus-ring-offset` outside |
| chosen | a 2 wide `primary` ring, over its neighbors |
| faded | a clip that is being dragged, or one on a hidden or muted track: half strength (each color's `faded` forms, for cells) |
| locked | the lane on `muted/50` |
| dragging, blocked, arriving | the landing in `primary`, in `destructive` when blocked, with a `primary/10` wash for a thing from outside; the snap line in `ring` |
| narrow | below 640 the headers are 112 wide |

## Keyboard

- Tab reaches the toggles, the playhead's knob, then each clip.
- Enter or Space on a clip chooses it. With Shift, Cmd or Ctrl, it adds the clip to the choice or removes it.
- Left and Right move the playhead a frame (a second with Shift). Home and End move it to 0 and the length.
- Alt with Left and Right moves the chosen clips a frame, all of them or none.
- I trims the chosen clips' start to the playhead, and O trims their end. These are the in and out points
  that an editor knows. The trim stays within the source and the neighbors, as a drag does. A clip on a
  locked track does not change, and neither does a clip that the playhead is beyond (`trimTo` in
  `ClipTimeline.tsx`). No bracket key is used (principle 17).
- S splits the chosen clips at the playhead. Delete or Backspace deletes them, and with Shift also closes the gap.
- Escape during a pointer drag puts the clip back.

## Words

`label` Timeline, `playhead` Playhead, `kinds.video` Video, `kinds.audio` Audio, `kinds.title` Title,
`mute` Mute, `lock` Lock, `hide` Hide, `clip` {label}, {start} to {end}, `start` Start {at}, `length`
Length {length}, `moved` {clip} moved to {at}, `movedTo` {clip} moved to {track} at {at}, `trimmed` {clip}
trimmed to {length}, `split` {clip} split at {at}, `deleted` Clip deleted / {count} clips deleted,
`deletedRipple` the same with ", the gap closed", `blocked` {clip} cannot go there, `dropped` {item} added
to {track} at {at}, `at` Playhead at {at}, `zoomIn` Zoom in, `zoomOut` Zoom out, `zoomFit` Fit.

sokkel-ui has one function for `moved` and `movedTo` (with its `track` or without it), and one for
`deleted` and `deletedRipple` (`ripple`). The spec keeps each wording as a word of its own, so a renderer
with templates needs no condition.

## Renderer-specific

- **sokkel-ui:** The ruler, corner and headers are sticky in one scroller. A ResizeObserver measures the
  lanes (640 until it does). The drag layer is fetched when a timeline that changes its clips is drawn for
  the first time. Each clip and grip is a drag item, and each track is a drop target. A mouse or pen drags
  after 4 px, and a touch drags after a hold of 300 ms. A screen reader reads each change.

## Where sokkel-egui differs today

As of ebf2a56, built. ClipTimeline (4686236, c9d6add) has tracks with the kind icon and toggles, the ruler
with minor ticks, the knob and the corner timecode. It has clips in kind colors with waveforms, moves,
trims and snap with the card and landing, and drops. It also has zoom and fit, narrow headers and the
keys.

## Where sokkel-tui differs today

As of ad6784e, built, as the cells note gives it (open questions, C27), with no differences. The icons are
drawn in their Unicode or ASCII forms, as every sokkel-tui icon is, because sokkel-tui has no Nerd Font
set yet.

## Where sokkel-gpui differs today

As of e224d77: built.
