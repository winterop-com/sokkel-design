# Number field

A field for a number that a person types. The number is written in one format, with its unit before or after it. The arrow keys or a stepper step it, and with scrub, a drag on its label changes it. The sizes are xs, sm and md. The structured spec is [`number-field.json`](number-field.json).

Sources: sokkel-ui `packages/core/src/components/NumberField.tsx`, `packages/core/src/components/NumberField.shared.ts`, `packages/core/src/components/entry.tsx`, `packages/core/src/components/entry.shared.ts`, `packages/core/src/lib/numbers.ts`, `packages/core/src/hooks/use-scrub.ts`, `packages/core/src/hooks/use-scrub.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| field | parts/text-field's frame around the control. It has the label with its hint and required mark, and the description. The help and the fallback are under the control, and the issue mark has its popover. Drawn bare, it is the control alone, named by the label. |
| label | The field's label. With scrub, it is the scrub handle: the cursor is a sideways arrow, and a finger can still scroll the page up and down. Drawn bare in a property row, the row's label is the handle instead (parts/property-row). |
| control | The frame: the prefix, the input, the suffix, then the frame's buttons at its end. A press anywhere in it except on a button gives the input the focus. |
| input | The number as format writes it, in tabular figures. On a phone, it opens a number keyboard. The keyboard is numeric for whole numbers (integer or places 0) that are not below 0, and decimal otherwise. |
| prefix | Text before the number, such as a currency, in muted-foreground. It cannot be selected. |
| suffix | Text after the number, such as its unit, in muted-foreground. It cannot be selected. |
| stepper | With stepper and while the field can be changed: two frame buttons, a minus named words.decrease and a plus named words.increase. They step the value and keep the focus in the input. Each is shut at its bound. They are never in the tab order. |

## Options

- `value`: The number, or null for none or for text that does not read. Thus a form never sends a value that the field shows as wrong. The app keeps it with onValueChange, or it starts at defaultValue.
- `min`: The lowest number allowed. The field keeps a number under it and tells the reader, with an action that puts in the bound. Steps and scrubs stop at it.
- `max`: The highest number allowed. It works as min does for the lowest.
- `step`, `1` by default: How far an arrow key, the stepper and a pixel of scrub move the number. The steps are on a grid from min, or from 0.
- `integer`, `false` by default: Only whole numbers. If a person types a fraction, the field shows words.whole and does not take the number.
- `places`: The most decimals that a number takes, such as 2 for a sum of money. If a person types more, the field shows words.places(places) and does not take the number. 0 is the same as integer. While it is above 0, a phone shows the decimal keyboard.
- `stepper`, `false` by default: The minus and plus buttons at the frame's end.
- `prefix`: Text before the number, such as $.
- `suffix`: Text after the number, such as ms, % or kr.
- `format`: How the number is written. By default, it is plain digits with a point. localeNumber gives a locale's marks and groups. parse reads what format writes.
- `mono`, `false` by default: The number is in the code face, for a timecode or an id.
- `scrub`, `false` by default: A sideways drag on the label changes the number: one step for each pixel, up to the right and down to the left. While Shift is held, a pixel is a tenth of a step. The number stays on the step grid and within min and max (a drag to the end reaches the bound). The drag starts after the pointer moves 3 pixels, so a click on the label still gives the input the focus. The click that ends a drag does nothing. Scrub is off while disabled or readOnly.
- `size` (`xs`, `sm`, `md`), `md` by default: The frame's height, inset and text. Use md in a form, and sm and xs in a dense row such as an inspector's.
- `placeholder`: The input's placeholder.
- `required`, `false` by default: Marks the label (parts/text-field).
- `bare`, `false` by default: The control alone, for a form, a table cell or a property row that draws its own label. The label names the input. What the field finds wrong itself goes only to onIssueChange.
- `disabled`, `false` by default: The field cannot be used: it is faded, with no buttons and no scrub.
- `readOnly`, `false` by default: Shows the number with no buttons and no scrub. It can get the focus, and its text can be selected.
- `issues`: The app's issues for the field, critical or warning. The issue mark shows them with the field's own, and the worst sets the edge. onIssueChange tells the app what the field finds wrong itself.

- `reason`: Why the field cannot be used now, in the app's words. The field is shut as disabled, but it stays in the tab order as one group named by its label. It shows the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues are shown. With mark, they are in the issue mark at the control's end with its popover, so a form never changes height. With below, each issue is a line under the control, for a narrow place that has no room for the mark. The line's icon and text are in the tone's ink (critical-ink, warning-ink) at text.help, with its detail and actions after it.

## Sizes

- md: height `density.control`, padX `10`, gap `4`, radius `radius-control`, phoneMinHeight `spacing-finger`, text `text.sm`, note `The text 16 below 768 and text.sm from it, so a phone does not zoom the page on focus; the end padding 4 while it holds buttons.`. 
- sm: height `density.control-sm`, padX `8`, gap `4`, radius `radius-control`, phoneMinHeight `spacing-finger`, text `text.xs`, note `The text 16 below 768, text.xs from it; the end padding 4 while it holds buttons.`. 
- xs: height `density.control-xs`, padX `6`, gap `2`, radius `radius-control`, text `text.xs`, note `No finger height on a phone; the text 16 below 768, text.xs from it; the end padding 2 while it holds buttons, which shrink to 16 square.`. 
- frameButton: height `density.control-xs`, width `density.control-xs`, icon `14`, radius `radius-sm`, note `The stepper's buttons: control-xs square, 16 square at size xs.`. 

