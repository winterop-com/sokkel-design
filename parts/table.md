# Table

The one table. It draws every listing and table, five rows or fifty thousand, flat, grouped or a
tree. Rows sit at the density's row height, and only those in view are drawn. Heads sort and
resize. Rows select with a bar, or one row is picked for a detail beside the list. When the table's
**own box** is narrow, its rows stack as cards. The structured spec is [`table.json`](table.json).

Sources: sokkel-ui `packages/core/src/components/DataTable.tsx` (`DataTableProps`, `DataColumn`,
`DataTableWords`/`WORDS`, `onKeyDown`, `stacksAt`), `lib/table.ts` (`TABLE_HEAD_ROW`,
`TABLE_HEAD_TEXT`), `PageState.tsx` (drawn unframed for a failed read). sokkel-egui:
`crates/core/src/widgets/table.rs`, the table and list variants, built in step 3 of the order.

## Anatomy

**frame**, then the **bar** (search, tools, count, sort menu in the grid view, Table/Grid switch,
**columns button**, which opens the **columns menu**), which becomes the **selection bar** while
rows are selected. An empty table (no rows, neither loading nor failed) whose bar would hold only the
columns button draws no bar, unless `bar` is true. Under it the **head** row, which stays put while the rows scroll. Then the
**rows**: a select box, the cells (the first stays put while rows scroll sideways, led by a row's
**grip** while the rows reorder) and a menu button at the end. **Group heads**, a row's
**detail**, **placeholder** rows, the **empty** line or the **failure**, and the **foot** (count,
pager, Load more). Stacked, each row is a **card**: its title's line (leads, the title, the **end
values** and its menu), a labeled line per column, and the secondary facts on its last line, each named after its value when its column's `stackLabel` is
`true` or a word ("3 runs"), or said whole when it is a function ("1 run", "No runs").

## Options

The full list is in the JSON. These shape the look:
- `variant`: `table` or `list`. A list has no bar unless it has a search or tools, a gap between
  columns, a head row at `density.panel-head`, and it stacks as soon as its columns no longer fit.
- `selectable`, or `onOpen` with `opened` (one row picked for a detail beside the list), `chevron`
  (the row leads to its own page).
- `sort`, `groupBy`, `childRows` (a tree), `detail`, `rowActions` with `actionButton`, `rowTone`.
- `search`, `toolbar`, `paging`, `loading`, `loadMore`, `card` (the grid view).
- `searchBy`: a search of the table's own, its field first in the bar (`searchField` sets its
  placeholder, Search by default, its label, words and `/` key), the rows cut to those whose text
  holds every word typed; an app that keeps the query itself passes `search` instead.
- A stacked card opens its row from a press anywhere on it, its leads (`stack: 'lead'`) included,
  unless the press lands on a control in them. A lead stands at its own height, at least the
  title's line, the title centered on it, so a lead taller than the line (a cover, a name over its
  code) never reaches the lines under it. A card with leads, or whose primary value may take more
  than one line, is as tall as its values take, and stacked cards are drawn only in view and a half
  view either side, placed by their measured heights.
- A stacked card reads in two parts. Its title's line: the leads, the title, then the end values
  (`stack: 'end'`, a state or an amount) at the line's end before the menu, each as wide as it is
  up to half the line, the title giving way; on a free title's line they stand at its top, with the
  menu. A press on a control in an end value is the control's. Then its labeled lines: the names in
  a column as wide as the widest (at most 192), each value 12 after it, so every value starts at
  one edge. The row's name is the title, never a lead: a lead is a mark, a box or a cover, and a
  name in a lead leaves the next column floating beside it as the title.
- A failed read: `error` (the server's words), `status` (what it answered, which picks the
  heading), `problems` (each failure it named) and `onRetry` (Try again).
- `stackBelow` (576 px **of its own box**, never the window), `minWidth` (768 for a table, `auto`
  for a list, which never scrolls sideways), `stackLayout` (`labeled` or `compact`).
- `rowHeight`, `resizable`, `reorderable`, `onReorder`, `framed`, `bar`, `columnHeads`, `hover`,
  `empty`.
- Made explicit: `inSection` (today `Section` around a `framed={false}` table, the section head as
  tall as the table head).
