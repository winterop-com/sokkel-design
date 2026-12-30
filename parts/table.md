# Table

The one table. It draws every listing and table, five rows or fifty thousand, flat, grouped or a
tree. Rows have the density's row height, and only the rows in view are drawn. Heads sort and
resize.

Rows select with a bar, or one row is picked for a detail beside the list. When the table's
**own box** is narrow, its rows stack as cards. The structured spec is [`table.json`](table.json).

Sources: sokkel-ui `packages/core/src/components/DataTable.tsx` (`DataTableProps`, `DataColumn`,
`DataTableWords`/`WORDS`, `onKeyDown`, `stacksAt`), `lib/table.ts` (`TABLE_HEAD_ROW`,
`TABLE_HEAD_TEXT`), `PageState.tsx` (drawn unframed for a failed read). sokkel-egui:
`crates/core/src/widgets/table.rs`, the table and list variants, built in step 3 of the order.

## Anatomy

The outer piece is the **frame**. In it is the **bar** (search, tools, count, sort menu in the grid view,
Table/Grid switch, and the **columns button**, which opens the **columns menu**). While rows are selected,
the bar becomes the **selection bar**. An empty table has no rows, and is neither loading nor failed. If its
bar would have only the columns button, it draws no bar, unless `bar` is true.

Under the bar is the **head** row, which does not move while the rows scroll. Then come the **rows**: a
select box, the cells and a menu button at the end. The first cell does not move while the rows scroll
sideways. While the rows reorder, a row's **grip** is before the first cell.

The table also has **group heads**, a row's **detail**, **placeholder** rows, the **empty** line or the
**failure**, and the **foot** (count, pager, Load more).

When stacked, each row is a **card**. First is its title's line (leads, the title, the **end values** and
its menu). Then comes a labeled line for each column. The secondary facts are on its last line. If its
column's `stackLabel` is `true` or a word, the name of a fact is after its value ("3 runs"). If `stackLabel`
is a function, the function gives the whole fact ("1 run", "No runs").

## Options

The full list is in the JSON. These options shape the look:
- `columns`: each column has an `id`, a `header`, a `width` and a `cell`. The JSON gives the other fields
  of a column.
- `variant`: `table` or `list`. A list has no bar unless it has a search or tools. It has a gap between
  columns and a head row at `density.panel-head`, and it stacks as soon as its columns no longer fit.
- `selectable`, or `onOpen` with `opened` (one row picked for a detail beside the list), `chevron`
  (the row leads to its own page).
- `sort`, `groupBy`, `childRows` (a tree), `detail`, `rowActions` with `actionButton`, `rowTone`.
- `search`, `toolbar`, `paging`, `loading`, `loadMore`, `card` (the grid view).
- `searchBy`: a search of the table's own, with its field first in the bar. `searchField` sets the field's
  placeholder (Search by default), its label, words and `/` key. The table shows only the rows whose text
  has every typed word. An app that keeps the query itself passes `search` instead.
- A press anywhere on a stacked card opens its row, its leads (`stack: 'lead'`) included, unless the press
  is on a control in them. A lead has its own height, at least the title's line, and the title is centered
  on it. Thus a lead taller than the line (a cover, a name over its code) never reaches the lines under it.
  If a card has leads, or its primary value may take more than one line, the card is as tall as its values
  take. Stacked cards are drawn only in view and a half view at each side, and are placed by their measured
  heights.
- A stacked card has two parts.
  - The first part is its title's line: the leads, the title, then the end values at the line's end before
    the menu. An end value is `stack: 'end'`, a state or an amount. Each end value is as wide as it is, up
    to half the line, and the title becomes narrower. On a free title's line, they are at its top, with the
    menu. A press on a control in an end value is the control's.
  - The second part is its labeled lines. The names are in a column as wide as the widest name (at most
    192). Each value is 12 after it, so every value starts at one edge.
  - The row's name is the title, never a lead. A lead is a mark, a box or a cover. If the name is in a lead,
    the next column becomes the title, beside the name.
- A failed read: `error` (the server's words), `status` (what the server answered, which selects the
  heading), `problems` (each failure that it named) and `onRetry` (Try again).
