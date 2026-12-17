# Schema form

Status: preview. Specified in full, as it stands with the inline layout and the widgets this round adds; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting the new parts of it.

A form drawn from a JSON Schema: a field for each property in the schema's order, labeled by its title (or its key in mono), its description as help, checked against the schema as it is filled in, each issue said by a colored edge and a mark at the end of its input. Strings, numbers, choices, switches, nested objects, lists, records, sets of choices, maps of scalars and choices of scalar types each get a control; anything else is edited as JSON. Some fields take a built-in widget the schema picks (a vector, a color, a slider, a reference). It lays its fields out as a form's grid, or as an inspector's compact rows. The structured spec is [`schema-form.json`](schema-form.json).

Sources: sokkel-ui `packages/core/src/components/schema/SchemaForm.tsx`, `packages/core/src/components/schema/SchemaForm.shared.ts`, `packages/core/src/components/schema/MapField.tsx`, `packages/core/src/components/schema/issues.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| form | The form: an optional banner for what is wrong with the value as a whole (one that cannot be checked: a schema the renderer cannot compile, or a pattern its engine cannot read, sokkel-tui's proposal c82). A pattern is an ECMAScript regular expression, as JSON Schema names it and ajv reads it; a renderer whose engine cannot read one (a look-around or a back-reference in an engine of linear time) shows the unchecked banner and does not send the form, never passing the value as if it matched, then the fields; 16 between them in the grid layout, 8 in the inline one. |
| marks | With marks: a strip along the scroll area's edge marking where each issue sits (parts' issue marks), named words.marks. |
| grid | layout grid: the fields in rows 16 apart, in two columns 20 apart once the form is 512 wide (a container query), one below. Numbers, choices, switches, dates, short text and the widgets take one column; the rest span both. |
| field | In the grid: a field's label (its title, else its key in mono, the key beside a title that does not already say it), its required mark (a star, or words.required), its help, and its control with its issue mark: beside a control with no mark of its own (a select, a bare number, a switch, a widget) the mark is a button and a keyboard stop of its own right after the control while the field shows an issue, as sokkel-ui's IssueMark is, so a keyboard reader reaches the issue and its fixes (a text field keeps its mark inside its box); with fallbacks, words.fallback under it. |
| label | A field's label: its title in foreground, or its key in mono; the key beside it in mono, muted-foreground, where the title does not already say it. |
| help | A field's description under its label, in text.xs muted-foreground; in the rows it is said on hover over the label instead. |
| rows | layout inline: the fields as a property group of property rows (parts/property-row), each the field's name in the label column (its description said on hover) and its control at the small size beside it: inputs and selects density.control-sm tall in text.xs, numbers scrubbed by dragging their label. |
| section | layout inline: a nested object as a component section (parts/component-section), its title the object's, open at the start, its fields as rows inside it. In the grid a nested object is a box with a 1 wide border edge, corners radius-surface, 12 in, its title as a legend. |
| block | Lists, records, sets of choices, maps and long text or JSON keep their own blocks in either layout: a head with the label, the list's issue mark and Add, and an item per row with Move up, Move down and Remove. |
| more | With fold: the fields neither required nor set at the start behind one ghost button, words.more with their count, words.fewer once open; it opens by itself when one of them has an issue to show. |
| widget | A built-in widget in a field's place: a vector field (parts/vector-field), a color field (parts/color-field, with its alpha), an editable slider field (parts/slider-field) or a reference field (parts/reference-field), at md in the grid and sm in the rows. |

## Options

- `form`: The form's state, from useSchemaForm: the schema, the value, what has been left and submitted, and the issues.
- `layout` (`grid`, `inline`), default `"grid"`: grid lays the fields out as a form's rows, short ones two to a row once it is wide enough; inline draws them as an inspector's compact rows, each nested object a component section.
- `marks`, default `true`: The strip along the scroll area's edge that marks where each issue sits.
- `field`: An app's own control for any field, or its parts (control, below, note), or nothing for the form's own; it comes before every built-in control and widget. The form keeps the label, the help and the issue mark around it.
- `requiredMark` (`star`, `word`), default `"star"`: How a required field is marked: a star in its label, or words.required after it.
- `fallbacks`, default `false`: Says a field's schema default under it (words.fallback), as what applies when it is left empty.
- `fold`, default `false`: Puts the fields neither required nor set at the start behind one disclosure (words.more).
- `references`: The things a reference widget can point at ({ id, label, kind? }), narrowed to its x-accept kinds.
- `loadReferences`: Answers a reference widget's search in place of references, as the reference field's loadOptions does.
- `renderReferenceIcon`: A reference's icon, before its name in a reference widget.
- `widgets` (from the field's schema): The built-in widget a field takes, by its schema. A list of two to four numbers whose minItems and maxItems are the same is a vector field, its axes xy, xyz or xyzw, starting at zeros. A string of format color is a color field, carrying its alpha (#rrggbbaa) when x-alpha is true or, without x-alpha, when its pattern takes eight hex digits. A number with minimum, maximum and x-widget slider is an editable slider field, stepping by multipleOf (else 1 for an integer, a hundredth of the span otherwise). A string with x-widget reference is a reference field that holds the id of what it points at, taking the kinds x-accept names (one kind or a list). x-widget (vector, color, slider or reference) picks a widget the schema fits; any other x-widget keeps the form's own control. The field option comes before all of them.

## Built-in widgets

| Schema | Widget |
|---|---|
| `type: array`, `items` a number or integer, `minItems` = `maxItems` from 2 to 4 | vector field, axes `xy`, `xyz` or `xyzw`, starting at zeros |
| `type: string`, `format: color` | color field; alpha with `x-alpha: true`, or a `pattern` that takes `#` and eight hex digits |
| `type: number` or `integer` with `minimum`, `maximum` and `x-widget: slider` | editable slider field, inline, stepping by `multipleOf` |
| `type: string` with `x-widget: reference`, `x-accept` a kind or a list | reference field holding the id; options from `references` or `loadReferences` |