- Columns: `width` (a grid track, or `content`: as wide as its widest cell and its head on one line
  up to `maxWidth`, 320 by default, and never narrower than its head's longest word), `align`,
  `sortValue`, `hideable`, `resizable`, `stack` (`lead`, `end`, `line`, `primary`, `secondary`,
  `none`; the title is the first column that is neither `lead` nor `end`),
  `stackLabel` (a line's name, `false` for none; a secondary fact is unnamed unless `true` or a
  word, when the name follows the value as a unit does; a word is said in the name's place; a
  function of the cell's value and the row says the whole fact, value and name, so the name can
  follow the value as a plural does, "1 run", "3 runs", "No runs": an empty value goes to it too, a
  secondary fact it says nothing for is left out, a line it says takes the whole line unnamed, and a
  column being edited keeps its name and its field), `band`, `aggregate`, `fill`, `edit`.
- A cell may lead its text with an icon, such as what kind of thing a title names: 16 in
  `muted-foreground`, 8 before the text, which is cut where the column has no room while the icon
  stays. On the web the app's `cell` draws it.
- `editing` (`tableEditing` from `table-editing`): the cells of columns with `edit` edit, each
  saved on its own; `cellFocus` (`underline` by default, `ring`, `soft`, `row`) marks the active
  cell while the focus is anywhere in the table (a press as well as a key), each inside the cell
  (`CELL_FOCUS` in `table-editing`, inset box-shadows): `underline` a line 2 tall in `ring` along
  its foot; `ring` a ring 2 wide in `ring` inside its edge; `soft` the cell on `hover` with a ring 1
  wide in `border-strong` inside its edge; `row` a line 1 tall in `border-strong` along its foot and
  the cell's row on `hover`. A cell whose save was refused is on `critical/8` with a line 2 tall in
  `critical` along its foot, whatever the value.

### An entry grid is this table

A grid of counts entered by row and column (a form's tally, sokkel-egui's `EntryGrid`) is no part
of its own: sokkel-ui draws it as this table with `groupBy` and each group's `aggregate` in its
head, columns under `band` heads, editable number columns (`editing`, each cell saved on its own),
and labeled cards with a field per column below `stackBelow`. Every piece it draws is already
specified here (group heads, bands, editing, stacking), so a renderer that draws it as a widget of
its own still meets this spec, not another.

## Sizes per density

| | Regular | Compact |
|---|---|---|
| Row and head row (`density.row`) | 40 | 34 |
| List head row (`density.panel-head`) | 36 | 32 |
| Cell padding x | 12 | 12 |
| List row padding x (`density.panel-pad`), column gap | 12, 12 | 8, 12 |
| Row menu button, inline row actions, view switch (square `xs`, `density.control-xs`) | 24 | 20 |
| Sort and columns menus, pager, rows per page, Load more (`sm`, square `sm`, `density.control-sm`) | 28 | 24 |
| A stacked card's edit field (`density.control`) | 32 | 28 |

The table's controls are buttons and inputs at their sizes, so they follow the density's control
heights; below 768 the square `xs` ones keep their size and take a finger's hit area, and a stacked
card's edit field and its open editor stand at least a finger tall. Fixed at both:
select column 40, sort arrow 14, a resized column at least 64, row grip 22. Cards pad 12 x and 8 y,
with a title line 24 and lines 20 (primary 22, facts 24), a line's name 12 before its value; a
line that edits is 36, a finger and 4 (48) below 768, and the cards are placed at the height it is drawn at. A stacked line's name is at most 192. A
placeholder bar is 12 tall at 60 percent of its cell. Text is `text.body` in rows and
`text.column-head` in the head, one text step above the cells (16 / 24 at 450 over 15 / 22).

A head's name wider than its column wraps between its words onto a second line, lined up as its
column is (at the end for an end-aligned one, its sort arrow beside it), and the head row grows to
hold it: one line fills the row height, padded by half of what the row leaves over the line, so a
head row whose names all fit stays at 40 (36 for a list). Only past two lines is a name cut, with an
ellipsis, its whole name on hover; a name never breaks inside a word, and a word wider than its
column is cut with an ellipsis. The head is never made smaller to fit. A `content` column is never
narrower than its head's longest word, and a sortable one keeps room for its sort arrow (18) while
unsorted, so sorting it never wraps its head.

## States and tokens

| State | Piece: paint |
|---|---|
| rest | frame: ground `card`, edge `border-strong`, `radius-surface`. head: ground `table-head-ground`, rule `table-head-line`, ink `table-head-ink` (`foreground` unless a theme sets one), `text.column-head` (size `table-head-size`, one step above the cells' `text.body`, weight `table-head-weight`, tracking `table-head-tracking`, case `table-head-transform`). row: ground `card`, every other line `table-zebra`, rule `border` |
| hover | row ground `hover`; a sortable head's ink `foreground`; a card's ground `hover` |
| sorted | the head's ink `foreground`, an arrow up or down (14) after its name |
| selected | row ground `secondary`, kept under the pointer; card ring 2 `primary`; the bar says `{count} selected` |
| opened | row ground `secondary`; card ring 2 `ring/60` |
| active (with keyboard focus) | row: a 2px `ring` bar inside its start edge (a literal 2, not `focus-ring-width`); card: ring `focus-ring-width` `ring` |
| head active (with keyboard focus) | the head the keys chose in the head row: a 2px `ring` outline 2 off around its name, as a focused button; the active row's mark waits meanwhile |
| stacked | cards: ground `card`, edge `border`, `radius-surface`; a card's detail on `panel-ground` |
| empty | `words.empty` ("Nothing here.") in `muted-foreground`, under the heads; an app's own `empty` stands alone without them unless a search or tools may have emptied it |
| loading | placeholder rows under the heads: a `muted` bar per cell at row height, filling the view (three after the last row when loading more); they pulse unless motion is reduced. The table's one loading look: the bar, its search, the heads and the frame keep their places, and the bar counts nothing while the first rows load |
| failed | in place of the rows under the heads, unframed inside the table's frame, padded `density.panel-pad` across and 12 down: a `destructive` mark, the heading by what the server answered (`refused`, `missing`, `unreachable`) at 450, the diagnostic and each problem in `text.help` `muted-foreground`, and Try again (an outline sm button). The bar and the frame stay, the bar counting nothing. While `loading` reads again, placeholder rows take its place |
| tone critical / warning | row ground `mix-oklab(critical 8%, card)` / `mix-oklab(warning 10%, card)`, opaque so a pinned cell keeps it |
| muted | the cells' content at 0.6 |

A missing value in a cell is a quiet dash, never a blank (principle 10).

## Keyboard

The table is **one tab stop**. The head buttons and row boxes are not separate stops.
- Up and Down move the active row (a line of cards in the grid view). PageUp and PageDown move a
  view's worth. Home and End go to the first and the last row.
- Sorting by keys: Up from the first row enters the head row, on the sorted column's head or else
  the first sortable head. Left and Right choose the sortable head before or after, stopping at the
  ends. Enter or Space turns its order: ascending, descending, then as given. Down goes back to the
  first row. The rows' other keys stay in the head row; the table view only, as the grid's sort is
  its menu.
- Space selects the active row (Shift for a range), or picks it when the table does not select.
  Enter picks it: `onOpen`, or it opens and closes its detail.
- Right opens a branch or a detail (the next card in the grid view). Left closes it or goes to the
  parent (the previous card).
- Alt with Up or Down moves the active row a place, with `onReorder` while the rows are drawn as
  given.
- A press with Shift selects a range; with Cmd or Ctrl it selects or clears one row.
- On a resize handle, Left and Right move the edge, and Enter or a double click puts the width back.
- With `editing`: Enter, F2 or a typed character opens the cell. Enter saves and moves down, Tab
  saves and moves on, Escape drops the edit.

## In cells

The table's cells note in `table.json` reads its frame, head, rows, grip, stacked cards, foot, the
Columns button and its menu (open questions, C30), and, from sokkel-tui's proposal c32 (open
questions, C32):

- **Cards under the bar:** stacked or in the grid, cards stand in the frame under the bar, a blank
  row under it at regular (none at compact), a column in from the frame, the range and pager on the
  frame's bottom line.
- **The grid view:** each card drawn as a stacked card (the table's own, a terminal app handing it
  no node), at least 23 columns (`cardWidth`), 2 columns and at regular a blank row apart, every card
  one height; no head row, detail or cell editing; Up and Down a line of cards, Left and Right a card.
- **The sort button and menu:** over cards, and in the table view without heads, an `sm` ghost
  button of the order's arrow (`arrow-up-down`, `arrow-up`, `arrow-down`, kept in ASCII) and the
  sorted column's name or Sort; its menu a dropdown menu's popup of radio rows (As given and the
  columns, then Ascending and Descending), choosing with the menu open.
- **The view switch:** `table` and `layout-grid` as icons alone, three columns each, a column apart,
  their names in the status line on focus; the view shown on `secondary`, the other in
  `muted-foreground` with no ground; reverse video in sixteen colors and without color.
- **The bar's stops:** each control a Tab stop in its order along the bar (sort, Table, Grid,
  Columns) before the table's one stop; Shift+Tab from the table reaches the last.
