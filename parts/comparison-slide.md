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

## In cells

On parts/slide's stage and canvas. Two equal panels on the panel's flat ground, padded 32 px, each a
kicker over its words in bold. The arrow is 48 px of rule ending in `arrow-right` on the panels'
middle row; the after panel's bar a column of `bar-levels`' half block. Before it is revealed the
after panel and the arrow keep their places undrawn (sokkel-tui's proposal c110).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of 62cce70: built. ComparisonSlide::new(before, after) with kicker, headline,
  revealed and words (ComparisonSlideWords, comparisonSlide.before and comparisonSlide.after from
  the catalog): the panels centered in the room under the header, equal shares 24 from a 48
  ArrowRight in terminal-accent, each on comparison-slide.base.rest.panel rounded by radius-surface
  at the canvas's scale and padded 32, a kicker label (Before in terminal-muted, After in the
  accent) 16 over the words at text.stat at 600, balanced; the after panel's start edge a 4 bar in
  the accent. The after panel and the arrow fade in over motion-base from a two-step slide's second
  step, or as revealed says, at once with motion off. A screen reader reads the kicker and the
  headline (a heading at level 2), then each side as a section, its label a heading at level 3 over
  its words, the after side only once it shows, inside the stage's group; the arrow is drawn for the
  eye alone.
- sokkel-tui, as of 6c966a1: built. As its cells note reads it (c110): ComparisonSlide, the header,
  then two equal panels on comparison-slide.base.rest.panel's flat ground padded 32 px, as tall as
  the taller one's words, each a kicker (Before in terminal-muted, After in the accent) over its
  words bold and balanced; the arrow between, 48 px of rule ending in arrow-right in
  comparison-slide.base.rest.arrow on the panels' middle row, 24 px from each; the after panel's bar
  a column of bar-levels' half block in comparison-slide.base.rest.bar; before it is revealed
  (revealed, else the deck slide's second step) the after panel and the arrow undrawn, their places
  kept; words before and after (ComparisonSlideWords).
