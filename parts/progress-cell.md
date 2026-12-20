# Progress cell

How far a thing with counted steps has come, small enough for a table's cell: a thin bar on its
track and the count after it (`2/3`). Partial in primary, good once every step is done, critical
when it failed; the count fainter with nothing done; faded for a row that is no longer going. A
column of them sorts by the share done. The structured spec is [`progress-cell.json`](progress-cell.json).

Sources: sokkel-ui `packages/core/src/components/ProgressCell.tsx`, `ProgressCell.shared.ts`.

## Why a part of its own

A table of things with counted steps (a run's steps, a checklist, questions answered) needs to show
how far each row has come in a narrow column. `meter` and sokkel-ui's `Progress` are blocks with a
label line over the track, a share as a percent and tones from bounds; `table` names what a column
holds (`cell`, `sortValue`) but no kinds of cell. The cell is neither: one line, a count of whole
steps said as numbers and a slash, a failed state, and a quiet look for a row no longer going. Like
the chip and the badge it is a part a table's `cell` draws, so it is a part of its own and the table
spec stays about the table. It reuses the meter's paints and `Progress`'s track.

## Anatomy

| Piece | What it is |
|---|---|
| container | One line across the width it is given: the track, then the count, 8 apart. A progressbar from 0 to the total, named `words.label`, its value text `words.value` ("2 of 3"); the count itself is not read. |
| track | 4 tall, fully rounded, on `muted`, filling what the count leaves and at least 48 wide (sokkel-ui's `ProgressTrack`). |
| indicator | The share done, fully rounded: `primary` while partial (`good` with `tone="good"`), `good` once every step is done, `critical` when failed. |
| count | `done/total` in the code face at `text.xs`, tabular, one line: `muted-foreground`; `faint` with nothing done; `critical-ink` when failed. At least `countChars` figures wide. |

## Options

- `value`: the steps done, whole; past `max` it reads as `max`.
- `max`: the steps in all; under 1 there are none, the track empty and the count `0/0`.
- `tone` (`primary`, `good`): the partial bar's paint; `primary` by default.
- `failed`: the indicator in `critical` and the count in `critical-ink`, at any count.
- `quiet`: the whole cell at `disabled-opacity`.
- `countChars`: the count's least width in figures; by default the room `max/max` takes.
- `words`: the cell's words over the catalog's.

## Sizes and layout

- track: height 4; at least 48 wide.
- count: `text.xs` in the code face.
- gap between them: 8.

## States

- rest: partial, the indicator in `primary`.
- good: partial with `tone="good"`, the indicator in `good`.
- done: every step done, the indicator full in `good`.
- zero: nothing done yet, the track empty and the count in `faint`.
- failed: the indicator in `critical` and the count in `critical-ink`, at any count.
- quiet: with any of the others, the whole cell at `disabled-opacity`.

## Words

- `label` (`progressRing.label`): "Progress", its name to a screen reader.
- `value` (`downloadButton.progress`): "{count} of {total}", its value: "2 of 3".

Both are other parts' messages, so a translation of either serves the cell too.

## Settled for this part

- **Partial fill.** `primary`, as `Progress` and the board item panel's progress fill; `tone="good"`
  for a table where every step done is a good thing. A full bar is `good` either way, so done reads
  apart from partial without bounds.
- **The count.** `done/total`, numbers and a slash with no word, so it needs no message; the steps
  done never past the total. It is `aria-hidden`: the progressbar's value text says it in words.
  `text.xs` in the code face, as the table's own counts are set.
- **Quiet.** The whole cell, bar and count, at `disabled-opacity`. Opacity keeps each tone's hue,
  so a quiet full bar still reads as done and a quiet failed one as failed. A quiet cell is not
  disabled: it takes no focus in any state.
- **Room.** The count is at least `countChars` figures wide, so cells in a column line their bars up
  when the counts differ (`12/12` is 5); an app gives the widest count the column holds, and by
  default a cell takes the room of its own `max/max`. The track is at least 48 wide, so a column
  that sizes to its content keeps room for it.
- **Density.** Nothing changes: the track stays 4 tall and the gap 8 at both densities; the table's
  row height (`density.row`) is what compact shortens.
- **Sort.** A column of progress cells sorts by the share done, done over the total, a thing with no
  steps as 0: 7 of 12 sorts between 1 of 2 and 2 of 3. sokkel-ui gives `progressShare(value, max)`
  for the column's `sortValue`.
- **On a selected row.** The track stays `muted`. Where it nears a selected row's ground the fill
  and the count still read; no paint of its own for a selected row.

## In cells

One row: the track as the meter's, `rule-heavy` in the indicator's ground over the share, rounded to
whole columns, and in `muted` past it (the light `rule` without color), then a column, then the count
right-aligned in its room of `countChars` columns in the body role. Quiet draws each piece in its
faded form. A terminal has no progressbar role: the count is what is read.

## Where each renderer stands

- sokkel-ui, as of 5c66397: built (preview), `ProgressCell` with `progressShare`, `progressState` and
  `progressCountChars`.
- sokkel-egui, as of 9938192: missing.
- sokkel-tui, as of 042d86b: missing.
- sokkel-gpui, a renderer not yet listed in `renderers`: built as `ProgressCell`, from the proposal
  this spec settles. It differs from this spec in the count's role (`text.sm`, where the spec has
  `text.xs`) and the gap at compact density (6, where the spec keeps 8).
