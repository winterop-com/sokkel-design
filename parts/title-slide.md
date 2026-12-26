# Title slide

A deck's opening slide. It has a kicker, a headline one and a half times the display size, and a muted subtitle under it. They are stacked at the stage's start and centered from top to bottom. The structured spec is [`title-slide.json`](title-slide.json).

Sources: sokkel-ui `packages/presentation/src/TitleSlide.tsx`, `packages/presentation/src/slide-look.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, which fills the stage, padded 48 on every side, on the terminal ground. Its lines are stacked 16 apart and centered from top to bottom. |
| kicker | The small line over the headline, which the app gives: a kicker part, in the accent, in capitals. |
| headline | The title, which the app gives: 1.5 × text.display (72) at 600, leading tight, balanced, in terminal-foreground. |
| subtitle | Under it, a line that the app gives: text.page (24) in terminal-muted, at most four fifths of the slide wide. |

## Options

- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The title.
- `subtitle`: The line under the title.

## States

- rest: The slide on the stage.

## Words

None of its own: the app gives its lines.

## In cells

On parts/slide's stage and canvas: the kicker, the title, then the subtitle, 16 px apart and
centered from top to bottom. The title is in the page title's role (bold), balanced over the
frame. The subtitle is plain and wraps to four fifths of the frame (sokkel-tui's proposal c109).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of 62cce70: built. TitleSlide::new(headline) has kicker and subtitle. The headline
  is at 1.5 × text.display (72) at 600 with leading 1.25, balanced. The subtitle is at text.page in
  terminal-muted at most four fifths wide. The kicker, the headline and the subtitle are 16 apart,
  set from the start edge and centered down the slide, at the canvas's scale. A screen reader reads
  the kicker, the headline (a heading at level 2) and the subtitle in that order, inside the stage's
  group.
- sokkel-tui, as of 6c966a1: built. It follows its cells note (c109). TitleSlide has the kicker,
  then the title, bold in title-slide.base.rest.headline and balanced over the frame. The subtitle
  is plain in title-slide.base.rest.subtitle and wraps to four fifths of the frame. The lines are
  from the frame's start, 16 px apart and centered from top to bottom, on the stage's canvas.
- sokkel-gpui, as of e224d77: built.
