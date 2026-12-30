# Sortable grid

Cards that the reader puts in order, with as many in each row as the room allows. The reader drags a whole card, or drags it by a grip that the app draws in it. The other cards move aside to show the new place. When the reader releases the card, it moves. Escape puts it back.

If a card has the focus, the arrow keys move it one place, and the focus follows it. Space or Enter picks the card up to move it further. A screen reader reads each step. The structured spec is [`sortable-grid.json`](sortable-grid.json).

Sources: sokkel-ui `packages/core/src/components/Sortable.tsx (SortableGrid, SortableGroup, SortableItem, SORTABLE_WORDS)`, `packages/core/src/components/DragDrop.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| grid | The cards in a grid of as many equal columns as fit, 12 apart. Each column is at least minItemWidth, or the whole width when the grid is narrower. |
| item | The cell of one card, which its content fills. With handle item, the whole card is the grip. It has a grab cursor, and the focus outline when the keyboard moves the focus to it. |
| placeholder | While a card is dragged, its own cell stays in place at 40 percent, as the room that it will leave. The other cards move aside. |
| lifted | The copy that follows the pointer: the card of the drag engine (DragDrop), which every drag uses. |

## Options

- `items`: The cards, in their order.
- `itemKey`: The key of each card, which stays the same when cards move.
- `itemLabel`: The name of a card for a screen reader and for a grip.
- `renderItem`: Draws the content of a card. It gets the place of the card, whether the card is dragged, and whether it is the copy that follows the pointer.
- `onMove`: Moves the card at from to to. The grid draws the order that the app gives.
- `handle` (`item`, `grip`; `item` by default):
  - item: the whole card is the grip and gets the focus.
  - grip: the app draws a SortableGrip in each card.
- `minItemWidth` (`192` by default): The minimum width of a cell. The grid puts as many cells in a row as its room allows.
- `kind`: The kind that a target outside the grid gets the cards as, such as the folders of a tree.
- `disabled` (`false` by default): Nothing moves.
- `label`: The name of the grid for a screen reader.

## Sizes

- grid: gap `12`
- layout.minItemWidth: `192`. The default of minItemWidth (12rem).

## States and tokens

- rest: The cards are in their order.
- focus: A card has keyboard focus (handle item). The focus outline is around it.
- dragging: A card moves. Its cell stays at 40 percent, a copy follows the pointer, and the other cards move aside.
- item at focus: ring `{"color": "ring", "width": "focus-ring-width", "offset": "focus-ring-offset"}`.

## Keyboard

- Tab: Moves to each card in sequence (handle item), or to each grip.
- ArrowUp, ArrowLeft (a card has focus): Moves the card one place back, and the focus follows it. A screen reader reads words.moved.
- ArrowDown, ArrowRight (a card has focus): Moves the card one place forward, and the focus follows it. A screen reader reads words.moved.
- Space, Enter (a card has focus): Picks the card up, so that the arrows move it further. A second press puts it down there.
- Escape (a card is being moved): Puts a picked-up card back in the place that it had before.

## Words

- `move` Move {item} (`sortable.move`)
- `moved` {item} moved to {place} of {count} (`sortable.moved`)

## In cells

There is a column at each side for the focus ring. Between them are as many equal columns as fit,
one column apart. Each is at least `minItemWidth` (23 columns), or the whole width. The rows of
cards are a blank row apart at regular, and have no blank row at compact. Focus is
`focus-ring-start` and `focus-ring-end` in `ring` down each side of a card.

A picked-up card moves through the grid itself. Nothing is drawn at 40 percent, and no copy follows
the pointer. While the card is held, its ring is in `grip-vertical`. The status line shows the words
of the screen reader (proposal c13).

With `handle` grip, the grid draws the grip of each card: `grip-vertical` in `muted-foreground`, one
column in from the end of its first row. The grip is a tab stop, with its ring beside it. A press on
the grip picks the card up. A press on another part of the card is for the app.

With `kind`, a card that is dragged out of the grid goes back to its place, and is faint there. The
grid gives it to the app as a `DragData`, and the app gives that to the part under the pointer. When
the card is over the grid again, the grid sorts it again. With the keyboard, a card never leaves its
grid (proposal c93).

For a screen reader, the grid is a list and each card is an item of it. If the whole card is the grip, the grid
is a group, because a list cannot hold buttons.

## Where each renderer stands

- sokkel-egui: As of fc9d27e: The placeholder is at 0.5 (spec 0.4).
  - There is no lifted copy, and the other cards do not move aside (a bar marks where the card
    lands).
  - Escape does not put the card back. There are no keys, no move and moved words, and no handle,
    kind or disabled.
  - The columns match.
- sokkel-tui, as of 0b8d41c: built. It follows its cells note (c13, c93).
  - A picked-up card moves through the grid itself, with its ring in grip-vertical. The words of the
    screen reader are in the status line.
  - With handle grip, each card has a grip-vertical in muted-foreground, one column in from the end
    of its first row (SortCell::grip). It is a tab stop with its ring beside it. A press on it picks
    the card up, and a press on another part of the card is for the app.
  - With kind, a card that is dragged out of the grid goes back to its place, and is faint there.
    The status line shows its label.
  - The grid gives the card to the app (SortEvent::Carry, Drop) with what it carries
    (SortableGrid::drag_data). The app gives it to the part under the pointer. When the card is over
    the grid again, the grid sorts it again.
- sokkel-gpui, as of e224d77: built.
