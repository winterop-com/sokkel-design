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

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
