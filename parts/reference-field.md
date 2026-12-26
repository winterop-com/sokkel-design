# Reference field

Points at one object or asset, such as a texture, a clip or a prefab in a scene. A field shows its icon and name, with a button that clears it and a pick button. The pick button opens a search list of the things that the field can point at. The list is parts' async select list, over options or over a search that the app answers. It is narrowed to the kinds that the field accepts.

Inside a drag area, the field also takes a thing that is dropped on it, if the field accepts its kind. Examples are a tile of an asset grid or a row of a listing. While such a thing is over the field, the edge is dashed in primary, and the field shows what a drop sets. The structured spec is [`reference-field.json`](reference-field.json).

Sources: sokkel-ui `packages/core/src/components/ReferenceField.tsx`, `packages/core/src/components/ReferenceField.shared.ts`, `packages/core/src/components/reference-field-drop.tsx`, `packages/core/src/components/AsyncSelect.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| field | The box at its size (md: density.control tall, a finger below 768; sm: density.control-sm, a finger below 768; xs: density.control-xs). It is on field with a 1 wide input edge, corners radius-control. It is 8 in at the start and 2 at the end (6 and 1 at xs), with 6 between its pieces at md, 4 at sm and 2 at xs. Its text is text.sm at md and text.xs at sm and xs. Below 768, its text is 16 at every size, as in the other inputs. It shows the invalid edge with invalid. When disabled, it is on input at 50 percent, at disabled-opacity, and the cursor is not-allowed. |
| icon | With renderIcon: the icon of the thing, 16 (14 at xs), in muted-foreground, before its name. |
| name | The name of the thing that it points at, on one line in text.sm, cut with an ellipsis. While it points at nothing, words.none in muted-foreground. While a thing that it takes is over it, words.drop with the name of the dragged thing. |
| clear | While it points at something: a button density.control-xs square, corners radius-sm, with an X 14 in muted-foreground, named words.clear. On hover, it has a wash in hover and the X is in foreground. A press makes the field point at nothing. |
| pick | A button density.control-xs square, corners radius-sm, with a crosshair 14 in muted-foreground, named words.pick. On hover, it has a wash in hover and the crosshair is in foreground. It opens the search list under the field, at least as wide as the field, with a check on the selected thing. When the reader selects a thing, the field points at it. |
| dropOver | While a thing that it takes is dragged over it: the edge is dashed in primary on accent, and its ink is accent-foreground. It shows the icon of the dragged thing, and words.drop with its name. |

## Options

- `value`: The thing that it points at, { id, label, kind? } or null. The app keeps the value and changes it with onValueChange.
- `defaultValue`: The thing that it points at at the start, when value is not given.
- `onValueChange`: Tells the app the thing that was selected in the list or dropped on the field, or null from the clear button.
- `accept`: The kinds that it takes, from the list and from a drop. Without it, the field takes every kind.
- `options`: Every thing that it can point at. The field keeps the list and narrows it while the reader types the search.
- `loadOptions`: Answers a search with the things that it can point at, or with a page of them, as the load of the async select does.
- `renderIcon`: The icon of a thing, before its name in the field and in the list.
- `label`: The name of the field for a screen reader, where no label names it. It is also the name of the drop target.
- `size` (`xs`, `sm`, `md`), `md` by default: The height and the text of the field, as in the other fields of a row. Use md in a form, and sm and xs in a dense row, such as the row of a property.
- `disabled`, default `false`: Shows the thing that it points at, dimmed, with no clear button, no list and no drop.
- `invalid`, default `false`: Draws the invalid edge.

## Sizes

- xs: height `density.control-xs`, padX `6`, gap `2`, radius `radius-control`, text `text.xs`, textBelowMd `16`, icon `14`. 6 in at the start, 1 at the end; the clear and pick buttons 16 square.
- sm: height `density.control-sm`, phoneMinHeight `spacing-finger`, padX `8`, gap `4`, radius `radius-control`, text `text.xs`, textBelowMd `16`, icon `16`. 8 in at the start, 2 at the end.
- md: height `density.control`, phoneMinHeight `spacing-finger`, padX `8`, gap `6`, radius `radius-control`, text `text.sm`, textBelowMd `16`, icon `16`. 8 in at the start, 2 at the end.
- pick: width `density.control-xs`, height `density.control-xs`, icon `14`, radius `radius-sm`. At sm and md; the clear button is the same. At xs both are 16 square.

## States

- rest: It points at something, or at nothing.
- hover: The pointer is over the clear button or the pick button. The button has a wash in hover, and its glyph is in foreground.
- focus: The clear button or the pick button has keyboard focus. The focus outline is around it.
- dropOver: A thing that it takes is dragged over it. The edge is dashed in primary on accent.
- invalid: The invalid edge.
- disabled: The field is off: at disabled-opacity, no clear button, no list, no drop. Effect on field: opacity `disabled-opacity`, cursor `not-allowed`.

## Paints

- field at rest: ground `field`, edge `input`, ink `foreground`.
- field at dropOver: ground `accent`, edge `primary`, ink `accent-foreground`. The edge is dashed.
- field at disabled: ground `input/50`.
- icon at rest: ink `muted-foreground`.
- clear at rest: ink `muted-foreground`.
- clear at hover: ground `hover`, ink `foreground`.
- clear at focus: ring `ring` focus-ring-width wide.
- pick at rest: ink `muted-foreground`.
- pick at hover: ground `hover`, ink `foreground`.
- pick at focus: ring `ring` focus-ring-width wide.

## Keyboard

- Enter, Space (the pick button has focus): Opens the search list. The search gets the focus.
- Enter, Space (the clear button has focus): Makes the field point at nothing.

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

For the item wood_albedo, `drop` reads "Drop to set wood_albedo".

## In cells

The field is the one-row control of parts/text-field. It has the icon of the thing and a column,
then its name, cut with the ellipsis (`None` in `muted-foreground`). At the end are Clear (`x`),
while the field is set, and the pick (`crosshair`). Each is one column, with a column before it. The
field is not a tab stop. Clear and the pick are tab stops, and the status line shows their words.

The pick opens the list of the select. The search is on its first row, then comes a rule row, then
up to 8 things, one on each row. The selected thing has `check` at its end, and the highlighted
thing has `focus-mark` at its start.

A terminal has no drag between parts, so the app tells the field which thing is carried over it. The
field then draws the drop-over paint, with `dashed-down` at both ends and `Drop to set {item}` in
place of the name (proposal c45).

With `loadOptions`, the field asks the app between frames, when the list opens and when the search
changes. It gives the app the typed text and whether it wants the next page. It lists what the app
last answered, and does not narrow it again. If there is a next page, the field asks for it when the
last thing is highlighted.

A note row ends the list. It shows one of these:

- the `spinner` and `loading`
- the `spinner` and `loadingMore`
- `empty` in `muted-foreground`
- `failed` in `critical-ink`, with `rotate-cw` and `retry` at its end. Where the words would cut the
  failure short, the glyph is alone.

After a failure, the field asks again on a press, on Enter with nothing listed, or on Down on the
last thing. The web's rule over that line takes no row (proposal c78).

## Renderer-specific

- sokkel-ui: ["A drag carries the thing in its value, or in the value of its row. The rows of a listing and the tiles of an asset grid do the same (referenceOf). The drag engine loads the first time that a field is drawn. Outside a DragDrop, the field takes no drops."]

## Where each renderer stands

- sokkel-egui: As of 237b5f8: there is no such part. egui has no drag and drop between widgets yet,
  so the part would start as pick only.
- sokkel-tui, as of e4527df: built.
  - ReferenceField has the icon and name or None, and Clear. The search list of the pick is narrowed
    by kind and typed words. The app tells it about a drop (drop_over, takes, dropped). It has
    invalid and disabled.
  - loadOptions follows its cells note (c78). When the list opens and when the search changes, the
    field asks the app. It gives the app Load, with the typed text and whether it is the next page.
    It lists what the app last answered (ReferenceAnswer): the things that it takes, not narrowed
    again. If there is a next page, the field asks for it when the last thing is highlighted.
  - The note row ends the list. It shows the spinner and Searching, the spinner and Loading more, or
    Nothing matches. in muted-foreground. For a failure, it shows The search did not answer. in
    critical-ink, with rotate-cw and Try again at its end. After a failure, a press, Enter with
    nothing listed or Down on the last thing asks again.
  - Its words are the words of the async select (asyncSelect.*).
- sokkel-gpui, as of e224d77: built.