- `stackBelow` (576 px **of its own box**, never the window), `minWidth` (768 for a table, `auto`
  for a list, which never scrolls sideways), `stackLayout` (`labeled` or `compact`).
- `rowHeight`, `resizable`, `reorderable`, `onReorder`, `framed`, `bar`, `columnHeads`, `hover`,
  `empty`.
- Made explicit: `inSection` (today `Section` around a `framed={false}` table, the section head as
  tall as the table head).
- Columns: `width`, `align`, `sortValue`, `hideable`, `resizable`, `stack`, `stackLabel`, `band`,
  `aggregate`, `fill`, `edit`.
  - `width` is a grid track, or `content`. With `content`, the column is as wide as its widest cell and its
    head on one line, up to `maxWidth`, 320 by default. It is never narrower than its head's longest word.
  - `stack` is `lead`, `end`, `line`, `primary`, `secondary` or `none`. The title is the first column that is
    neither `lead` nor `end`.
  - `stackLabel` is a line's name, or `false` for none. A secondary fact has no name unless `stackLabel` is
    `true` or a word. Then the name is after the value, as a unit is, and a word replaces the name.
  - `stackLabel` can also be a function of the cell's value and the row. It gives the whole fact, value and
    name, so the name can follow the value as a plural does ("1 run", "3 runs", "No runs"). The function gets
    an empty value too. A secondary fact for which it gives nothing is not drawn. A line that it gives takes
    the whole line without a name.
  - A column that is being edited keeps its name and its field.
- A cell may have an icon before its text, for example for the kind of thing that a title names. The icon is
  16 in `muted-foreground`, 8 before the text. If the column has no room, the text is cut and the icon
  stays. On the web, the app's `cell` draws it.
- `editing` (`tableEditing` from `table-editing`): the reader can edit the cells of columns with `edit`, and
  each cell is saved on its own.
  - `cellFocus` (`underline` by default, `ring`, `soft`, `row`) marks the active cell while the focus is
    anywhere in the table. This applies after a press as well as a key. Each mark is inside the cell
    (`CELL_FOCUS` in `table-editing`, inset box-shadows).
  - `underline` is a line 2 tall in `ring` along the cell's foot.
  - `ring` is a ring 2 wide in `ring` inside the cell's edge.
  - `soft` is the cell on `hover` with a ring 1 wide in `border-strong` inside its edge.
  - `row` is a line 1 tall in `border-strong` along the cell's foot, with the cell's row on `hover`.
  - If the save of a cell is refused, the cell is on `critical/8` with a line 2 tall in `critical` along its
    foot. This applies whatever the value of `cellFocus`.

### An entry grid is this table

In an entry grid, a person enters counts by row and column (a form's tally, sokkel-egui's `EntryGrid`). It
is not a separate part. sokkel-ui draws it as this table, with these options:

- `groupBy`, with each group's `aggregate` in its head
- columns under `band` heads
- editable number columns (`editing`, each cell saved on its own)
- labeled cards with a field for each column below `stackBelow`.

This page already specifies every piece that it draws (group heads, bands, editing, stacking). Thus a
renderer that draws it as a widget of its own still meets this spec, not another.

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
heights. Below 768, the square `xs` controls keep their size and take a finger's hit area. A stacked
card's edit field and its open editor are then at least a finger tall.

These sizes are the same at both densities:

- The select column is 40, the sort arrow 14, a resized column at least 64, and the row grip 22.
- Cards pad 12 x and 8 y, with a title line of 24 and lines of 20 (primary 22, facts 24). A line's name is
  12 before its value.
- A line that edits is 36. Below 768 it is a finger and 4 (48). The cards are placed at the height at which
  the line is drawn.
- A stacked line's name is at most 192.
- A placeholder bar is 12 tall at 60 percent of its cell.

Text is `text.body` in rows and `text.column-head` in the head, one text step above the cells (16 / 24 at
450 over 15 / 22).

