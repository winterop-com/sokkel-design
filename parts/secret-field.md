# Secret field

A secret that a form sets but never reads back, such as a connection's token or password. If no secret is
set, it is a masked input with Show, which reveals the typed text.

If a secret is already set (`sealed`), the field shows this, masked. It also shows when the secret was set,
if `setAt` is given. It does not change the secret unless the reader presses Replace. Replace opens an
empty input for the new secret. Cancel or Escape seals the field again and drops the typed text.

The value is the new secret, or none. Thus a form can tell an unchanged secret from a new one, and leaves
an unchanged secret out of what it sends. The label, help and issue mark are
[parts/text-field](text-field.md)'s, so the form never changes height (principle 12). The structured spec
is [`secret-field.json`](secret-field.json).

Sources: sokkel-ui `packages/core/src/components/SecretField.tsx` (`SecretField`,
`SecretFieldProps`, `SecretFieldWords`, `SECRET_FIELD_WORDS`), `entry.tsx` (`FRAME_BUTTON`),
`Field.tsx`, `RelativeTime.tsx`, `ui/input.tsx`, `ui/button.tsx` and `lib/issue-edge.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| field | parts/text-field's frame: label, hint, required mark, description, help, issue mark |
| control | The frame: `density.control` tall, 10 at the start and 4 at the end, `radius-control`, on `field` with an `input` edge; its pieces 4 apart |
| input | Open: the typed secret. The browser masks it until it is revealed. Spell checking is off, `autoComplete` is `new-password` unless given, and the text is in the code face unless `mono={false}` |
| reveal | Open and changeable: a control-xs square frame button. It is an eye named `words.show`, or a crossed eye named `words.hide` while the secret shows; a toggle (`aria-pressed`) |
| cancel | A sealed field open for a new secret: parts/button's ghost at xs, `words.cancel` |
| sealedMark | Sealed: a 14 key in `muted-foreground` |
| dots | Sealed: eight dots in the code face, widely tracked, `muted-foreground`; never the secret |
| setNote | Sealed: `words.set`, or `words.setWhen` with `setAt` written relative to `now`, `text.xs` `muted-foreground`, cut with an ellipsis |
| replace | Sealed and changeable: parts/button's ghost at xs, `words.replace`. It is named `words.replaceLabel(label)` and described by the set note, and the label points at it |

## Options

`value` with `onValueChange` (the new secret, or undefined for none; an emptied input is none), `sealed`
(off), `setAt` and `now`, `defaultReplacing` (off), `placeholder`, `autoComplete`, `mono` (on), `bare` (the
control alone, for a form that draws its own label), and parts/text-field's `label`, `hint`, `description`,
`help`, `required`, `requiredMark`, `error`, `issues`, `issueOpen`, `readOnly`, `disabled`.

`autoComplete` is `new-password` by default. Use `current-password` for a box that asks for a secret that
the reader already has. A renderer asks for it where the platform makes this possible, as for
parts/one-time-code-field's input.

A read-only or disabled field has no reveal, no Cancel and no Replace. `SchemaForm` draws a `writeOnly`
property with this field. The field is sealed where `useSchemaForm`'s `sealed` says that a secret is set.

- `reason`: Why it cannot be used now, in the app's words. The field is disabled, but stays in the tab order as one group named by its label. It shows the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues show. With mark, the issue mark is at the control's end with its popover, so a form never changes height. With below, each issue is a line under the control, for a narrow place where the mark has no room. Its icon and text are in the tone's ink (critical-ink, warning-ink) at text.help, with its detail and actions after it.

## States and tokens

| State | Paint |
|---|---|
| rest | `field` ground, `input` edge, the page's ink |
| focus (any) | Focus anywhere in an open frame: `ring` edge and a 1px `ring` ring. A sealed frame draws no ring; Replace shows its own focus |
| frame button | The reveal: `muted-foreground`; hover on `hover` in `foreground`; keyboard focus is the focus outline in `ring`, `focus-ring-width` wide, drawn `focus-ring-offset` inside the button (`outline-offset-focus-inset` on `FRAME_BUTTON`, `entry.shared.ts`) |
| Replace, Cancel | parts/button's ghost: hover on `hover` in `foreground`, the focus outline in `ring` |
| sealed | The frame on `muted/40`, the key, the dots and the set note in `muted-foreground` |
| replacing | The empty input, the reveal and Cancel; focus moves into the input |
| shown | The secret as text; the reveal is named `words.hide` and is pressed |
| disabled | `input/50` ground at `disabled-opacity`, no buttons, cursor not-allowed |
| invalid | `critical/80` edge; with focus the invalid ring (`invalid-ring`, `invalid-ring-width`) round the frame |
| warning | `warning/80` edge; with focus a 1px `warning/25` ring |

The frame draws the issue's edge and ring itself (`ISSUE_WITHIN_EDGE`), in a field or bare, as the
other typed fields do (parts/date-field).

## Keyboard

- Tab reaches the input, the reveal, Cancel while a sealed field is open, then the issue mark. The one
  stop of a sealed field is Replace.
- Enter or Space on the reveal shows the secret, or masks it again.
- Enter or Space on Replace opens the field for a new secret and moves focus into the input.
- Escape in a sealed field's input, or Cancel, seals the field again. The typed text is dropped, the value
  is none, the secret is masked, and focus moves to Replace.

## Words

parts/text-field's words, then `set` Set, `setWhen` Set {when} (`secretField.setWhen`), `replace` Replace,
`replaceLabel` Replace {label} (`secretField.replaceLabel`), `cancel` Cancel, `show` Show, `hide` Hide.

- **setWhen:** `when` is the relative time, a node, which the message puts in its place.
- **replaceLabel:** A label that starts with a capitalized word is put in lower case there, as in the middle
  of a sentence: "Replace password". "API token" does not change: "Replace API token".

## In cells

The control is one row with parts/text-field's edge glyphs. Each typed character is one `mask`
glyph, one cell each, while hidden. The value is never on screen until it is revealed. A paste goes in at
the cursor. A terminal leaves out its control characters and newlines, as parts/text-field's
one-line input does.

The reveal is the `eye` icon (Show) or `eye-off` (Hide), one column at the control's end. It is a stop of
its own, and Enter or Space toggles it. The status line shows its word while it has focus.

Sealed, the row is `key-round`, eight `mask` glyphs and the set words, cut with `ellipsis`. Then comes
Replace as a one-row ghost button. Cancel is a one-row ghost button too.

## Where sokkel-egui and sokkel-tui differ today

- sokkel-egui, as of ff63c38: built. SecretField is over Field.
  - The open field is masked while the reader types, in the code face by default (mono). The reveal after
    the input shows words.show or words.hide.
  - A press anywhere in the frame, except on a button, puts the focus in the input.
  - The sealed field has the key, eight dots and Set, or Set {when}. The time is set_at, already in words,
    or set_at_time, written relative to now (the clock when not given). Replace is named replaceLabel, with
    the label as in the middle of a sentence (Replace password, Replace API token).
  - Cancel and Escape seal the field again: the typed secret is dropped and the focus is on Replace. Tab
    reaches the input, the reveal, then Cancel.
  - The frame has the ring edge and ring while the focus is anywhere in it.
  - It has required with the star or the word, hint, description, help and error. Its issues have their
    details and actions, in the worst tone's edge, with the issue mark or the issues below. The app can
    keep issue_open.
  - It has read_only, enabled, reason, bare and focus. It does not ask the platform for autoComplete,
    because egui's input asks only for a text or a password keyboard.
- sokkel-tui, as of 248f24e: built. It follows its cells note: the mask, the reveal, and sealed with
  Replace and Cancel. Replace is a column before the control's end. setWhen is Set {when} with the app's
  relative time in its place (c12).

## Where sokkel-gpui differs today

As of e224d77: built.

- The exact moment when it was set is the tooltip of the whole sentence. The reason is that the time in
  it is not an element of its own.