## Layout

- scrubSlop: `3`

## States

- rest: Empty with its placeholder, or with a number written in the field's format.
- hover: The pointer is over a stepper button: it has a hover wash, and its icon is in foreground.
- focus: Focus anywhere in the frame: the ring edge and a 1px ring.
- scrubbing: A drag on the label is in progress, and the number follows it.
- disabled: The field cannot be used: it is faded, with no buttons and no scrub, and the cursor is not-allowed.
- invalid: The worst issue is critical. This is text that is not a number (after the field loses the focus), a fraction in an integer field, or more decimals than places. It is also a number outside the bounds, or the app's error. At rest, only the edge shows it.
- invalid+focus: An invalid field with focus: the critical edge.

## Paints

- control at rest: ground `field`, edge `input`, ink `inherit`, radius `radius-control`, note `The page's ink.`.
- control at focus: edge `ring`.
- control at disabled: ground `input/50`, opacity `disabled-opacity`.
- control at invalid: edge `critical/80`.
- control at invalid+focus: edge `critical`.
- prefix at rest: ink `muted-foreground`.
- suffix at rest: ink `muted-foreground`.
- stepper at rest: ink `muted-foreground`, radius `radius-sm`.
- stepper at hover: ground `hover`, ink `foreground`.

## Keyboard

- ArrowUp, ArrowDown (the input has focus): Steps the number up or down by step, or ten steps with Shift, and keeps it within the bounds. If there is no number, it starts from 0.
- PageUp, PageDown (the input has focus): Steps the number up or down ten steps.
- Tab: Gives the focus to the input, then to the issue mark if there is one. The stepper is never in the tab order.

## Words

- `required` (`field.required`): "required"
- `issueCritical` (`issue.issueCritical`): "Error: "
- `issueWarning` (`issue.issueWarning`): "Warning: "
- `errors` (`issueCount.errors`): "{'one': '{count} error', 'other': '{count} errors'}"
- `warnings` (`issueCount.warnings`): "{'one': '{count} warning', 'other': '{count} warnings'}"
- `unreadable` (`numberField.unreadable`): "Enter a number"
- `whole` (`numberField.whole`): "Enter a whole number"
- `places` (`numberField.places`): "Enter at most {count, plural, one {# decimal} other {# decimals}}": 1 says "Enter at most 1 decimal", 2 "Enter at most 2 decimals"
- `example` (`numberField.example`): "As in {sample}."
- `under` (`numberField.under`): "Enter {min} or more"
- `over` (`numberField.over`): "Enter {max} or less"
- `use` (`numberField.use`): "Use {bound}"
- `increase` (`numberField.increase`): "Increase"
- `decrease` (`numberField.decrease`): "Decrease"

## In cells

parts/text-field's frame and one-row control at every size. The row has the prefix and a column, the
number, then the suffix a column before the stepper. The prefix and the suffix are in
`muted-foreground`. The stepper is `minus` and `plus` at the control's end, a column each with a
column before it. Each is shut at the bound that it reaches. The stepper is never a stop, and its
words are in the status line.

With `scrub`, the label is the handle, and it is underlined during a scrub. A sideways drag moves the
number a step for each column (the cells reading of a step a pixel). A terminal's pointer does not
give Shift, so a drag has no tenth of a step.

An issue's action (`Use {bound}`) is Enter on the mark while its popover is open. Space opens and
closes the popover, as parts/text-field's cells say. `mono` draws as the rest do, because a terminal
has one face (proposal c43).

## Where each renderer stands

- sokkel-egui, as of ff63c38: built. NumberField draws the labeled field, required or optional.
  - It shows min and max, and the issue mark's action puts in the bound.
  - It has integer, the stepper, prefix and suffix, format and parse, mono and bare. It has ArrowUp
    and ArrowDown (ten steps with Shift), PageUp and PageDown, and scrub (by the label, or by a
    property row's label). It has the sizes, disabled and read-only.
  - onIssueChange is own_issue, a slot that the field puts its own issue in. The field does this for
    each frame that it is drawn (told at once, the bound with it). The app's issues set the edge of
    a bare field.
  - places: a number with more decimals shows numberField.places (numberField.whole at 0) and is not
    taken.
  - It has placeholder. The bound in under, over and use is written another way if a part built on
    it asks (money-field's sums). Its words come from the catalog under numberField.*.
  - As of ff63c38, it has reason: the field is shut with no stepper or scrub, and is one stop that
    gives the reason. It also has issues_below: the issues are lines under the field, and the
    bound's action is a link under its line.
- sokkel-tui, as of d7c4a6c: built. NumberField has prefix and suffix, a stepper that is shut at its
  bound, Up/Down (x10 with Shift) and PageUp/PageDown. It reads typed text at once and has bounds
  with Use {bound}. It has integer, NumberFormat, scrub by the label, bare, sizes, read only and
  disabled. places: a number with more decimals shows numberField.places (numberField.whole at 0)
  and is not taken. The bound in under, over and use is written another way if a part built on it
  asks (money-field's sums).
- sokkel-gpui, as of e224d77: built.
