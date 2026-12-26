# Problem

Tells a person that something went wrong, in a box of its own in the content. It starts with what
happened, in one sentence after the mark of the tone. Then it gives where the problem is and what a
correct value looks like. Machine words that are marked by backticks are drawn in the code face.

The raw message that a program produced (from a validator, a stack trace) is folded away under
Technical details, for the people who need it. The app's actions follow. The part is an error or a
warning. It is on the faint wash of the tone, with a rule in the tone at its start. The structured
spec is [`problem.json`](problem.json).

Sources: sokkel-ui `packages/core/src/components/Problem.tsx` (`Problem`, `ProblemProps`,
`PROBLEM_WORDS`), `ProseText.tsx` (the backticked detail) and `Unfoldable.tsx` (the technical
details). `Problem` also exports `ProblemLine`, which shows a problem in one line with no box.
`ProblemLine` is not this part.

## Anatomy

| Piece | What it is |
|---|---|
| box | A column padded 12 across and 10 down, 6 between its lines, `text.body`. It has a 2px rule in the tone at its start, and the end corners are rounded by `radius-control`. `role=alert` for an error, `role=status` for a warning |
| head | The mark, then the title, 8 apart, aligned to the top |
| mark | 16 square, 2 down: `CircleAlert` in `critical-ink`, or `TriangleAlert` in `warning-ink` |
| title | `title`, `text.action`, in the ink of the surface that it stands on |
| detail | `detail`, 24 in (under the title), `text.body` in `muted-foreground`; the backticked parts of a string are drawn as code |
| code | A backticked part: the code face on `muted`, `radius-sm`, padded 4 across |
| technical | With `technical`: an unfoldable row 20 in, with the heading `words.technical` in `text.help` and `muted-foreground`, closed at first |
| technicalText | When open: the raw message in a `pre`, the code face, `text.help` in `muted-foreground` on `muted`, `radius-sm`, padded 8 across and 6 down. The whitespace is kept, and long words break at any character |
| actions | With `actions`: 24 in, 4 more above them, 8 apart, wrapping |

## Options

`title`, `detail`, `technical`, `actions`, `tone` (`error` (default) or `warning`), `words`.

## States and tokens

| State | Box | Mark |
|---|---|---|
| rest (error) | `critical/6` ground, `critical` rule | `critical` |
| warning | `warning/6` ground, `warning` rule | `warning` |

It stands on `background`. It also stands on `card` (the failure of a dashboard panel) and `popover`
(the status of a dialog). Thus the resolver writes the opaque forms of its washes over all three.

## Keyboard

- Tab moves to the row of the technical details, then to each action.
- Enter or Space on that row opens or closes the technical details.

## In cells

Each row is on the flat ground of the tone. A `rule-start` in the rule color of the tone stands in
the first column, then 1 column of padding. The box has no blank rows inside. The mark takes 1
column, with a gap of 1 before the title, which is bold.

The detail, the technical row and the actions are 2 columns in, under the title. The technical row
is a chevron, a gap of 1 and the words. When it is open, the raw message is 2 columns further in on
the muted ground, and keeps its own line breaks. The actions are one-row buttons after one blank
row.

When the pointer is over the technical row, its chevron and words take `foreground` on the ground of
the box (sokkel-tui's proposal c105). The reason is the web's `hover` wash over the row. It is
resolved flat over the page, the card, the popover and the sidebar, but not over the tint of the
tone. Open: a `flatOn` for the box under `unfoldable.base.hover.row`, so that a renderer can draw
the wash.

## Words

`technical` Technical details (`problem.technical`).

## Where the other renderers differ today

- sokkel-egui, as of 9bb6d83: built. Both tones are on the tone's 6 percent wash with the 2px rule,
  and the end corners are rounded. The mark is in the ink of its kind, then the title. The detail is
  24 in, with code chips. The technical details unfold, and the actions are 24 in. A screen reader
  gets an error as an alert and a warning as a status.
- sokkel-tui, as of fe1be36: built. It follows its cells note. When the pointer is over the
  technical row, its chevron and words are in foreground (Problem::hovers, technical_hovered), and
  the ground of the box is kept (c105).

## Where sokkel-gpui differs today

As of e224d77: built.
