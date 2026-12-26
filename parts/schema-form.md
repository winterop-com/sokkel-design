# Schema form

A form drawn from a JSON Schema. It has a field for each property, in the schema's order. The label of a field is its title (or its key in mono), and its help is its description. The form checks each field against the schema while a user fills it in. A colored edge and a mark at the end of the input show each issue.

Strings, numbers, choices, switches, nested objects, lists, records, sets of choices, maps of scalars and choices of scalar types each get a control. Anything else is edited as JSON. Some fields use a built-in widget that the schema picks (a vector, a color, a slider, a reference). The form lays out its fields as a form's grid, or as an inspector's compact rows. The structured spec is [`schema-form.json`](schema-form.json).

Sources: sokkel-ui `packages/core/src/components/schema/SchemaForm.tsx`, `packages/core/src/components/schema/SchemaForm.shared.ts`, `packages/core/src/components/schema/MapField.tsx`, `packages/core/src/components/schema/issues.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| form | The form: an optional banner, then the fields, with 16 between them in the grid layout and 8 in the inline one. The banner shows what is wrong with the value as a whole. This includes a value that cannot be checked: the renderer cannot compile the schema, or its engine cannot read a pattern (sokkel-tui's proposal c82). A pattern is an ECMAScript regular expression, as JSON Schema names it and ajv reads it. Some engines cannot read a pattern, such as a look-around or a back-reference in an engine of linear time. Such a renderer shows the unchecked banner and does not send the form. It never passes the value as if it matched. |
| marks | With marks: a strip along the scroll area's edge that marks where each issue is (parts' issue marks), named words.marks. |
| grid | layout grid: the fields in rows 16 apart. They are in two columns 20 apart when the form is at least 512 wide (a container query), and in one column below that. Numbers, choices, switches, dates, short text and the widgets use one column. The rest span both. |
| field | In the grid: a field's label, its required mark (a star, or words.required), its help, and its control with its issue mark. The label is the field's title, else its key in mono, with the key beside a title that does not already show it. Some controls have no mark of their own (a select, a bare number, a switch, a widget). Beside such a control, the mark is a button, as sokkel-ui's IssueMark is. It is a keyboard stop of its own right after the control while the field shows an issue. Thus a keyboard reader reaches the issue and its fixes. A text field keeps its mark inside its box. With fallbacks, words.fallback is under the control. |
| label | A field's label: its title in foreground, or its key in mono. The key is beside the title in mono, muted-foreground, where the title does not already show it. |
| help | A field's description under its label, in text.xs muted-foreground. In the rows, it shows on hover over the label instead. |
| rows | layout inline: the fields as a property group of property rows (parts/property-row). Each row has the field's name in the label column (its description shows on hover) and its control at the small size beside it. Inputs and selects are density.control-sm tall in text.xs, and a drag on a number's label scrubs the number. |
| section | layout inline: a nested object as a component section (parts/component-section). Its title is the object's, it is open at the start, and its fields are rows inside it. In the grid, a nested object is a box with a 1 wide border edge, corners radius-surface, 12 in, and its title is a legend. |
| block | Lists, records, sets of choices, maps and long text or JSON keep their own blocks in the two layouts. A block has a head with the label, the list's issue mark and Add. Each item is a row with Move up, Move down and Remove. |
| more | With fold: the fields that are neither required nor set at the start are behind one ghost button. The button has words.more with their count, or words.fewer when open. It opens by itself when one of the fields has an issue to show. |
| widget | A built-in widget in the place of a field's control: a vector field (parts/vector-field), a color field (parts/color-field, with its alpha), an editable slider field (parts/slider-field) or a reference field (parts/reference-field). It is at md in the grid and sm in the rows. |

## Options

- `form`: The form's state, from useSchemaForm: the schema, the value, what the user has left and submitted, and the issues.
- `layout` (`grid`, `inline`), default `"grid"`:
  - grid lays out the fields as a form's rows, with short ones two to a row when it is wide enough.
  - inline draws the fields as an inspector's compact rows, with each nested object a component section.
- `marks`, default `true`: The strip along the scroll area's edge that marks where each issue is.
- `field`: An app's own control for any field, or its parts (control, below, note), or nothing for the form's own. It has priority over every built-in control and widget. The form keeps the label, the help and the issue mark around it.
- `requiredMark` (`star`, `word`), default `"star"`: How a required field is marked: a star in its label, or words.required after it.
- `fallbacks`, default `false`: Shows a field's schema default under it (words.fallback), as the value that applies when the field is empty.
- `fold`, default `false`: Puts the fields that are neither required nor set at the start behind one disclosure (words.more).
- `references`: The things a reference widget can point at ({ id, label, kind? }), narrowed to its x-accept kinds.
- `loadReferences`: Answers a reference widget's search instead of references, as the reference field's loadOptions does.
- `renderReferenceIcon`: A reference's icon, before its name in a reference widget.
- `widgets` (from the field's schema): The built-in widget that a field uses, by its schema.
  - A list of two to four numbers whose minItems and maxItems are the same is a vector field. Its axes are xy, xyz or xyzw, and it starts at zeros.
  - A string of format color is a color field. It has its alpha (#rrggbbaa) when x-alpha is true or, without x-alpha, when its pattern accepts eight hex digits.
  - A number with minimum, maximum and x-widget slider is an editable slider field. Its step is multipleOf (else 1 for an integer, and a hundredth of the span for other numbers).
  - A string with x-widget reference is a reference field that has the id of what it points at. It accepts the kinds that x-accept names (one kind or a list).
  - x-widget (vector, color, slider or reference) picks a widget that the schema fits. Any other x-widget keeps the form's own control.
  - The field option has priority over all of them.

## Built-in widgets

| Schema | Widget |
|---|---|
| `type: array`, `items` a number or integer, `minItems` = `maxItems` from 2 to 4 | vector field, axes `xy`, `xyz` or `xyzw`, starting at zeros |
| `type: string`, `format: color` | color field. It has alpha with `x-alpha: true`, or with a `pattern` that accepts `#` and eight hex digits |
| `type: number` or `integer` with `minimum`, `maximum` and `x-widget: slider` | editable slider field, inline, with `multipleOf` as its step |
| `type: string` with `x-widget: reference`, `x-accept` a kind or a list | reference field that has the id, with options from `references` or `loadReferences` |

