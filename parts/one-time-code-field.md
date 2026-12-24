# One-time code field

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
| input | One input under the places, which takes the typing, the paste and the phone's offered code; where the platform lets a renderer ask, `autocomplete` one-time-code and `inputmode` numeric for digits (sokkel-egui's proposal f13). A paste goes in at the caret, cut to the places, with its separators left out (any space, the hyphen, the dashes U+2010 to U+2015 and the minus sign), so a code written 123 456 or 123-456 fills the places: taken whole when every character left is one the places take, refused whole otherwise. |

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

## In cells

A place is a one-row control `density.control` square: 32 px is 4 columns, one of them the edge it
shares with the next, so a place is its character centered in 3 columns and a group of n places is
4n + 1 columns: `edge-start`, the places with the box's `down` between them, `edge-end` (`[ 4 | 8 |
1 ]` in ASCII). Groups stand a column apart with the `minus` separator between them; the row wraps
between groups, each kept whole. The active place draws its two edges in `ring` (`critical` while
invalid) over the edges it shares; its 3 px ring at half strength is a blend no cell draws, and
without color it is in reverse video. The caret is the terminal's cursor in the empty active place.
A character the places do not take is not typed, and a paste is taken whole when they take every
character in it, its separators left out as the input's row says, else refused. The issues below are lines under the places; with `mark` the issue
mark is a stop after the input. `reason` draws its words under the label in `muted-foreground`, the
field staying a stop that says them in the status line. `autoFocus` is the app's, which holds the
focus in a terminal. Whether the caret may stay at the code's end, where the web's moves between the
places, is open (sokkel-tui's proposal c68).

## Where each renderer stands

- sokkel-ui: built (preview), with input-otp's one input under the places.
- sokkel-egui, as of 0b26f25: built. OneTimeCodeField: the field's label, hint, description, help
  and the required star, or with required_mark the word after the label, over the places,
  density.control square in the code face at text.base, a group's places sharing their edges with
  its ends rounded by radius-control, groups 8 apart with a dash between, the row wrapping between
  groups; the active place in ring with a 3 ring at 50 percent and a blinking caret while it is
  empty; length, groups and characters, a character not taken not typed; one focus stop reading the
  typing, an IME's commit and a paste into the places, its caret kept at the code's end, Backspace
  taking the last; a paste taken whole when each of its characters is, its separators left out (any
  space, the hyphen, the dashes U+2010 to U+2015 and the minus sign, code_from_paste), and refused
  otherwise; complete answers onComplete; error and issues said under the places, or behind the mark
  (issues_marked), every place edged critical while a critical issue stands; reason shutting it,
  saying why on hover, focus and a tap and as its description; enabled and auto_focus. No
  one-time-code hint or number pad is asked of the platform (proposal f13).
- sokkel-tui, as of f6995f7: built. As its cells note reads it (c68): a place its character centered
  in 3 columns, a group 4n + 1 columns with the places' shared edges, the minus between groups,
  wrapping between them; the active place's edges in ring (critical while invalid), reverse video
  without color, the terminal's cursor in it; the caret kept at the code's end, a character the
  places do not take not typed, a paste taken whole with its separators left out (any space, the
  hyphen, the dashes U+2010 to U+2015 and the minus sign, code_from_paste), or refused; the issues
  as lines below or behind the mark; reason under the label. autoFocus is the app's.
- sokkel-gpui, as of 07075b4: partial. The reason as a description: the tooltip shows the reason,
  but the keyboard stop around the field has neither a role nor a name, so a screen reader that
  lands on it hears neither the label nor the reason. The caret stays after the last character: a
  character typed fills the next place, and Backspace takes the last one away.