If a head's name is wider than its column, it wraps between its words onto a second line. It is lined up as
its column is (at the end for an end-aligned column, with its sort arrow beside it). The head row grows to
hold the name. One line fills the row height, padded by half of the room that the line leaves in the row.
Thus a head row whose names all fit stays at 40 (36 for a list).

A name is cut with an ellipsis only past two lines, and its whole name shows on hover. A name never breaks
inside a word. A word that is wider than its column is cut with an ellipsis. The head is never made smaller
to fit. A `content` column is never narrower than its head's longest word. A sortable one keeps room for its
sort arrow (18) while unsorted, so a sort never wraps its head.

## States and tokens

| State | Piece: paint |
|---|---|
| rest | frame: ground `card`, edge `border-strong`, `radius-surface`. head: ground `table-head-ground`, rule `table-head-line`, ink `table-head-ink` (`foreground` unless a theme sets one), `text.column-head` (size `table-head-size`, one step above the cells' `text.body`, weight `table-head-weight`, tracking `table-head-tracking`, case `table-head-transform`). row: ground `card`, every other line `table-zebra`, rule `border` |
| hover | row ground `hover`; a sortable head's ink `foreground`; a card's ground `hover` |
| sorted | the head's ink `foreground`, an arrow up or down (14) after its name |
| selected | row ground `secondary`, which stays under the pointer; card ring 2 `primary`; the bar shows `{count} selected` |
| opened | row ground `secondary`; card ring 2 `ring/60` |
| active (with keyboard focus) | row: a 2px `ring` bar inside its start edge (a literal 2, not `focus-ring-width`); card: ring `focus-ring-width` `ring` |
| head active (with keyboard focus) | the head that the keys selected in the head row: a 2px `ring` outline 2 off around its name, as on a focused button. The active row's mark does not show meanwhile |
| stacked | cards: ground `card`, edge `border`, `radius-surface`; a card's detail on `panel-ground` |
| empty | `words.empty` ("Nothing here.") in `muted-foreground`, under the heads. An app's own `empty` shows alone without the heads, unless a search or tools may have emptied the table |
| loading | placeholder rows under the heads: a `muted` bar for each cell at row height. They fill the view (three after the last row when more rows load). They pulse, but do not move with reduced motion. This is the table's only loading look. The bar, its search, the heads and the frame keep their places, and the bar shows no count while the first rows load |
| failed | in place of the rows under the heads, unframed inside the table's frame, padded `density.panel-pad` across and 12 down. It has a `destructive` mark and the heading by what the server answered (`refused`, `missing`, `unreachable`) at 450. Then come the diagnostic and each problem in `text.help` `muted-foreground`, and Try again (an outline sm button). The bar and the frame stay, and the bar shows no count. While `loading` reads again, placeholder rows take its place |
| tone critical / warning | row ground `mix-oklab(critical 8%, card)` / `mix-oklab(warning 10%, card)`, opaque so that a pinned cell keeps it |
| muted | the cells' content at 0.6 |

A missing value in a cell is a quiet dash, never a blank (principle 10).

## Keyboard

The table is **one tab stop**. The head buttons and row boxes are not separate stops. A screen reader
reads the active row each time that it moves, and `label` tells it what the table is.
- Up and Down move the active row (a line of cards in the grid view). PageUp and PageDown move by one
  view. Home and End go to the first and the last row.
- Sorting by keys: Up on the first row enters the head row, on the sorted column's head or else the first
  sortable head.
  - Left and Right go to the sortable head before or after, and stop at the ends.
  - On a head, Enter or Space changes its order: ascending, descending, then as given.
  - Down goes back to the first row. The rows' other keys do not leave the head row.
  - Sorting by keys applies only to the table view, because the grid's sort is its menu.
- Space selects the active row (Shift for a range), or picks it when the table does not select.
  Enter picks it: `onOpen`, or it opens and closes its detail.
- Shift+F10 or the menu key opens the active row's menu, with `rowActions`. The menu has every action,
  the inline ones too. Escape or a choice closes the menu, and the table gets the focus again.
- Right opens a branch or a detail (the next card in the grid view). Left closes it or goes to the
  parent (the previous card).
- Alt with Up or Down moves the active row one place, with `onReorder`, while the rows are drawn as
  given.
- A press with Shift selects a range. With Cmd or Ctrl, it selects or clears one row.
- On a resize handle, Left and Right move the edge. Enter or a double click puts the width back.
- With `editing`: Enter, F2 or a typed character opens the cell. Enter saves and moves down, Tab
  saves and moves on, and Escape drops the edit.

For a screen reader, the table is a tree grid when its rows open or when it has groups. Otherwise, it is a
grid. Each control and each text of a row, a card or a stacked row is in a cell. What a drag says is outside
the grid.

If a part of the table loads late, it does not take the text or the focus of a person who types in a row.

## In cells

The table's cells note in `table.json` gives its frame, head, rows, grip, stacked cards, foot, and the
Columns button and its menu (open questions, C30). These come from sokkel-tui's proposal c32 (open
questions, C32):

