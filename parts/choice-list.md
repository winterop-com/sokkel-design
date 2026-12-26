# Choice list

The reader selects one of a few choices. Each choice is a row with its radio, its name and a line that tells what the choice means. The whole row can be pressed, and the chosen row is filled. Thus the choice is easy to see, where a bare radio is easy to miss. The structured spec is [`choice-list.json`](choice-list.json).

Sources: sokkel-ui `packages/core/src/components/ChoiceList.tsx`, `packages/core/src/components/ui/radio-group.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| list | The rows, one under the other, 2 apart. The list is a radio group. |
| row | One choice. The whole row can be pressed: the radio, then the label over the description. It is padded 10 across and 8 down, with 12 between the radio and the words, and is rounded by radius-control. The chosen row is filled. |
| radio | The choice's radio, 16 square and round, with an edge in input. While it is chosen, it is filled in primary with a dot in primary-foreground. With a description, it is at the top, 2 down, level with the first line of the label. |
| label | The choice's name, text.sm at 450 where it is words. A richer row (a person, a sample of a theme) is as the app draws it. |
| description | A line under the label that tells what the choice means, text.xs in muted-foreground. |
| aside | With a choice's aside: a value at the end of the row, 12 after the words, in tabular figures and muted-foreground. It is level with the label (at the top with a description) and never shrinks. Thus prices (parts/money, with was for a lowered one) or counts line up down the list. |

## Options

- `options`: The choices, in order: { value, label, description?, aside? }.
- `value`: The chosen value.
- `onValueChange`: Called with the value that the reader chooses.
- `label`: The accessible name of the list, for use where no visible heading names it.
- `readOnly`: The choice is shown and cannot be changed, for example while its form is sent. A press, the arrows and Space do not change it. The focus still moves through the rows. The list tells assistive technology that it is read only (`aria-readonly` on the radio group).

## Sizes

- list: gap `2`
- row: padX `10`, padY `8`, gap `12`, radius `radius-control`
- radio: height `16`, width `16`

## States and tokens

- rest: A choice that is not chosen.
- hover: The pointer is over a row that is not chosen.
- chosen: The chosen row. It is filled in secondary, and its radio is filled in primary.
- focus: Keyboard focus is on the chosen radio, or on the first radio if none is chosen. The focus outline is around the radio.
- readOnly: The choice cannot change, and the chosen row stays filled. A row shows no hover fill and no pointer, because nothing in it can be pressed. The state has no other look of its own. The rows can still get the focus.
- row at rest: radius `radius-control`, text `text.sm`.
- row at hover: ground `hover`.
- row at chosen: ground `secondary`.
- radio at rest: edge `input`, dark `{"ground": "input/30"}`.
- radio at chosen: ground `primary`, edge `primary`, ink `primary-foreground`.
- radio at focus: ring `{"color": "ring", "width": "focus-ring-width", "offset": "focus-ring-offset"}`.
- label at rest: text `text.sm`, weight `450`.
- description at rest: ink `muted-foreground`, text `text.xs`.
- aside at rest: ink `muted-foreground`.

## Keyboard

- Tab: Reaches the list at the chosen choice, or at the first choice if none is chosen. Tab again leaves the list.
- ArrowDown, ArrowRight (a choice has focus): Moves to the next choice and chooses it. After the last choice, it goes to the first. With `readOnly` it moves and chooses nothing.
- ArrowUp, ArrowLeft (a choice has focus): Moves to the choice before and chooses it. Before the first choice, it goes to the last. With `readOnly` it moves and chooses nothing.
- Space (a choice has focus): Chooses the choice that has the focus, unless `readOnly`.

## Words

None: the app gives every word.

## Where each renderer stands

- sokkel-ui only: `labelledBy` names the list by the id of a visible heading (`aria-labelledby`), for use where `label` is not given.
- sokkel-ui only: `readOnly` is the `readOnly` of Base UI's `RadioGroup`. It sets `aria-readonly` and `data-readonly` on the group. A press, the arrows and Space then choose nothing.

- sokkel-egui: As of fc9d27e: Each row is a Tab stop of its own (no roving focus, no arrows), and Enter also chooses. There is no dark input/30 ground. The radio is centered on a wrapped label, not level with its first line. To assistive technology, the list is not a radio group. Paints and sizes match.
- sokkel-tui, as of f137bfe: built. As proposal c11 reads it: the list is one stop, and the arrows
  choose. A chosen radio is status-dot and a radio that is not chosen is grid-dot, because glyphs.json
  has no radio.
- sokkel-gpui, as of e224d77: built.