`x-widget` names one of `vector`, `color`, `slider`, `reference` where the schema fits it; any other value keeps the form's own control. `field` comes before every one.

## Sizes and layout

- row: height `density.control-sm`, text `text.xs`. The inline layout's controls; the grid's are each control's md.
- layout: gridRowGap `16`, gridColumnGap `20`, twoColumnsFrom `512`, formGap `16`, inlineFormGap `8`, objectPad `12`.

## States

- rest: Every field with what it holds, no issue shown yet.
- checking: The schema checker is loading: the form takes input, and its issues show once it is there.
- invalid: A field with an issue that stops the submit, shown once the field has been left with a value or the form submitted: its edge in critical and the issue mark at its end.
- warning: A field with a warning only: its edge and mark in warning.

## Paints

- section at rest: edge `border`.
- label at rest: ink `foreground`.
- help at rest: ink `muted-foreground`.

The fields' own paints are their parts' (text field, select, number field, the widgets); an issue's edge and mark are parts/issue-count's tones.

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

Fields a blank row apart at regular, none at compact; from 64 columns (512 px) two columns 3 apart,
short fields one each and the rest spanning both. Each field is its part's frame; a boolean is a
switch field. A nested object in the grid is a box in the section's edge, its title as the legend in
the top edge two columns in, its fields two columns in; inline it is a component section. The inline
rows have no row between them, each control at `sm` and drawn bare (a bare switch at `md`); long
text and JSON keep their block. An issue is said once a field is left or the form submitted: the
control's edge in its tone and its mark at its end, or, for a control with no mark of its own, two
columns kept at its end, its words in the status line. That mark is a button, as sokkel-ui's
IssueMark is: a stop right after its control while the field shows an issue, its ring beside it;
Enter, Space or a press opens the issue popover, Enter there puts the fix in and focus goes back to
the control, Escape closes it (proposal c92). The marks' strip is the form's last column, a column
clear before it. Fold is one ghost `sm` button with `chevron-down` or
`chevron-up` at its end. The form scrolls by the wheel; a field the top edge cuts is left out. The
checks are the renderer's own, `pattern` among them: a failed format is said first and the pattern
then not checked, and a pattern the renderer's engine cannot read (a look-around, a back-reference)
leaves the value unchecked, said in the banner, parts/banner's one row in the issue's tone over the
fields with its detail under it, and the form is not sent, as sokkel-ui's fails closed on a schema
it cannot compile (proposal c82).

