# Tags field

Several short values typed into one field, each a chip: Enter or a comma adds one, Backspace in an empty input takes the last off, and suggestions are offered as the viewer types. The structured spec is [`tags-field.json`](tags-field.json).

Sources: sokkel-ui `packages/core/src/components/TagsField.tsx`, `packages/core/src/components/Chip.tsx`, `packages/core/src/components/Field.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A field (parts' Field: label, hint, description, help, issue mark) around the frame. |
| frame | At least the control's height, wrapping, 4 apart, padded 6 across and 4 down, on field, edged in input, rounded by radius-control: the chips, then the input taking the rest of the line, never narrower than 96. Focused, edged and ringed 1 in ring; with an issue, edged in critical at 80 percent. |
| chip | Each tag as parts/chip with its remove button, named by remove. |
| input | 24 tall, padded 4 across, at text.sm, no frame of its own; the placeholder only while there are no tags. |
| suggestions | While the text matches suggestions not in already: a list under the frame, 4 below it, of up to six, on the popup layer (layer-popover), wearing every popup's look (popover ground, radius-surface, a 1px border-strong edge, elevation-pop) and padded 4. |
| option | A suggestion in the list, a row as every list of choices draws it: density.control tall and a finger tall below 768, padded 6 across and 2 down, at text.body, rounded by radius-md; marked by the arrows or the pointer, on accent in accent-foreground. |

## Options

- `value`: The tags.
- `onValueChange`: Called with the tags after each one added or removed.
- `suggestions`: Tags offered as the viewer types.
- `max`: The most tags it takes.
- `normalize`: Turns what is typed into a tag; trimmed by default.
- `disabled`: Turns it off: no input and no remove buttons.

- `reason`: Why it cannot be used now, in the app's words: the field is shut as disabled, yet stays in the tab order as one group named by its label, and says the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.

## Sizes

- frame: padX `6`, padY `4`, gap `4`, radius `radius-control`. 
- input: height `24`, text `text.sm`. 
- option: height `density.control`, padX `6`, padY `2`, text `text.body`, radius `radius-md`, phoneMinHeight `spacing-finger`. A row of a select's list, a menu's or the combobox's.

## States

- rest: The tags and the input.
- focus: The input focused: the frame edged and ringed in ring.
- suggesting: Suggestions open under the frame.
- hover: The pointer over a suggestion marks it, as the arrows do: marked's paint.
- marked: A suggestion marked by the arrow keys or the pointer: on accent in accent-foreground, as every list of choices highlights, and taken by Enter.
- refused: A tag in already or past max: not added, the issue said.
- disabled: Turned off.

## Keyboard

- Enter (the input has focus): Adds what is typed, or the marked suggestion. Not while an input method composes.
- , (the input has focus): Adds what is typed. Not while an input method composes. Text pasted with commas adds each part before the last comma in one change, each checked against the ones before it.
- Backspace (the input is empty): Takes the last tag off.
- ArrowDown, ArrowUp (suggestions are open): Marks the next or the previous suggestion, stopping at the first and the last, as every list of choices does; ArrowUp with none marked marks the last.
- Home, End (suggestions are open): Marks the first or the last suggestion.
- Escape (suggestions are open): Clears what is typed, closing the suggestions.

## Words

- `remove` (`tagsField.remove`): "Remove {tag}"
- `duplicate` (`tagsField.duplicate`): "{tag} is in already"
- `full` (`tagsField.full`): "{'one': 'Up to 1 tag', 'other': 'Up to {count} tags'}"
- `suggestions` (`tagsField.suggestions`): "Suggestions"

## In sokkel-ui

`TagsField.tsx`: the suggestions wear `POPUP` (`lib/popup`) on `z-popover`; each row is `min-h-(--density-control)` with `bg-accent text-accent-foreground` while marked, the pointer marking the row it is over; `markAfter` in `TagsField.shared.ts` stops the arrows at the ends and takes Home and End.

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-gpui, as of 07075b4: partial. A shut field's name and reason: the tooltip shows the reason,
  but the keyboard stop around the field has neither a role nor a name, so a screen reader that
  lands on it hears neither the label nor the reason.
