# Tree

A hierarchy a reader opens a level at a time (regions, folders, teams, a scene's objects): one row
per visible node, indented by its level, with a toggle on each branch, the node's icon, its label and
a short fact at its end. It chooses one row, several (with checkboxes, or as an editor's hierarchy
does with Shift and Cmd), or none. A query keeps the matches under their ancestors, marked; a large
hierarchy loads a level when it is first opened and answers a search over the whole of it. As a file
tree a row carries a menu, toggles such as show and lock, renames in place, and moves by drag or from
the keyboard. [`tree-select`](tree-select.md) draws it in its popup. The structured spec is
[`tree.json`](tree.json).

Sources: sokkel-ui `packages/core/src/components/Tree.tsx` (`Tree`, `TreeProps`, `TreeNode`,
`TreeRowToggle`, `TreeRowControl`, `TreeRenameAnswer`, `TreeOrder`), `Tree.shared.ts` (`TREE_WORDS`,
`moveTreeNode` and the helpers) and `tree-drag.tsx` (the drag layer). Stories: Patterns/Tree (Tree,
Lazy, File tree, Hierarchy, Long labels, Fifty thousand).

## Anatomy

| Piece | What it is |
|---|---|
| row | 32 tall, `radius-md`, indented 16 a level from 4, 8 at its end: toggle, icon, checkbox, label, then reason and meta, 6 apart; then its row toggles and its actions button. A renderer with no focus that Tab passes by and a screen reader still reaches may make the tree's one stop the only focusable node, the arrows moving the focus row by row, each row named as a tree item with its chosen state (sokkel-egui's proposal f61) |
| toggle | On a branch: a 20 square button, the chevron at 14 pointing right while closed and down while open; a leaf keeps the room empty. Out of the tab order |
| icon | The node's `icon` at 16 in `muted-foreground`; an open branch its `openIcon` |
| checkbox | Multiple choice with `selectionBehavior="toggle"`: 16, ticked when chosen, a dash on a branch holding choices below it |
| label | One line, cut at its end (or before its tail with `cut="middle"`); cut short, its whole text in a tooltip on hover and keyboard focus; the query's match marked in `primary/15` under `primary-ink` |
| reason, meta | On a shut row its reason (at most half the row); a short fact at the end in tabular figures; both `text.help` in `muted-foreground` |
| row toggles | `rowToggles`: ghost xs square buttons at the end, the icon while set and `iconOff` while not; an unset one shows on hover or keyboard focus only (always on a coarse pointer) |
| actions | With `actions`: a ghost xs square more button 4 from the end, named `words.actions`, shown on hover, keyboard focus or while open; it opens the row's menu (parts/dropdown-menu, 192 wide), and a right-click opens the same menu. The row's words fade out under it while it shows |
| rename field | While renamed: the label becomes a field 24 tall, padded 4, on `field` with a `primary` edge, `radius-sm`, its text chosen, named `words.rename` |
| refusal | A refused name's reason under the field, from the row's indent to 4 before its end, over the rows below: `popover` ground, `critical` edge, `critical-ink`, `text.help`, padded 6 by 4, `elevation-pop`; an alert that describes the field |
| drop line, drop ring | While dragging: a 2 line in `primary` along a row's top or bottom edge, or a 2 ring in `ring` inside a branch (or the whole tree, for the top level) |
| status rows | Under a branch: loading (a spinner and `words.loading`), failed (`words.failed` in `critical` with the retry), empty (`words.emptyBranch`) |
| note | Under the tree: `words.searching`, `words.searchFailed` with the retry, or `words.empty` centered |

## Options

- `nodes` (`{ id, label, meta?, children?, hasChildren?, icon?, openIcon?, renamable? }`), `label`.
- `selectionMode`: `single` (the default), `multiple` or `none`; `selected` with `onSelectedChange`.
  `selectionBehavior`: `toggle` (the default, checkboxes) or `replace` (no boxes; a press chooses its
  row alone, Shift a run, Cmd one more).
