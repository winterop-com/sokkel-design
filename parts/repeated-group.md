# Repeated group

A group of fields that is asked again for each of several things in a hand-composed form, such as a
run's steps. Its head has the group's name, its required mark, the issue mark for the whole group,
and Add at its end. A description is under the head. Then each row is in a box of its own, over the
row's fields. The row's head has its name (its place, counted from 1), with Move up, Move down and
Remove at the end.

A problem with the whole group is in [parts/text-field](text-field.md)'s issue mark beside its name.
The fields of each row show their own problems, so the form never changes height (principle 12). The
structured spec is [`repeated-group.json`](repeated-group.json).

Sources: sokkel-ui `packages/core/src/components/RepeatedGroup.tsx` (`RepeatedGroup`,
`RepeatedGroupProps`, `RepeatedGroupWords`, `REPEATED_GROUP_WORDS`), `RepeatedDrag.tsx`
(`RepeatedDrag`, the grip), `drag-parts.ts` (`DragPartsContext`), `Sortable.tsx`, `IssueMark.tsx`,
`IconButton.tsx` and `ui/button.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| group | A fieldset named by its title: the head, the description and the rows in a column, 8 apart |
| head | At least `density.control-sm` tall: the title, the required mark, the issue mark, Add at the end, 8 apart |
| title | The name in `text.action`, cut at the end. It takes the focus (tabindex -1) for a form's issue count |
| requiredStar / requiredWord | A star in `critical-ink` (a screen reader reads `words.required`), or the word after the title in `text.help` |
| issueMark | parts/text-field's issue mark in a `density.control-sm` square box beside the title |
| add | parts/button's ghost at size sm: a plus and `words.add` |
| description | 4 under the head, `text.help` in `muted-foreground` |
| row | A box with a 1px `border` edge, `radius-surface`, no ground, padded 12; its head and fields 12 apart |
| rowHead | The row's name (`text.badge`, `muted-foreground`), then Move up, Move down and Remove, 4 apart |
| moveUp / moveDown | Ghost icon buttons (size icon, `density.control` square) in `muted-foreground`. They are shut at the first and last row |
| remove | parts/button's ghost at size sm in `muted-foreground`: an x and `words.remove` |
| fields | The row's own fields, which the app draws for the row's key and place |
| grip | Inside a `RepeatedDrag`: the drag grip 4 before the row's box, 12 down from its top |

## Options

The options are:

- `label`, `description`, `id`
- `required` with `requiredMark` (`star`, the default, or `word`)
- `error` and `issues` for the whole group, with `issueOpen` and `onIssueOpenChange`
- `rows` (the keys, such as `useRepeated`'s) and `children(key, index)` for each row's fields
- `onAdd`, `onRemove` and `onMove(from, to)`, each of which brings its buttons
- `min` (0) and `max`
- `readOnly`
- `words`.

Add shows with `onAdd` below `max`. Remove shows with `onRemove` above `min`. Move up and Move down
show with `onMove` and more than one row. `readOnly` removes them all.

## States and tokens

| State | Paint |
|---|---|
| rest | the row box has a `border` edge on no ground; the title is in the page's ink |
| hover | Add, a Move or a Remove: `hover` ground in `foreground` (parts/button's ghost) |
| focus (keyboard) | parts/button's focus outline on a button or the grip |
| shut | Move up on the first row, Move down on the last: `disabled-opacity`. Tab still reaches them. The reason (`words.first`, `words.last`) is in the tooltip and a screen reader reads it (principle 13) |
| invalid / warning | the issue mark is in `critical-ink` or `warning-ink` beside the title |
| dragging | inside a `RepeatedDrag`: the row lifts and the others move aside |

## Keyboard

- Tab reaches Add, the issue mark, then each row's grip, Move up, Move down, Remove and fields. It
  reaches a shut Move too, which shows why it is shut.
- Enter or Space on Add, a Move or a Remove presses it.
- Inside a `RepeatedDrag`, with the focus on a grip, ArrowUp and ArrowDown move the row a place, and
  the focus follows it. Space or Enter picks it up and puts it down. Escape puts a dragged row back.

## Words

`add` Add, `remove` Remove, `moveUp` Move up, `moveDown` Move down, `item` Item {place},
`itemAction` {action}: {item}, `first` Already first, `last` Already last, `required` required, and
the issue words `issueCritical` Error: and `issueWarning` Warning: (message ids `issue.*`).

`item` takes the row's place counted from 1. Every row control is named in one way, `itemAction` of
its action and the row's name: "Move up: Item 2", "Move down: Item 2", "Remove: Item 2".

## Cells

The head, each row's head and the description are one row each. A row's box is a box in `border`
with corners by `radius-surface`. It is 1 column in, with a blank row inside it at regular and none
at compact. Add, Move and Remove are ghost buttons: they have no edge, and keyboard focus is
`focus-ring-start` and `focus-ring-end` beside them. The status line shows the issue mark's message
while the title has focus (principle 23).

## Where sokkel-egui differs today

As of d3f6de8, built. RepeatedGroup has a head at least control-sm tall, with the title in
text.action cut at the end on one line. Required is the star (a screen reader reads words.required)
or the word. The issue mark is for error and issues, with their details and actions. The app can
keep issue_open, and a pressed action is answered in RepeatedOutcome::action.

Add is a ghost sm button with a plus, at the head's end while adds, under max and not read_only.
The description is 4 under the head.

Each row is a 1px border box on radius-surface, padded 12. Its head is pulled 4 into the padding,
with the row's name, and Move up, Move down and Remove at its end. Move up and Move down are shut on
the first and the last row, with words.first and words.last as the reason. Remove is a muted ghost
sm, and shows while there are more rows than min. Each is named words.itemAction with the row's
name. A move is answered in RepeatedOutcome::moved. title_id lets the app put the focus on the
title, which Tab passes by (proposal f27).

With grip, each row has a grip 4 before its box and 12 down, named sortable.move. It drags the row
with SortableRow's engine. The row is at 40 percent where it will land, and the others move aside.

A copy follows the pointer as the web's drag overlay draws it. The copy is of the row's size, on
card with the pop shadow. The row's name is in a chip along its top. Escape puts the row back.

A finger lifts the row when it has held the grip still for 300 ms within 8, and a swipe sooner lifts
nothing.

The arrows move the row of a focused grip a place, and the focus follows it. Space or Enter picks up
the row, the arrows then move it, and Space or Enter puts it down. Escape puts it back where it was
picked up. A live region announces each move (proposal f26).

sokkel-tui, as of e996bdf: built. It is as its cells note gives. Inside a RepeatedDrag
(RepeatedGroup::drags), each row that can move has its grip. The grip is grip-vertical, one column
before a gap of one before its box, level with its head.

The grip is a stop before Move up. Up and Down move the row, and the focus follows. Space or Enter
picks it up and puts it down, and Escape puts it back.

A press on the grip picks up the row, and a drag over another row's box moves it there. The next
points are as proposal c13 reads the sortable grid. There is no 40 percent lift: the held row moves
through the group with its box edge in ring. The status line shows the grip's name and each move
(Item 2 moved to 1 of 3).

## Where sokkel-gpui differs today

As of e224d77: built.

- A drag near an edge scrolls a `scroll_area` around the group, but not an element that scrolls by
  itself.
