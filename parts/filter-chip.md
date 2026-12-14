# Filter chip

One filter in a toolbar: the facet it filters on, how it compares, and what it is set to. Unset it reads as an offer, the facet and a chevron on the field's ground with the field's edge, so it is plainly a control. Set it says the operator in the quiet ink and the value in the full ink on the accent's wash, edged in primary at 40 percent, and ends in a remove button. Given options it owns its menu (one value to pick, headed by Any, or several to tick, with a search past eight values); given an editor it opens that under the chip, as the filter bar opens a filter's operator and value; with neither a press calls onOpen. It keeps to one line and never shrinks in a row of filters; a long value ends in an ellipsis. The structured spec is [`filter-chip.json`](filter-chip.json).

Sources: sokkel-ui `packages/core/src/components/FilterChip.tsx`, `packages/core/src/components/option-list.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The chip: one line, as tall as a control, rounded by radius-control, a 1px edge all round, clipping what it holds. It never shrinks in a row of filters and is at most as wide as its room. |
| face | The press: the chip but its remove button, padded 10 across, its pieces 6 apart; a menu's or a popover's trigger, or a button calling onOpen. Washed in hover under the pointer and while its menu or editor is open. |
| icon | The app's icon before the facet, 14 square. |
| facet | What it filters on: in the chip's ink unset, in muted-foreground set. |
| operator | How it compares (is, at least), in muted-foreground between the facet and the value; drawn only when set and given. |
| value | What it is set to: the chosen labels (one or two, or the first and more) or the value the app gives, at the medium weight in foreground, at most 192 wide, ending in an ellipsis; its whole said on hover (title). |
| chevron | chevron-down after the facet while unset, 14 square, in muted-foreground. |
| remove | A button at the chip's end while set (and removable): an X 14 square, padded 6 across, ruled from the face by a 1px line in primary at 30 percent, in muted-foreground until hovered; named words.clear with the facet. Its own stop in the tab order. |
| menu | With options and no search: parts/dropdown-menu's popup under the chip, lined up with its start, at least as wide as the chip and at most 320: check rows with multiple, else Any, a separator and radio rows; a pick of one closes it. |
| popover | With a search (search, or more than eight options) or an editor: a popover under the chip lined up with its start, its search a box 36 tall over the values (288 wide), or the app's editor (320 wide); the field it marks data-autofocus takes focus as it opens. |

## Options

- `facet`: What it filters on, said first.
- `operator`: How it compares, said in the quiet ink between the facet and the value: is, at least.
- `value`: What the chip says it is set to, in place of the chosen labels; unset when absent and
  nothing is chosen.
- `options`: The facet's values (value, label, icon, row), which give the chip its own menu.
- `multiple` (`false` by default): Several values can be chosen at once: check rows, the menu
  staying open.
- `search`: A search box over the menu's values, matching their labels; on past eight values when
  left out.
- `selected`: The chosen values, held by the app (at most one without multiple); left out, the chip
  holds them (defaultSelected, onSelectedChange).
- `order` (`options`, `picked`; `options` by default): The order of the chosen values, in
  onSelectedChange and on the chip: the options' order, or the order they were ticked in.
- `editor`: What a press opens in a popover under the chip in place of a menu of options: the app's
  own editor of the filter (the filter bar's). A field in it marked data-autofocus takes focus as it
  opens.
- `editorLabel`: The editor's accessible name; the facet by default.
- `open`: The menu or the editor open, held by the app; left out, the chip holds it (defaultOpen,
  onOpenChange).
- `onOpen`: Called on a press when the chip has neither options nor an editor; the app opens what it
  likes.
- `onClear`: Ends a set chip in the remove button; with options, the chip clears its choice too.
- `icon`: Drawn before the facet.

## Sizes

- default: height `density.control`, padX `10`, gap `6`, icon `14`, text `text.sm`, radius
  `radius-control`, phoneMinHeight `spacing-finger`. padX and gap are the face's (px-2.5, gap-1.5);
  the value at the medium weight.
- remove: padX `6`, icon `14`. px-1.5 either side of the X; it keeps its width.
- valueMaxWidth: `192`. max-w-48: a longer value ends in an ellipsis.
- menuMaxWidth: `320`. The dropdown menu: w-max, at least the chip's width, at most 320 (max-w-80).
- searchWidth: `288`. The popover with a search (w-72).
- editorWidth: `320`. The popover with an editor (w-80).
- searchPast: `8`. More options than this hold a search when search is left out (SEARCH_PAST).

## States and tokens

- rest: The chip drawn: unset or set, as its variant says.
- hover: The pointer is over the face (washed in hover) or the remove button (washed, its X in
  foreground).
- open: Its menu or editor is open: the face washed as on hover.
- focus: Keyboard focus on the face or the remove button. On the face, the whole chip is ringed
  outside its edge, as a button: `ring`, `focus-ring-width` wide, `focus-ring-offset` off; on the
  remove button, the same ring inside the button. Keyboard focus only.
- unset at rest: ground `field`, edge `input`, ink `foreground`. Nothing chosen and no value: the
  field's ground and edge (bg-field, border-input), the facet in foreground.
- set at rest: ground `accent`, edge `primary/40`, ink `foreground`. A value said: the accent's wash
  edged in primary at 40 percent (bg-accent, border-primary/40).
- face at rest: ink `inherit`.
- face at hover: ground `hover`, ink `inherit`.
- face at open: ground `hover`, ink `inherit`.
- facet at rest: ink `muted-foreground`. Set only; unset the facet is in the chip's ink.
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
  values and pick or tick the highlighted one; what is typed goes into the search and narrows them.
- Escape (open): Closes the menu or the popover, focus back on the face.

## Words

- `clear` (`filterChip.clear`): "Clear {facet}"
- `any` (`filterChip.any`): "Any"
- `more` (`filterChip.more`): "+{count}"
- `search` (`filterChip.search`): "Search"
- `empty` (`filterChip.empty`): "Nothing matches."

## In cells

Its words' width in cells, measured: padX, [the icon and a column,] the facet, then set the operator
a column after it and the value a column after that, cut at 192 px (23 columns) with the ellipsis,
then a column and the remove's X; unset, chevron-down a column after the facet; then padX. A set
chip is 2 + facet + 1 + operator + 1 + value + 2 columns.

- face: The chip but its remove: a press or Enter opens its menu or editor, or with neither calls
  onOpen. Hover and open take filter-chip.<unset|set>.<hover|open>.face, its ground laid flat over
  the variant's.
- remove: The X and the column before it: the face's end pad and the remove's start pad are one
  column, and its rule (primary/30) has no cell. x in filter-chip.base.rest.remove's ink
  (muted-foreground), on hover its flat ground and foreground. Keyboard focus on it is
  focus-ring-start in the column before the X and focus-ring-end in the chip's end column, over
  edge-end, inside the chip.
- value: One or two chosen labels joined with a comma, past two the first and words.more (+{count}),
  as sokkel-ui's saidOptions writes them; the whole said in the status line under the pointer or on
  focus.
- menu: With options and no search, parts/dropdown-menu's popup under the chip, lined up with its
  start, at least the chip's width and 16 columns, at most 38. One value to pick leads with
  words.any and a separator before radio rows, a pick closing it; multiple has check rows and stays
  open.
- popover: With a search (search, or past eight values), at least 36 columns: a search row leads the
  menu as the filter bar's does (c31), what is typed narrowing the values, Space typing and Enter
  alone picking, words.empty alone when nothing matches. The app's editor stands in 38 columns under
  the chip, over it where there is no room below.

A one-row control (T3): edge-start and edge-end in the chip's end columns in the variant's flat
edge, unset filter-chip.unset.rest.container (field, input, foreground: the text field's rest
control), set filter-chip.set.rest.container, accent with primary/40 laid over it as its flat edge,
so no renderer mixes it (open questions, C31). The facet set, the operator and the chevron in
muted-foreground, the value in foreground in the label role. Keyboard focus on the face is
focus-ring-start and focus-ring-end in ring in the column beside the chip's ends, outside it, in the
gap the filter bar keeps (T4); without color, the face or the X in reverse video. On card, the
sidebar or a popover read flatOn for that surface. Its menu is parts/dropdown-menu's cells; its
search, a search row leading the menu (parts/filter-bar's cells say how it is read). The chip on its
own, from sokkel-tui's proposal c61.

## sokkel-ui only

- words.clear is a function of the facet; the filter bar gives its own (filterBar.remove, Remove
  {field}).
- The popover's search is the library's OptionList (Base UI's Combobox, inline), the menu
  parts/dropdown-menu's.

## Where each renderer stands

- sokkel-ui, as of 2035b63: built.
- sokkel-egui, as of 97bfeb9: built. FilterChip as the spec draws it: unset on the field's ground
  with a chevron, set saying its operator and value (192 at most, an ellipsis, the whole on hover)
  on accent with the remove button, an icon before the facet; options with a single choice headed by
  Any (radio rows, a pick closing it) or multiple (check rows), a popover with a search past eight
  values (the ticked leading, the arrows and Enter moving and picking, words.empty when none is
  left), an editor in a 320 popover, or a press reported for the app (onOpen); open held by the app
  or at first. Colors from filter-chip.<unset|set>.<state>.<piece>, words from filterChip.* in the
  app's Catalog; Tab reaches the face and the remove; keyboard focus on the face rings the chip
  outside its edge from filter-chip.<unset|set>.focus.container and takes the focus, focus+hover and
  focus+open faces, and on the remove rings it inside itself from filter-chip.base.focus.remove
  (c31); ArrowDown opens a menu, Escape closes it onto the face. The filter bar draws its chips with
  it.
- sokkel-tui, as of c350c86: built. Drawn as the filter bar's chips (FilterBar): unset or set in
  filter-chip.<unset|set>.rest.container's flat paints (the set edge primary/40 laid over accent),
  the facet and operator quiet, the value cut at 23 columns, the remove in
  filter-chip.base.<rest|hover>.remove; the face washed in filter-chip.<v>.open.face while its
  editor is open and hover.face under the pointer; focus rings as the cells note says. FilterChip on
  its own (c61), drawn as the filter bar's chips: options, Any, radio or check rows, a search past
  eight values, the app's editor or onOpen, clear, +{count}.

## Where the renderers differ today

- sokkel-egui, no order picked, no option row: As of c1d312d, the chosen values are always in the
  options' order (no order: picked), and an option is a value and its label with an optional mark
  painted before it, not a row the app draws in its place. The spec: options: order, options (row).