- **Cards under the bar:** stacked or in the grid, cards are in the frame under the bar. Under the bar is a
  blank row at regular (none at compact). The cards are a column in from the frame. The range and pager are
  on the frame's bottom line.
- **The grid view:** each card is drawn as a stacked card, at least 23 columns (`cardWidth`). The card is
  the table's own: a terminal app gives it no node. Cards are 2 columns apart, and at regular a blank row
  apart. Every card has one height. There is no head row, detail or cell editing. Up and Down move a line of
  cards, and Left and Right move a card.
- **The sort button and menu:** over cards, and in the table view without heads. The button is an `sm` ghost
  button of the order's arrow (`arrow-up-down`, `arrow-up`, `arrow-down`, kept in ASCII) and the
  sorted column's name or Sort. Its menu is a dropdown menu's popup of radio rows (As given and the
  columns, then Ascending and Descending). The menu stays open after a choice.
- **The view switch:** `table` and `layout-grid` as icons alone, three columns each, a column apart. The
  status line shows their names on focus. The view that shows is on `secondary`, and the other is in
  `muted-foreground` without a ground. In sixteen colors and without color, the view that shows is in
  reverse video.
- **The bar's stops:** each control is a Tab stop in its order along the bar (sort, Table, Grid,
  Columns), before the table's one stop. Shift+Tab from the table reaches the last.
- **The number editor:** it writes the decimal mark of the locale and no group marks, and reads the
  marks of the locale. Thus `1,5` is one and a half in nb-NO. Text that it cannot read is never saved.
- **The date editor:** the date field's input is bare in the cell with its pick (`chevron-down`) at the
  end. Enter, F2, a press, Backspace or Delete open it, but a typed character does not. Down opens the
  date field's calendar as a popup under the cell (above if there is no room), over the rows.
- **Row actions** (sokkel-tui's proposal c57): the inline actions, then the menu button (`ellipsis`, three
  columns), a column after the last cell.
  - The end column is as wide as the widest row's.
  - An icon action is three columns, and a labeled one is an `xs` ghost button.
  - With `inlineActions` hover, the inline actions show on the row under the pointer, and on the active row
    while the table has focus. Their columns are kept on every row. With always, they show on every row,
    and on a card's title line before its menu button.
  - A disabled action is faded and cannot be used. Its reason shows in the status line and on a row under
    its label in the menu. A destructive action is in `critical-ink`.
  - The buttons are not stops. Shift+F10 opens the active row's menu, which has every action.

## Words

Every default is from `WORDS` in `DataTable.tsx`, written as templates (`{count} rows`, `Resize
{column}`, `{from}–{to} of {total}`). `DataTableWords` also takes these words, with their owners' defaults:

- the words of a failed read from `PageState` (`refused` "The server refused this read", `missing`
  "Nothing is there", `unreachable` "The server is not answering", `retry` "Try again")
- the words that an editable cell's issue mark has before its message (`issueCritical` "Error: ",
  `issueWarning` "Warning: ").

The empty line is "Nothing here." The app gives every column's `header` and each row's `expandLabel`. The
`header` is used in the column's head, the columns menu, a stacked line and the resize handle's name.

## Renderer-specific