- **The date editor:** the date field's input bare in the cell with its pick (`chevron-down`) at the
  end; Enter, F2, a press, Backspace or Delete open it, a typed character does not; Down opens the
  date field's calendar as a popup under the cell (above where there is no room), over the rows.
- **Row actions** (sokkel-tui's proposal c57): the inline actions, then the menu button (`ellipsis`,
  three columns), a column after the last cell, the end column as wide as the widest row's; an icon
  action three columns, a labeled one an `xs` ghost button. With `inlineActions` hover they show on
  the row under the pointer and on the active row while the table has focus, their columns kept on
  every row; with always on every row, and on a card's title line before its menu button. A shut
  action is faded and never taken, its reason said in the status line and on a row under its label
  in the menu; a destructive one in `critical-ink`. The buttons are no stops; Shift+F10 opens the
  active row's menu, which holds every action.

## Words

Every default from `WORDS` in `DataTable.tsx`, written as templates (`{count} rows`, `Resize
{column}`, `{from}–{to} of {total}`). `DataTableWords` also takes, with their owners' defaults, the
words of a failed read from `PageState` (`refused` "The server refused this read", `missing`
"Nothing is there", `unreachable` "The server is not answering", `retry` "Try again") and what an
editable cell's issue mark says before its message (`issueCritical` "Error: ", `issueWarning`
"Warning: "). The empty line is "Nothing here." The app gives every column's `header` (used in its
head, the columns menu, a stacked line and the resize handle's name) and each row's `expandLabel`.

