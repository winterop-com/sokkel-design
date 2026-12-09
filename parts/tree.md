# Tree

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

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
| row | 32 tall, `radius-md`, indented 16 a level from 4, 8 at its end: toggle, icon, checkbox, label, then reason and meta, 6 apart; then its row toggles and its actions button |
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

## Where the other renderers differ today

- sokkel-egui, as of abf4a88: partial. Tree draws one choice, none, or several (selectionBehavior
  toggle with boxes and a dash on a branch, or replace with Cmd and Shift), rename by a double click
  or F2 with the refusal's reason under the field and renamable false, row toggles, a query, icons,
  meta, a row menu from its button, drag moves with order's bands and the arrows, Home, End, Enter
  and Space. Not yet: lazy levels and search, trails, unavailable, openOnChoose, cut, keyboard
  moves, onDrop, the right-click menu; a row's toggles are in the tab order on every row.
- sokkel-tui, as of c0c1668: not built; TreeSelect draws a tree in its popup.
