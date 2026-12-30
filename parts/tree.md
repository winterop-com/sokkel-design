# Tree

A hierarchy that a reader opens one level at a time (regions, folders, teams, the objects of a
scene). It has one row for each visible node, indented by its level. A row has a toggle if it is a
branch, the icon of the node, its label and a short fact at its end. The reader selects one row,
several rows, or none. For several rows, the tree uses checkboxes, or Shift and Cmd as the hierarchy
of an editor does.

A query keeps the matches under their ancestors, and marks them. A large hierarchy loads a level
when the reader first opens it, and answers a search over the whole hierarchy. As a file tree, a row
has a menu and toggles such as show and lock. The reader renames it in place, and moves it by drag
or from the keyboard. [`tree-select`](tree-select.md) draws the tree in its popup. The structured
spec is [`tree.json`](tree.json).

Sources: sokkel-ui `packages/core/src/components/Tree.tsx` (`Tree`, `TreeProps`, `TreeNode`,
`TreeRowToggle`, `TreeRowControl`, `TreeRenameAnswer`, `TreeOrder`), `Tree.shared.ts` (`TREE_WORDS`,
`moveTreeNode` and the helpers) and `tree-drag.tsx` (the drag layer). Stories: Patterns/Tree (Tree,
Lazy, File tree, Hierarchy, Long labels, Fifty thousand).

## Anatomy

| Piece | What it is |
|---|---|
| row | 32 tall, `radius-md`, indented 16 a level from 4, 8 at its end. It has the toggle, icon, checkbox, label, then reason and meta, 6 apart; then its row toggles and its actions button. In some renderers, Tab cannot pass by a focusable node that a screen reader still gets to. Such a renderer may make the tree's one stop the only focusable node. The arrows then move the focus row by row, and each row is named as a tree item with its selected state (sokkel-egui's proposal f61) |
| toggle | On a branch: a 20 square button with the chevron at 14. The chevron points right while the branch is closed and down while it is open. A leaf keeps the room empty. The toggle is not in the tab order |
| icon | The `icon` of the node at 16 in `muted-foreground`; an open branch shows its `openIcon` |
| checkbox | Multiple choice with `selectionBehavior="toggle"`: 16, with a tick when selected, and a dash on a branch that has selected rows below it |
| label | One line, cut with an ellipsis at its end (or before its tail with `cut="middle"`). If it is cut, a tooltip shows its whole text on hover and keyboard focus. The match of the query is marked in `primary/15` under `primary-ink` |
| reason, meta | On a row that is off, its reason (at most half the row); a short fact at the end in tabular figures. Both are `text.help` in `muted-foreground` |
| row toggles | `rowToggles`: ghost xs square buttons at the end, with the icon while set and `iconOff` while not set. A toggle that is not set shows on hover or keyboard focus only (always on a coarse pointer) |
| actions | With `actions`: a ghost xs square more button 4 from the end, named `words.actions`, shown on hover, on keyboard focus or while open. It opens the menu of the row (parts/dropdown-menu, 192 wide), and a right-click opens the same menu. While the button shows, the row toggles and the meta step to the left of it, and the label is cut before them. A label with nothing after it fades out under the button |
| rename field | While the row is renamed: the label becomes a field 24 tall, padded 4, on `field` with a `primary` edge, `radius-sm`. Its text is selected, and its name is `words.rename` |
| refusal | The reason why a name is refused, under the field, over the rows below. It goes from the indent of the row to 4 before its end: `popover` ground, `critical` edge, `critical-ink`, `text.help`, padded 6 by 4, `elevation-pop`. It is an alert that describes the field |
| drop line, drop ring | During a drag. The line is 2, in `primary`, along the top or bottom edge of a row. The ring is 2, in `ring`, inside a branch (or inside the whole tree, for the top level) |
| status rows | Under a branch: loading (a spinner and `words.loading`), failed (`words.failed` in `critical` with the retry), empty (`words.emptyBranch`) |
| note | Under the tree: `words.searching`, `words.searchFailed` with the retry, or `words.empty` centered |

## Options

