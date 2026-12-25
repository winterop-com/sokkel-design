# Reference field

Points at one object or asset, such as a texture, a clip or a prefab in a scene: its icon and name in a field, a button that clears it, and a pick button that opens a search list of the things it can point at (parts' async select list, over options or a search the app answers), narrowed to the kinds it accepts. Inside a drag area it also takes a thing dropped on it, such as an asset grid's tile or a listing's row, of a kind it accepts: while one is over it, its edge is dashed in primary and it says what dropping sets. The structured spec is [`reference-field.json`](reference-field.json).

Sources: sokkel-ui `packages/core/src/components/ReferenceField.tsx`, `packages/core/src/components/ReferenceField.shared.ts`, `packages/core/src/components/reference-field-drop.tsx`, `packages/core/src/components/AsyncSelect.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| field | The box at its size (md: density.control tall, a finger below 768; sm: density.control-sm, a finger below 768; xs: density.control-xs), on field with a 1 wide input edge, corners radius-control, 8 in at the start and 2 at the end (6 and 1 at xs), 6 between its pieces at md, 4 at sm and 2 at xs. Its text is text.sm at md and text.xs at sm and xs, and 16 below 768 at every size, as the other inputs'. The invalid edge with invalid; disabled, on input at 50 percent, at disabled-opacity, the cursor not-allowed. |
| icon | With renderIcon: the thing's icon, 16 (14 at xs), in muted-foreground, before its name. |
| name | What it points at on one line in text.sm, cut with an ellipsis; words.none in muted-foreground while it points at nothing; words.drop with the dragged thing's name while one it takes is over it. |
| clear | While it points at something: a button density.control-xs square, corners radius-sm, with an X 14 in muted-foreground (on hover, washed in hover and the X in foreground), named words.clear; it points the field at nothing. |
| pick | A button density.control-xs square, corners radius-sm, with a crosshair 14 in muted-foreground (on hover, washed in hover and the crosshair in foreground), named words.pick: it opens the search list under the field, at least as wide as it, the thing chosen checked; choosing one points the field at it. |
| dropOver | While a thing it takes is dragged over it: the edge dashed in primary on accent, its ink accent-foreground, the dragged thing's icon and words.drop with its name. |

## Options

- `value`: What it points at, { id, label, kind? } or null, held from outside with onValueChange.
- `defaultValue`: What it points at at the start when value is not given.
- `onValueChange`: Hears the thing chosen from the list, dropped on it, or null from the clear button.
- `accept`: The kinds it takes, from the list and from a drop; every kind without it.
- `options`: Every thing it can point at, held here and narrowed as the search is typed.
- `loadOptions`: Answers a search with the things it can point at, or a page of them, as the async select's load does.
- `renderIcon`: A thing's icon, before its name in the field and in the list.
- `label`: What the field is called, for a screen reader, where no label names it; the drop target's name.
- `size` (`xs`, `sm`, `md`), `md` by default: The field's height and text, as the other fields of a row: md in a form, sm and xs in a dense row such as a property row's.
- `disabled`, default `false`: Shows what it points at, dimmed, with no clear button, no list and no drop.
- `invalid`, default `false`: Draws the invalid edge.

## Sizes

- xs: height `density.control-xs`, padX `6`, gap `2`, radius `radius-control`, text `text.xs`, textBelowMd `16`, icon `14`. 6 in at the start, 1 at the end; the clear and pick buttons 16 square.
- sm: height `density.control-sm`, phoneMinHeight `spacing-finger`, padX `8`, gap `4`, radius `radius-control`, text `text.xs`, textBelowMd `16`, icon `16`. 8 in at the start, 2 at the end.
- md: height `density.control`, phoneMinHeight `spacing-finger`, padX `8`, gap `6`, radius `radius-control`, text `text.sm`, textBelowMd `16`, icon `16`. 8 in at the start, 2 at the end.
- pick: width `density.control-xs`, height `density.control-xs`, icon `14`, radius `radius-sm`. At sm and md; the clear button is the same. At xs both are 16 square.

## States

- rest: Pointing at something, or at nothing.
- hover: The pointer over the clear or the pick button: washed in hover, its glyph in foreground.
- focus: Keyboard focus on the clear or the pick button: the focus outline around it.
- dropOver: A thing it takes dragged over it: the edge dashed in primary on accent.
- invalid: The invalid edge.
- disabled: Shut: at disabled-opacity, no clear button, no list, no drop. Effect on field: opacity `disabled-opacity`, cursor `not-allowed`.

## Paints

- field at rest: ground `field`, edge `input`, ink `foreground`.
- field at dropOver: ground `accent`, edge `primary`, ink `accent-foreground`. The edge dashed.
- field at disabled: ground `input/50`.
- icon at rest: ink `muted-foreground`.
- clear at rest: ink `muted-foreground`.
- clear at hover: ground `hover`, ink `foreground`.
- clear at focus: ring `ring` focus-ring-width wide.
- pick at rest: ink `muted-foreground`.
- pick at hover: ground `hover`, ink `foreground`.
- pick at focus: ring `ring` focus-ring-width wide.

## Keyboard

- Enter, Space (the pick button has focus): Opens the search list, the search focused.
- Enter, Space (the clear button has focus): Points the field at nothing.

## Words

- `none` (`referenceField.none`): "None"
- `pick` (`referenceField.pick`): "Pick"
- `clear` (`referenceField.clear`): "Clear"
- `drop` (`referenceField.drop`): "Drop to set {item}"
- `loading` (`asyncSelect.loading`): "Searching"
- `loadingMore` (`asyncSelect.loadingMore`): "Loading more"
- `empty` (`asyncSelect.empty`): "Nothing matches."
- `failed` (`asyncSelect.failed`): "The search did not answer."
- `retry` (`asyncSelect.retry`): "Try again"

`drop` says "Drop to set wood_albedo" for item wood_albedo.

## In cells

parts/text-field's one-row control: the thing's icon and a column, its name cut with the ellipsis
(`None` in `muted-foreground`), then Clear (`x`) while set and the pick (`crosshair`) at the end, a
column each with a column before it. The field is no stop; Clear and the pick are, their words in the
status line. The pick opens the select's list: the search on its first row, a rule row, then up to 8
things a row, `check` at the chosen one's end and `focus-mark` at the highlighted one's start. A
terminal has no drag between parts, so the app says what is carried over the field, which draws the
drop-over paint with `dashed-down` at both ends and `Drop to set {item}` in place of the name
(proposal c45). With `loadOptions` the field asks the app between frames, with what is typed and
whether it is the next page, as the list opens and the search changes, and lists what the app last
answered, not narrowed again; highlighting the last thing while a next page is there asks for it.
A note row ends the list: the `spinner` and `loading`, the `spinner` and `loadingMore`, `empty` in
`muted-foreground`, or `failed` in `critical-ink` with `rotate-cw` and `retry` at its end (the glyph
alone where the words would cut the failure short), which a press, Enter with nothing listed or
Down on the last thing asks again. The web's rule over that line is no row (proposal c78).

## Renderer-specific

- sokkel-ui: ["A drag carries the thing in its value, or in its value's row as a listing's rows and an asset grid's tiles do (referenceOf); the drag engine is loaded the first time a field is drawn, and outside a DragDrop the field takes no drops."]

## Where each renderer stands

- sokkel-egui: As of 237b5f8: no such part; egui has no drag and drop between widgets yet, so it would start as pick only.
- sokkel-tui, as of e4527df: built. ReferenceField: icon and name or None, Clear, the pick's search
  list narrowed by kind and typed words, a drop told by the app (drop_over, takes, dropped),
  invalid, disabled. loadOptions as its cells note reads it (c78): the field asks the app (Load,
  what is typed and whether it is the next page) as the list opens and as the search changes, and
  lists what the app last answered (ReferenceAnswer), the things it takes, unnarrowed; the last
  thing highlighted while a next page is there asks for it; the note row ends the list: the spinner
  and Searching, the spinner and Loading more, Nothing matches. in muted-foreground, or The search
  did not answer. in critical-ink with rotate-cw and Try again at its end, which a press, Enter with
  nothing listed or Down on the last thing asks again; its words the async select's (asyncSelect.*).
- sokkel-gpui, as of e224d77: built.
