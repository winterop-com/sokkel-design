# Progress cell

How far a thing with counted steps has come, small enough for a table's cell. It is a thin bar on
its track, with the count after it (`2/3`). The bar is in primary while partial, in good when every
step is done, and in critical when it failed. The count is fainter with nothing done.

The cell is faded for a row that no longer runs. A column of them sorts by the share done. The
structured spec is [`progress-cell.json`](progress-cell.json).

Sources: sokkel-ui `packages/core/src/components/ProgressCell.tsx`, `ProgressCell.shared.ts`.

## Why a part of its own

A table of things with counted steps (a run's steps, a checklist, questions answered) must show in a
narrow column how far each row is. Two parts were near, but neither fits. `meter` and sokkel-ui's
`Progress` are blocks with a label line over the track, a share as a percent, and tones from bounds.
`table` names what a column has (`cell`, `sortValue`) but no kinds of cell.

The cell is neither. It is one line, with a count of whole steps in numbers and a slash. It has a
failed state, and a quiet look for a row that no longer runs. Like the chip and the badge, it is a
part that a table's `cell` draws. Thus it is a part of its own, and the table spec stays about the
table. It uses the meter's paints and `Progress`'s track.

## Anatomy

| Piece | What it is |
|---|---|
| container | One line across the width that it is given: the track, then the count, 8 apart. It is a progressbar from 0 to the total, named `words.label`, with the value text `words.value` ("2 of 3"). A screen reader does not read the count itself. |
| track | 4 tall, fully rounded, on `muted`. It fills what the count leaves, and is at least 48 wide (sokkel-ui's `ProgressTrack`). |
| indicator | The share done, fully rounded: `primary` while partial (`good` with `tone="good"`), `good` when every step is done, `critical` when failed. |
| count | `done/total` in the code face at `text.xs`, tabular, on one line: `muted-foreground`; `faint` with nothing done; `critical-ink` when failed. It is at least `countChars` figures wide. |

## Options

- `value`: the steps done, a whole number. A value past `max` is read as `max`.
- `max`: the steps in all. Under 1 there are none: the track is empty and the count is `0/0`.
- `tone` (`primary`, `good`): the partial bar's paint, `primary` by default.
- `failed`: the indicator in `critical` and the count in `critical-ink`, at any count.
- `quiet`: the whole cell at `disabled-opacity`.
- `countChars`: the count's smallest width in figures. By default it is the room that `max/max` takes.
- `words`: the cell's words, which replace the catalog's.

## Sizes and layout

- track: height 4; at least 48 wide.
- count: `text.xs` in the code face.
- gap between them: 8.

## States

- rest: partial, the indicator in `primary`.
- good: partial with `tone="good"`, the indicator in `good`.
- done: every step is done, and the indicator is full in `good`.
- zero: nothing is done yet, the track is empty and the count is in `faint`.
- failed: the indicator in `critical` and the count in `critical-ink`, at any count.
- quiet: with any of the others, the whole cell at `disabled-opacity`.

## Words

- `label` (`progressRing.label`): "Progress", its name to a screen reader.
- `value` (`downloadButton.progress`): "{count} of {total}", its value: "2 of 3".

Both are messages of other parts, so a translation of either applies to the cell too.

## Settled for this part

- **Partial fill.** `primary`, as in `Progress` and the board item panel's progress fill.
  `tone="good"` is for a table where every step done is a good thing. A full bar is `good` in both
  cases, so done looks different from partial without bounds.
- **The count.** It is `done/total`, numbers and a slash with no word, so it needs no message. The
  steps done are never past the total. The count is `aria-hidden`, because the progressbar's value
  text gives it in words. It is `text.xs` in the code face, as the table's own counts are.
- **Quiet.** The whole cell, bar and count, is at `disabled-opacity`. Opacity keeps the hue of each
  tone. Thus a quiet full bar still shows as done, and a quiet failed one as failed. A quiet cell is
  not disabled: it takes no focus in any state.
- **Room.** The count is at least `countChars` figures wide, so the bars in a column line up when
  the counts differ (`12/12` is 5). An app gives the widest count in the column. By default, a cell
  takes the room of its own `max/max`. The track is at least 48 wide, so a column that sizes to its
  content keeps room for it.
- **Density.** Nothing changes: the track stays 4 tall and the gap 8 at both densities. Compact
  makes only the table's row height (`density.row`) shorter.
- **Sort.** A column of progress cells sorts by the share done, which is done over the total. A
  thing with no steps sorts as 0. Thus 7 of 12 sorts between 1 of 2 and 2 of 3. sokkel-ui gives
  `progressShare(value, max)` for the column's `sortValue`.
- **On a selected row.** The track stays `muted`. Where its color is near a selected row's ground,
  the fill and the count are still clear. There is no paint of its own for a selected row.

## In cells

One row: the track, one column, then the count. The track is as the meter's. It is `rule-heavy` in
the indicator's ground over the share, rounded to whole columns, and in `muted` past it (the light
`rule` without color). The count is right-aligned in its room of `countChars` columns, in the body
role. Quiet draws each piece in its faded form. A terminal has no progressbar role: the count is
what is read.

## Where each renderer stands

- sokkel-ui, as of 5208266: built (preview), `ProgressCell` with `progressShare`, `progressState` and
  `progressCountChars`.
- sokkel-egui, as of 9938192: missing.
- sokkel-tui, as of 042d86b: missing.
- sokkel-gpui, as of e224d77: built.