Lists, records, sets of choices, maps of scalars and choices of scalar types are blocks across both
columns under parts/repeated-group's head row (the label, the description, Add with `plus`). A list
of scalars is a row an item, its control bare, then Move up, Move down and Remove (`arrow-up`,
`arrow-down`, `x`), three columns each, `first` and `last` said by the shut ones; a list of objects
is a repeated group, `item` at each box's head. A set of choices is one stop of `checkbox-on` and
`checkbox-off` that wraps, Tab walking the choices, a choice turned on going at the array's end. A
map is a captions row (`key`, `value`) then a row a key, the key two fifths of the width, rows held
between frames, a key given twice said with `repeatedKey`. A choice of scalar types is one text
field writing the narrowest type it reads as (proposal c81). With `field` the form asks the app for
each field and leaves the rows it answers with to it, the field one stop that hands the app every
key but Tab and Shift+Tab, a press and a paste; `loadReferences` asks as the reference field's
`loadOptions` does in cells (proposal c83).

The switch is one row: its track `spacing-switch-width` in columns (4, 3 at `sm`) on `primary` while
on and `input` while off, its thumb `status-dot` in the thumb's ink at the track's first column off
and its last on. Without color the dot and `rule`, the on track in reverse video; focus is
`focus-ring-start` and `focus-ring-end`. Shut: the track on `muted`, the dot in `faint`, drawn as
without color in `faint` where `muted` falls to the page's ground. Enter, Space or a press turns
it. The switch field is one row: the label, a note in `faint`, the switch at the end; its
explanation in the status line, a reason on a row under the label (proposals c46 and c47).

## Renderer-specific

- sokkel-ui: The checker is ajv, loaded when the first form is drawn; a page with a Content Security Policy needs 'unsafe-eval' for it.
- sokkel-ui: words.say and words.issues say each schema issue; words.secret and words.count reach the secret fields and the issue count; the issue mark's words are its own (issueMark.*).

## Where each renderer stands

- sokkel-egui, as of d501ba6: partial. SchemaForm draws the grid layout and the inline one
  (SchemaFormLayout::Inline: a PropertyGroup of PropertyRows at the small size, each nested object
  a ComponentSection, a boolean a bare Switch, a number scrubbed by dragging its label), its issue
  marks, the gap the marks' strip keeps before the fields (marks, off for an inspector), and the
  vector, color, slider and reference widgets chosen as the web chooses them (x-widget, format
  color, a list of two to four numbers; the slider an editable inline SliderField on a number with
  both bounds; references narrowed by x-accept, or answered by the app's search with
  reference_search). An inline row's label carries its description on hover, a star when required
  and an untitled key in mono. Not yet: a pattern its engine cannot read passes the value, where
  the spec has the unchecked banner.
  - **An unreadable pattern:** A pattern its own engine cannot read is passed by: the value counts
    as matching and no banner shows, so the form fails open.
- sokkel-tui, as of 0b8d41c: built. SchemaForm draws the grid (two columns from 64, nested objects
  boxed with their legend) and the inline rows (property rows, a section per object, bare controls,
  a switch). Strings, long text, numbers, choices and switches, plus the vector, color (with its
  alpha) and slider widgets and the reference widget with loadReferences (c83); lists, records, sets
  of choices, maps and scalar unions as their own blocks (c81); the app's own control, field (c83);
  JSON for the rest. Checks are shown once a field is left or the form submitted, with Use {fix};
  pattern by the regex crate, a pattern it cannot read leaving the value unchecked in the banner
  over the fields, the form not sent (c82). Also the marks' strip, fold, fallbacks, requiredMark,
  Tab, the pointer and scrolling. As its cells note reads it (c92): the form's issue mark beside a
  control with none of its own (a select, a bare number, a switch, a widget) a stop right after the
  control while an issue shows, its ring beside it, its issues' words in the status line; Enter,
  Space or a press opens the issue popover under it, Enter there puts the fix in and focus goes back
  to the control, Escape closes it.