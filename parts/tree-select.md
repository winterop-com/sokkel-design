# Tree select

A field that picks from a hierarchy. Its trigger looks like a select and shows the choice with its path.
Under the trigger is a popup with a search over a tree. A single choice closes the popup. Multiple
choice ticks checkboxes and keeps the popup open, and the trigger lists the choices by name with their
count at its end.

The tree opens with the branches that lead to a choice open. In a large hierarchy, a level loads when it is
first opened, and a search goes through all of the hierarchy. As a field, it is in
[parts/text-field](text-field.md)'s frame. The popup has [parts/select](select.md)'s list look.
The structured spec is [`tree-select.json`](tree-select.json).

Sources: sokkel-ui `packages/core/src/components/TreeSelect.tsx` (`TreeSelect`, `TreeSelectProps`,
`TreeSelectWords`, `TREE_SELECT_WORDS`), `Tree.tsx` (the rows, their keys, loading and search),
`ui/popover.tsx`, `ui/popover-engine.ts`, `ui/input.tsx`, `ui/checkbox-look.tsx`, `Highlight.tsx`,
`lib/issue-edge.ts` and `lib/popup.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| trigger | `density.control` tall, padded 10, `radius-control`, on `field` with an `input` edge: the value, the count, the chevrons, 8 apart |
| value | The placeholder; one label with its path (` / `, `text.help`, quiet), 6 apart; or several labels joined by a comma |
| count | With more than one choice: the number in `text.help`, named `words.selected` |
| popup | Under the trigger, 4 away, at its start; as wide as it and at least 288; the popup's look |
| searchBar | Padded 10, a `border` rule under it: the magnifier, the search input (36 tall), the clear button |
| clear | While something is chosen and the field is not `optional`: an x and `words.clear`, `text.help`, quiet |
| list | Padded 4, at most 320 tall: the Clear row (with `optional` and no search), then the tree |
| row | 32 tall, `radius-md`, indented 16 a level from 4: toggle, icon, checkbox, label, reason, meta, 6 apart |
| toggle | 20 square: `chevron-right` when closed, turned down when open; empty for a leaf. A branch is a node with a list of children, even an empty one, or a node that is marked as having some to load |
| checkbox | Multiple choice: 16, ticked when chosen, a dash when the branch has choices in it |
| label | On one line, cut with an ellipsis. When it is cut, its title is its whole text (and a search result's trail) |
| match | The matched part of a label on `primary/15` in `primary-ink` |
| reason / meta / trailPath | Small and quiet: why a row is not available, a count or code, a search result's path |
| loadingRow / failedRow | Under a branch: a spinner and `words.loading`, or `words.failed` in `critical` with a retry |
| emptyRow | Under an open branch that is empty: `words.emptyBranch`, quiet |
| note | `words.searching`, `words.searchFailed` with a retry, or `words.empty` centered |

## Options

`nodes`; `value` with `onValueChange`; `multiple`; `defaultExpanded`; `open` with `onOpenChange`, or
`defaultOpen`; `defaultQuery`; `loadChildren`; `search`; `trails`; `unavailable`; `optional`;
`invalid`; `id`; `words`.

If a renderer's parts own no tasks, the part may use state. Through it, the part asks for a node's children
and gives a query to the app. The app gives back the children, the matches or the failure, and keeps the levels
loaded (sokkel-egui's proposal f25, as parts/map-search's f12).

## States and tokens

| State | Paint |
|---|---|
| rest | trigger on `field`, `input` edge, the page's ink |
| placeholder | the value in `muted-foreground` |
| focus (keyboard) | `ring` edge and a 1px `ring` ring |
| invalid | `critical/80` edge; with keyboard focus `critical` and the invalid ring |
| hover | a row on `hover`; a toggle, the clear button in `foreground`; retry underlined |
| rowFocus (keyboard) | a `focus-ring-width` ring in `ring` inside the row |
| chosen (single) | `primary/12` in `primary-ink`, medium; `primary/18` under the pointer |
| checked / mixed | the checkbox on `primary` in `primary-foreground` |
| shut | the row in `muted-foreground`, its checkbox at `disabled-opacity` |
| loading / searching / failed / empty | the status rows and the note: quiet, failures in `critical` |

## Keyboard

- Tab reaches the trigger; in the popup, the search, the clear button, the Clear row and the tree's one stop.
- Enter or Space on the trigger opens the popup, and the search has the focus.
- In the tree: ArrowDown and ArrowUp move a row, and Home and End go to the ends. ArrowRight opens a
  branch or enters it. ArrowLeft closes it or goes to the parent. Enter or Space chooses.
- In multiple choice, Shift with ArrowDown or ArrowUp moves a row. It also ticks the run from the last
  pressed row to the new row, in the order shown. Shift with a press ticks that run. A plain press still
  ticks or unticks only its row.
- Escape closes the popup. After a keyboard close, focus goes back to the trigger.

## Words

`placeholder` Choose, `search` Search, `clear` Clear, `empty` Nothing matches., `emptyBranch` Empty, `selected` {count}
chosen, `loading` Loading, `failed` This level did not load., `retry` Try again,
`searching` Searching, `searchFailed` The search did not answer. Each has its own `treeSelect.*`
id.

## Cells

The trigger is one row with its edge as `edge-start` and `edge-end`. Keyboard focus is
`focus-ring-start` and `focus-ring-end` beside it.

The popup is a box in `border-strong`. The search bar is a row with a rule row under it. Then there is one
row for each node, indented 2 columns a level. The toggle is 2 columns (`chevron-right`, `chevron-down`).
In multiple choice, the row has the checkbox (`checkbox-off`, `checkbox-on`, `checkbox-mixed`). The focused
row has `focus-mark` at its start.

## Where sokkel-egui differs today

As of ff63c38, built. TreeSelect has one choice (new), or several (multiple). Several choices have checkboxes
and are in the order chosen, and the popover stays open.

The trigger fills its row. It shows the placeholder, one choice's label with its path 6 after it, or several
labels joined. Several labels have their count at the end in tabular figures. Every choice is in its hover
text. The trigger has the chevrons, and its edge and ring are by state, invalid included.

The popover has the search bar, which has the focus when the popover opens, and its clear button (not when
optional). Then come the Clear row (when optional) and the tree. The tree is opened to the choices and the
expanded branches. A branch with choices in it shows a dash.

Lazy levels and the app's search over the whole hierarchy go through TreeLoads and TreeSearch. Each is asked
for once, in TreeSelectResponse::load and ::search (proposal f25). There are loading, failed and retry
rows, searching, searchFailed, empty and emptyBranch. trails names choices that are not loaded yet.
Unavailable rows are disabled, with their reason.

The app can keep open, and there is default_query. The tree has its keys. In multiple choice, Shift with
the arrows or a press ticks a run. Its words come from the catalog under treeSelect.*.

## Where sokkel-tui differs today

As of f137bfe: built. It follows its cells note. Without the app's search, the matches are
listed flat with their path (c12). Down moves from the search to the tree.
