# Tags field

Several short values typed into one field, each a chip. Enter or a comma adds one, and Backspace in an empty input removes the last. The field offers suggestions while the viewer types. The structured spec is [`tags-field.json`](tags-field.json).

Sources: sokkel-ui `packages/core/src/components/TagsField.tsx`, `packages/core/src/components/Chip.tsx`, `packages/core/src/components/Field.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A field (parts' Field: label, hint, description, help, issue mark) around the frame. |
| frame | At least the control's height, wrapping, 4 apart, padded 6 across and 4 down. It is on field, with an edge in input, rounded by radius-control. It holds the chips, then the input, which takes the rest of the line and is never narrower than 96. When focused, it has an edge and a 1 ring in ring. With an issue, it has an edge in critical at 80 percent. |
| chip | Each tag as parts/chip with its remove button, named by remove. |
| input | 24 tall, padded 4 across, at text.sm, with no frame of its own. The placeholder shows only while there are no tags. |
| suggestions | A list under the frame, while the text matches suggestions that are not in already. It is 4 below the frame, has up to six suggestions, and is on the popup layer (layer-popover). It has every popup's look (popover ground, radius-surface, a 1px border-strong edge, elevation-pop) and is padded 4. |
| option | A suggestion in the list, a row as every list of choices draws it. It is density.control tall and a finger tall below 768, padded 6 across and 2 down, at text.body, rounded by radius-md. When the arrows or the pointer mark it, it is on accent in accent-foreground. |

## Options

- `value`: The tags.
- `onValueChange`: Called with the tags after each one is added or removed.
- `suggestions`: The tags that the field offers while the viewer types.
- `max`: The most tags it takes.
- `normalize`: Turns what is typed into a tag; by default, it removes the spaces at the ends.
- `disabled`: Turns the field off: no input and no remove buttons.

- `reason`: Why it cannot be used now, in the app's words. The field is disabled, but stays in the tab order as one group named by its label. It shows the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.

## Sizes

- frame: padX `6`, padY `4`, gap `4`, radius `radius-control`. 
- input: height `24`, text `text.sm`. 
- option: height `density.control`, padX `6`, padY `2`, text `text.body`, radius `radius-md`, phoneMinHeight `spacing-finger`. A row of a select's list, a menu's or the combobox's.

## States

- rest: The tags and the input.
- focus: The input has the focus: the frame has its edge and ring in ring.
- suggesting: Suggestions open under the frame.
- hover: The pointer is over a suggestion and marks it, as the arrows do: marked's paint.
- marked: A suggestion that the arrow keys or the pointer mark. It is on accent in accent-foreground, as every list of choices highlights, and Enter takes it.
- refused: A tag that is in already or past max: the field does not add it, and shows the issue.
- disabled: Turned off.

## Keyboard

- Enter (the input has focus): Adds what is typed, or the marked suggestion. Not while an input method composes.
- , (the input has focus): Adds what is typed. Not while an input method composes. Text pasted with commas adds each part before the last comma in one change. Each part is checked against the ones before it.
- Backspace (the input is empty): Removes the last tag.
- ArrowDown, ArrowUp (suggestions are open): Marks the next or the previous suggestion, and stops at the first and the last, as every list of choices does. With none marked, ArrowUp marks the last.
- Home, End (suggestions are open): Marks the first or the last suggestion.
- Escape (suggestions are open): Clears what is typed and closes the suggestions.

## Words

- `remove` (`tagsField.remove`): "Remove {tag}"
- `duplicate` (`tagsField.duplicate`): "{tag} is in already"
- `full` (`tagsField.full`): "{'one': 'Up to 1 tag', 'other': 'Up to {count} tags'}"
- `suggestions` (`tagsField.suggestions`): "Suggestions"

## In sokkel-ui

`TagsField.tsx`: the suggestions have `POPUP` (`lib/popup`) on `z-popover`. Each row is `min-h-(--density-control)`, with `bg-accent text-accent-foreground` while marked, and the pointer marks the row that it is over. `markAfter` in `TagsField.shared.ts` stops the arrows at the ends and handles Home and End.

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-tui, as of e14b359: built. The field frame wraps its chips and input onto more rows. The suggestions are
  in a box under it.
- sokkel-gpui, as of e224d77: built.