- **sokkel-ui:** a CSS grid for each row, with a sticky head and first column.
  - In the head row, the focus is on the selected head's sort button (tabindex -1, no tab stop). Thus its
    own focus look marks it. The focus stays on the table while the keys move the active row.
  - The grid names the active row for a screen reader (`aria-activedescendant`, and an id on each drawn
    row). While the table edits, it names the active cell. If the active row is not drawn, the grid names
    nothing. `label` is the grid's accessible name.
  - Shift+F10 or the menu key opens the row's right-click menu under the active row, at the row's start.
  - Content columns are measured in the DOM, and again when fonts load. The checkbox and menus load after
    first paint.
  - Counts are written in the locale of `LocaleProvider`, or in `en-US` without a provider.
- **sokkel-egui:** colors come from `paints` (`table.base.<state>.<piece>`), the row tones among them, so the
  widget mixes nothing.
  - It uses `ScrollArea::show_rows` at `density.row`.
  - Content columns are measured from laid-out galleys.
  - The table's box is the width that egui gives it. This is exactly what `stackBelow` needs, so no container
    query is necessary.
  - The table is one focus stop. The widget's state keeps the active row, and the head that the keys selected
    in the head row.

## Where the renderers differ from the spec today

- **sokkel-egui:** as of 7e9a022, partial. No key opens the active row's menu, and sokkel-egui is deprecated.
  - Drawn from the spec: trees, its own loading and failed states, editing, band heads and aggregates, and the
    chosen look in every view.
  - Selection works by Shift and Cmd/Ctrl. A range is in the order drawn (group by group, folded groups left
    out, as the web's).
  - Rows can be dragged out to another part by a grip at their start (`DataTable::drag_grip`, the web's
    `dragKind`). The drag and drop of egui carries the drag.
  - Built since (to d501ba6): a row's own actions (`MenuItem::inline`) show on every row with
    `inline_actions_always`, as well as on hover. A labeled one is an xs ghost button with its label
    (`MenuItem::inline_label`). A disabled one (`disabled_because`) is faded and takes no press, and its
    reason is in its tooltip. Stacked rows and cards have the actions on the title line before the menu's
    button.
  - Built since (to a7d7635): a stacked row's lead has its own height, at least the title's line. A name over
    its code and two lines of words are measured as drawn. On a labeled card, the title's line grows to its
    tallest lead. The title, the box, the grip, the tree's control and the menu are on its middle. The card is
    as tall as its values take.
  - In the compact layout (`Table::stacked_row`), the lead starts at the line's top. The row grows where the
    lead is taller than the title and its facts.
  - `StackPlace::End` puts a column at the end of the title's line before the menu (and the row's own
    actions). Each value is as wide as it is, 8 apart, and together they are at most half the line. The title
    gives way 8 before them. They are centered on the line.
  - The title is the first column that is neither a lead nor an end value. A card's line puts its value 12
    after the column of names (`cardLabelGap`). Story Patterns/Data table stacked card.
  - Built since (to b1b10b5, its PR 130): a free title is drawn as it is, as tall as it needs, 2 over and
    under it. It is `Column::stack_title` with `StackTitle::Free`, the web's `stackTitle: 'free'`. It has its
    words wrapped, a name over its code never cut, or the app's own slot. The card or compact row grows with
    it. The box, the grip, the tree's control, the end values and the menu are at the top of its line. The
    leads start from its top.
  - The app's own `Cell::Slot` is drawn in stacked rows and cards, measured as it draws. As a lead (a cover),
    it has the size that it draws, at most its column's width and at least the title's line. It can also be
    the title, or an end value as wide as it draws. Story Patterns/Data table stacked free title.
  - Built since (to 7e9a022, its PR 134): an empty table draws no bar if its bar would have only the Columns
    button. An empty table has no rows, and is neither loading nor failed. `DataTable::bar(true)` is the web's
    bar by default. `DataTable::keep_bar` keeps it over an empty table too, as the web's `bar: true`.
