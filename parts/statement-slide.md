# Statement slide

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

One thing said large, centered on the stage: a statement at the display size, or a big number in the accent at two and a half times the display size with the statement under it at the stat size, and a muted detail line. The structured spec is [`statement-slide.json`](statement-slide.json).

Sources: sokkel-ui `packages/presentation/src/StatementSlide.tsx`, `packages/presentation/src/slide-look.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, filling the stage, padded 48 on every side, on the terminal ground. Its lines centered both ways, 16 apart, the text centered. |
| kicker | The small line over the headline, the app's: a kicker part, in the accent, in capitals. |
| figure | The big number, the app's, when given: 2.5 × text.display (120) at 700, leading none, tabular figures, in terminal-accent. |
| statement | The words, the app's: text.display (48) at 700 alone, text.stat (32) at 600 under a figure; in terminal-foreground, balanced, at most four fifths wide. |
| detail | Under it, the app's: text.page (24) in terminal-muted, at most three quarters wide. |

## Options

- `statement`: What the slide says.
- `figure`: A big number over it, such as 99.8%.
- `kicker`: The small line over the headline, in capitals in the accent.
- `detail`: A muted line under it.

## States

- rest: The slide on the stage.

## Words

None of its own: its lines are the app's.

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
