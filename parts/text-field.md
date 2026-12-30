# Text field

A text input with a label. It is the field frame that every field shares (label, hint, description,
control, help, fallback, issue mark). In the frame is a one-line input, or a text area that grows. A mark
at the control's end shows a problem. A line is never inserted under the control, so **a form never
changes height**. The structured spec is [`text-field.json`](text-field.json).

Sources: sokkel-ui `TextField.tsx`, `Field.tsx` (the frame, `FieldWords`, `describedBy`), `IssueMark.tsx`
(`Issue`, `IssueMark`, `IssueWords`, `ISSUE_EDGE`, `IssueCount`), `ui/input.tsx`, `ui/textarea.tsx`,
`ui/label.tsx`; sokkel-egui `crates/core/src/widgets/text_field.rs` (`TextField`, `Input`).

## Anatomy

From top to bottom, the pieces are:

- the **label** row (label, `requiredMark`, `hint`, `note`)
- the **description**
- the **control**, with the **issue mark** inside its end and the **issue popover** that opens from the
  mark
- the **help**
- the **fallback**.

A field with no description and no help draws only its label row and control.

If the label's line has no room for the hint or the note, it goes under the label and wraps there. It
never passes the end of the field.

With `issuePlacement` `below`, the issues are **issue lines** under the control, in place of the mark.
Each line has its icon and text in the tone's ink (`critical-ink`, `warning-ink`) at `text.help`, with
its detail and actions after it. The form then grows by those lines. This is for a narrow place, where
there is no room for the mark.

The control fills the room that it is given. In a row of parts, this is the width that the row's layout
gives it. How a renderer shares a row is the renderer's decision (sokkel-egui's proposal f16).

## Options

The field has these options:

- `label` (required), `hint` and `keyHint`, `description`, `help`, `fallback`
- `required` with `requiredMark` (`star` or `word`)
- `error` (one critical issue) or `issues`, and `issueOpen`. Each issue is
  `{ tone: critical | warning, text, detail?, actions? }`
- `mono`, `monoLabel`, `numeric`
- `multiline` with `rows`, `maxRows` and `onSubmit` with `submitKey`
- `placeholder`, `readOnly`, `disabled`.

The `issues` shape is sokkel-api's issue shape too: `text`, `detail`, and a `tone`, where `critical`
stops and `warning` does not. A server's refusal maps onto the field with no change of shape.