- `nodes` (`{ id, label, meta?, children?, hasChildren?, icon?, openIcon?, renamable? }`), `label`.
- `selectionMode`: `single` (the default), `multiple` or `none`; `selected` with `onSelectedChange`.
  `selectionBehavior`: `toggle` (the default, checkboxes) or `replace` (no boxes). With `replace`, a
  press selects its row alone, with Shift a run, and with Cmd one more row.
- `query`, `defaultExpanded`, `openOnChoose`, `cut` (`end` or `middle`).
- `loadChildren`, `childrenVersion`, `search`, `trails`, `unavailable`.
- `actions(node, row)`: the menu items of the row; `row.rename()` opens the rename field.
- `onRename(id, name)`: renames in place, by a double-click, F2 or `row.rename()`.
  - Enter, or a move out of the field, keeps the name. Escape drops it, and an unchanged or empty
    name is dropped.
  - `onRename` returns nothing to keep the name, or a reason to refuse it (immediately, from a
    promise, or as the message of a rejection). After a refusal, the field stays open with the name
    in the `critical` edge and the reason under it. It stays until the reader changes the name and
    keeps it again, or drops it.
  - `renamable: false` on a node prevents a rename.
- `rowToggles` (`{ id, icon, iconOff?, label, value, onValueChange }`).
- `onMove(id, into, index)`, `canMove`, `order` (`band`, `sorted`), `onDrop`, `accepts`, `nodeOf`.

## States and tokens

| State | Paint |
|---|---|
| rest | A row in the ink of the surface, no ground |
| hover | `hover` ground; the toggle in `foreground` |
| rowFocus (keyboard) | A `focus-ring-width` ring in `ring` inside the row |
| chosen | Single, or multiple with replace: `primary/12` under `primary-ink` at 450; `primary/18` on hover |
| checked, mixed | The checkbox on `primary`, with a tick or a dash |
| shut | `muted-foreground`, the checkbox at `disabled-opacity`; the row can never be selected |
| renaming, refused | The edge of the field in `primary`, then in `critical` with the refusal under it |
| dragging, dropInside | The dragged row at 40 percent; the branch that it is held inside has a ring in `ring` |
| loading, failed, searching, empty | The status rows and the note |

## Keyboard

- Tab moves to the one stop of the tree (the focused row, else the first drawn row), then to the
  toggles of the row.
- ArrowDown, ArrowUp, Home, End move through the visible rows. ArrowRight opens a branch or moves to
  its first child. ArrowLeft closes it or moves to the parent.
- Enter or Space selects. In multiple choice, Space adds or removes a row. Shift with the arrows or
  a press selects a run. Cmd (Ctrl) with a press adds or removes one row.
- F2 opens the rename field. In the field, Enter keeps the name and Escape drops it.
  A key that an input method uses to compose a word does not keep or drop the name.
- With `onMove`: Alt with ArrowUp or ArrowDown moves the row one place in its level. Alt with
  ArrowRight moves it into the branch above it, and Alt with ArrowLeft moves it out beside its
  parent. `words.moved` tells the new place.

## Words

`actions` Actions (`tree.actions`), `loading` Loading (`tree.loading`), `failed` This level did not
load. (`tree.failed`), `retry` Try again (`tree.retry`), `searching` Searching (`tree.searching`),
`searchFailed` The search did not answer. (`tree.searchFailed`), `empty` Nothing matches.
(`tree.empty`), `emptyBranch` Empty (`tree.emptyBranch`), `moved` {item} moved to {place} of {count}
in {into} (`tree.moved`), `topLevel` the top level (`tree.topLevel`), `rename` Rename {item}
(`tree.rename`).

## In cells

A row is one row, whatever its 32 px. Its first column has `focus-mark` in `ring` on the focused
row. Then come two columns of indent for each level, and the toggle (two columns, `chevron-right` or
`chevron-down`). The icon, the checkbox, the label, the reason and the meta follow, one column
apart, with a column at the end. Without color, the selected row is in reverse video.

The label is cut at its end, or in the middle with at least four characters of the head kept. When
the row has the focus, the status line shows the whole label. Where the wash of the match does not
show, the match is also underlined.

Each row toggle is three columns. The actions button (`ellipsis`) is in the last three columns on
hover, on focus or with an open menu. It is a tab stop after the toggles, because a terminal has no
context-menu key. Where the mouse is captured, the right button opens the menu.

