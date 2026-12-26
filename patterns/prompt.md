# Prompt

A dialog that asks for one value: a name for a new project, a token for a service. It is
[`parts/dialog`](../parts/dialog.md) at its narrowest with one field in its body, and Cancel and Submit.
The field is [`parts/text-field`](../parts/text-field.md), or
[`parts/secret-field`](../parts/secret-field.md) for a secret. This pattern gives how the two are put
together and what the prompt does between them; their looks are in their own specs. The structured spec is
[`prompt.json`](prompt.json).

Sources: sokkel-ui `PromptDialog.tsx` (`PromptDialog`, `PromptDialogProps`, `PromptDialogWords`,
`PROMPT_DIALOG_WORDS`), on `DialogShell.tsx`, `TextField.tsx`, `SecretField.tsx` and `ProblemLine`
(`ProseText.tsx`). Stories: `Patterns/Prompt dialog` (Open, Secret, Validation, Busy, Failed).

## Anatomy

| Piece | What it is |
|---|---|
| dialog | parts/dialog at `sm` (384) and phone `fit`: a box with the size of its content at every width, as a ConfirmDialog is |
| title | What is asked (the app's) |
| description | One optional line under the title that tells what the value is for |
| field | The body's one field: parts/text-field, or parts/secret-field with `secret`. Opening focuses it |
| status | parts/dialog's status slot: a problem line with the reason that the value was not taken |
| cancel | parts/dialog's Cancel, `words.cancel`; Stop waiting after a busy submit has run busy-release |
| submit | The dialog's confirm, `words.submit`, and `words.submitting` with its spinner while busy |

## Options

`open`, `title`, `description`, the field's `label`, `hint`, `help` and `placeholder`, `defaultValue`
(what each opening starts from), `secret` (off), `mono` (off), `allowEmpty` (off), `destructive`
(off; Submit has the destructive look, for a removal), `validate` (the value's issue, or nothing),
`onSubmit` (takes the value; the dialog is busy during its work and shows its failure), `busy` and
`error` (the same states, held from outside), `words`.

## Behavior

- Every opening starts over: the field has `defaultValue`, and no issue or failure is shown.
- Submit is disabled while the field is empty (its reason is `words.empty`) unless `allowEmpty`. It is
  also disabled while `validate` refuses the value (its reason is the issue). The issue is the field's,
  drawn as parts/text-field draws a critical issue. It shows after something is typed or Submit is
  pressed.
- Enter in the field submits, as a press on Submit does. On a disabled Submit, it shows the issue.
- If the value is taken at once, the dialog closes. While the work runs, the dialog is busy as
  parts/dialog's busy confirm is. Submit has its spinner and shows `words.submitting`, and the field is
  read only. Cancel, Escape and the backdrop wait until busy-release.
- When the value is not taken, the dialog stays open and keeps the value. The status slot shows why: the
  failure's own message, or `words.failed`. Submit tries again.

## Keyboard

- Enter submits while the field has focus and Submit is neither disabled nor busy.
- Escape closes the dialog and takes no value, as parts/dialog's does.
- Tab moves through the field (and a secret's reveal), Cancel and Submit, and stays inside the dialog.

## Words

`submit` Submit, `submitting` Submitting, `cancel` Cancel, `empty` Fill in the field first., `failed`
Could not submit. Try again. An app names Submit for what it does (Create, Save) through its words.

## In cells

This is parts/dialog's cells at `sm`, 46 columns, with the field's one row (and its label row) as the
body. While a failure is shown, the status slot is one row over the footer.

## Where sokkel-egui and sokkel-tui differ today

- sokkel-egui, as of cb26531: built. SecretField and PromptDialog are drawn from the pattern. The input gets
  the focus when the prompt opens, and the value is new each time. Enter submits. It has the disabled Submit,
  busy with Stop waiting, and a failure in the status slot.
- sokkel-tui, as of e4527df: built. Rest, empty, invalid, busy and failed are as specified, with the five
  words and the keys. It has a box with the size of its content at every width, paste and the pointer. A
  secret is parts/secret-field, masked, and read only while busy. Its Show and Hide reveal is a stop of
  its own after the input. Enter or Space on the reveal turns it, and Enter in the input submits.

## Where sokkel-gpui differs today

As of 9faeada: built.

- It is `PromptDialog`, drawn while open. The app gives `busy` and `failed` itself.
