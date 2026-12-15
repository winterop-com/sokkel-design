# Comparison slide

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

Before and after, side by side: two panels on a raised ground with an arrow in the accent between them, the after panel marked by an accent bar down its start edge. In a deck slide of two steps the before panel shows alone first and the after panel comes in at the second. The structured spec is [`comparison-slide.json`](comparison-slide.json).

Sources: sokkel-ui `packages/presentation/src/ComparisonSlide.tsx`, `packages/presentation/src/ComparisonSlide.shared.ts`, `packages/presentation/src/slide-look.ts`, `packages/presentation/src/slide-step.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, filling the stage, padded 48 on every side, on the terminal ground. A column: the header, then the panels centered in the rest, 32 apart. |
| kicker | The small line over the headline, the app's: a kicker part, in the accent, in capitals. |
| headline | The large line, the app's: text.display (48) at 700 in terminal-foreground, balanced. |
| panel | Before or after: on terminal-foreground/10, rounded by radius-surface, padded 32; its label a kicker (Before muted, After in the accent) over the app's words at text.stat (32), 600. The two take equal shares, 24 from the arrow. |
| arrow | Between them, drawn for the eye alone: an arrow 48 in terminal-accent, pointing to the after panel (mirrored right to left). |
| bar | The after panel's start edge: 4 wide in terminal-accent. |

## Options

- `before`: How it was.
- `after`: How it is.
- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The slide's large line.
- `revealed`: Whether the after panel shows; left out, from the deck slide's second step when it has two, else always.

## States

- rest: Both panels shown.
- before: The before panel alone: the after panel and the arrow hidden in their places, out of the reading order.

## Words

- `comparisonSlide.before`: Before
- `comparisonSlide.after`: After

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
