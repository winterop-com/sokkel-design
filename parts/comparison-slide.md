# Comparison slide

Before and after, side by side: two panels on a raised ground, with an arrow in the accent between them. An accent bar down its start edge marks the after panel. In a deck slide of two steps, the before panel shows alone first, and the after panel comes in at the second step. The structured spec is [`comparison-slide.json`](comparison-slide.json).

Sources: sokkel-ui `packages/presentation/src/ComparisonSlide.tsx`, `packages/presentation/src/ComparisonSlide.shared.ts`, `packages/presentation/src/slide-look.ts`, `packages/presentation/src/slide-step.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide. It fills the stage, padded 48 on every side, on the terminal ground. It is a column: the header, then the panels centered in the rest, 32 apart. |
| kicker | The small line over the headline, from the app: a kicker part, in the accent, in capitals. |
| headline | The large line, from the app: text.display (48) at 600 in terminal-foreground, balanced. |
| panel | Before or after: on terminal-foreground/10, rounded by radius-surface, padded 32. Its label is a kicker (Before muted, After in the accent) over the app's words at text.stat (32), 500. The two panels take equal shares, 24 from the arrow. |
| arrow | Between them, only for the eye: an arrow 48 in terminal-accent that points to the after panel (mirrored right to left). |
| bar | The after panel's start edge: 4 wide in terminal-accent. |

## Options

- `before`: How it was.
- `after`: How it is.
- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The slide's large line.
- `revealed`: Whether the after panel shows. If it is not given, the panel shows from the deck slide's second step when the slide has two steps, else always.

## States

- rest: Both panels show.
- before: The before panel shows alone. The after panel and the arrow keep their places, but are hidden and out of the reading order.

## Words

- `comparisonSlide.before`: Before
- `comparisonSlide.after`: After

## In cells

The slide is on parts/slide's stage and canvas. The two equal panels are on the panel's flat ground,
padded 32 px, each a kicker over its words in bold. The arrow is 48 px of rule that ends in
`arrow-right`, on the panels' middle row. The after panel's bar is a column of `bar-levels`' half block.
Before the after panel is revealed, the panel and the arrow keep their places but are not drawn
(sokkel-tui's proposal c110).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of 4b5ff68: built. ComparisonSlide::new(before, after) has kicker, headline, revealed
  and words (ComparisonSlideWords, comparisonSlide.before and comparisonSlide.after from the catalog).
  - The panels are centered in the room under the header, in equal shares, 24 from a 48 ArrowRight in
    terminal-accent. Each panel is on comparison-slide.base.rest.panel, rounded by radius-surface at the
    canvas's scale and padded 32. A kicker label (Before in terminal-muted, After in the accent) is 16
    over the words, which are at text.stat at 500, balanced. The after panel's start edge is a 4 bar in
    the accent.
  - The after panel and the arrow fade in over motion-base from a two-step slide's second step, or as
    revealed sets it. With reduced motion (the app's or the system's), they show at once.
  - A screen reader reads the kicker and the headline (a heading at level 2), then each side as a
    section, inside the stage's group. The label of a section is a heading at level 3 over its words. The
    after side is read only when it shows. The arrow is drawn only for the eye.
- sokkel-tui, as of 6c966a1: built. ComparisonSlide follows its cells note (c110).
  - It draws the header, then two equal panels on comparison-slide.base.rest.panel's flat ground, padded
    32 px. Both are as tall as the words of the taller one need. Each panel is a kicker (Before in
    terminal-muted, After in the accent) over its words, bold and balanced.
  - The arrow is between the panels, 24 px from each: 48 px of rule that ends in arrow-right, in
    comparison-slide.base.rest.arrow on the panels' middle row.
  - The after panel's bar is a column of bar-levels' half block in comparison-slide.base.rest.bar. Before
    the after panel is revealed (revealed, else the deck slide's second step), the panel and the arrow
    are not drawn, but keep their places.
  - The words are before and after (ComparisonSlideWords).
- sokkel-gpui, as of e224d77: built.
