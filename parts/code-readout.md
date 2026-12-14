# Code readout

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A short code shown to be read out or typed by hand elsewhere, such as a pairing or a pickup code: large
in the code face, its characters spaced and, with `group`, set in groups, its label over it, a button
that copies it at the label's end, and a note under it. A screen reader hears it one character at a
time. `expired` draws a code that no longer works quiet, without the copy button, and says so beside the
label. The structured spec is [`code-readout.json`](code-readout.json).

Sources: sokkel-ui `packages/core/src/components/CodeReadout.tsx`, `CodeReadout.shared.ts`, `CopyButton.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A column, 4 apart. |
| tile | With `variant="tile"`: on `card` with a `border-strong` edge, `radius-surface`, padded 16, in `card-foreground`. |
| label | What the code is for: plain, `text.xs` in `muted-foreground`; in a tile, `text.label` in `foreground`. |
| expired | `words.expired` beside the label, `text.xs` at 500 in `muted-foreground`. |
| copy | The copy button (`CopyButton`, ghost, xs) at the label row's end; none when expired or `copy` is false. |
| code | The code in the code face, letters spaced widest, tabular: `text.statistic`, or `text.statistic-hero` at `lg`; groups half a character apart, each on one line. `faint` when expired. Said one character at a time. |
| note | A line under the code in `muted-foreground`: `text.xs`, or `text.help` in a tile. |

## Options

- `value`, `label`, `note`, `group` (characters a group), `expired`, `copy` (true).
- `size` (`md`, `lg`) and `variant` (`plain`, `tile`).

## Keyboard

- Enter or Space on the copy button: copies the code.

## Words

- `expired` (`codeReadout.expired`): "Expired".
- `copy` and `copied`, the copy button's (`copyButton.copy`, `copyButton.copied`).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
