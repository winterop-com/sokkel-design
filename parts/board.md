# Board

Work items as cards in columns, moved by drag and drop. Each column has a head (its icon, title and a
count that warns past the column's limit), its cards in a list that scrolls on its own, and an
optional foot such as Add item. A card shows its code, its title on up to three lines, its labels,
and a foot with the due date, the comment and checklist counts and the assignee. The whole card opens
the item, and a menu sits at its head's end. A card drags from anywhere, and from the keyboard by its
grip: it fades where it was, a copy follows the pointer, and a line shows where it lands. With lanes,
a header across the board heads each lane and folds it away. The board holds no order of its own: it
says each move and the app moves the card. The open item is
[board-item-panel](board-item-panel.md). The structured spec is [`board.json`](board.json).

Sources: sokkel-ui `packages/core/src/components/board/` (`Board`, `BoardDrop`, `BoardItem`,
`BoardGrip`, `BoardLane`, `DropLine` in `Board.tsx`; `BoardColumn`, `BoardColumnHead` in
`BoardColumn.tsx`; `BoardCard`, `BoardLabel` in `BoardCard.tsx`), on the library's `DragDrop`
(dnd-kit), with `DueText` and `PersonAvatar`.

## Anatomy

| Piece | What it is |
|---|---|
| board | The scrolling ground and its layout: the columns side by side 12 apart, as tall as the board; with `lanes`, the heads then the lanes 4 apart. It scrolls toward an edge a card is carried near |
| column | `columnWidth` (288) wide on `muted/50` (`muted/30` in dark), `radius-surface`: head, zone, foot |
| head | Icon, title (one line, cut short), count; the app's actions, then the grip when columns move |
| count | A chip: the count, or count / limit; past the limit in the warning tone; its tooltip `limit` or `over` |
| zone | Where cards lie and land, 8 apart, at least 80 tall; washed in `primary/5` while a card is over it |
| empty | An empty zone's words in a dashed box, in `muted-foreground` |
| dropLine | A 2 line in `primary` where a carried card or column would land |
| card | `card` ground, a `border-strong` edge, `radius-surface`, `elevation-surface`; one control opening the item |
| code, cardTitle | The code in the code face; the title on up to `titleLines` (3) lines in `text.section-title` |
| grip, menu | The drag grip (`move`) and the menu button (`menu`), shown from md up on hover or focus |
| labels | Small chips, each in its kind's wash and ink |
| cardFoot | Due date (critical-ink once passed, warning-ink on the day), comment and checklist counts (good-ink once all done), the assignee |
| laneHead, laneToggle, lane | A header that stays in view, its fold button, title and count; the lane's cells 12 apart |
| heads | With lanes, the columns' heads in a row over the lanes on the background, each with a rule under it, staying in view as the board scrolls down |

## Options

`onMove`, `canDrop` and `onColumnMove` on the board; `columnWidth` (288); `lanes`, which lays the board out as its heads then its lanes; `align` (`stretch`, the default, or `start`, each column only as tall as its cards); a column's `limit`,
`empty`, `foot` and `locked`; a card's `selected`, `onSelect`, `menu`, `titleLines` (1 to 4, 3 by
default) and `locked`; a lane's `collapsed` with `onCollapsedChange`. A locked column or zone
neither gives nor takes a card, and no column crosses a locked one.

## States

rest; hover (a card's edge strengthens, its grip and menu show); focus (the focus outline); selected
(a primary edge with a 1px primary ring); over (a count past its limit); dragging (the carried card
or column at 40 percent, a copy following the pointer, the zone washed, the line shown); collapsed
(a lane folded).

## Keyboard

| Keys | Does | When |
|---|---|---|
| Tab | Each card's control, then its grip and menu; a lane's fold button before its cells | |
| Enter, Space | Opens the card's item | a card's control has focus |
| Space, Enter | Picks the card up; again lets it go | a card's grip has focus |
| Arrows | Carry the picked-up card between cards and columns, past the last to the zone's end; a renderer may step by the places themselves, Up and Down along the zone and past its ends, Left and Right to the nearest zone that way, a locked zone passed by (sokkel-egui's proposal f70) | a card is picked up |
| Escape | Puts a carried card or column back | carrying |
| Space, Enter | Picks the column up; the arrows carry it beside the next | a column's grip has focus, with `onColumnMove` |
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

In a terminal the columns are 34 columns wide (288 px) and a column apart, each on its wash the
board's whole height; only whole columns are drawn and the board scrolls across to the focus. The
head is one row: the title cut first, the count as a chip (`count/limit`, the over wash past it),
the grip at its end with column moves. Cards stand a column in from the column's sides with no row
between them: a box in `border-strong` on `card`, padded a column and a blank row at regular, its
rows the code with the menu's ellipsis, the title in bold on up to `titleLines` rows, the labels on
one row and the foot (the due date after `clock`, tinted once passed and on the day; the counts;
the assignee's name at the end). Selection draws the edge in `primary`, focus in the focus outline's
color; with no color, focus reverses the top edge and selection marks the start edge. An empty
zone's words stand in a dashed box. A column's foot is its last row under the zone that scrolls,
such as a ghost `sm` button with `plus`, a stop after its cards; a board with lanes has none. With
lanes the heads row and a rule under it stay in view; each lane is a head row (fold button, bold
title, count) over its cells. A card is carried by the keyboard (Space, the arrows, Space or Enter,
Escape), a row of `rule-heavy` showing where it lands; Up past its zone's first place goes to the
open lane above and Down past its last to the lane below, as the web's arrows go to the nearest
place that way; not carrying, the arrows move focus between cards. By the pointer a card pressed and
let go on its cell opens its item, the web's click; dragged off its cell it is carried, the drop
line following the column, the lane and the place by the cards' middle rows under the pointer, the
board scrolling at its start and end columns; a column's grip drags the column (index.json's pointer
rule; proposal c87).

## Renderer-specific

sokkel-ui: dnd-kit through `DragDrop` (a mouse drags after a few pixels, a finger after holding
still, the keyboard from a grip; dnd-kit's live region says each move). `Board` is the scroller and
the drag's context, sets `--board-column`, and lays out its children: the columns in a row, or with
`lanes` a `BoardHeads` and the `BoardLane`s stacked. A card's control is a button covering it.

sokkel-egui: `Board::show` answers a `BoardResponse` (`moved`, `column_moved`), a card a
`CardResponse`, a lane a `LaneResponse`. A touch is a pointer with no hold, so a card lifts as soon
as a finger moves on it and the board scrolls from outside its cards, as a renderer whose drag
starts at once does (f68); each step of a carry is said in a polite live region with `dragDrop`'s
words; a card carried from the keyboard steps by places, fading in its place while the line shows
where it lands (f70).

## Drift

sokkel-egui (4f29bf3) draws the board: built. Cards with their code, labels, due date in
`words.due` with `words.dueTitle` on hover, comment and checklist counts and assignee, `titleLines`,
selected and locked, the whole card one control with its grip and menu after it; columns as tall as
their cards up to their room, the zone scrolling on its own past it, with the limit, the empty box,
the zone's wash, actions, foot, locked and label; `canDrop`, `columnWidth`, `align` and moving
columns; lanes with their heads and fold; the keyboard carry from a grip, each step said in a polite
live region. A finger drags a card at once (proposal f68), and the keyboard carry steps by places
(f70).

sokkel-tui (9a69666) draws the board as its cells say: built. Its own: the right button on a card
with a menu opens the menu, which the web's board does not name.

## Where sokkel-gpui differs today

As of 07075b4: built.

- gpui does not tell a finger from a pointer, so a finger drags at once, with no hold before it.
