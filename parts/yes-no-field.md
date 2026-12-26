# Yes-no field

A question that is answered yes or no, and that can also be left unanswered. Yes and No are side by
side, and neither is selected until the reader selects one. After an answer, Clear is beside them,
and it removes the answer. Thus an optional question never has to keep a No that the reader did not
give. While the question is unanswered, the field says so.

A required question has no Clear. `yesOnly` offers Yes alone, for a question that keeps no No. The
label, help and issue mark are those of [parts/text-field](text-field.md), so the form never changes
height (principle 12). The structured spec is [`yes-no-field.json`](yes-no-field.json).

Sources: sokkel-ui `packages/core/src/components/YesNoField.tsx` (`YesNoField`, `YesNoFieldProps`,
`YesNoFieldWords`, `YES_NO_FIELD_WORDS`), `Segmented.tsx` (the choice, at `md` with the `track`
look), `Field.tsx` and `ui/button.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| field | The frame of parts/text-field: label, required mark, description, help, issue mark |
| choice | Yes and No as one segmented control, named by the label. It is on `muted` with a `border` edge (`background` and `border-strong` in dark), `radius-control`, 1 inside its edge. From md, it is a row at least `density.control` tall. Below md, it is a grid two wide |
| option | A button, pressed while it is the answer: 12 across, `text.sm`, `radius-mini`. From md, it is at least `density.control-sm` tall, and below md a finger tall |
| unanswered | While unanswered: `words.unanswered` in `text.help`, `muted-foreground`, 8 after the choice |
| clear | When answered, unless required: the ghost of parts/button at sm with an eraser and `words.clear`, 8 after the choice |

## Options

`value` with `onValueChange` (true, false, or null while unanswered), `required` (off; removes
Clear), `yesOnly` (off), `description`, `help`, `error`, `issues`, `disabled` (off), `words`.

- `reason`: Why the field cannot be used now, in the words of the app. The field is off, as when it
  is disabled, but it stays in the tab order as one group named by its label. A tooltip shows the
  reason on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as the reason of
  parts/button does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues are shown. mark: the issue
  mark at the end of the control with its popover, so a form never changes height. below: each issue
  is a line under the control. Its icon and text are in the ink of the tone (critical-ink,
  warning-ink) at text.help, with its detail and actions after it. Use below in a narrow place that
  has no room for the mark.

## States and tokens

| State | Paint |
|---|---|
| rest | Unanswered: options in `muted-foreground`, neither pressed, `words.unanswered` beside them |
| hover | An option that is not the answer: `foreground/5` ground, `foreground` ink; Clear: the ghost hover of parts/button |
| chosen | The answer: `card` ground (`input/50` in dark), `foreground`, 500, a 1px `border-strong` ring (`input` in dark), the node shadow in light |
| keyFocus | An option: the focus outline in `ring`, `focus-ring-width`, 1 off; Clear: that of parts/button |
| disabled | The choice at `disabled-opacity`, its options out of the tab order, Clear disabled |
| invalid, warning | The issue mark at the end of the row. The choice keeps its own edge. The reason is that the edge of the issue goes on the row that contains the choice, and that row has no edge |

## Keyboard

- Tab moves to Yes, No, Clear when it is there, then the issue mark.
- Enter or Space on an option answers with that option. A press on the answer again keeps it.
- Enter or Space on Clear removes the answer.

## Words

The words of parts/text-field, then `yes` Yes, `no` No, `clear` Clear, `unanswered` Not answered.

## In cells

The choice is one row with `edge-start` and `edge-end`. Its options are inside, with a gap of 1
between them for the focus bars of an option. The answer is bold, on the flat ground of its chosen
paint. Without color, it is in reverse video. The unanswered words or Clear (a one-row ghost button,
its eraser before its word) follow after a gap of 1.

## Where sokkel-egui and sokkel-tui differ today

- sokkel-egui, as of ff63c38: built. YesNoField is over Field. Yes and No are a Segmented at md (a
  finger tall on a phone), with the selected answer on input/50 in dark. Not answered is beside them
  while unanswered. Clear, a ghost sm button with the eraser, is there when answered unless
  required. It has yes_only, required with the star or the word, description and help. error and
  issues edge the choice in the worst tone at 80 percent, with the issue mark or with issues below.
  The app keeps issue_open, and FieldOutput::action answers an action. enabled(false) fades the
  choice, removes it from the tab order and disables Clear. It has reason.
- sokkel-tui, as of f137bfe: built. It follows its cells note. When disabled, only bold shows the
  answer, because the selected option has no faded form (c12).

## Where sokkel-gpui differs today

As of e224d77: built.