`x-widget` names one of `vector`, `color`, `slider`, `reference` where the schema fits it. Any other value keeps the form's own control. `field` has priority over every one.

## Sizes and layout

- row: height `density.control-sm`, text `text.xs`. These are the inline layout's controls. The grid's are each control's md.
- layout: gridRowGap `16`, gridColumnGap `20`, twoColumnsFrom `512`, formGap `16`, inlineFormGap `8`, objectPad `12`.

## States

- rest: Every field with its value, and no issue shown yet.
- checking: The schema checker is loading. The form accepts input, and shows its issues when the checker is there.
- invalid: A field with an issue that stops the submit. It shows after a user leaves the field with a value or submits the form. The field's edge is in critical, with the issue mark at its end.
- warning: A field with only a warning: its edge and mark are in warning.

## Paints

- section at rest: edge `border`.
- label at rest: ink `foreground`.
- help at rest: ink `muted-foreground`.

The fields' own paints are those of their parts (text field, select, number field, the widgets). An issue's edge and mark have parts/issue-count's tones.

## Keyboard

None of its own: each control keeps its part's keys, and a list's Move up, Move down and Remove are buttons.

## Words

- `use` (`schemaForm.use`): "{fix, select, undefined {Use the list without the extras} other {Use {fix}}}"
- `add` (`schemaForm.add`): "Add"
- `remove` (`schemaForm.remove`): "Remove"
- `choose` (`schemaForm.choose`): "Choose"
- `none` (`schemaForm.none`): "None"
- `notJson` (`schemaForm.notJson`): "Not valid JSON"
- `item` (`schemaForm.item`): "Item {place, number}"
- `itemAction` (`schemaForm.itemAction`): "{action}: {item}"
- `moveUp` (`schemaForm.moveUp`): "Move up"
- `moveDown` (`schemaForm.moveDown`): "Move down"
- `first` (`schemaForm.first`): "Already first"
- `last` (`schemaForm.last`): "Already last"
- `required` (`schemaForm.required`): "required"
- `fallback` (`schemaForm.fallback`): "Default is {value}"
- `default` (`schemaForm.default`): "default"
- `key` (`schemaForm.key`): "Key"
- `value` (`schemaForm.value`): "Value"
- `mapKey` (`schemaForm.mapKey`): "{field} key {row}"
- `mapValue` (`schemaForm.mapValue`): "{field} value {row}"
- `removeEntry` (`schemaForm.removeEntry`): "Remove {field} {key}"
- `removeRow` (`schemaForm.removeRow`): "Remove {field} row {row}"
- `useDefault` (`schemaForm.useDefault`): "Default ({value})"
- `repeatedKey` (`schemaForm.repeatedKey`): "Each key only once"
- `more` (`schemaForm.more`): "{count, plural, one {# more field} other {# more fields}}"
- `fewer` (`schemaForm.fewer`): "Fewer fields"
- `marks` (`schemaForm.marks`): "Issues in this form"

