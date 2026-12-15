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

## In cells

A column with no blank rows (4 px): the label row, the code's rows, the note. The label row holds
the label (plain, the body role in `muted-foreground`; in a tile, the label role in `foreground`),
`words.expired` a column after it, and the copy button at the row's end, a ghost icon button with
`copy`, `check` while the app says it is copied; the label is cut with the ellipsis rather than
wrapped, so the button keeps its row. The code is the statistic role, `faint` once expired; `lg`'s
statistic-hero is the same in a cell, which has one size. The widest tracking is under a column, and
groups half a character apart are a column apart, each kept whole, wrapping between groups. A tile
is the stat's tile: `border-strong` on `card`, two columns across and a blank row down at regular,
none at compact. The copy button is the one stop: Enter or Space hands the app the code, and the
status line says `words.copy`, then `words.copied` (sokkel-tui's proposal c70).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of 586f905: built. CodeReadout: a column, the label (text.xs in muted-foreground,
  or the label's text in foreground as a tile) wrapping with words.expired after it at 500, the copy
  button at the label row's end (an xs IconButton, Copy then Check, words.copy then words.copied for
  1.5 s), the code in the code face spaced widest in tabular figures at text.statistic
  (text.statistic-hero at lg), 4 more above it in a tile, in groups of group half a character apart
  wrapping between them, said one character at a time; the note (text.xs, the help text in a tile)
  in muted-foreground; expired faint without the copy button; copy(false); Tile on card with a
  border-strong edge, radius-surface, padded 16.
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c70): a column with no blank rows,
  the label row with words.expired and the copy button, the code in the statistic role (lg drawn as
  md, a cell having one size) with groups a column apart and wrapping between them, the note; the
  tile in border-strong on card; the copy button the one stop, Enter or Space handing the app the
  code, the status line saying words.copy, then words.copied. Its copy glyph is its own, ⧉ (ASCII
  c), the forms glyphs.json gives copy since c70.
