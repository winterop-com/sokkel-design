# Line badge

The code of a transit line in its color. It is a small solid block, as a departure board, a timetable or a notice names a line. The structured spec is [`line-badge.json`](line-badge.json).

Sources: sokkel-ui `packages/core/src/components/LineBadge.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A block in the line's color, rounded by radius-mini. Its code is centered, in semibold tabular figures, in the page's own ground, which stands out on the color in either scheme. Without a hue, the block is the foreground. A line's own color fills it instead. Then the code is in on-fill or the ink that the app gives, the same in either scheme. |

## Options

- `code`: The line's code, such as R10 or H1.
- `hue` (`1`, `2`, `3`, `4`, `5`, `blue`, `green`, `jade`, `pink`, `teal`, `violet`): The line's color. It is one of the five colors of the chart palette, or a kind color by name, as a chip's hue. Without a hue, the block is drawn in the foreground.
- `color`: The line's own color, any CSS color, such as the one that its operator gives it. It is used in place of hue and stays the same in either scheme.
- `ink`: The code's color on the line's own color. By default, it is the light ink that is drawn on
  a fill (on-fill).
- `name`: What the line is called, such as where it runs. A screen reader reads it after the code,
  and it shows on hover.
- `size` (`sm`, `md`, `lg`): Small in a dense list, medium in a page, large on a board that people
  read across a hall.

## Sizes

- sm: height `16`, minWidth `28`, padX `4`, text `text.2xs`.
- md: height `20`, minWidth `36`, padX `6`, text `text.badge`.
- lg: height `32`, minWidth `56`, padX `8`, text `text.base`.

## States

- rest: The code in its color.

## Paints

- 1 at rest: ground `chart-1-badge`, ink `background`.
- 2 at rest: ground `chart-2-badge`, ink `background`.
- 3 at rest: ground `chart-3-badge`, ink `background`.
- 4 at rest: ground `chart-4-badge`, ink `background`.
- 5 at rest: ground `chart-5-badge`, ink `background`.
- blue at rest: ground `kind-blue-ink`, ink `background`.
- green at rest: ground `kind-green-ink`, ink `background`.
- jade at rest: ground `kind-jade-ink`, ink `background`.
- pink at rest: ground `kind-pink-ink`, ink `background`.
- teal at rest: ground `kind-teal-ink`, ink `background`.
- violet at rest: ground `kind-violet-ink`, ink `background`.
- none at rest: ground `foreground`, ink `background`.

## Cells

Side padding 1 column. The badge is one row at every size, with the code centered in semibold. The sizes differ only in their least width (minWidth). A board or a notice sets every badge in a column as wide as the widest. radius-mini draws no corner in a one-row block.

A line's own color is drawn as given. In sixteen colors it is drawn as colorDepth.ansi16.appColor says (reverse video), and so is the foreground of a badge without a hue. Without color, typed brackets mark the ends. While the pointer is over the badge, the status line shows the line's name as its tip.

## Where each renderer stands

- sokkel-egui, as of cc609fb: built. LineBadge draws the code in semibold on the hue's ground
  (chart-N-badge, kind-<hue>-ink) in the page's background. With a line's own color, the code is in
  on-fill or the app's ink. A screen reader reads the name after the code, and the name shows on
  hover.
- sokkel-tui, as of c927669: built. It is as its cells note says. A line's own color goes through
  colorDepth.ansi16.appColor (reverse video).
- sokkel-gpui, as of e224d77: built.
