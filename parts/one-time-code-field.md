# One-time code field

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A short code typed into its places, such as the one-time code a sign-in sends: a field with
[text-field](text-field.md)'s label, hint, description, help and issues, holding a row of places, one
character each, read from one input. It takes digits only by default, with the number keyboard on a
phone, and says `autocomplete="one-time-code"`, so a phone offers the code from a message; a code
pasted whole fills every place. The app's refusal (`error`) edges every place and is said under them.
The structured spec is [`one-time-code-field.json`](one-time-code-field.json).

Sources: sokkel-ui `packages/core/src/components/OneTimeCodeField.tsx`, `OneTimeCodeField.shared.ts`,
`ui/input-otp.tsx`, `Field.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| field | text-field's field: the label with its hint and required mark, the description, the help and the issues, said under the places by default. |
| places | One square box a character, `density.control` on a side, in groups 8 apart; a group's boxes share their edges, its first and last rounded by `radius-control`. The character in the code face at `text.base`, centered. The row wraps where the field is narrower. |
| active | The place the next character goes into while the input has focus: its edge in `ring` with a 3 ring in `ring` at 50 percent, over its neighbours, and a blinking caret while it is empty. |
| separator | Between groups: a dash, 16, in the field's ink. |
| input | One input under the places, which takes the typing, the paste and the phone's offered code. |

## Options

- `value`, `defaultValue`, `onValueChange`: the code typed so far; `onComplete` hears it once every place is filled.
- `length` (6) and `groups` (`[3, 3]`: two groups of three with a dash between; groups that do not add up are one group).
- `characters` (`digits`, `alphanumeric`): what a place takes.
- text-field's `label`, `hint`, `description`, `help`, `required`, `requiredMark`, `error` and `issues`;
  `issuePlacement` (`below`, the default, or `mark`).
- `reason`: shut, saying why on hover, focus and a tap; `disabled`, `autoFocus`.

## Sizes

- place: `density.control` square, `text.base`, `radius-control` at a group's ends.
- row: 8 between groups and around a separator; the separator's dash 16.

## States

- rest; active (the next place, while focused); invalid (every place edged in `critical/80`, the active one in `critical` with `invalid-ring`); disabled (faded).

## Keyboard

- Tab: focuses the code's one input, then the issue mark when the issues are behind one.

## Words

text-field's words under their message ids: `field.required`, `issue.issueCritical`,
`issue.issueWarning`, `issueCount.errors`, `issueCount.warnings`.

## Where each renderer stands

- sokkel-ui: built (preview), with input-otp's one input under the places.
- sokkel-egui, sokkel-tui: not built yet.
