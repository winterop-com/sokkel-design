# Board

Work items as cards in columns, moved by drag and drop. Each column has a head: its icon, its title and a
count that warns when it is past the column's limit. Under the head are its cards, in a list that scrolls
on its own, and an optional foot such as Add item. A card shows its code, its title on up to three lines
and its labels. Its foot shows the due date, the comment and checklist counts and the assignee. A press
anywhere on the card opens the item, and a menu is at the end of the card's head.

A user can drag a card from any point on it, and from the keyboard by its grip. The card fades where it
was, a copy follows the pointer, and a line shows where it lands. With lanes, a header across the board
heads each lane and folds it away. The board keeps no order of its own: it tells the app each move, and
the app moves the card. The open item is [board-item-panel](board-item-panel.md). The structured spec is
[`board.json`](board.json).

Sources: sokkel-ui `packages/core/src/components/board/` (`Board`, `BoardDrop`, `BoardItem`, `BoardGrip`,
`BoardLane`, `DropLine` in `Board.tsx`; `BoardColumn`, `BoardColumnHead` in `BoardColumn.tsx`;
`BoardCard`, `BoardLabel` in `BoardCard.tsx`), on the library's `DragDrop` (dnd-kit), with `DueText` and
`PersonAvatar`.

## Anatomy

| Piece | What it is |
|---|---|
| board | The scrolling ground and its layout: the columns side by side 12 apart, as tall as the board. With `lanes`, the heads and then the lanes, 4 apart. It scrolls toward an edge when a card is carried near that edge |
| column | `columnWidth` (288) wide on `muted/50` (`muted/30` in dark), `radius-surface`: head, zone, foot |
| head | Icon, title (one line, cut with an ellipsis), count. Then the app's actions, then the grip when columns move |
| count | A chip: the count, or count / limit. Past the limit, it is in the warning tone. Its tooltip is `limit` or `over` |
| zone | Where cards lie and land, 8 apart, at least 80 tall. It has a wash of `primary/5` while a card is over it |
| empty | An empty zone's words in a dashed box, in `muted-foreground` |
| dropLine | A 2 line in `primary` where a carried card or column would land |
| card | `card` ground, a `border-strong` edge, `radius-surface`, `elevation-surface`. It is one control that opens the item |
| code, cardTitle | The code in the code face. The title is on up to `titleLines` (3) lines in `text.section-title` |
| grip, menu | The drag grip (`move`) and the menu button (`menu`), shown from md up on hover or focus |
| labels | Small chips, each in its kind's wash and ink |
| cardFoot | Due date (critical-ink when it is past, warning-ink on the day), comment and checklist counts (good-ink when all are done), the assignee |
| laneHead, laneToggle, lane | A header that stays in view, with its fold button, title and count. The lane's cells are 12 apart |
| heads | With lanes, the columns' heads in a row over the lanes on the background, each with a rule under it. They stay in view as the board scrolls down |

## Options

The options of the board are `onMove`, `canDrop` and `onColumnMove`, and these:

- `columnWidth` (288)
- `lanes`, which lays the board out as its heads and then its lanes
- `align` (`stretch`, the default, or `start`, where each column is only as tall as its cards).

A column has `limit`, `empty`, `foot` and `locked`. A card has `selected`, `onSelect`, `menu`,
`titleLines` (1 to 4, 3 by default) and `locked`. A lane has `collapsed` with `onCollapsedChange`. No
card can leave or enter a locked column or zone, and no column crosses a locked one.

## States

The states are:

- rest
- hover: a card's edge becomes stronger, and its grip and menu show
- focus: the focus outline
- selected: a primary edge with a 1px primary ring
- over: a count past its limit
- dragging: the carried card or column is at 40 percent, and a copy follows the pointer. The zone has its
  wash, and the line shows
- collapsed: a lane is folded.

## Keyboard

| Keys | Does | When |
|---|---|---|
| Tab | Each card's control, then its grip and menu. A lane's fold button comes before its cells | |
| Enter, Space | Opens the card's item | a card's control has focus |
| Space, Enter | Picks the card up. A second press lets it go | a card's grip has focus |
| Arrows | Carry the picked-up card between cards and columns, and past the last card to the zone's end. A renderer may step by the places themselves. Then Up and Down go along the zone and past its ends. Left and Right go to the nearest zone in that direction, past a locked zone (sokkel-egui's proposal f70) | a card is picked up |
| Escape | Puts a carried card or column back | carrying |
| Space, Enter | Picks the column up. The arrows carry it beside the next column | a column's grip has focus, with `onColumnMove` |
| Enter, Space | Folds or unfolds the lane | a lane's fold button has focus |

