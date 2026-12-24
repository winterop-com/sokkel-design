# Number field

A number typed in, written in one format with its unit before or after it, stepped by the arrow keys or a stepper, and with scrub dragged from its label; at xs, sm or md. The structured spec is [`number-field.json`](number-field.json).

Sources: sokkel-ui `packages/core/src/components/NumberField.tsx`, `packages/core/src/components/NumberField.shared.ts`, `packages/core/src/components/entry.tsx`, `packages/core/src/components/entry.shared.ts`, `packages/core/src/lib/numbers.ts`, `packages/core/src/hooks/use-scrub.ts`, `packages/core/src/hooks/use-scrub.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| field | parts/text-field's frame around the control: the label with its hint and required mark, the description, the help and the fallback under it, and the issue mark with its popover. Drawn bare, the control alone, named by the label. |
| label | The field's label. With scrub it is the scrub handle: the cursor a sideways arrow, the page still scrolling up and down under a finger; drawn bare in a property row, the row's label is the handle instead (parts/property-row). |
| control | The frame: the prefix, the input, the suffix, then the frame's buttons at its end; focusing anywhere in it but a button focuses the input. |
| input | The number written by format, in tabular figures; a number keyboard (numeric for whole numbers, integer or places 0, not below 0, decimal otherwise) on a phone. |
| prefix | Text before the number, such as a currency, in muted-foreground, never selected. |
| suffix | Text after the number, such as its unit, in muted-foreground, never selected. |
| stepper | With stepper and while the field can be changed: two frame buttons, a minus named words.decrease and a plus named words.increase, that step the value and keep the focus in the input; each shut at its bound. Never in the tab order. |

## Options

- `value`: The number, or null for none, or for text that does not read, so a form never sends a value the field shows as wrong; held from outside with onValueChange, or started at defaultValue.
- `min`: The lowest number allowed: one under it is kept and said, with an action that puts in the bound. Steps and scrubs stop at it.
- `max`: The highest number allowed, as min is the lowest.
- `step`, `1` by default: How far an arrow key, the stepper and a pixel of scrub move the number; the steps fall on a grid from min, or from 0.
- `integer`, `false` by default: Only whole numbers: a fraction typed is said with words.whole and not taken.
- `places`: The most decimals a number takes, such as 2 for a sum of money: one typed with more is said with words.places(places) and not taken. 0 is integer; the decimal keyboard on a phone while it is above 0.
- `stepper`, `false` by default: The minus and plus buttons at the frame's end.
- `prefix`: Text before the number, such as $.
- `suffix`: Text after the number, such as ms, % or kr.
- `format`: How the number is written: plain digits with a point by default; localeNumber gives a locale's marks and groups. parse reads what it writes.
- `mono`, `false` by default: The number in the code face, for a timecode or an id.
- `scrub`, `false` by default: Dragging the label sideways changes the number: one step a pixel to the right, back to the left, a tenth of a step while Shift is held, on the step grid and kept within min and max (a drag to the end reaches the bound). The drag starts once the pointer has moved 3 pixels, so a click on the label still focuses the input; the click that ends a drag does nothing. Off while disabled or readOnly.
- `size` (`xs`, `sm`, `md`), `md` by default: The frame's height, inset and text: md in a form, sm and xs in a dense row such as an inspector's.
- `placeholder`: The input's placeholder.
- `required`, `false` by default: Marks the label (parts/text-field).
- `bare`, `false` by default: The control alone, for a form, a table cell or a property row that draws its own label: the label names the input, and what the field finds wrong itself goes only to onIssueChange.
- `disabled`, `false` by default: Cannot be used: faded, no buttons, no scrub.
- `readOnly`, `false` by default: Shows the number with no buttons and no scrub; focusable and selectable.
- `issues`: The app's issues for the field, critical or warning, said in the issue mark with the field's own; the worst sets the edge. onIssueChange is told what the field finds wrong itself.

- `reason`: Why it cannot be used now, in the app's words: the field is shut as disabled, yet stays in the tab order as one group named by its label, and says the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues are said: mark, the issue mark at the control's end with its popover, so a form never changes height; below, each issue a line under the control, its icon and text in the tone's ink (critical-ink, warning-ink) at text.help, its detail and actions after it, for a narrow place where the mark has no room.

## Sizes

- md: height `density.control`, padX `10`, gap `4`, radius `radius-control`, phoneMinHeight `spacing-finger`, text `text.sm`, note `The text 16 below 768 and text.sm from it, so a phone does not zoom the page on focus; the end padding 4 while it holds buttons.`. 
- sm: height `density.control-sm`, padX `8`, gap `4`, radius `radius-control`, phoneMinHeight `spacing-finger`, text `text.xs`, note `The text 16 below 768, text.xs from it; the end padding 4 while it holds buttons.`. 
- xs: height `density.control-xs`, padX `6`, gap `2`, radius `radius-control`, text `text.xs`, note `No finger height on a phone; the text 16 below 768, text.xs from it; the end padding 2 while it holds buttons, which shrink to 16 square.`. 
- frameButton: height `density.control-xs`, width `density.control-xs`, icon `14`, radius `radius-sm`, note `The stepper's buttons: control-xs square, 16 square at size xs.`. 

