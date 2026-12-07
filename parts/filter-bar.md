# Filter bar

Filters on a listing, each a chip (parts/filter-chip) that says what it keeps: the field, how it compares and the value. Filter adds one from a menu of the fields with a search over them; choosing a field adds its filter and opens its editor at once, and choosing one already set opens its chip. The editor offers the field's operators over its value: is, is not and contains for text, any of and none of for a set (its values ticked from a list with a search), between, at least and at most for a number, between, after and before for a date. Changes apply as they are made, and closing an editor with nothing filled in takes its filter away. Clear all removes every filter. The chips wrap onto more lines; Add and Clear all wrap together after the last. The bar holds no rows: the app filters them with the same fields. The structured spec is [`filter-bar.json`](filter-bar.json).

Sources: sokkel-ui `packages/core/src/components/FilterBar.tsx`, `packages/core/src/components/FilterChip.tsx`, `packages/core/src/lib/filters.ts`, `packages/core/src/components/option-list.tsx`, `packages/core/src/components/Segmented.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A group named words.label: its pieces in a row 8 apart, wrapping onto more lines 8 apart, each piece keeping its width. |
| chip | Each filter's chip (parts/filter-chip) in the order the filters were added, its editor the filter's; unset while its editor is open with nothing filled in, set once the filter says enough. Its remove is named words.remove with the field. |
| add | A ghost button in muted-foreground, as tall and at least as wide as a control: with no filter, list-filter and words.add; with filters, plus alone, named words.addMore. It opens the fields menu. |
| clear | A ghost button in muted-foreground saying words.clear, drawn once a filter is set; it removes every filter. Add and Clear all are one group that wraps together. |
| fieldsMenu | A popover under Add lined up with its start, 256 wide: a search (words.fields) over the fields, each a row with its icon and label, words.noField when none matches. |
| editor | A filter's editor in its chip's popover (320 wide): the field's operators as a segmented choice (words.operator) over a rule, where it offers more than one; then the value: a set's values ticked from a list with a search (words.search, words.empty); a between's two fields (words.from, words.to) with an en dash between; else one field (words.value). A number's field says its unit at its end; a date's is a date field. |
| search | The search over a list (the fields, a set's values): a bare input 36 tall with the search icon in faint, its placeholder words.fields or words.search, a rule under it; what is typed narrows the list, and words.noField or words.empty is said when nothing is left. |

## Options

- `fields`: The fields a listing filters on: id, label, type (text, set, number, date), a set's
  options, the operators offered (the type's own by default, the first a new filter's), icon, a
  number's unit, a value's format, and how a row gives its value.
- `filters`: The filters, one to a field, held by the app (a filter still without a value is among
  them while its editor is open); left out, the bar holds them from defaultFilters. onFiltersChange
  hears each change.
- `defaultMenuOpen` (`false` by default): Opens the fields menu at first.
- `defaultEditing`: The field whose filter's editor is open at first.

## Sizes

- add: height `density.control`, minWidth `density.control`, padX `10`, padXWithIcon `8`, gap `6`,
  icon `16`, text `text.action`, radius `radius-control`, phoneMinHeight `spacing-finger`.
  parts/button ghost at its default size; with filters its icon size, a control square (size-auto
  h-(--density-control) min-w-(--density-control)).
- clear: height `density.control`, padX `10`, text `text.action`, radius `radius-control`,
  phoneMinHeight `spacing-finger`. parts/button ghost at its default size.
- gap: `8`. Between pieces and between wrapped lines (gap-2).
- fieldsMenuWidth: `256`. w-64, at most the room there is.
- fieldsMenuMaxHeight: `384`. The fields' list, at most the room there is.
- editorWidth: `320`. The chip's editor popover (w-80).
- editorPadding: `8`. Round the Compare choice and round the value's fields (p-2).
- searchHeight: `36`. The search over a list (h-9).

## States and tokens

- rest: The bar drawn.
- hover: The pointer is over Add or Clear all: the ghost's hover ground and foreground.
- open: The fields menu is open: Add washed as on hover.
- focus: Keyboard focus on Add or Clear all: the button's focus outline.
- add at rest: ground `none`, edge `none`, ink `muted-foreground`. A ghost button with the bar's
  quiet ink (text-muted-foreground) in place of the inherited one.
- add at hover: ground `hover`, ink `foreground`.
- add at open: ground `hover`, ink `foreground`.
- clear at rest: ground `none`, edge `none`, ink `muted-foreground`.
- clear at hover: ground `hover`, ink `foreground`.

## Keyboard

- Tab: Goes through each chip's face and its remove, in the filters' order, then Add, then Clear
  all.
- Enter, Space (Add has focus): Opens the fields menu, focus in its search.
- ArrowUp, ArrowDown (the fields menu is open): Move the highlight through the fields; what is typed
  goes into the search and narrows them.
- Enter (the fields menu is open): Picks the highlighted field: adds its filter (or finds the one
  set) and opens its editor, focus on its first field.
- Enter, Space (a chip's face has focus): Opens the filter's editor.
- ArrowLeft, ArrowRight (the editor's Compare has focus): Moves the operator, as parts of a
  segmented choice do.
- ArrowUp, ArrowDown, Enter (a set's editor is open): Move the highlight through a set's values and
  tick or untick the highlighted one; what is typed goes into the search.
- Enter (a value's field has focus): Closes the editor; one left with nothing filled in takes its
  filter away.
- Escape (open): Closes the fields menu or the editor, focus back on what opened it when it was
  opened from the keyboard; an editor closed with nothing filled in takes its filter away.
- Enter, Space (a chip's remove has focus): Removes that filter.
- Enter, Space (Clear all has focus): Removes every filter.

## Words

- `add` (`filterBar.add`): "Filter"
- `addMore` (`filterBar.addMore`): "Add filter"
- `fields` (`filterBar.fields`): "Filter by"
- `noField` (`filterBar.noField`): "No field matches."
- `clear` (`filterBar.clear`): "Clear all"
- `remove` (`filterBar.remove`): "Remove {field}"
- `label` (`filterBar.label`): "Filters"
- `operators.is` (`filterBar.operators.is`): "is"
- `operators.isNot` (`filterBar.operators.isNot`): "is not"
- `operators.contains` (`filterBar.operators.contains`): "contains"
- `operators.oneOf` (`filterBar.operators.oneOf`): "is any of"
- `operators.noneOf` (`filterBar.operators.noneOf`): "is none of"
- `operators.between` (`filterBar.operators.between`): "between"
- `operators.atLeast` (`filterBar.operators.atLeast`): "at least"
- `operators.atMost` (`filterBar.operators.atMost`): "at most"
- `operators.after` (`filterBar.operators.after`): "after"
- `operators.before` (`filterBar.operators.before`): "before"
- `operator` (`filterBar.operator`): "Compare"
- `value` (`filterBar.value`): "Value"
- `from` (`filterBar.from`): "From"
- `to` (`filterBar.to`): "To"
- `since` (`filterBar.since`): "from"
- `until` (`filterBar.until`): "until"
- `search` (`filterBar.search`): "Search"
- `empty` (`filterBar.empty`): "Nothing matches."
- `more` (`filterBar.more`): "+{count}"
- `number` (no message: it formats): "1,200 s"
- `date` (no message: it formats): "Nov 2"
- `range` (`filterBar.range`): "{from} – {to}"

## In cells

Fills its container. Its pieces flow from its first column, each as wide as it draws, a column apart
(8 px); a piece that does not fit the row left starts the next row, with no blank row between (8 px
is none). Add and Clear all are one piece for the flow, a column apart within it, so Clear all never
stands on a row alone.

- chip: parts/filter-chip's cells. Said in the status line while its face has focus: the facet, the
  operator and the value whole (Kind is not Sensor), or the facet alone while unset; while its
  remove has focus, words.remove (Remove Kind).
- add: With no filter, list-filter, a column and words.add between padX (the icon left out in ASCII,
  glyphs.json's rule); with filters, plus alone, 3 columns, its name (words.addMore) in the status
  line while it has focus. A ghost button in filter-bar.base.<state>.add: muted-foreground at rest,
  on hover and while its menu is open the hover ground (flat) in foreground.
- clear: words.clear as a ghost button in filter-bar.base.<state>.clear.
- fieldsMenu: 256 px, 30 columns, at most the window less 2. Read as parts/dropdown-menu's popup
  under Add, lined up with its start, drawn over what the bar stands in: each field a row, its icon
  a column before its label. With more than eight fields a search row leads it (below); with eight
  or fewer none, ArrowUp, ArrowDown, Home, End and a typed letter reaching a field, as the menu's
  own typeahead. Enter, Space or a press picks one: its filter is added (or the one set found) and
  its editor opens under its chip, focus on the chip.
- editor: 320 px, 38 columns, at most the window less 2. Read as one dropdown menu's popup under its
  chip, lined up with its start, where the web has a popover: where the field offers more than one
  operator, each a radio row (words.operators, the segmented Compare's choices), then a separator;
  then a set's values as check rows, each its icon (a dot in its color, a shape) a column before its
  label; a text, number or date field's value as one row of a text field's control (between: two,
  From and To, with an en dash between; a number's unit after it). Space or Enter on a row picks the
  operator or ticks the value, the menu staying open; Enter in a value's field closes it. Escape
  closes it onto the chip, Tab closes it and moves on; an editor closed with nothing filled in takes
  its filter away, focus going to Add.
- search: The web's search over a list (the fields, a set's values) is a row leading the list where
  it holds more than eight rows (FilterChip's searchPast): search, a column, then what is typed,
  words.fields or words.search as its placeholder in muted-foreground, a rule row under it; what is
  typed narrows the rows, words.noField or words.empty when none is left. While it is there Space
  types into it and Enter picks or ticks the highlighted row. With eight or fewer rows there is
  none.

No rule of its own: a container's (the track roster's bar) stands under its last row. Its first
piece's focus ring takes the column before the bar, which its container's padding gives. Tab goes
through each chip's face and its remove, then Add, then Clear all, the web's order, the container's
Tab going on past either end; on the web ArrowDown does not open the editor, but in cells, where the
editor and the fields are read as menus, ArrowDown on a chip's face or on Add opens it as a dropdown
menu's trigger does. Removing a filter puts focus on the chip that takes its place, else on Add;
Clear all puts it on Add. Keyboard focus on a chip or a button is focus-ring-start and
focus-ring-end in ring in the column beside its ends (T4); on a remove, inside the chip
(parts/filter-chip's cells). From sokkel-tui's proposal, section c31 (open questions, C31).

## sokkel-ui only

- In a DataTable's toolbar; a listing filtered in the browser passes its rows through filterRows
  (lib/filters) with the same fields, one filtered on a server sends it activeFilters.
- number and date write values in the locale (Intl), so they format rather than say: no catalog
  message.
- The fields menu and a set's values are the library's OptionList (Base UI's Combobox, inline); the
  editor's Compare is Segmented; a chip's popover is FilterChip's editor.

## Where each renderer stands

- sokkel-ui, as of 2035b63: built.
- sokkel-egui, as of c1d312d: built. FilterBar with FilterField (text, set, number with its unit,
  date) and Filter, each filter a FilterChip whose editor is the field's operators as a segmented
  Compare over the value; Filter with list-filter or plus alone, and Clear all, one piece wrapping
  together, in filter-bar.base.<state>.add and .clear; the fields menu and a set's values with a
  search past eight rows (words.noField, words.empty); Enter in a value's field closes the editor,
  an editor closed empty takes its filter away; words from filterBar.* in the app's Catalog (remove,
  label and operator said); keyboard focus rings each chip's face and remove, Add and Clear all. The
  track roster's bar holds it.
- sokkel-tui, as of a8f6518: built. FilterBar on text, set, number and date fields with each type's
  operators (or the field's own): the chips (parts/filter-chip), Add (list-filter and Filter, the
  icon left out in ASCII; plus alone with filters, addMore in the status line) and Clear all in
  filter-bar.base.<state>.<add|clear>, one piece for the flow; the fields menu (30 columns) and each
  editor (38) as dropdown menus, the operators as radio rows, a set's values as check rows, a
  value's field as a text field's control row (a range's From and To with an en dash, a number's
  unit after it, a date typed as YYYY-MM-DD); a search row past eight rows. Each chip, remove and
  button a Tab stop with its ring, the chip's words in the status line. A value's format is
  FilterBarWords' number and date, not a per-field format. The track roster's bar holds it.

## Where the renderers differ today

- sokkel-egui, no search over the lists: As of e774c88, the fields menu lists every field and a
  set's editor every value as check boxes, with no search and no words.noField or words.empty when a
  search matches nothing. The spec: anatomy.fieldsMenu, anatomy.editor: a search over the fields and
  over a set's values.
- sokkel-egui, colors and words not from the contract: As of e774c88, the chips' colors are tokens
  and color_at at the call, plus with filters is an IconButton in its own ink rather than muted, and
  the words are FilterBarWords' fixed English with the operators in operator_word: words.remove,
  words.label and words.operator are unsaid, and a number field has no unit. The spec:
  parts/filter-chip's paints; pieces add and clear; words and messages.
- sokkel-egui, no focus outline on a chip: As of e774c88, a chip's face and its clear take focus by
  Tab and act on Enter (egui's click sense) but draw no focus outline, and Enter in an editor's
  value field does not close it. The spec: keyboard.
- sokkel-tui, set fields only, no search: As of 08d710e, only set fields: no text, number or date
  editor; no search row over more than eight fields or values (Up, Down and a typed letter reach a
  row). The spec: anatomy.editor; cells.pieces.editor and search.
- sokkel-tui, Add and Clear all: As of 08d710e, both in the ghost button's own ink rather than
  muted-foreground, Filter without list-filter (glyphs.json had none), and each wrapping on its own,
  so Clear all may start a row alone. The spec: cells.pieces.add and clear:
  filter-bar.base.<state>.add and clear; list-filter before words.add; one piece for the flow.
