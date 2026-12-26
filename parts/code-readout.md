# Code readout

A short code that a person reads out or types by hand elsewhere, such as a pairing or a pickup code. It
is large, in the code face, with its characters spaced and, with `group`, set in groups. Its label is
over it, a button that copies it is at the label's end, and a note is under it. A screen reader reads it
one character at a time. `expired` draws a code that no longer works quiet, without the copy button, and
shows the word for this beside the label. The structured spec is
[`code-readout.json`](code-readout.json).

Sources: sokkel-ui `packages/core/src/components/CodeReadout.tsx`, `CodeReadout.shared.ts`, `CopyButton.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A column, 4 apart. |
| tile | With `variant="tile"`: on `card` with a `border-strong` edge, `radius-surface`, padded 16, in `card-foreground`. |
| label | What the code is for. Plain: `text.xs` in `muted-foreground`. In a tile: `text.label` in `foreground`. |
| expired | `words.expired` beside the label, `text.xs` at 450 in `muted-foreground`. |
| copy | The copy button (`CopyButton`, ghost, xs) at the label row's end. There is none when expired or when `copy` is false. |
| code | The code in the code face, letters spaced widest, tabular: `text.statistic`, or `text.statistic-hero` at `lg`. Groups are half a character apart, each on one line. It is `faint` when expired. A screen reader reads it one character at a time. |
| note | A line under the code in `muted-foreground`: `text.xs`, or `text.help` in a tile. |

## Options

- `value`, `label`, `note`, `group` (characters a group), `expired`, `copy` (true).
- `size` (`md`, `lg`) and `variant` (`plain`, `tile`).

## Keyboard

- Enter or Space on the copy button: copies the code.

## Words

- `expired` (`codeReadout.expired`): "Expired".
- `copy` and `copied`, the copy button's (`copyButton.copy`, `copyButton.copied`).

## In cells

A column with no blank rows (4 px): the label row, the code's rows, the note.

The label row has the label (plain, the body role in `muted-foreground`; in a tile, the label role
in `foreground`). `words.expired` is a column after it, and the copy button is at the row's end. The
button is a ghost icon button with `copy`, and with `check` while the app says that the code is
copied. The label is cut with the ellipsis and does not wrap, so the button keeps its row.

The code is the statistic role, and is `faint` when expired. `lg`'s statistic-hero is the same in a
cell, which has one size. The widest tracking is less than a column. Groups that are half a
character apart are a column apart in cells. Each group is kept whole, and the code wraps between
groups.

A tile is the stat's tile: `border-strong` on `card`, with two columns across. It has a blank row
down at regular and none at compact. The copy button is the one stop. Enter or Space gives the app
the code, and the status line shows `words.copy`, then `words.copied` (sokkel-tui's proposal c70).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of 586f905: built. CodeReadout is a column.
  - The label (text.xs in muted-foreground, or the label's text in foreground as a tile) wraps, with
    words.expired after it at 450. The copy button is at the label row's end (an xs IconButton, Copy
    then Check, words.copy then words.copied for 1.5 s).
  - The code is in the code face, spaced widest, in tabular figures at text.statistic
    (text.statistic-hero at lg), with 4 more above it in a tile. It is in groups of group, half a
    character apart, and wraps between them. A screen reader reads it one character at a time.
  - The note (text.xs, the help text in a tile) is in muted-foreground.
  - An expired code is faint, without the copy button. CodeReadout has copy(false).
  - Tile is on card with a border-strong edge, radius-surface, padded 16.
- sokkel-tui, as of fe1be36: built. It follows its cells note (c70). It is a column with no blank
  rows.
  - The label row has words.expired and the copy button.
  - The code is in the statistic role (lg is drawn as md, because a cell has one size). Its groups
    are a column apart, and it wraps between them.
  - Then comes the note. The tile is in border-strong on card.
  - The copy button is the one stop. Enter or Space gives the app the code, and the status line
    shows words.copy, then words.copied. Its copy glyph is glyphs.json's copy.
- sokkel-gpui, as of e224d77: built.