## Renderer-specific

- **sokkel-ui:** a CSS grid per row, with a sticky head and first column. In the head row the focus
  is on the chosen head's sort button (tabindex -1, no tab stop), so its own focus look marks it.
  Content columns are measured in the DOM, and again once fonts load. The checkbox and menus load
  after first paint. Counts are formatted for `en-US` until the locale lands.
- **sokkel-egui:** colors from `paints` (`table.base.<state>.<piece>`), the row tones among them,
  so the widget mixes nothing. `ScrollArea::show_rows` at `density.row`. Content columns are measured from
  laid-out galleys. The table's box is the width egui gives it, which is exactly what `stackBelow`
  asks for, so no container query is needed. One focus stop, with the active row kept in the
  widget's state, as the head the keys chose in the head row is.

## Where the renderers differ from the spec today

- **sokkel-egui:** as of 7e9a022, built. Drawn from the spec: trees, its own loading and failed
  states, editing, band heads and aggregates, selection by Shift and Cmd/Ctrl with a range in the
  order drawn (group by group, folded groups left out, as the web's), and the chosen look in every
  view; rows dragged out to another part by a grip at their start (`DataTable::drag_grip`, the
  web's `dragKind`), the drag carried by egui's drag and drop. Built since (to d501ba6): a row's own
  actions (`MenuItem::inline`) on every row with `inline_actions_always`, as well as on hover; a
  labeled one an xs ghost button with its label (`MenuItem::inline_label`); a shut one
  (`disabled_because`) faded, taking no press, its reason in its tooltip; stacked rows and cards
  carry them on the title line before the menu's button. Built since (to a7d7635): a stacked row's
  lead at its own height, at least the title's line (a name over its code and two lines of words
  measured as drawn): on a labeled card the title's line grows to its tallest lead, the title, the
  box, the grip, the tree's control and the menu on its middle, the card as tall as its values take;
  in the compact layout (`Table::stacked_row`) the lead stands from the line's top and the row grows
  where the lead is taller than the title and its facts. `StackPlace::End` puts a column at the end
  of the title's line before the menu (and the row's own actions), each value as wide as it is, 8
  apart, together at most half the line, the title giving way 8 before them, centered on the line;
  the title is the first column that is neither a lead nor an end value. A card's line puts its
  value 12 after the column of names (`cardLabelGap`). Story Patterns/Data table stacked card.
  Built since (to b1b10b5, its PR 130): a free title (`Column::stack_title` with
  `StackTitle::Free`, the web's `stackTitle: 'free'`) drawn as it is, as tall as it needs (words
  wrapped, a name over its code never cut, or the app's own slot), 2 over and under it, the card or
  compact row growing with it, the box, the grip, the tree's control, the end values and the menu
  at the top of its line and the leads from its top; the app's own `Cell::Slot` drawn in stacked
  rows and cards, measured as it draws: as a lead (a cover) at the size it draws, at most its
  column's width and at least the title's line, as the title, and as an end value as wide as it
  draws. Story Patterns/Data table stacked free title.
  Built since (to 7e9a022, its PR 134): an empty table (no rows, neither loading nor failed) whose
  bar would hold only the Columns button draws no bar; `DataTable::bar(true)` is the web's bar by
  default and `DataTable::keep_bar` keeps it over an empty table too, as the web's `bar: true`.
- sokkel-tui, as of a33431a: built. Rows reorder on , and . and by a grip's press and drag
  (onReorder), F2 and any character but , and . opening a cell where the rows reorder (C29); the
  grip leads the first cell after the select column and before a detail's chevron, and a card's
  title line before its box, muted-foreground at rest and foreground on the hover ground under the
  pointer or while held (C30); the Columns button is columns-3 alone, three columns, its name in the
  status line on focus, a Tab stop of its own before the table's, Escape from its menu returning to
  it; the menu shows, hides and moves columns, a column that does not hide a ticked check row in
  muted-foreground, the move chevrons at the row's end, , and . moving the highlighted column; no
  Columns button over stacked cards; a select editor and words by message id (c14); a head wraps to
  two rows where it must (layout.headLines); in sixteen colors the selected row in reverse video.
  The grid view and the bar over cards (C32): cards stacked or in the grid in the frame under the
  bar, a blank row under it at regular and a column in; grid cards as many a line as are at least 23
  columns, 2 columns and a blank row apart, one height, names at most half a card; the active card's
  focus-mark in ring at its title line's start; where groups are given a group head across the grid
  before its cards; placeholder cards filling the view while loading; the view switch as table and
  layout-grid alone, three columns a column apart, tableView and gridView in the status line on
  focus, the view shown on secondary (reverse video in sixteen colors and without color), the other
  in muted-foreground and in foreground on the hover ground under the pointer; the sort button (the
  order's arrow and the sorted column's header or Sort) and its menu over cards and in a table drawn
  without heads (columnHeads false); the bar's controls Tab stops in their order before the table's,
  Down opening the sort menu. The date editor: the date field's input bare in the cell with its
  pick, critical while it does not read, Enter, F2, a press, Backspace or Delete opening it, Down
  its calendar as the date field's popup under the cell lined up with its start, past the frame
  where it must and above the cell where the window has no room below. Row actions (c57): the inline
  ones, an icon or a label, before the menu button at the row's end, always shown or on hover; a
  shut action faded, its reason in the status line and under its label in the menu; a destructive
  one in critical-ink; Shift+F10 opening the active row's menu; on cards too. Stacked cards by
  place (9cecb2b): `Column::stack` takes `StackPlace` `Line`, `Lead`, `End` or `None`; the title is
  the first column shown that is neither a lead nor an end value; end values stand at the end of
  the title's line before the actions and the menu, a column apart, together at most half the
  line, the title cut short; the values of the lines two columns after the column of names
  (cardLabelGap's 12 px read as the table's own gap between cells); placeholder cards keep a short
  bar for the end values; the same in the grid view. Built since (to a33431a, its PR 126): `Table::plain_bar`, the bar
  without a search (the web's bar on a table given no search); an empty table, its rows neither
  loading nor failed, whose bar would hold only the Columns button (no search, sort menu or view
  switch) draws no bar, and `Table::keep_bar(true)` keeps it, as the web's `bar: true`.
- **sokkel-ui, counts:** formatted with `en-US` in `WORDS`.

## Group heads

A group's head row is set as the column heads are, `text.column-head` in `table-head-ink`, in the
group's own case (a group is named by its value): one text step above the rows it heads, never
weaker than them (`GROUP_HEAD_TEXT` in `lib/table.ts`), principle 3. A stacked card's labels are not
column heads: each labels one value beside it, so they stay `text.xs` in `muted-foreground`, the
size of that value.

## Where sokkel-gpui differs today

As of e224d77: built.

- A table inside a card is `Section::flush()` with the table `unframed()` in it and its count in the
  section's `meta`, rather than an `inSection` of the table's own.
