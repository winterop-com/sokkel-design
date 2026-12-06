# Repeated group

A group of fields asked again for each of several things in a hand-composed form, such as a run's
steps: a head with the group's name, its required mark, the issue mark for the group as a whole and
Add at its end; a description under it; then each row in a box of its own, headed by its name (its
place, counted from 1) with Move up, Move down and Remove at the end, over the row's fields. What is
wrong with the group as a whole is [parts/text-field](text-field.md)'s issue mark beside its name,
while each row's fields say their own, so the form never changes height (principle 12). The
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
| title | The name in `text.action`, cut short; it takes the focus (tabindex -1) for a form's issue count |
| requiredStar / requiredWord | A star in `critical-ink` (said as `words.required`), or the word after the title in `text.help` |
| issueMark | parts/text-field's issue mark in a `density.control-sm` square box beside the title |
| add | parts/button's ghost at size sm: a plus and `words.add` |
| description | 4 under the head, `text.help` in `muted-foreground` |
| row | A box with a 1px `border` edge, `radius-surface`, no ground, padded 12; its head and fields 12 apart |
| rowHead | The row's name (`text.badge`, `muted-foreground`), then Move up, Move down and Remove, 4 apart |
| moveUp / moveDown | Ghost icon buttons (size icon, `density.control` square) in `muted-foreground`; shut at the first and last row |
| remove | parts/button's ghost at size sm in `muted-foreground`: an x and `words.remove` |
| fields | The row's own fields, drawn by the app for the row's key and place |
| grip | Inside a `RepeatedDrag`: the drag grip 4 before the row's box, 12 down from its top |

## Options

`label`, `description`, `id`; `required` with `requiredMark` (`star`, the default, or `word`);
`error` and `issues` for the group as a whole, with `issueOpen` and `onIssueOpenChange`; `rows` (the
keys, such as `useRepeated`'s) and `children(key, index)` for each row's fields; `onAdd`, `onRemove`
and `onMove(from, to)`, each of which brings its buttons; `min` (0) and `max`; `readOnly`; `words`.

Add shows with `onAdd` below `max`; Remove with `onRemove` above `min`; Move up and Move down with
`onMove` and more than one row. `readOnly` takes them all away.

## States and tokens

| State | Paint |
|---|---|
| rest | the row box `border` edge on no ground; the title in the page's ink |
| hover | Add, a Move or a Remove: `hover` ground in `foreground` (parts/button's ghost) |
| focus (keyboard) | parts/button's focus outline on a button or the grip |
| shut | Move up on the first row, Move down on the last: `disabled-opacity`, still reached by Tab, saying why (`words.first`, `words.last`) in its tooltip and to a screen reader (principle 13) |
| invalid / warning | the issue mark in `critical-ink` or `warning-ink` beside the title |
| dragging | inside a `RepeatedDrag`: the row lifts and the others move aside |

## Keyboard

- Tab reaches Add, the issue mark, then each row's grip, Move up, Move down, Remove and fields; a
  shut Move too, which says why.
- Enter or Space on Add, a Move or a Remove presses it.
- Inside a `RepeatedDrag`, with a grip focused, ArrowUp and ArrowDown move the row a place, the focus
  following it; Space or Enter picks it up and puts it down; Escape puts a dragged row back.

## Words

`add` Add, `remove` Remove, `moveUp` Move up, `moveDown` Move down, `item` Item {place},
`itemAction` {action}: {item}, `first` Already first, `last` Already last, `required` required,
and the issue words `issueCritical` Error: and `issueWarning` Warning: (message ids `issue.*`).
`item` takes the row's place counted from 1. Every row control is named one way, `itemAction` of its
action and the row's name: "Move up: Item 2", "Move down: Item 2", "Remove: Item 2".

## Cells

The head, each row's head and the description are one row each; a row's box is a box in `border`
with corners by `radius-surface`, 1 column in and a blank row inside it at regular, none at compact.
Add, Move and Remove are ghost buttons: no edge, keyboard focus as `focus-ring-start` and
`focus-ring-end` beside them. The issue mark's message is said in the status line while the title
has focus (principle 23).

## Where sokkel-egui differs today

As of ebf2a56, partial. The title with a star, the description, Add, and each row's box with its name
and Remove, which goes at min. Move, the grip, max, readOnly, the group's issue mark and the word mark
not drawn yet.

- **Not built yet:** RepeatedGroup draws the head (control-sm tall, the title and a star, Add as a
  ghost sm button at its end), the description 4 under it, and each row in a 1px border box
  (radius-surface, padded 12, 12 apart) headed by its name with Remove (muted ghost sm) while there
  are more rows than min. Not yet: requiredMark word, error and issues with the issue mark, issueOpen,
  onMove with Move up, Move down and the grip, max, readOnly, Add left out without onAdd, the title in
  text.action (it is text.label) and focusable, the row head pulled 4 into the padding, and the words
  moveUp, moveDown, itemAction, first, last, required and the issue words.

sokkel-tui, as of 10fea67: built. As its cells note says. Inside a RepeatedDrag
(RepeatedGroup::drags) each moving row has its grip, grip-vertical a column before a gap of one
before its box, level with its head, a stop before Move up: Up and Down move the row with focus
following, Space or Enter picks it up and puts it down, Escape puts it back; a press on the grip
picks it up and a drag over another row's box moves it there. As proposal c13 reads the sortable
grid: no 40 percent lift, the held row moving through the group with its box edged in ring; the
grip's name and each move (Item 2 moved to 1 of 3) said in the status line.
