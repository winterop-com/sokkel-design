# Issue count

The issues of a form as one control beside its verb. It shows a figure for each kind, on the tint of the worst kind. The errors, which stop the submit, are in the critical ink, and the warnings are in the warning ink. A press opens the issues at the control, and each issue names its field. When the reader selects an issue, the focus goes to that field and its mark opens.

If the count is zero, nothing is drawn. A dialog takes the control in its count slot, beside its verbs. The structured spec is [`issue-count.json`](issue-count.json).

Sources: sokkel-ui `packages/core/src/components/IssueMark.tsx (IssueCount, ISSUE_COUNT_WORDS)`, `packages/core/src/components/ui/popover.tsx`, `packages/core/src/components/ui/popover-engine.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| face | The control: control-sm tall, with a 1px edge and a faint wash in the tone of the worst issue. It is rounded by radius-control, with text.xs at 450 in tabular figures. If there is a list to open, it is a button. If not, it is a status. Its name gives every count in words (words.errors, words.warnings), joined by a comma. |
| figure | The count of one kind after its mark (a circled alert for errors, a triangle for warnings). The mark is 14 square, with a gap of 4. The figure is padded 8 across, in the ink of its kind. The figure of the warnings follows the figure of the errors, behind a rule in its ink at 25 percent. |
| list | The popup above the face, at its start. The issues stand one below the other, 4 apart, padded 6. It is layout.listWidth wide at most. |
| entry | One issue, as a button. It has its mark (16, 2 down). At 8 after the mark, the label of the field in text.xs and muted-foreground is over the words of the issue in text.sm. When the reader selects it, the list closes, the focus goes to the field, and the mark of the field opens. |

## Options

- `critical`: The number of issues that stop the submit.
- `warning` (`0` by default): The number of warnings.
- `list`: The issues, each { label, issue, onGo, target? }: the label of the field, its issue, and how to go to it. If the list is empty, the face is a status with nothing to open.
- `defaultOpen` (`false` by default): The list is open at the start.

## Sizes

- face: height `density.control-sm`, radius `radius-control`, phoneMinHeight `spacing-finger`. Below md, it is a finger tall when it opens a list.
- figure: padX `8`, gap `4`
- list: padX `6`, padY `6`, gap `4`
- entry: padX `8`, padY `6`, gap `8`
- layout.listWidth: `352`. min(352, window - 32): the width is 352, or less if the window is narrower than 384 (`w-[min(22rem,calc(100vw-2rem))]`).

## States and tokens

- rest: There is at least one error: the critical tone.
- warning: There are warnings only: the warning tone.
- hover: The pointer is over the face, or over an entry.
- focus: The face has keyboard focus. It shows the focus outline in ring, focus-ring-width wide, focus-ring-offset outside it. An entry with keyboard focus shows its wash. (sokkel-ui: `focus-visible:outline-focus outline-offset-focus outline-ring` on the face, `IssueMark.tsx`.)
- open: The list is open. The face has the same wash as when the pointer is over it.
- face at rest: ground `critical/8`, edge `critical/40`, radius `radius-control`, text `text.xs`, weight `450`.
- face at hover: ground `critical/12`.
- face at open: ground `critical/12`.
- face at focus: ring `{"color": "ring", "width": "focus-ring-width", "offset": "focus-ring-offset"}`.
- face at warning: ground `warning/8`, edge `warning/45`.
- face at warning+hover: ground `warning/12`.
- face at warning+open: ground `warning/12`.
- figure at rest: ink `critical-ink`.
- figure at warning: ink `warning-ink`.
- entry at rest: radius `radius-md`.
- entry at hover: ground `hover`.
- entry at focus: ground `hover`.

## Keyboard

- Tab: Moves to the face when it opens a list.
- Enter, Space (the face has focus): Opens the list. Its first issue gets the focus.
- Enter, Space (an entry has focus): Goes to the field of the issue and opens its mark. The list closes.
- Escape (the list is open): Closes the list. The face gets the focus again.

## Words

- `errors` {count} error / {count} errors (`issueCount.errors`)
- `warnings` {count} warning / {count} warnings (`issueCount.warnings`)

## Where each renderer stands

- sokkel-egui: As of fc9d27e, it draws no count without a list. The count is the length of the list,
  and there are no critical or warning options. Thus it cannot show a count that has nothing to
  open.
  - It has no warnings tone and no rule. The accessible name is English in code and does not give
    the counts together.
  - It has no focus ring and no keys (focus to the first issue, the arrows, Escape back).
  - The entries are a fixed 40 tall and are not cut. The list is a fixed 352 wide, not
    layout.listWidth. The paints of the face match.
- sokkel-tui, as of f137bfe: built. It follows proposal c11. The upright line of the box is between
  the figures, in the edge of the face. The reason is that the warnings' 25 percent rule has no
  paint. The list is a box on popover above the face.
- sokkel-gpui, as of e224d77: built.
