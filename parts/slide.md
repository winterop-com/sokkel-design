# Slide

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A free slide: an optional kicker and headline at its top and the rest of the stage the app's, for a chart, a table or a picture of its own. A chart from the charts package goes in as children; the stage is dark in its own theme scope, so the chart reads the dark tokens. The structured spec is [`slide.json`](slide.json).

Sources: sokkel-ui `packages/presentation/src/Slide.tsx`, `packages/presentation/src/slide-look.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, filling the stage, padded 48 on every side, on the terminal ground. A column: the header, then the body taking the rest, 32 apart. |
| kicker | The small line over the headline, the app's: a kicker part, in the accent, in capitals. |
| headline | The large line, the app's: text.display (48) at 700 in terminal-foreground, balanced. |
| body | The app's children, filling the rest of the slide (a positioned column, so a chart sized to its box fills it). |

## Options

- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The slide's large line.
- `children`: What fills the slide under the header: a chart, a table, anything.

## States

- rest: The slide on the stage.

## Words

None of its own: its lines are the app's.

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