An action is its words and what it does. On the web, the action is called. If a renderer's parts have no
callbacks, the field returns the issue's place and the action's place. The app then does the action
(sokkel-egui's proposal f19).

This option is made explicit (rule 2): `inRow` is Field inside `Columns` with `fields`. The field then
shares four rows (label, description, control, help) with its neighbors, so their controls are level.
In sokkel-ui, the `FieldRows` context and CSS subgrid do this.

- `reason`: Why the field cannot be used now, in the app's words. The field is disabled, but it stays in the tab order as one group named by its label. It shows the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues are shown.
  - mark: the issue mark at the control's end with its popover, so a form never changes height.
  - below: each issue is a line under the control, for a narrow place where there is no room for the mark. The line has its icon and text in the tone's ink (critical-ink, warning-ink) at text.help, with its detail and actions after it.

## Sizes

| | Value |
|---|---|
| Control height | `density.control`: 32 regular, 28 compact. At least `spacing-finger` (44) below 768 |
| Control padding | 10 x, 4 y. A text area has 10 x, 8 y, is at least 112 tall, and grows to `maxRows` lines |
| Text | `text.body` (15/22). It is 16px below 768, so a phone does not zoom the page on focus |
| Corners | `radius-control` |
| Gaps | 6 between label row, description, control and help. The label row has 8 across, 2 down. 2 between help lines |
| Issue mark | square at `density.control-sm` (28 / 24), 4 from the end, icon 16. The control pads its end 36 while the mark shows |
| Issue popover | `min(320, window - 32)` wide, below the mark at its end, 6 away, padding 12 |

## States

| State | Reached by | Control paint |
|---|---|---|
| rest | | ground `field`, edge `input`, ink `foreground`, placeholder `muted-foreground` |
| hover | pointer | no change today |
| focus (`on: any`) | Tab or a press | edge `ring`; effect: a 1px `ring` ring on the control |
| pressed | | a press focuses it, and it has no look of its own |
| disabled | `disabled` | ground `input/50` (dark `input/80`), opacity `disabled-opacity` (0.5), out of the tab order |
| readOnly | `readOnly` | no look of its own today |
| invalid | `error` or a critical issue | edge `critical/80`, no ring at rest; mark in `critical-ink` |
| invalid+focus | focus on an invalid control | edge `critical`; effect: the invalid ring, `invalid-ring` (`critical` at 20 percent, 40 in dark) `invalid-ring-width` (3) wide, on the control, only while it has focus |
| warning | a warning issue | edge `warning/80`; mark in `warning-ink` |
| warning+focus | focus with a warning | edge `warning`; effect: a 1px `warning/25` ring |
| issueOpen | a press on the mark, Enter or Space, or `issueOpen` | mark ground `hover`; popover on `popover` / `popover-foreground`, corners `radius-surface` |
| busy | | the text is kept read only, with a spinner at the control's end, and the focus is kept |

`TextField` has `busy`, for a value that the app adds or saves.

The other pieces have these paints:

- the label: `text.label` (15/20/500) in the ink around it
- the star: `critical-ink`
- the required word, the hint, the help and the fallback: `text.help` (13/20/400) in
  `muted-foreground`
- a `keyHint`: the code face in `muted-foreground`
- the description: `text.body` in `muted-foreground`.

## Keyboard

- Tab focuses the control. When there is an issue, the next Tab reaches the issue mark, a button.
- Enter calls `onEnter` and Escape calls `onEscape` (one-line input only). The Enter that ends a word that an
  input method composes calls nothing.
- In a text area with `onSubmit`, Enter sends the text and Shift+Enter starts a line. Cmd+Enter or
  Ctrl+Enter sends it too. With `submitKey` `modEnter`, only those two send it and Enter starts a line,
  for a text that has paragraphs. On a touch screen, Enter always starts a line, so a button beside the
  area sends the text as well. Nothing is sent while the field is busy, read only or disabled. The Enter
  that ends a word that an input method composes sends nothing.
- Keyboard focus on the mark draws the focus outline in `ring`, `focus-ring-width` wide, `focus-ring-offset` inside it (`outline-offset-focus-inset`, `IssueMark.tsx`). The filter chip's remove draws its outline inside its chip in the same way.
- On the mark, Enter or Space opens the popover. Escape closes it, and the focus stays where it was.
- A press on the label focuses the control. This is also true for a control that a label does not focus
  by itself (an editor drawn as text).

## Words

| Key | Default | Said |
|---|---|---|
| `required` | required | After a star for a screen reader, or drawn as the word |
| `issueCritical` | `Error: ` | Before a critical issue in the mark's name |
| `issueWarning` | `Warning: ` | Before a warning |
| `errors` | `{count} error` / `{count} errors` | The form's issue count beside its verb |
| `warnings` | `{count} warning` / `{count} warnings` | |

In sokkel-ui, `FieldWords` (`Field.tsx`, defaults in `FIELD_WORDS`) has `required` and extends
`IssueWords` (`IssueMark.tsx`, defaults in `ISSUE_WORDS`). Thus a field gives `issueCritical` and
`issueWarning` to its mark. `errors` and `warnings` are `IssueCount`'s. The app gives the label, hint,
description, help, fallback, placeholder and every issue's text.

## In cells

When the field is drawn bare, as in a schema form's inline row, it is only the control's one row. Its
issue mark is at its end, and its label names it in the status line (proposal c46).

## Renderer-specific

- **sokkel-ui:** the popover is Base UI's. The mark's accessible name is all issues as one sentence.
  `describedBy()` points the control at its description, help and fallback. A row of fields lines up
  through CSS subgrid.
- **sokkel-egui:** the widget draws the frame and centers `TextEdit` in the control height.
  - The 16px phone text prevents a browser zoom, and a native renderer may skip it.
  - To line up fields in a row, every field's label and description must be measured first. Across a row,
    egui gives a part the rest of the row, not a share of it. Thus a field there is 280 wide unless it is
    given a width (proposal f16).
  - egui has no hidden text: the label has the required word after its text, and a busy field gives a
    screen reader nothing more. Only a disabled field's reason is a description. Which words each
    renderer must give is open (proposal f18).
  - An issue's actions are words. `FieldOutput::action` returns the pressed one, and the app does it
    (proposal f19).

## Where the renderers differ from the spec today

sokkel-egui, as of ef28444: partial. It was compared side by side with sokkel-ui's stories in light and
dark. Nothing differs except `onSubmit` on a text area, which it does not have. TextField is over Field, the
frame that every field shares:

- **Label row.** The label is in the code face with mono_label. Required has the star, which a screen
  reader reads as words.required, or with requiredMark word, the word after the label. The hint is in the
  code face and never translated with key_hint. The note is after the hint: its words (note), or a part
  that the app draws (note_ui: a badge, a docs link). It is 8 after the label on its line, or under it
  where the line has no room.
- **Text.** It has the description, help and fallback.
- **Issues.** error and issues each have their detail and their actions. The input has its edge in the
  worst tone. Warning has a 1px warning/25 ring on focus, and critical has the 3 invalid ring on focus
  only. The control-sm issue mark is 4 from the input's end, and the input keeps 36 at its end (64 with
  the spinner too). The app keeps issue_open. With issues_below, each issue is a line after its 14 mark,
  with its detail quiet and its actions as links.
