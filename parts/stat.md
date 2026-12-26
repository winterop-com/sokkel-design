# Stat

One number with what it counts: runs today, the failure rate, the median duration. A change against an earlier period can be beside it. The change has the ink for good or bad, and the app says which it is. The reason is that a rise in failures and a rise in runs have opposite meanings.

A state's dot can come before the label. As a tile, the stat is on a card of its own, and can be one control that goes to what it counts. With emphasis, the one tile that asks for work has an edge in its dot's color. With size lg, the one hero figure is larger than its neighbors. The structured spec is [`stat.json`](stat.json).

Sources: sokkel-ui `packages/core/src/components/Stat.tsx`, `packages/core/src/components/Dot.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A column, 4 apart. As a tile: on card with a border-strong edge, rounded by radius-surface, padded 16, in card-foreground. With href or onSelect, the whole tile is one control under its pieces. |
| label | What it counts, cut to one line, after the dot (8 apart). Plain: text.xs in muted-foreground. As a tile: text.label in foreground. |
| dot | With dot: the color that the app gives (a status's), small in plain, large in a tile. |
| value | The number in tabular figures, with its unit and the change after it on one baseline, 8 apart. In a tile, there are 4 more above it. plain: text.page at 500; tile: text.statistic; lg: text.statistic-hero. It is never cut, never breaks inside a figure and never goes outside its tile. It stays on one line and steps down the type scale: text.statistic-hero for lg, text.statistic for a tile, then text.page, text.base, text.sm, text.xs and text.2xs. It takes the largest step at which its own width fits the room that its row gives it. It is measured again when the room, the value or the fonts change. Thus a long figure steps down while a short one beside it keeps its size. Only a value that is too wide at the last step wraps, and then only at its spaces. If the row has no room for the unit and the change, they go to a line of their own. |
| unit | With unit: text.sm in muted-foreground. |
| change | With change: an arrow up and right (down and right, or across, as direction says), 14, then the change, 2 apart. The change is text.xs at 450 in tabular figures. It is muted-foreground when good is not given, good-ink when good, and critical-ink when not. |
| note | With note: under the number. Plain: text.xs in muted-foreground. In a tile: text.help in muted-foreground, wrapped into even lines. |
| trend | With trend: a small chart under the number, 4 down, such as a sparkline. |

## Options

- `label`: What it counts.
- `value`: The number.
- `unit`: Its unit, after it.
- `change`: The change, written for a reader: +12%, -0.4s. `direction` gives its arrow.
- `direction` (`up`, `down`, `flat`): Which way the change goes, for its arrow. When it is not given, it is down for a change that starts with a minus (- or the minus sign −), else up.
- `good`: Whether the change is an improvement. It is neutral when not given.
- `note`: A short qualifier under the number: vs last week.
- `trend`: A small chart under the number, such as a sparkline.
- `dot`: A color, drawn as a dot before the label, such as a status's.
- `variant` (`plain`, `tile`; `plain` by default):
  - plain is drawn in the part that it is in, with no card.
  - tile is a card of its own.
- `href`: Where the tile goes, such as a list filtered to what it counts.
- `onSelect`: Called on a press on the tile.
- `emphasis` (`false` by default): Edges the tile in its dot's color at 55 percent alpha, `<dot>/55` (`status-failed/55` for a failed dot), as `primary/80` is primary at 80. It is for the count that asks for work. The dot is a color that the app gives, so no paint resolves it. A renderer draws the dot's color at that alpha.
- `size` (`md`, `lg`; `md` by default): lg draws the number at text.statistic-hero. It is the one hero figure, larger than its neighbors.

## Sizes

- container: gap `4`
- tile: padX `16`, padY `16`, gap `4`, radius `radius-surface`
- label: gap `8`
- value: gap `8`
- change: gap `2`
- md: text `text.statistic`. This is a tile's number. Plain is text.page at 500.
- lg: text `text.statistic-hero`

## States and tokens

- rest: The number and what it counts, with a neutral change.
- good: The change is an improvement: in good-ink.
- bad: The change is a setback: in critical-ink.
- hover: The pointer is over a tile that is a control. The tile has a wash, and its edge is stronger.
- focus: Keyboard focus on the tile: the focus outline around it.
- tile at rest: ground `card`, edge `border-strong`, ink `card-foreground`, radius `radius-surface`.
- tile at hover: ground `hover`, edge `foreground/25`.
- label at rest: ink `muted-foreground`, text `text.xs`.
- value at rest: text `text.page`, weight `500`.
- unit at rest: ink `muted-foreground`, text `text.sm`.
- change at rest: ink `muted-foreground`, text `text.xs`, weight `450`.
- change at good: ink `good-ink`.
- change at bad: ink `critical-ink`.
- note at rest: ink `muted-foreground`, text `text.xs`.

## Keyboard

- Tab: Reaches the tile if it is a control.
- Enter (the tile has focus): Goes to href, or calls onSelect.

## Words

None: the app gives every word.

## In sokkel-ui

The value is measured in the browser (a Range's width against its row's, in each step until one
fits) and stays `whitespace-nowrap`. Before that, as in server rendering, the tile guesses the
step from its own width alone. The tile is an inline-size container (`@container/stat`), and it
uses `@max-[12rem]/stat`, `@max-[8rem]/stat` and `@max-[5.5rem]/stat` variants.

## Where each renderer stands

- sokkel-egui, as of a917ce2: built. It is drawn from the spec. The plain stat has a dot, unit,
  change, note and trend. The change's arrow is by direction, else down for a leading - or U+2212.
  The tile is a control only with href or selectable. A value is never cut.
- sokkel-tui, as of 1ede106: built. It follows proposal c11. The change's arrows are arrow-up and
  arrow-down, and arrow-right when flat (direction; else down for a leading - or U+2212). The
  emphasis is an opaque edge in the dot's color. A tile's focus is its edge in ring.
- sokkel-gpui, as of e224d77: built.
