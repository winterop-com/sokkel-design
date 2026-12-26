# One-time code field

A short code typed into its places, such as the one-time code that a sign-in sends. It is a field
with [text-field](text-field.md)'s label, hint, description, help and issues. It has a row of
places, one character each, read from one input. By default it takes digits only, with the number
keyboard on a phone.

It sets `autocomplete="one-time-code"`, so a phone offers the code from a message. A code pasted
whole fills every place. If the app refuses the code (`error`), every place has an edge that shows
it, and the message is under the places. The structured spec is
[`one-time-code-field.json`](one-time-code-field.json).

Sources: sokkel-ui `packages/core/src/components/OneTimeCodeField.tsx`, `OneTimeCodeField.shared.ts`,
`ui/input-otp.tsx`, `Field.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| field | text-field's field: the label with its hint and required mark, the description, the help and the issues. By default, the issues are shown under the places. |
| places | One square box for each character, `density.control` on a side, in groups 8 apart. A group's boxes share their edges, and its first and last are rounded by `radius-control`. The character is in the code face at `text.base`, centered. The row wraps where the field is narrower. |
| active | The place that the next character goes into while the input has focus. Its edge is in `ring` with a 3 ring in `ring` at 50 percent, over its neighbors. It has a blinking caret while it is empty. |
| separator | Between groups: a dash, 16, in the field's ink. |
| input | One input under the places, which takes the typing, the paste and the code that the phone offers. Where the platform lets a renderer ask, it has `autocomplete` one-time-code, and `inputmode` numeric for digits (sokkel-egui's proposal f13). A paste goes in at the caret, cut to the places, with its separators left out. The separators are any space, the hyphen, the dashes U+2010 to U+2015 and the minus sign. Thus a code written 123 456 or 123-456 fills the places. If the places take every character that is left, the paste is taken whole; otherwise it is refused whole. |

## Options

- `value`, `defaultValue`, `onValueChange`: the code typed so far. `onComplete` gets it when every place is filled.
- `length` (6) and `groups` (`[3, 3]`: two groups of three with a dash between). Groups that do not add up are one group.
- `characters` (`digits`, `alphanumeric`): what a place takes.
- text-field's `label`, `hint`, `description`, `help`, `required`, `requiredMark`, `error` and
  `issues`; `issuePlacement` (`below`, the default, or `mark`).
- `reason`: the field is shut, and shows why on hover, focus and a tap; `disabled`, `autoFocus`.

## Sizes

- place: `density.control` square, `text.base`, `radius-control` at a group's ends.
- row: 8 between groups and around a separator; the separator's dash 16.

## States

- rest; active (the next place, while focused); invalid (every place with its edge in `critical/80`, the active one in `critical` with `invalid-ring`); disabled (faded).

## Keyboard

- Tab: focuses the code's one input, then the issue mark when the issues are behind one.

## Words

text-field's words under their message ids: `field.required`, `issue.issueCritical`,
`issue.issueWarning`, `issueCount.errors`, `issueCount.warnings`.

## In cells

A place is a one-row control, `density.control` square. Its 32 px are 4 columns, and one of them is
the edge that it shares with the next place. Thus a place is its character centered in 3 columns,
and a group of n places is 4n + 1 columns. The group is `edge-start`, the places with the box's
`down` between them, and `edge-end` (`[ 4 | 8 | 1 ]` in ASCII). Groups are one column apart with the
`minus` separator between them. The row wraps between groups, and each group stays whole.

The active place draws its two edges in `ring` (`critical` while invalid) over the edges that it
shares. Its 3 px ring at half strength is a blend that no cell draws. Without color, the place is in
reverse video. The caret is the terminal's cursor in the empty active place.

A character that the places do not take is not typed. A paste is taken whole when the places take
every character in it, else it is refused. Its separators are left out, as in the input's row above.
With `below`, the issues are lines under the places. With `mark`, the issue mark is a stop after the
input.

`reason` draws its words under the label in `muted-foreground`. The field is still a stop, and the
status line shows the words there. `autoFocus` is the app's, because the app keeps the focus in a
terminal. On the web, the caret moves between the places. Whether it may stay at the code's end here
is open (sokkel-tui's proposal c68).

## Where each renderer stands

- sokkel-ui: built (preview), with input-otp's one input under the places.
- sokkel-egui, as of 0b26f25: built. OneTimeCodeField has the field's label, hint, description and
  help over the places. It has the required star, or with required_mark the word after the label.
  - The places are density.control square in the code face at text.base. A group's places share
    their edges, and its ends are rounded by radius-control. Groups are 8 apart with a dash between,
    and the row wraps between groups.
  - The active place is in ring with a 3 ring at 50 percent, and has a blinking caret while it is
    empty.
  - It has length, groups and characters, and a character that is not taken is not typed.
  - One focus stop reads the typing, an IME's commit and a paste into the places. Its caret stays at
    the code's end, and Backspace removes the last character.
  - A paste is taken whole when each of its characters is taken, and refused otherwise. Its
    separators are left out: any space, the hyphen, the dashes U+2010 to U+2015 and the minus sign
    (code_from_paste).
  - complete answers onComplete.
  - error and issues show under the places, or behind the mark (issues_marked), and every place has
    a critical edge while a critical issue exists.
  - reason shuts the field, and shows why on hover, focus and a tap and as its description.
  - It also has enabled and auto_focus. It asks the platform for no one-time-code hint or number pad
    (proposal f13).
- sokkel-tui, as of f6995f7: built.
  - As its cells note reads it (c68), a place is its character centered in 3 columns. A group is
    4n + 1 columns with the places' shared edges, the minus is between groups, and the row wraps
    between them.
  - The active place's edges are in ring (critical while invalid), in reverse video without color,
    with the terminal's cursor in it. The caret stays at the code's end, and a character that the
    places do not take is not typed.
  - A paste is taken whole or refused. Its separators are left out: any space, the hyphen, the
    dashes U+2010 to U+2015 and the minus sign (code_from_paste).
  - The issues are lines below or are behind the mark, and reason is under the label.
  - autoFocus is the app's.
- sokkel-gpui, as of e224d77: built. The arrows, Home and End move the caret from place to place,
  and typing replaces the character there. Shift with an arrow chooses no run of them. A whole code
  pasted over a whole one is a new code.
