# Call stage

A call's picture: the call tiles (parts/call-tile) in two columns for up to four people, three for up to nine and four past that, fewer as the room narrows, on the call's dark ground, which wears the dark scheme in either scheme (scheme dark), with the call bar (parts/call-bar) floating over its foot and the bar's height kept under the last row so the bar never covers a name. The structured spec is [`call-stage.json`](call-stage.json).

Sources: sokkel-ui `packages/core/src/components/CallStage.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The stage: on terminal, its ink terminal-foreground, its content clipped to it. It wears the dark scheme in either scheme (scheme dark): its own paints are the dark scheme's, and so are those of every part drawn in it, the call tiles and the call bar, so they draw as on a dark page on a light one too. As tall as its tiles and the bar and rounded by radius-surface, with no edge; or with fill as tall as its container, square, its tiles scrolling under the bar, and then it takes focus to scroll (words.label) with the focus ring inside its edge. |
| tiles | The call tiles, in the order given, in equal columns 8 apart with 12 around them: two columns for up to four people, three for up to nine, four past that, and fewer while a column would be narrower than the column's least width (sizes.column.width, 160), down to one. |
| overlay | What the app draws over the tiles and under the bar, such as captions or a reaction just given; it takes no presses. |
| bar | The call bar, 12 in from the stage's sides and foot. It stands after the tiles, so they keep the bar's own height and 12 more under their last row (the stage's 12 at its foot below it), and while a filled stage scrolls it stays 12 above the foot, over the tiles. |

## Options

- `children`: The people on the call, a call tile each.
- `bar`: The call bar, floating over the stage's foot.
- `overlay`: Drawn over the tiles and under the bar.
- `fill` (`false` by default): Fills its container's height, square, the tiles scrolling under the bar; the stage then takes focus, and the keys scroll it.
- `words`: The stage's words.

## Sizes and layout

- stage: padX `12`, padY `12`, gap `8`, radius `radius-surface`. No radius with fill. With a bar, the bar's own height and 12 under the last row.
- column: width `160`. A column's least width: narrower, the stage takes a column away, down to one.
- bar: padX `12`, padY `12`. The bar's distance from the stage's sides and foot, and its distance from the last row.

## Scheme

Dark in either scheme: the stage's paints resolve in the dark scheme under both, and a renderer draws the parts inside it (the call tiles, the call bar) with the dark scheme's paints.

## Paints

- container at rest: ground `terminal`, ink `terminal-foreground`.
- container at focus: an inset ring in `ring/50`, `focus-ring-width` wide.

## Cells

Side padding 1 column, tiles 1 column apart. Its corners square: a cell grid rounds only an edge, and the stage draws none. The bar keeps one blank row under the last row of tiles and stays on the stage's last row while the tiles scroll.

## Keyboard

- Tab (fill): Reaches the stage, before its tiles' and the bar's controls.
- ArrowUp, ArrowDown (the filled stage has focus): Scrolls the tiles a line.
- PageUp, PageDown, Space (the filled stage has focus): Scrolls the tiles a view's worth.
- Home, End (the filled stage has focus): Scrolls to the first or the last row.

## Words

- `label`: "People on the call" (`callStage.label`). The filled stage's name, said when it takes focus to scroll its tiles.

## Where each renderer stands

- sokkel-egui, as of ebf2a56: there is no call stage.
- sokkel-tui, as of 7a57efe: built. In sixteen colors the stage and the call bar wear the dark scheme
  (colorDepth.ansi16.darkScheme), so the bar stays dark in a light terminal.
