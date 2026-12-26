# Filter chip

One filter in a toolbar: the facet that it filters on, how it compares, and what it is set to. An unset chip is an offer. It shows the facet and a chevron on the field's ground with the field's edge, so it is clearly a control. A set chip shows the operator in the quiet ink and the value in the full ink. It is on the accent's wash, edged in primary at 40 percent, and ends in a remove button.

If the app gives options, the chip has its own menu. The menu has one value to pick, headed by Any, or several to tick. Past eight values, it has a search. If the app gives an editor, the chip opens it under itself, as the filter bar opens a filter's operator and value. With neither, a press calls onOpen.

The chip stays on one line and never shrinks in a row of filters. A long value ends in an ellipsis. The structured spec is [`filter-chip.json`](filter-chip.json).

Sources: sokkel-ui `packages/core/src/components/FilterChip.tsx`, `packages/core/src/components/option-list.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The chip: one line, as tall as a control, rounded by radius-control, with a 1px edge all round. It clips its content. It never shrinks in a row of filters and is at most as wide as its room. |
| face | The area to press: the chip without its remove button, padded 10 across, its pieces 6 apart. It is the trigger of a menu or a popover, or a button that calls onOpen. Its ground is hover under the pointer and while its menu or editor is open. |
| icon | The app's icon before the facet, 14 square. |
| facet | What it filters on: in the chip's ink when unset, in muted-foreground when set. |
| operator | How it compares (is, at least), in muted-foreground between the facet and the value. It is drawn only when the chip is set and the operator is given. |
| value | What it is set to: the chosen labels (one or two, or the first and more) or the value that the app gives. It is at the medium weight in foreground, at most 192 wide, and ends in an ellipsis. The full value shows on hover (title). |
| chevron | chevron-down after the facet while unset, 14 square, in muted-foreground. |
| remove | A button at the chip's end while the chip is set (and removable): an X 14 square, padded 6 across. A 1px line in primary at 30 percent divides it from the face. It is in muted-foreground until the pointer is over it. Its name is words.clear with the facet. It is its own stop in the tab order. |
| menu | With options and no search: parts/dropdown-menu's popup under the chip, lined up with its start. It is at least as wide as the chip and at most 320. With multiple, it has check rows. Else it has Any, a separator and radio rows, and a pick of one closes it. |
| popover | With a search (search, or more than eight options) or an editor: a popover under the chip, lined up with its start. It has a search box 36 tall over the values (288 wide), or the app's editor (320 wide). When it opens, the field that the editor marks data-autofocus gets the focus. |

## Options

- `facet`: What it filters on, shown first.
- `operator`: How it compares, shown in the quiet ink between the facet and the value: is, at least.
- `value`: What the chip shows that it is set to, in place of the chosen labels. The chip is unset when
  this is absent and nothing is chosen.
- `options`: The facet's values (value, label, icon, row), which give the chip its own menu.
- `multiple` (`false` by default): Several values can be chosen at once: the menu has check rows and
  stays open.
- `search`: A search box over the menu's values, which matches their labels. If it is not given, it is on
  past eight values.
- `selected`: The chosen values, which the app keeps (at most one without multiple). If it is not given,
  the chip keeps them (defaultSelected, onSelectedChange).
- `order` (`options`, `picked`; `options` by default): The order of the chosen values, in
  onSelectedChange and on the chip: the options' order, or the order in which they were ticked.
- `editor`: What a press opens in a popover under the chip in place of a menu of options. It is the
  app's own editor of the filter (the filter bar's). When it opens, a field in it that is marked
  data-autofocus gets the focus.
- `editorLabel`: The editor's accessible name; the facet by default.
- `open`: Whether the menu or the editor is open, which the app keeps. If it is not given, the chip keeps
  it (defaultOpen, onOpenChange).
- `onOpen`: Called on a press when the chip has neither options nor an editor. The app opens what it
  wants.
- `onClear`: Gives a set chip the remove button at its end. With options, the chip clears its choice too.
- `icon`: Drawn before the facet.

## Sizes

- default: height `density.control`, padX `10`, gap `6`, icon `14`, text `text.sm`, radius
  `radius-control`, phoneMinHeight `spacing-finger`. padX and gap are the face's (px-2.5, gap-1.5).
  The value is at the medium weight.
- remove: padX `6`, icon `14`. px-1.5 at each side of the X. It keeps its width.
- valueMaxWidth: `192`. max-w-48: a longer value ends in an ellipsis.
- menuMaxWidth: `320`. The dropdown menu: w-max, at least the chip's width, at most 320 (max-w-80).
- searchWidth: `288`. The popover with a search (w-72).
- editorWidth: `320`. The popover with an editor (w-80).
- searchPast: `8`. If there are more options than this and search is not given, the chip has a search
  (SEARCH_PAST).

## States and tokens

- rest: The chip is drawn: unset or set, as its variant gives.
- hover: The pointer is over the face (ground hover) or the remove button (ground hover, its X in
  foreground).
- open: Its menu or editor is open: the face has the same ground as on hover.
- focus: Keyboard focus on the face or the remove button. On the face, the ring is around the whole chip,
  outside its edge, as on a button: `ring`, `focus-ring-width` wide, `focus-ring-offset` off. On the
  remove button, the same ring is inside the button. Only keyboard focus shows it.
- unset at rest: ground `field`, edge `input`, ink `foreground`. Nothing is chosen and there is no value:
  the field's ground and edge (bg-field, border-input), the facet in foreground.
- set at rest: ground `accent`, edge `primary/40`, ink `foreground`. A value shows: the accent's wash
  edged in primary at 40 percent (bg-accent, border-primary/40).
- face at rest: ink `inherit`.
- face at hover: ground `hover`, ink `inherit`.
- face at open: ground `hover`, ink `inherit`.
- facet at rest: ink `muted-foreground`. Only when set. When unset, the facet is in the chip's ink.
- operator at rest: ink `muted-foreground`.
- value at rest: ink `foreground`, text `text.label`.
- chevron at rest: ink `muted-foreground`.
- remove at rest: rule `primary/30`, ink `muted-foreground`. The rule is its start edge (border-l).
- remove at hover: ground `hover`, ink `foreground`.
- remove at focus: ring `ring`, `focus-ring-width` wide, `focus-ring-offset` in, inside the button.

## Keyboard

- Tab: Reaches the face, then the remove button of a set chip.
- Enter, Space (the face has focus): Opens its menu or editor, or calls onOpen.
- ArrowDown (the face opens a menu (options with no search)): Opens the menu, as
  parts/dropdown-menu's trigger does.
- Enter, Space (the remove button has focus): Clears the chip.
- ArrowUp, ArrowDown, Enter (the popover with a search is open): Move the highlight through the
  values, and pick or tick the highlighted value. Typed text goes into the search and narrows the values.
- Escape (open): Closes the menu or the popover, and focus goes back to the face.

## Words

- `clear` (`filterChip.clear`): "Clear {facet}"
- `any` (`filterChip.any`): "Any"
- `more` (`filterChip.more`): "+{count}"
- `search` (`filterChip.search`): "Search"
- `empty` (`filterChip.empty`): "Nothing matches."

## In cells

Its words' width in cells, measured: first padX, [the icon and a column,] and the facet. If the chip is set, the
operator is a column after the facet, and the value a column after the operator. The value is cut at 192 px (23
columns) with the ellipsis. Then come a column and the remove's X. If the chip is unset, chevron-down is a column
after the facet.

Last comes padX. A set chip is 2 + facet + 1 + operator + 1 + value + 2 columns.

- face: The chip without its remove. A press or Enter opens its menu or editor, or with neither calls
  onOpen. Hover and open take filter-chip.<unset|set>.<hover|open>.face, its ground laid flat over
  the variant's.
- remove: The X and the column before it. The face's end pad and the remove's start pad are one
  column, and its rule (primary/30) has no cell. x is in filter-chip.base.rest.remove's ink
  (muted-foreground). On hover, it takes its flat ground and foreground. Keyboard focus on it is
  focus-ring-start in the column before the X and focus-ring-end in the chip's end column, over
  edge-end, inside the chip.
- value: One or two chosen labels are joined with a comma. Past two, it is the first label and words.more
  (+{count}), as sokkel-ui's saidOptions writes them. The status line shows the full value under the
  pointer or on focus.
- menu: With options and no search, it is parts/dropdown-menu's popup under the chip, lined up with its
  start. It is at least the chip's width and 16 columns, at most 38. With one value to pick, words.any and a
  separator come before the radio rows, and a pick closes the menu. With multiple, the menu has check rows
  and stays open.
- popover: With a search (search, or past eight values), it is at least 36 columns. A search row is first in
  the menu, as in the filter bar's (c31).
  - Typed text narrows the values. Space types a space, and only Enter picks. When nothing matches, words.empty
    shows alone.
  - The app's editor is in 38 columns under the chip, or over it if there is no room below.

The chip is a one-row control (T3). edge-start and edge-end are in the chip's end columns, in the variant's
flat edge. Unset, this is filter-chip.unset.rest.container (field, input, foreground: the text field's rest
control). Set, it is filter-chip.set.rest.container: accent, with primary/40 laid over it as its flat edge,
so no renderer mixes it (open questions, C31). The facet of a set chip, the operator and the chevron are in
muted-foreground. The value is in foreground in the label role.

Keyboard focus on the face is focus-ring-start and focus-ring-end in ring. They are in the column beside
the chip's ends, outside the chip, in the gap that the filter bar keeps (T4). Without color, the face or the
X is in reverse video. On card, the sidebar or a popover, read flatOn for that surface.

The chip's menu is parts/dropdown-menu's cells. Its search is a search row at the start of the menu
(parts/filter-bar's cells say how it is read). The chip on its own comes from sokkel-tui's proposal c61.

## sokkel-ui only

- words.clear is a function of the facet. The filter bar gives its own (filterBar.remove, Remove
  {field}).
- The popover's search is the library's OptionList (Base UI's Combobox, inline). The menu is
  parts/dropdown-menu's.

## Where each renderer stands

- sokkel-ui, as of 2035b63: built.
- sokkel-egui, as of 82ee4f5: built. FilterChip follows the spec.
  - Unset, it is on the field's ground with a chevron. Set, it shows its operator and value (192 at most,
    an ellipsis, the full value on hover) on accent with the remove button. An icon can be before the
    facet.
  - With options, a single choice is headed by Any (radio rows, and a pick closes the menu), and multiple
    has check rows. Past eight values, it has a popover with a search. There, the ticked values come first,
    the arrows and Enter move and pick, and words.empty shows when no value is left.
  - An editor is in a 320 popover, or the part reports a press to the app (onOpen). The app keeps open, or
    sets it only at first.
  - Colors come from filter-chip.<unset|set>.<state>.<piece>, and words from filterChip.* in the app's
    Catalog.
  - Tab reaches the face and the remove. Keyboard focus on the face draws a ring around the chip outside
    its edge. The ring is from filter-chip.<unset|set>.focus.container, with the focus, focus+hover and
    focus+open faces. On the remove, the ring is inside it, from filter-chip.base.focus.remove (c31).
    ArrowDown opens a menu, and Escape closes it and puts the focus on the face.
  - It has the picked order (FilterChipOrder::Picked) and an option's row drawn by the app (option_row).
    The filter bar draws its chips with it.
- sokkel-tui, as of c350c86: built. It is drawn as the filter bar's chips (FilterBar), unset or set. It is
  in filter-chip.<unset|set>.rest.container's flat paints (the set edge is primary/40 laid over accent).
  - The facet and operator are quiet, and the value is cut at 23 columns. The remove is in
    filter-chip.base.<rest|hover>.remove.
  - The face takes filter-chip.<v>.open.face while its editor is open, and hover.face under the pointer.
    The focus rings are as the cells note gives them.
  - FilterChip on its own (c61) is drawn in the same way. It has options, Any, radio or check rows, a
    search past eight values, the app's editor or onOpen, clear, and +{count}.
- sokkel-gpui, as of e224d77: built.
