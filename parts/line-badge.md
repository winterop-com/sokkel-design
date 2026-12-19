# Line badge

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A transit line's code in its color: a small solid block, as a departure board, a timetable or a notice names a line. The structured spec is [`line-badge.json`](line-badge.json).

Sources: sokkel-ui `packages/core/src/components/LineBadge.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A block in the line's color, rounded by radius-mini, its code centered in semibold tabular figures in the page's own ground, which stands out on the color in either scheme. Without a hue, the block is the foreground. A line's own color fills it instead, its code in on-fill or the ink the app gives, the same in either scheme. |

## Options

- `code`: The line's code, such as R10 or H1.
- `hue` (`1`, `2`, `3`, `4`, `5`, `blue`, `green`, `jade`, `pink`, `teal`, `violet`): The line's color: one of the chart palette's five, or a kind color by name, as a chip's hue. None draws it in the foreground.
- `color`: The line's own color, any CSS color, such as the one its operator gives it: it takes the place of hue and stays the same in either scheme.
- `ink`: The code's color on the line's own color; the light ink drawn on a fill (on-fill) by default.
- `name`: What the line is called, such as where it runs: said to a screen reader after the code, and shown on hover.
- `size` (`sm`, `md`, `lg`): Small in a dense list, medium in a page, large on a board read across a hall.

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

Side padding 1 column. One row at every size, the code centered in semibold at every size; the sizes differ only in their least width (minWidth). A board or a notice sets every badge in a column as wide as the widest. radius-mini draws no corner in a one-row block. A line's own color is drawn as given, and in sixteen colors as colorDepth.ansi16.appColor says (reverse video), as is the foreground of a badge without a hue. Without color, typed brackets mark the ends. The line's name is the status line's tip while the pointer is over it.

## Where each renderer stands

- sokkel-egui, as of cc609fb: built. LineBadge: the code in semibold on the hue's ground
  (chart-N-badge, kind-<hue>-ink) in the page's background, or a line's own color with on-fill or
  the app's ink; its name said after the code and shown on hover.
- sokkel-tui, as of c927669: built. As its cells note says; a line's own color through
  colorDepth.ansi16.appColor (reverse video).