- `query`, `defaultExpanded`, `openOnChoose`, `cut` (`end` or `middle`).
- `loadChildren`, `childrenVersion`, `search`, `trails`, `unavailable`.
- `actions(node, row)`: the row's menu items; `row.rename()` opens the rename field.
- `onRename(id, name)`: renames in place, by a double-click, F2 or `row.rename()`. Enter or leaving
  keeps the name, Escape drops it, an unchanged or empty name is dropped. It gives back nothing to
  keep the name, or a reason (at once, from a promise, or as a rejection's message) to refuse it: the
  field stays open with the name in the `critical` edge and the reason under it, until the name is
  changed and kept again or dropped. `renamable: false` on a node keeps it from being renamed.
- `rowToggles` (`{ id, icon, iconOff?, label, value, onValueChange }`).
- `onMove(id, into, index)`, `canMove`, `order` (`band`, `sorted`), `onDrop`, `accepts`, `nodeOf`.

## States and tokens

| State | Paint |
|---|---|
| rest | A row in the surface's ink, no ground |
| hover | `hover` ground; the toggle in `foreground` |
| rowFocus (keyboard) | A `focus-ring-width` ring in `ring` inside the row |
| chosen | Single, or multiple with replace: `primary/12` under `primary-ink` at 450; `primary/18` on hover |
| checked, mixed | The checkbox on `primary`, ticked or a dash |
| shut | `muted-foreground`, the checkbox at `disabled-opacity`; never chosen |
| renaming, refused | The field's edge `primary`, then `critical` with the refusal under it |
| dragging, dropInside | The dragged row at 40 percent; the branch it is held inside ringed in `ring` |
| loading, failed, searching, empty | The status rows and the note |

## Keyboard

- Tab reaches the tree's one stop (the focused row, else the first drawn), then the row's toggles.
- ArrowDown, ArrowUp, Home, End move through the visible rows. ArrowRight opens a branch or moves to
  its first child; ArrowLeft closes it or moves to the parent.
- Enter or Space chooses; in multiple choice Space adds or takes away. Shift with the arrows or a
  press chooses a run; Cmd (Ctrl) with a press adds or takes away one row.
- F2 opens the rename field; in it Enter keeps the name and Escape drops it.
- With `onMove`: Alt with ArrowUp or ArrowDown moves the row a place in its level, with ArrowRight
  into the branch above it, with ArrowLeft out beside its parent; `words.moved` says where.

## Words

`actions` Actions (`tree.actions`), `loading` Loading (`tree.loading`), `failed` This level did not
load. (`tree.failed`), `retry` Try again (`tree.retry`), `searching` Searching (`tree.searching`),
`searchFailed` The search did not answer. (`tree.searchFailed`), `empty` Nothing matches.
(`tree.empty`), `emptyBranch` Empty (`tree.emptyBranch`), `moved` {item} moved to {place} of {count}
in {into} (`tree.moved`), `topLevel` the top level (`tree.topLevel`), `rename` Rename {item}
(`tree.rename`).

## In cells

A row is one row whatever its 32 px: its first column holds `focus-mark` in `ring` on the focused
row, then two columns of indent a level, the toggle (two columns, `chevron-right` or
`chevron-down`), the icon, the checkbox, the label, the reason and the meta a column apart, and a
column at the end. The chosen row is in reverse video without color. The label is cut at its end
or in the middle keeping at least four characters of the head, and said whole in the status line
on focus. The match is underlined too where its wash does not show. Row toggles are three columns
each; the actions button (`ellipsis`) stands in the last three columns on hover, focus or an open
menu, and is a tab stop after the toggles, as a terminal has no context-menu key; the right button
opens the menu where the mouse is captured. Rename is F2, the menu's Rename or a double click, the
label's room a text field's control, a refusal a box under the row. Mod (Ctrl) and Shift with a
press add one or a run where the terminal sends them. `,` and `.` move a row a place, `>` into the
branch above and `<` out beside its parent. The loading, failed (a stop of its own) and empty rows
and the note are drawn as the tree select's. Only the rows in view are drawn (proposal c48).

A drag lands by where the pointer is in its one row, the web's quarters having no cell form: over a
branch's row inside it, over a leaf's after it, over a row's indent and toggle before it, and below
the rows at the top level's end. The dragged row is `faint`. The drop line is the row's underline in
`primary`, the row above's for a drop before a row, as a cell draws no overline; the drop inside is
a box in `ring` round the branch's row, or the ring's glyphs down the tree's sides for the top
level. A closed branch held opens after `openAfter` by the app's clock. A thing from another part
is handed to the tree by the app, `accepts` and `nodeOf` reading it as on the web (index.json's
pointer rule; proposals c84 and c85).

## Where the other renderers differ today

- sokkel-egui, as of d501ba6: built. Tree draws one choice, none, or several (boxes with a dash on a
  branch, or replace with Cmd and Shift), rename in place with its refusal, row toggles reached by
  Tab from the focused row alone, the tree one tab stop, a query with its match marked, icons, meta,
  lazy levels (loadChildren as Tree::lazy: the loading, failed with Try again, and empty rows;
  childrenVersion), the app's search over the whole hierarchy with each answer's trail, its
  searching, failed and empty notes, trails, unavailable rows with their reason, openOnChoose, cut
  at the end or before the tail, the row menu from its button and a right-click, drag moves with
  order's bands and a closed branch opening after 600 ms held, moves from the keyboard with Alt and
  the arrows said in words.moved, onDrop with accepts and nodeOf (a DragData from egui's drag and
  drop, or carried from the keyboard by another part's grip). Built since (to d501ba6): the first
  choice, and one changed from outside, opens the levels above it and is scrolled to and made the
  tree's stop, the focus left where it is, a choice not loaded yet opened to when it arrives; while
  the actions button shows, the row's words fade out under it (toggles moved 24 over for it); only
  the rows in view and a few round them are drawn, the rest holding their place, save the stop and a
  row being renamed or dragged. A screen reader focuses the tree's one stop and reaches the other
  rows with the arrows (proposal f61).
- sokkel-tui, as of 0b8d41c: built. One, several or no choices; query, search and lazy levels; row
  toggles and the row menu; rename (F2); moves by , . < >. As its cells note reads them (c84, c85):
  a row dragged off its cell carried inside a branch, after a leaf, before a row (over its indent
  and toggle) or to the top level's end below the rows, never into itself, the dragged row faint,
  the drop line as the underline in the drop line's color (the row above's before a row), the ring's
  box round a branch's row or its glyphs down the tree's sides, a closed branch held open after 600
  ms of the app's ticks (Tree::tick); order's bands and sorted for drags and keys alike (TreeOrder);
  things from another part handed over by the app (Tree::drag_over, drop_on, drag_leave, DragData)
  with onDrop (drops, TreeViewEvent::Drop), accepts and nodeOf (node_of); a double click renaming,
  the right button opening the row menu, Ctrl and Shift with a press adding one or a run; its
  visible rows the places a thing carried by the keyboard from another part reaches
  (Tree::carry_targets, c94).

## Where sokkel-gpui differs today

As of 07075b4: partial.

- `onRename` from a promise: a name is refused at once alone.
- Moves and refusals said: gpui has no live region: the words stand on an element of the status
  role, which a screen reader does not say by itself.
- A row's words are cut before its actions, not faded, as gpui has no mask.
- The app holds the levels loaded.