`use` says "Use 30s" for fix 30s.
`item` says "Item 2" for place 2; "Item 1,200" for place 1200.
`itemAction` says "Move up: Item 2" for action Move up, item Item 2.
`fallback` says "Default is 3" for value 3.
`mapKey` says "Headers key 2" for field Headers, row 2.
`mapValue` says "Headers value 2" for field Headers, row 2.
`removeEntry` says "Remove Headers accept" for field Headers, key accept.
`removeRow` says "Remove Headers row 2" for field Headers, row 2.
`useDefault` says "Default (normal)" for value normal.
`more` says "0 more fields" for count 0; "1 more field" for count 1; "1,200 more fields" for count 1200.

## In cells

Fields are a blank row apart at regular, and none at compact. From 64 columns (512 px), there are two
columns 3 apart: short fields use one each and the rest span both. Each field is its part's frame, and a
boolean is a switch field.

A nested object in the grid is a box in the section's edge. Its title is the legend in the top edge, two
columns in, and its fields are two columns in. Inline, it is a component section. The inline rows have
no row between them, and each control is at `sm` and drawn bare (a bare switch at `md`). Long text and
JSON keep their block.

An issue shows after a user leaves the field or submits the form. The control's edge is in the issue's
tone, with its mark at its end. For a control with no mark of its own, two columns are kept at its end
for the mark. The status line shows the issue's words.

The mark of such a control is a button, as sokkel-ui's IssueMark is. It is a stop right after its
control while the field shows an issue, with its ring beside it. Enter, Space or a press opens the issue
popover. Enter there puts the fix in, and the focus goes back to the control. Escape closes it (proposal
c92).

The marks' strip is the form's last column, with a clear column before it. Fold is one ghost `sm` button
with `chevron-down` or `chevron-up` at its end. The wheel scrolls the form. A field that the top edge
cuts is left out.

The checks are the renderer's own, and `pattern` is one of them. A failed format is shown first, and then
the pattern is not checked. If the renderer's engine cannot read a pattern (a look-around, a
back-reference), the value is unchecked. The banner shows this: parts/banner's one row in the issue's
tone over the fields, with its detail under it. The form is not sent, as sokkel-ui's form is not sent
when it cannot compile a schema (proposal c82).

Lists, records, sets of choices, maps of scalars and choices of scalar types are blocks across the two
columns. They are under parts/repeated-group's head row (the label, the description, Add with `plus`).

- **A list of scalars** is a row for each item: its control bare, then Move up, Move down and
  Remove. These buttons (`arrow-up`, `arrow-down`, `x`) are three columns each. The disabled ones
  give `first` and `last`.