## Words

| Key | English | Message id |
|---|---|---|
| move | Move {card} | `boardCard.move` (`boardGrip.move` for a `BoardItem`'s grip) |
| columnMove | Move {column} | `boardColumn.move` |
| limit | {count} of a limit of {limit} | `boardColumn.limit` |
| over | {past} over the limit of {limit} | `boardColumn.over` |
| menu | More actions | `boardCard.menu` |
| due | Dec 3 | `boardCard.due` |
| dueTitle | Due Thursday, December 3 (Overdue, was due ...) | `boardCard.dueTitle` |
| comments | 1 comment, 3 comments | `boardCard.comments` |
| checklist | {done} of {total} checklist items done | `boardCard.checklist` |
| assignee | Assigned to {name} | `boardCard.assignee` |
| collapse, expand | Fold the lane, Unfold the lane | `boardLane.collapse`, `boardLane.expand` |

## Cells

In a terminal, the columns are 34 columns wide (288 px) and a column apart. Each is on its wash, the
board's whole height. Only whole columns are drawn, and the board scrolls across to the focus. The head
is one row. Its title is cut first. It shows the count as a chip (`count/limit`, with the over wash past
the limit), and the grip at its end with column moves.

Cards are a column in from the column's sides, with no row between them. A card is a box in
`border-strong` on `card`, padded a column, and a blank row at regular. It has these rows:

- the code, with the menu's ellipsis
- the title in bold, on up to `titleLines` rows
- the labels, on one row
- the foot: the due date after `clock`, tinted when it is past and on the day; the counts; the assignee's
  name at the end.

Selection draws the edge in `primary`, and focus draws it in the focus outline's color. Without color,
focus reverses the top edge and selection marks the start edge.

An empty zone's words are in a dashed box. A column's foot is its last row, under the zone that scrolls.
It is, for example, a ghost `sm` button with `plus`, and it is a tab stop after the column's cards. A
board with lanes has no foot. With lanes, the heads row and a rule under it stay in view. Each lane is a
head row (fold button, bold title, count) over its cells.

The keyboard carries a card (Space, the arrows, Space or Enter, Escape), and a row of `rule-heavy` shows
where the card lands. Up past its zone's first place goes to the open lane above. Down past its zone's
last place goes to the lane below. The web's arrows go to the nearest place in that direction in the same
way. When no card is carried, the arrows move focus between cards.

With the pointer, a press and a release on a card's cell opens its item, as the web's click does. A drag
off the cell carries the card. The drop line follows the column, the lane and the place, by the cards'
middle rows under the pointer. The board scrolls at its start and end columns. A column's grip drags the
column (index.json's pointer rule; proposal c87).

## Renderer-specific

sokkel-ui: dnd-kit through `DragDrop`. A mouse drags after a few pixels, a finger drags after it holds
still, and the keyboard drags from a grip. dnd-kit's live region announces each move. `Board` is the
scroller and the drag's context. It sets `--board-column` and lays out its children: the columns in a
row, or with `lanes` a `BoardHeads` and the `BoardLane`s stacked. A card's control is a button that
covers the card.

sokkel-egui: `Board::show` returns a `BoardResponse` (`moved`, `column_moved`), a card a `CardResponse`,
and a lane a `LaneResponse`. A touch is a pointer with no hold. Thus a card lifts as soon as a finger
moves on it, and the board scrolls from outside its cards. A renderer whose drag starts at once does this
(f68).

A polite live region announces each step of a carry with `dragDrop`'s words. A card that the keyboard
carries moves by places. It fades in its place while the line shows where it lands (f70).

## Drift

sokkel-egui (4f29bf3) draws the board: built. It has these pieces:

- Cards with their code, labels, due date in `words.due` with `words.dueTitle` on hover, comment and
  checklist counts and assignee, `titleLines`, selected and locked. The whole card is one control, with
  its grip and menu after it.
- Columns as tall as their cards, up to the room that they have. Past that, the zone scrolls on its own.
  They have the limit, the empty box, the zone's wash, actions, foot, locked and label.
- `canDrop`, `columnWidth`, `align` and columns that move.
- Lanes with their heads and fold.
- The keyboard carry from a grip. A polite live region announces each step.

A finger drags a card at once (proposal f68), and the keyboard carry moves by places (f70).

sokkel-tui (9a69666) draws the board as its cells say: built. One thing is its own: the right button on a
card with a menu opens the menu. The web's board does not name this.

## Where sokkel-gpui differs today

As of e224d77: built.

- A finger drags a card at once, because gpui has no drag after a hold.
