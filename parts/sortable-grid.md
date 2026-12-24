# Sortable grid

Cards the reader puts in order, as many across as the room holds. A card is dragged as a whole (or by a grip the app draws in it), the rest moving aside to show where it lands; letting go moves it, and Escape puts it back. With a card focused, the arrow keys move it a place, the focus following it, and Space or Enter picks it up to move it further. A screen reader hears each step. The structured spec is [`sortable-grid.json`](sortable-grid.json).

Sources: sokkel-ui `packages/core/src/components/Sortable.tsx (SortableGrid, SortableGroup, SortableItem, SORTABLE_WORDS)`, `packages/core/src/components/DragDrop.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| grid | The cards in a grid of as many equal columns as fit, each at least minItemWidth (or the whole width when narrower), 12 apart. |
| item | One card's cell, its content filling it. With handle item, the whole card is the grip: a grab cursor, and the focus outline when reached by keyboard. |
| placeholder | While a card is dragged, its own cell stays in place at 40 percent, as the room it will leave, and the other cards move aside. |
| lifted | The copy that follows the pointer: the drag engine's card (DragDrop), shared by every drag. |

## Options

- `items`: The cards, in their order.
- `itemKey`: Each card's key, stable across moves.
- `itemLabel`: What a screen reader and a grip call a card.
- `renderItem`: Draws a card's content, given its place, whether it is dragged, and whether it is the copy following the pointer.
- `onMove`: Moves the card at from to to; the grid draws the order it is given.
- `handle` (`item`, `grip`; `item` by default): item: the whole card is the grip and takes the focus. grip: the app draws a SortableGrip in each card.
- `minItemWidth` (`192` by default): The least width of a cell; the grid fits as many across as its room holds.
- `kind`: What a target outside the grid takes its cards as, such as a tree's folders.
- `disabled` (`false` by default): Nothing moves.
- `label`: What the grid is, for a screen reader.

## Sizes

- grid: gap `12`
- layout.minItemWidth: `192`. minItemWidth's default (12rem).

## States and tokens

- rest: The cards in their order.
- focus: Keyboard focus on a card (handle item): the focus outline around it.
- dragging: A card is being moved: its cell stays at 40 percent, a copy follows the pointer, the rest move aside.
- item at focus: ring `{"color": "ring", "width": "focus-ring-width", "offset": "focus-ring-offset"}`.

## Keyboard

- Tab: Reaches each card in turn (handle item), or each grip.
- ArrowUp, ArrowLeft (a card has focus): Moves the card a place back, the focus following it; a screen reader hears words.moved.
- ArrowDown, ArrowRight (a card has focus): Moves the card a place on, the focus following it; a screen reader hears words.moved.
- Space, Enter (a card has focus): Picks the card up to move it further with the arrows; again lets it go there.
- Escape (a card is being moved): Puts a picked-up card back where it was.

## Words

- `move` Move {item} (`sortable.move`)
- `moved` {item} moved to {place} of {count} (`sortable.moved`)

## In cells

A column at each side for the focus ring, then as many equal columns as fit, each at least
`minItemWidth` (23 columns) or the whole width, a column apart; rows of cards a blank row apart at
regular, none at compact. Focus is `focus-ring-start` and `focus-ring-end` in `ring` down each side
of a card. A picked-up card moves through the grid itself, nothing being drawn at 40 percent and no
copy following the pointer, its ring in `grip-vertical` while it is held; the screen reader's words
are said in the status line (proposal c13). With `handle` grip the grid draws each card's grip,
`grip-vertical` in `muted-foreground` a column in from the end of its first row, a stop with its
ring beside it; a press on it picks the card up, one elsewhere on the card is the app's. With `kind`
a card dragged out of the grid goes back to its place, faint there, and is handed out as a
`DragData` for the app to give the part under the pointer; back over the grid it is sorted again. By
the keyboard a card never leaves its grid (proposal c93).

## Where each renderer stands

- sokkel-egui: As of fc9d27e: The placeholder at 0.5 (spec 0.4); no lifted copy, and the others do not move aside (a bar marks where it lands); Escape does not put it back; no keys, no move and moved words, no handle, kind or disabled. The columns match.
- sokkel-tui, as of 0b8d41c: built. As its cells note reads it (c13, c93): a picked-up card moves
  through the grid itself, its ring in grip-vertical; the screen reader's words in the status line.
  With handle grip, grip-vertical in muted-foreground a column in from the end of each card's first
  row (SortCell::grip), a stop with its ring beside it, a press on it picking the card up and one
  elsewhere on the card the app's. With kind, a card dragged out of the grid goes back to its place,
  faint there, the status line its label, and is handed out (SortEvent::Carry, Drop) with what it
  carries (SortableGrid::drag_data) for the app to give the part under the pointer; back over the
  grid it is sorted again.
- sokkel-gpui, as of 07075b4: partial. A move said: gpui has no live region: the words stand on an
  element of the status role, which a screen reader does not say by itself. The other cards move
  aside at once, without a glide.