- sokkel-tui, as of a33431a: built.
  - Rows reorder on , and . and by a grip's press and drag (onReorder). Where the rows reorder, F2 and any
    character but , and . open a cell (C29).
  - The grip is before the first cell, after the select column and before a detail's chevron. On a card, it is
    on the title line before the box. It is muted-foreground at rest, and foreground on the hover ground under
    the pointer or while held (C30).
  - The Columns button is columns-3 alone, three columns, and the status line shows its name on focus. It is a
    Tab stop of its own before the table's, and Escape from its menu goes back to it. The menu shows, hides
    and moves columns. A column that does not hide is a ticked check row in muted-foreground. The move
    chevrons are at the row's end, and , and . move the highlighted column. There is no Columns button over
    stacked cards.
  - It has a select editor and words by message id (c14).
  - A head wraps to two rows where it must (layout.headLines). In sixteen colors, the selected row is in
    reverse video.
  - The grid view and the bar over cards (C32): cards are in the frame under the bar, and a column in. This
    applies to cards that are stacked or in the grid. At regular, there is a blank row under the bar. A line
    has as many grid cards as fit at 23 columns or more. They are 2 columns and a blank row apart, of one
    height, with names at most half a card.
  - The active card has focus-mark in ring at its title line's start.
  - Where groups are given, a group head is across the grid before its cards. Placeholder cards fill the view
    while it loads.
  - The view switch is table and layout-grid alone, three columns, a column apart, and the status line shows
    tableView and gridView on focus. The view that shows is on secondary (reverse video in sixteen colors and
    without color). The other is in muted-foreground, and in foreground on the hover ground under the pointer.
  - The sort button and its menu are over cards and in a table drawn without heads (columnHeads false). The
    button is the order's arrow and the sorted column's header or Sort. The bar's controls are Tab stops in
    their order before the table's, and Down opens the sort menu.
  - The date editor is the date field's input, bare in the cell with its pick. It is critical while it cannot
    be read. Enter, F2, a press, Backspace or Delete opens it. Down opens its calendar as the date field's
    popup under the cell, lined up with its start. The popup goes past the frame where it must, and above the
    cell where the window has no room below.
  - Row actions (c57): the inline ones, an icon or a label, are before the menu button at the row's end,
    always shown or on hover. A disabled action is faded, and its reason is in the status line and under its
    label in the menu. A destructive one is in critical-ink. Shift+F10 opens the active row's menu. Cards have
    them too.
  - Stacked cards by place (9cecb2b): `Column::stack` takes `StackPlace` `Line`, `Lead`, `End` or `None`. The
    title is the first shown column that is neither a lead nor an end value. End values are at the end of the
    title's line before the actions and the menu, a column apart. Together they are at most half the line, and
    the title is cut short.
  - The values of the lines are two columns after the column of names (cardLabelGap's 12 px read as the
    table's own gap between cells). Placeholder cards keep a short bar for the end values. The grid view does
    the same.
  - Built since (to a33431a, its PR 126): `Table::plain_bar` is the bar without a search (the web's bar on a
    table given no search). An empty table draws no bar if its bar would have only the Columns button (no
    search, sort menu or view switch). The rows of an empty table are neither loading nor failed.
    `Table::keep_bar(true)` keeps the bar, as the web's `bar: true`.
- **sokkel-ui, counts:** written in the locale of `LocaleProvider`, or in `en-US` without a provider.

## Group heads

A group's head row is set as the column heads are, `text.column-head` in `table-head-ink`, in the group's
own case. A group is named by its value. It is one text step above the rows that it heads, and never
weaker than them (`GROUP_HEAD_TEXT` in `lib/table.ts`), principle 3. A stacked card's labels are not
column heads. Each labels one value beside it, so they stay `text.xs` in `muted-foreground`, the size of
that value.

## Where sokkel-gpui differs today

As of 9faeada: built.

- The menu key opens the active row's menu on Windows and Linux. In gpui 0.3.0, this key has no name on
  macOS, so only Shift+F10 works there.
- A screen reader reads the active row each time that it moves. While the table edits, it also reads the row,
  and not the active cell.
- A table inside a card is `Section::flush()` with the table `unframed()` in it and its count in the
  section's `meta`. It is not an `inSection` of the table's own.
