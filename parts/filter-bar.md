# Filter bar

Filters on a listing. Each filter is a chip (parts/filter-chip) that shows what it keeps: the field, how it compares and the value. Filter adds a filter from a menu of the fields, with a search over them. A choice of a field adds its filter and opens its editor at once. If the field already has a filter, the choice opens its chip.

The editor offers the field's operators over its value. For text, they are is, is not and contains. For a set, they are any of and none of, and its values are ticked from a list with a search. For a number, they are between, at least and at most. For a date, they are between, after and before. Changes apply as the user makes them. If an editor closes with nothing filled in, its filter is removed.

Clear all removes every filter. The chips wrap onto more lines, and Add and Clear all wrap together after the last chip. The bar has no rows: the app filters them with the same fields. The structured spec is [`filter-bar.json`](filter-bar.json).

Sources: sokkel-ui `packages/core/src/components/FilterBar.tsx`, `packages/core/src/components/FilterChip.tsx`, `packages/core/src/lib/filters.ts`, `packages/core/src/components/option-list.tsx`, `packages/core/src/components/Segmented.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A group named words.label. Its pieces are in a row 8 apart, and wrap onto more lines 8 apart. Each piece keeps its width. |
| chip | Each filter's chip (parts/filter-chip), in the order in which the filters were added. Its editor is the filter's. It is unset while its editor is open with nothing filled in, and set when the filter has enough. Its remove is named words.remove with the field. |
| add | A ghost button in muted-foreground, as tall as a control and at least as wide. With no filter, it has list-filter and words.add. With filters, it has only plus and is named words.addMore. It opens the fields menu. |
| clear | A ghost button in muted-foreground with words.clear, drawn when a filter is set. It removes every filter. Add and Clear all are one group that wraps together. |
| fieldsMenu | A popover under Add, lined up with its start, 256 wide. It has a search (words.fields) over the fields. Each field is a row with its icon and label. words.noField shows when no field matches. |
| editor | A filter's editor in its chip's popover (320 wide). If the field offers more than one operator, they are a segmented choice (words.operator) over a rule. Then comes the value. For a set, it is values ticked from a list with a search (words.search, words.empty). For a between, it is two fields (words.from, words.to) with an en dash between. Else it is one field (words.value). A number's field shows its unit at its end, and a date's is a date field. |
| search | The search over a list (the fields, a set's values): a bare input 36 tall with the search icon in faint, and a rule under it. Its placeholder is words.fields or words.search. The typed text narrows the list, and words.noField or words.empty shows when nothing is left. |

## Options

- `fields`: The fields that a listing filters on. Each has an id, a label, a type (text, set, number,
  date), a set's options and an icon. It also has the operators offered (the type's own by default; the
  first is a new filter's), a number's unit, a value's format, and how a row gives its value.
- `filters`: The filters, one to a field, kept by the app. A filter still without a value is among them
  while its editor is open. When filters is left out, the bar keeps them, from defaultFilters.
  onFiltersChange tells the app each change.
- `defaultMenuOpen` (`false` by default): The fields menu is open at the start.
- `defaultEditing`: The field whose filter's editor is open at the start.

## Sizes

- add: height `density.control`, minWidth `density.control`, padX `10`, padXWithIcon `8`, gap `6`, icon
  `16`, text `text.action`, radius `radius-control`, phoneMinHeight `spacing-finger`. parts/button ghost
  at its default size. With filters, it is square at md, a control square (size-auto
  h-(--density-control) min-w-(--density-control)).
- clear: height `density.control`, padX `10`, text `text.action`, radius `radius-control`,
  phoneMinHeight `spacing-finger`. parts/button ghost at its default size.
- gap: `8`. Between pieces and between wrapped lines (gap-2).
- fieldsMenuWidth: `256`. w-64, at most the available room.
- fieldsMenuMaxHeight: `384`. The fields' list, at most the available room.
- editorWidth: `320`. The chip's editor popover (w-80).
- editorPadding: `8`. Around the Compare choice and around the value's fields (p-2).
- searchHeight: `36`. The search over a list (h-9).

## States and tokens

- rest: The bar as drawn.
- hover: The pointer is over Add or Clear all: the ghost's hover ground and foreground.
- open: The fields menu is open: Add has its wash, as on hover.
- focus: Keyboard focus on Add or Clear all: the button's focus outline.
- add at rest: ground `none`, edge `none`, ink `muted-foreground`. A ghost button with the bar's quiet
  ink (text-muted-foreground) instead of the inherited one.
- add at hover: ground `hover`, ink `foreground`.
- add at open: ground `hover`, ink `foreground`.
- clear at rest: ground `none`, edge `none`, ink `muted-foreground`.
- clear at hover: ground `hover`, ink `foreground`.

## Keyboard

- Tab: Goes through each chip's face and its remove, in the filters' order, then Add, then Clear all.
- Enter, Space (Add has focus): Opens the fields menu, with the focus in its search.
- ArrowUp, ArrowDown (the fields menu is open): Move the highlight through the fields. The typed text
  goes into the search and narrows them.
- Enter (the fields menu is open): Picks the highlighted field. It adds the field's filter (or finds the
  one that is set) and opens its editor, with the focus on its first field.
- Enter, Space (a chip's face has focus): Opens the filter's editor.
- ArrowLeft, ArrowRight (the editor's Compare has focus): Moves the operator, as the parts of a segmented
  choice do.
- ArrowUp, ArrowDown, Enter (a set's editor is open): Move the highlight through a set's values, and tick
  the highlighted one or clear its tick. The typed text goes into the search.
- Enter (a value's field has focus): Closes the editor. If nothing is filled in, its filter is removed.
- Escape (open): Closes the fields menu or the editor. If it was opened from the keyboard, the focus goes
  back to what opened it. If an editor closes with nothing filled in, its filter is removed.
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

The bar fills its container. Its pieces flow from its first column, each as wide as it draws, a column
apart (8 px). A piece that does not fit in the rest of the row starts the next row, with no blank row
between (8 px is none). Add and Clear all are one piece for the flow, a column apart inside it, so Clear
all is never alone on a row.

- chip: parts/filter-chip's cells. While its face has focus, the status line shows the facet, the
  operator and the whole value (Kind is not Sensor), or only the facet while unset. While its remove has
  focus, the status line shows words.remove (Remove Kind).
- add: With no filter: list-filter, a column and words.add between padX (the icon is left out in ASCII,
  glyphs.json's rule). With filters: only plus, 3 columns, and the status line shows its name
  (words.addMore) while it has focus. It is a ghost button in filter-bar.base.<state>.add. It is
  muted-foreground at rest. On hover and while its menu is open, it is foreground on the hover ground
  (flat).
- clear: words.clear as a ghost button in filter-bar.base.<state>.clear.
- fieldsMenu: 256 px, 30 columns, at most the window less 2. It reads as parts/dropdown-menu's popup
  under Add, lined up with its start, drawn over what the bar stands in. Each field is a row, with its
  icon a column before its label. With more than eight fields, a search row is first (below). With eight
  or fewer, there is no search row, and ArrowUp, ArrowDown, Home, End and a typed letter reach a field,
  as the menu's own typeahead. Enter, Space or a press picks a field. Its filter is added (or the one
  that is set is found), and its editor opens under its chip, with the focus on the chip.
- editor: 320 px, 38 columns, at most the window less 2. It reads as one dropdown menu's popup under its
  chip, lined up with its start, where the web has a popover. If the field offers more than one operator,
  each is a radio row (words.operators, the segmented Compare's choices), then a separator. Then come a
  set's values as check rows, each with its icon (a dot in its color, a shape) a column before its label.
  A text, number or date field's value is one row of a text field's control (between: two, From and To,
  with an en dash between; a number's unit after it). Space or Enter on a row picks the operator or ticks
  the value, and the menu stays open. Enter in a value's field closes it. Escape closes it and the focus
  goes to the chip. Tab closes it and moves on. If an editor closes with nothing filled in, its filter is
  removed and the focus goes to Add.
- search: The web's search over a list (the fields, a set's values) is a first row in the list, if the
  list has more than eight rows (FilterChip's searchPast). The row has search, a column, then the typed
  text, with a rule row under it. Its placeholder is words.fields or words.search in muted-foreground.
  The typed text narrows the rows, and words.noField or words.empty shows when none is left. While the
  search row is there, Space types into it, and Enter picks or ticks the highlighted row. With eight or
  fewer rows, there is no search row.

The bar has no rule of its own: a container's rule (the track roster's bar) is under its last row. The
focus ring of its first piece is in the column before the bar, which its container's padding gives.

Tab goes through each chip's face and its remove, then Add, then Clear all, which is the web's order. The
container's Tab goes on past the two ends. On the web, ArrowDown does not open the editor. In cells, the
editor and the fields are read as menus, so ArrowDown on a chip's face or on Add opens it, as a dropdown
menu's trigger does.

When a filter is removed, the focus goes to the chip that takes its place, else to Add. After Clear all,
it goes to Add. Keyboard focus on a chip or a button is focus-ring-start and focus-ring-end in ring, in
the column beside its ends (T4). On a remove, it is inside the chip (parts/filter-chip's cells). This
section comes from sokkel-tui's proposal, section c31 (open questions, C31).

## sokkel-ui only

- The bar is in a DataTable's toolbar. A listing that is filtered in the browser passes its rows through
  filterRows (lib/filters) with the same fields. A listing that is filtered on a server sends
  activeFilters to the server.
- number and date write values in the locale (Intl). They format and do not say words, so they have no
  catalog message.
- The fields menu and a set's values are the library's OptionList (Base UI's Combobox, inline). The
  editor's Compare is Segmented. A chip's popover is FilterChip's editor.

## Where each renderer stands

- sokkel-ui, as of 2035b63: built.
- sokkel-egui, as of 47cc88d: built. FilterBar has FilterField (text, set, number with its unit, date)
  and Filter. Each filter is a FilterChip. Its editor is the field's operators as a segmented Compare
  over the value. Filter (with list-filter, or plus alone) and Clear all are one piece that wraps
  together, in filter-bar.base.<state>.add and .clear. The fields menu and a set's values always have
  their search, with the ticked values first (words.noField, words.empty). A date's value, and a
  between's From and To, are each a bare DateField with its calendar (Alt and the down arrow open it).
  The filter's text is read as a day and written back as YYYY-MM-DD. Today is from FilterBar::today or
  the system clock. Enter in a value's field closes the editor, but a picked day leaves it open. If an
  editor closes empty, its filter is removed. When the keys remove a chip, the focus goes to the next
  chip, or to Add after the last. Words are from filterBar.* in the app's Catalog (including remove,
  label and operator, which a screen reader reads). Keyboard focus draws a ring on each chip's face and
  remove, and on Add and Clear all. The track roster's bar has it. Built since (to 47cc88d): a date's
  value and range are drawn with DateField and its calendar.
- sokkel-tui, as of a8f6518: built. FilterBar is on text, set, number and date fields with each type's
  operators (or the field's own). It has the chips (parts/filter-chip), Add and Clear all, in
  filter-bar.base.<state>.<add|clear>. Add has list-filter and Filter (the icon is left out in ASCII), or
  with filters plus alone, with addMore in the status line. Add and Clear all are one piece for the flow.
  The fields menu (30 columns) and each editor (38) are dropdown menus. The operators are radio rows and
  a set's values are check rows. A value's field is a text field's control row (a range's From and To
  with an en dash, a number's unit after it, a date typed as YYYY-MM-DD). There is a search row past
  eight rows. Each chip, remove and button is a Tab stop with its ring, and the status line shows the
  chip's words. A value's format is FilterBarWords' number and date, not a per-field format. The track
  roster's bar has it.
- sokkel-gpui, as of e224d77: built.

## Where the renderers differ today

- sokkel-tui, set fields only, no search: As of 08d710e, it has only set fields, and no text, number or
  date editor. There is no search row over more than eight fields or values (Up, Down and a typed letter
  reach a row). The spec: anatomy.editor; cells.pieces.editor and search.
- sokkel-tui, Add and Clear all: As of 08d710e, both are in the ghost button's own ink, not
  muted-foreground. Filter has no list-filter (glyphs.json had none). Each wraps on its own, so Clear all
  may start a row alone. The spec: cells.pieces.add and clear: filter-bar.base.<state>.add and clear;
  list-filter before words.add; one piece for the flow.