## Layout

- scrubSlop: `3`

## States

- rest: Empty with its placeholder, or holding a number written in the field's format.
- hover: The pointer over a stepper button: washed hover, its icon in foreground.
- focus: Focus anywhere in the frame: the ring edge and a 1px ring.
- scrubbing: A drag on the label under way, the number following it.
- disabled: Cannot be used: faded, no buttons, no scrub, the cursor not-allowed.
- invalid: The worst issue is critical: text that is not a number (once the field is left), a fraction in an integer field, more decimals than places, a number outside the bounds, or the app's error. The edge alone at rest.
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

- ArrowUp, ArrowDown (the input has focus): Steps the number up or down by step, ten steps with Shift, kept within the bounds; no number starts from 0.
- PageUp, PageDown (the input has focus): Steps the number up or down ten steps.
- Tab: Focuses the input, then the issue mark when there is one; the stepper is never in the tab order.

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

parts/text-field's frame and one-row control at every size. The prefix and a column, the number, then
the suffix a column before the stepper, both in `muted-foreground`. The stepper is `minus` and `plus`
at the control's end, a column each with a column before it, shut at the bound it reaches; never a
stop, its words in the status line. With `scrub` the label is the handle, underlined while it
scrubs, and a drag sideways moves the number a step a column (the cells reading of a step a pixel);
a terminal's pointer carries no Shift, so a drag has no tenth of a step. An issue's action (`Use
{bound}`) is Enter on the mark while its popover is open, Space opening and closing it, as
parts/text-field's cells say. `mono` draws as the rest do: a terminal has one face (proposal c43).

## Where each renderer stands

- sokkel-egui, as of ff63c38: built. NumberField draws the labeled field, required or optional, with
  min and max said and the issue mark's action that puts in the bound, integer, the stepper, prefix
  and suffix, format and parse, mono and bare, ArrowUp and ArrowDown (ten steps with Shift), PageUp
  and PageDown, scrub (by the label, or by a property row's label), the sizes, disabled and
  read-only. onIssueChange is own_issue, a slot the field puts its own issue in each frame it is
  drawn (told at once, the bound with it), and the app's issues edge a bare field. places, a number
  with more decimals said with numberField.places (numberField.whole at 0) and not taken;
  placeholder; the bound in under, over and use written another way where a part built on it asks
  (money-field's sums); its words from the catalog under numberField.*. As of ff63c38: reason, the
  field shut with no stepper or scrub, one stop that says why; issues_below, the issues as lines
  under the field, the bound's action a link under its line.
- sokkel-tui, as of d7c4a6c: built. NumberField: prefix and suffix, stepper shut at its bound,
  Up/Down (x10 with Shift), PageUp/PageDown, typed text read at once, bounds with Use {bound},
  integer, NumberFormat, scrub by the label, bare, sizes, read only, disabled; places, a number with
  more decimals said with numberField.places (numberField.whole at 0) and not taken; the bound in
  under, over and use written another way where a part built on it asks (money-field's sums).
- sokkel-gpui, as of 07075b4: partial. A shut field's name and reason: the tooltip shows the reason,
  but the keyboard stop around the field has neither a role nor a name, so a screen reader that
  lands on it hears neither the label nor the reason.
