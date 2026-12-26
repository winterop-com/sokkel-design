# Statement slide

One large statement, centered on the stage. It is a statement at the display size, or a big number in the accent at two and a half times the display size. The number has the statement under it at the stat size. A muted detail line can come last. The structured spec is [`statement-slide.json`](statement-slide.json).

Sources: sokkel-ui `packages/presentation/src/StatementSlide.tsx`, `packages/presentation/src/slide-look.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, which fills the stage, padded 48 on every side, on the terminal ground. Its lines are centered both ways, 16 apart, with the text centered. |
| kicker | The small line over the statement or the figure, which the app gives: a kicker part, in the accent, in capitals. |
| figure | The big number, if the app gives one: 2.5 × text.display (120) at 600, leading none, tabular figures, in terminal-accent. |
| statement | The words, which the app gives: text.display (48) at 600 alone, text.stat (32) at 500 under a figure. They are in terminal-foreground, balanced, at most four fifths wide. |
| detail | Under it, a line that the app gives: text.page (24) in terminal-muted, at most three quarters wide. |

## Options

- `statement`: The words of the slide.
- `figure`: A big number over it, such as 99.8%.
- `kicker`: The small line over the statement or the figure, in capitals in the accent.
- `detail`: A muted line under it.

## States

- rest: The slide on the stage.

## Words

None of its own: the app gives its lines.

## In cells

On parts/slide's stage and canvas, centered both ways and 16 px apart. The figure is drawn in
glyphs.json's `figure-glyphs`, in `statement-slide.base.rest.figure`'s ink. It is three rows tall
and three columns a character, with a column between. The figure is its words on one row if the
font lacks one of its characters or if it is wider than the frame. In ASCII, it is always its
words on one row.

The statement is bold, balanced over four fifths of the frame. The detail is plain, over three
quarters (sokkel-tui's proposal c109).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of 62cce70: built.
  - StatementSlide::new(statement) has figure, kicker and detail, with its lines centered both ways
    16 apart. The kicker is centered.
  - The figure is at 2.5 × text.display at 600, leading none, in tabular figures in
    statement-slide.base.rest.figure's accent.
  - The statement is balanced at most four fifths wide, text.display at 600 alone or text.stat at
    500 under a figure. The detail is at text.page in terminal-muted at most three quarters wide.
  - A screen reader reads the kicker, the figure, the statement and the detail in that order,
    inside the stage's group.
- sokkel-tui, as of 6c966a1: built. It follows its cells note (c109).
  - StatementSlide has the kicker centered.
  - The figure is in block figures three rows tall (glyphs.json's figure-glyphs), in the statistic
    role and statement-slide.base.rest.figure's ink. Its words are bold on one row if a character
    has no block form, if it is wider than the frame, or in ASCII.
  - The statement is bold, balanced over four fifths of the frame, and the detail is plain over
    three quarters.
  - The lines are centered both ways, 16 px apart.
- sokkel-gpui, as of e224d77: built.
