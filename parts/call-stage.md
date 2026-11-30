# Call stage

A call's picture: the call tiles (parts/call-tile) in two columns for up to four people, three for up to nine and four past that, fewer as the room narrows, on the call's dark ground, which wears the dark scheme in either scheme, with the call bar (parts/call-bar) floating over its foot and room kept under the last row so the bar never covers a name. The structured spec is [`call-stage.json`](call-stage.json).

Sources: sokkel-ui `packages/core/src/components/CallStage.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The stage: on terminal, its ink terminal-foreground, its content clipped to it; everything in it wears the dark scheme, so a tile's picture, initials and the call bar draw as on a dark page in either scheme. As tall as its tiles and rounded by radius-surface, or with fill as tall as its container, square, its tiles scrolling under the bar. |
| tiles | The call tiles, in the order given, in equal columns 8 apart with 12 around them: two columns for up to four people, three for up to nine, four past that, and fewer while a column would be narrower than the small column width, down to one. |
| overlay | What the app draws over the tiles and under the bar, such as captions or a reaction just given; it takes no presses. |
| bar | The call bar, 12 in from the stage's sides and foot, over the tiles; with a bar the tiles keep 80 under their last row. |

## Options

- `children`: The people on the call, a call tile each.
- `bar`: The call bar, floating over the stage's foot.
- `overlay`: Drawn over the tiles and under the bar.
- `fill` (`false` by default): Fills its container's height, square, the tiles scrolling under the bar.

## Sizes and layout

- stage: padX `12`, padY `12`, gap `8`, radius `radius-surface`. 80 under the last row with a bar; no radius with fill.
- bar: padX `12`, padY `12`. The bar's distance from the stage's sides and foot.

## Paints

- container at rest: ground `terminal`, ink `terminal-foreground`.

## Keyboard

None: the stage takes no focus; its tiles and bar keep their own.

## Words

None.

## Where each renderer stands

- sokkel-egui: As of 5532f68: no call stage.
- sokkel-tui: As of b99664f its reports name no such part.