- **States.** busy keeps the text read only, with a spinner at the end and the focus kept. With
  read_only, a user can focus the field and select its text, on the field's ground. It has enabled. With
  reason, the field is disabled as one stop named by its label. It shows the reason in a tooltip on
  hover, focus and a tap.
- **Input.** It has mono, numeric (tabular), multiline with rows and max_rows, and placeholder. On a
  phone, it is as tall as a touch target.
- **Rows.** Fields line up across Columns::fields. In a row, a field is 280 wide unless it is given a
  width (proposal f16).

FieldOutput::action returns the pressed action of an issue (proposal f19).

Since d163191, the field draws through `Field`: the required mark, the hint, the description, the help
and the issue mark at the control's end. Fields line up across a `Columns` row. Inputs are 32 tall with
their edge since 68c156c, as `density.control` gives.

Its invalid focus ring (3px, `critical` at 20 / 40 percent, on focus only) is the spec's.

sokkel-ui itself: its height reads `density.control`. An invalid control draws only its edge at rest, and
the 3px ring only on focus (`src/rules.test.ts` fails a ring drawn at rest). The prefixes that a screen
reader reads are words.

Every invalid control, `Field`'s and a bare primitive alike, takes its tints from one place
(`lib/issue-edge.ts`). The edge is `critical/80` at rest and `critical` on focus. The invalid ring
(`invalid-ring`, `invalid-ring-width`) is on focus only, in the two schemes. `onSubmit` and `submitKey`
are built as of 1c0e458. Nothing is left.

## Where sokkel-tui differs today

Partial as of e996bdf. It has the frame, the issue mark and its popover, multiline, `inRow`, busy and
read only. The spinner of busy is in `text-field.base.rest.spinner`, and Enter and Escape call nothing
until it is done. A masked control is parts/secret-field's. `onSubmit` on a text area is not built.

It was compared side by side with sokkel-ui's text field stories. These are built too:

- **issuePlacement below.** Each issue is a line under the control in its tone's ink, with its detail and
  actions under it, and no mark.
- **reason.** The field is disabled, with the words of the reason under the label. It is still a stop
  that shows them in the status line, with the ring beside the control.

## Where sokkel-gpui differs today

As of 9faeada: built.

- `inRow` is `Columns::fields()`. Fields side by side in it share the row of their labels and the row of
  their descriptions.
