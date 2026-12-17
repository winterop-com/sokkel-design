# Quote slide

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A quotation on its own slide: a large opening mark in the accent, the words as large as a headline over most of the stage's width, and who said it under them, the name strong and the role muted. The structured spec is [`quote-slide.json`](quote-slide.json).

Sources: sokkel-ui `packages/presentation/src/QuoteSlide.tsx`, `packages/presentation/src/slide-look.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, filling the stage, padded 48 on every side, on the terminal ground. A figure, its pieces stacked 20 apart and centered from top to bottom. |
| kicker | The small line over the headline, the app's: a kicker part, in the accent, in capitals. |
| mark | The opening quotation mark, drawn for the eye alone: 2.5 × text.display at 700 in terminal-accent, its box 1.25 × text.display tall so the words sit close under it. |
| quote | The words, the app's, a blockquote: text.display (48) at 600 in terminal-foreground, balanced, at most five sixths wide. |
| credit | Who said it, the app's: the name at text.page (24), 600, in terminal-foreground, and the role after it at text.base in terminal-muted. |

## Options

- `quote`: The words quoted.
- `name`: Who said them.
- `role`: What they are, muted after the name.
- `kicker`: The small line over the headline, in capitals in the accent.

## States

- rest: The slide on the stage.

## Words

None of its own: its lines are the app's.

## In cells

On parts/slide's stage and canvas, 20 px apart and centered from top to bottom. The opening mark is
two rows of half blocks (`▄▀ ▄▀` over `██ ██`, `"` in ASCII), the renderer's own until glyphs.json
holds one; the words bold, balanced over five sixths of the frame; the name bold and the role plain
a column after it, on the next row where they do not fit (sokkel-tui's proposal c109).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of d501ba6: built. QuoteSlide::new(quote) with name, role and kicker, stacked 20
  apart and centered down the slide: the opening mark at 2.5 × text.display at 700 in
  terminal-accent in a box 1.25 × text.display tall, the words close under it; the quote at
  text.display at 600, balanced, at most five sixths wide; the credit, the name at text.page and the
  role 12 after it at text.base in terminal-muted. The name is bold (700), as sokkel-ui's QuoteSlide
  sets it (proposal f33).
  - **Weights:** The name at 700, as sokkel-ui's QuoteSlide sets it (font-bold); proposal f33 asks
    the spec to follow the code.
  - **Reading:** The slide's words are painted on the stage, not given to AccessKit; a screen reader
    hears the deck's stage, named by the slide's number and title (DeckSlide::title).
- sokkel-tui, as of 6c966a1: built. As its cells note reads it (c109): QuoteSlide, the kicker, the
  opening mark in two rows of half blocks in quote-slide.base.rest.mark (" in ASCII), the words bold
  in quote-slide.base.rest.quote balanced over five sixths of the frame, the name bold in
  terminal-foreground and the role plain in quote-slide.base.rest.credit a column after it, on the
  next row where the two do not fit; 20 px apart and centered from top to bottom. The mark is its
  own until glyphs.json holds one.