Rename is F2, the menu's Rename or a double click. A text field's control is in the room of the
label, and a refusal is a box under the row. Where the terminal sends them, Mod (Ctrl) with a press
adds one row and Shift with a press adds a run.

`,` and `.` move a row one place, `>` into the branch above and `<` out beside its parent. The
loading, failed (a stop of its own) and empty rows and the note are drawn as those of the tree
select. Only the rows in view are drawn (proposal c48).

The place where a drag lands depends on where the pointer is in its one row, because the web's
quarters have no cell form:

- over the row of a branch: inside the branch
- over the row of a leaf: after the leaf
- over the indent and toggle of a row: before the row
- below the rows: at the end of the top level.

The dragged row is `faint`. The drop line is the underline of the row in `primary`. For a drop
before a row, it is the underline of the row above, because a cell draws no overline. For a drop
inside, a box in `ring` is around the row of the branch. For the top level, the glyphs of the ring
go down the sides of the tree.

A closed branch under a held drag opens after `openAfter` by the clock of the app. The app gives the
tree a thing from another part. `accepts` and `nodeOf` read it as on the web (index.json's pointer
rule; proposals c84 and c85).

## Where the other renderers differ today

- sokkel-egui, as of d501ba6: built. Tree draws one choice, none, or several (boxes with a dash on a
  branch, or replace with Cmd and Shift).
  - It has rename in place with its refusal.
  - Tab moves to the row toggles from the focused row only, and the tree is one tab stop.
  - It has a query with its match marked, icons and meta. It has lazy levels (loadChildren as
    Tree::lazy: the loading, failed with Try again, and empty rows; childrenVersion). The search of
    the app goes over the whole hierarchy, with the trail of each answer and its searching, failed
    and empty notes.
  - It has trails, unavailable rows with their reason, openOnChoose, and a cut at the end or before
    the tail. The row menu opens from its button and from a right-click.
  - Drag moves follow the bands of order, and a closed branch opens after 600 ms held. Alt and the
    arrows move a row from the keyboard, and words.moved tells the new place. It has onDrop with
    accepts and nodeOf (a DragData from egui's drag and drop, or carried from the keyboard by the
    grip of another part).
  - The items that follow were added later (to d501ba6).
  - The first choice, and a choice changed from outside, opens the levels above it. The tree scrolls
    to that row and makes it the stop of the tree, and the focus stays where it is. If the choice is
    not loaded yet, the tree opens to it when it arrives.
  - While the actions button shows, the words of the row fade out under it (toggles moved 24 over
    for it).
  - Only the rows in view and a few around them are drawn, and the other rows keep their place. The
    stop, and a row that is renamed or dragged, are always drawn.
  - A screen reader focuses the one stop of the tree and gets to the other rows with the arrows
    (proposal f61).
- sokkel-tui, as of 0b8d41c: built.
  - It has one, several or no choices; query, search and lazy levels; row toggles and the row menu;
    rename (F2); moves by , . < >. It follows its cells note (c84, c85).
  - A row that is dragged off its cell is carried inside a branch, after a leaf or before a row
    (over its indent and toggle). It can also go to the end of the top level below the rows. It
    never goes into itself, and the dragged row is faint.
  - The drop line is the underline in the color of the drop line (that of the row above for a drop
    before a row). The box of the ring is around the row of a branch, or its glyphs go down the
    sides of the tree.
  - A closed branch under a held drag opens after 600 ms of the ticks of the app (Tree::tick). Drags
    and keys both use the bands and sorted of order (TreeOrder).
  - The app gives the tree things from another part (Tree::drag_over, drop_on, drag_leave,
    DragData), with onDrop (drops, TreeViewEvent::Drop), accepts and nodeOf (node_of).
  - A double click renames, and the right button opens the row menu. Ctrl with a press adds one row,
    and Shift with a press adds a run.
  - A thing that the keyboard carries from another part can go to the visible rows of the tree
    (Tree::carry_targets, c94).

## Where sokkel-gpui differs today

As of e224d77: built.

- While the actions of a row show, a label with nothing after it is cut before them. It does not fade,
  because gpui has no mask.
- The app keeps the levels that are loaded.
