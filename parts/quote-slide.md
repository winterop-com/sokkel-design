# Quote slide

A quotation on its own slide. It has a large opening mark in the accent. The words are as large as a headline, over most of the stage's width. Under them is who said it, with the name strong and the role muted. The structured spec is [`quote-slide.json`](quote-slide.json).

Sources: sokkel-ui `packages/presentation/src/QuoteSlide.tsx`, `packages/presentation/src/slide-look.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, which fills the stage, padded 48 on every side, on the terminal ground. It is a figure, with its pieces stacked 20 apart and centered from top to bottom. |
| kicker | The small line over the headline, the app's: a kicker part, in the accent, in capitals. |
| mark | The opening quotation mark, drawn for the eye only: 2.5 × text.display at 600 in terminal-accent. Its box is 1.25 × text.display tall, so the words are close under it. |
| quote | The words, the app's, a blockquote: text.display (48) at 500 in terminal-foreground, balanced, at most five sixths wide. |
| credit | Who said it, the app's. The name is at text.page (24), 600, in terminal-foreground, and the role after it is at text.base in terminal-muted. |

## Options

- `quote`: The quoted words.
- `name`: Who said them.
- `role`: The role of that person, muted after the name.
- `kicker`: The small line over the headline, in capitals in the accent.

## States

- rest: The slide on the stage.

## Words

None of its own: its lines are the app's.

## In cells

The slide is on parts/slide's stage and canvas, with its pieces 20 px apart and centered from top to
bottom. The opening mark is two rows of half blocks (`▄▀ ▄▀` over `██ ██`, `"` in ASCII). It is the
renderer's own until glyphs.json has one. The words are bold, balanced over five sixths of the frame. The
name is bold, and the role is plain, a column after it. If the two do not fit, the role is on the next
row (sokkel-tui's proposal c109).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of 62cce70: built.
  - QuoteSlide::new(quote) has name, role and kicker, stacked 20 apart and centered down the slide.
  - The opening mark is at 2.5 × text.display at 600 in terminal-accent, in a box 1.25 × text.display
    tall, with the words close under it.
  - The quote is at text.display at 500, balanced, at most five sixths wide.
  - In the credit, the name is at text.page, and the role is 12 after it at text.base in terminal-muted.
  - A screen reader reads the slide as a figure inside the stage's group. The figure has the kicker, a
    blockquote with the quote, and a figure caption with the name and the role. The opening mark is
    drawn for the eye only.
- sokkel-tui, as of 6c966a1: built. QuoteSlide follows its cells note (c109).
  - It has the kicker, then the opening mark in two rows of half blocks in quote-slide.base.rest.mark ("
    in ASCII).
  - The words are bold in quote-slide.base.rest.quote, balanced over five sixths of the frame.
  - The name is bold in terminal-foreground. The role is plain in quote-slide.base.rest.credit, a column
    after the name, or on the next row where the two do not fit.
  - The pieces are 20 px apart and centered from top to bottom.
  - The mark is its own until glyphs.json has one.
- sokkel-gpui, as of e224d77: built.