- **A list of objects** is a repeated group, with `item` at each box's head.
- **A set of choices** is one stop of `checkbox-on` and `checkbox-off` that wraps. Tab goes through the
  choices. A choice that is turned on goes to the array's end.
- **A map** is a captions row (`key`, `value`), then a row for each key. The key has two fifths of the
  width. The rows are kept between frames. For a key that is given twice, the issue is `repeatedKey`.
- **A choice of scalar types** is one text field that writes the narrowest type that its text reads as
  (proposal c81).

With `field`, the form asks the app for each field, and the app draws the rows that it answers with. The
field is one stop. It gives the app every key but Tab and Shift+Tab, a press and a paste.
`loadReferences` asks as the reference field's `loadOptions` does in cells (proposal c83).

The switch is one row. Its track is `spacing-switch-width` in columns (4, 3 at `sm`), on `primary` while
on and `input` while off. Its thumb is `status-dot` in the thumb's ink, at the track's first column when
off and its last when on. Without color, it is the dot and `rule`, with the on track in reverse video.

Focus is `focus-ring-start` and `focus-ring-end`. When disabled, the track is on `muted` and the dot is
in `faint`. Where `muted` falls to the page's ground, it is drawn as without color, in `faint`.

Enter, Space or a press turns the switch on or off. The switch field is one row: the label, a note in
`faint`, and the switch at the end. Its explanation is in the status line, and a reason is on a row under
the label (proposals c46 and c47).

## Renderer-specific

- sokkel-ui: The checker is ajv, loaded when the first form is drawn. A page with a Content Security Policy needs 'unsafe-eval' for it.
- sokkel-ui: words.say and words.issues give the words of each schema issue. words.secret and words.count reach the secret fields and the issue count. The issue mark's words are its own (issueMark.*).

## Where each renderer stands

- sokkel-egui, as of 2668f52: built. SchemaForm draws the grid layout and the inline one.
  - The inline layout (SchemaFormLayout::Inline) is a PropertyGroup of PropertyRows at the small size.
    Each nested object is a ComponentSection and a boolean is a bare Switch. A drag on a number's label
    scrubs the number.
  - The form draws its issue marks, and the gap that the marks' strip keeps before the fields (marks,
    off for an inspector).
  - It draws the vector, color, slider and reference widgets, chosen as the web chooses them (x-widget,
    format color, a list of two to four numbers). The slider is an editable inline SliderField on a
    number with both bounds. References are narrowed by x-accept, or answered by the app's search with
    reference_search.
  - An inline row's label shows its description on hover, a star when required, and an untitled key in
    mono.
  - If its engine cannot read a pattern, or a pattern's test runs out of steps, the value is unchecked.
    There is then one critical issue at the root in the banner, with the pattern and the reason on a
    line under it. The form is not sent.
- sokkel-tui, as of 0b8d41c: built.
  - SchemaForm draws the grid: two columns from 64, nested objects in a box with their legend. It also
    draws the inline rows: property rows, a section for each object, bare controls, a switch.
  - It has strings, long text, numbers, choices and switches. It also has the vector, color (with its
    alpha) and slider widgets, and the reference widget with loadReferences (c83). Lists, records, sets
    of choices, maps and scalar unions are their own blocks (c81). It has the app's own control, field
    (c83), and JSON for the rest.
  - Checks show after a user leaves the field or submits the form, with Use {fix}. The regex crate checks
    pattern. If it cannot read a pattern, the value is unchecked in the banner over the fields, and the
    form is not sent (c82).
  - It also has the marks' strip, fold, fallbacks, requiredMark, Tab, the pointer and scrolling.
  - The issue mark follows its cells note (c92). Some controls have no mark of their own (a select, a
    bare number, a switch, a widget). Beside such a control, it is a stop right after the control while
    an issue shows. Its ring is beside it, and its issues' words are in the status line.
  - Enter, Space or a press opens the issue popover under it. Enter there puts the fix in, and the focus
    goes back to the control. Escape closes it.
- sokkel-gpui, as of e224d77: built.
