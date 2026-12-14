# Text field

A labeled text input. It is the field frame every field shares (label, hint, description, control,
help, fallback, issue mark) around a one-line input or a text area that grows. A problem is said by
a mark at the control's end, never by a line inserted under it, so **a form never changes height**.
The structured spec is [`text-field.json`](text-field.json).

Sources: sokkel-ui `TextField.tsx`, `Field.tsx` (the frame, `FieldWords`, `describedBy`),
`IssueMark.tsx` (`Issue`, `IssueMark`, `IssueWords`, `ISSUE_EDGE`, `IssueCount`), `ui/input.tsx`,
`ui/textarea.tsx`, `ui/label.tsx`; sokkel-egui `crates/core/src/widgets/text_field.rs`
(`TextField`, `Input`).

## Anatomy

Top to bottom: **label** row (label, `requiredMark`, `hint`, `note`); **description**; **control**,
with the **issue mark** inside its end and the **issue popover** opening from the mark; **help**;
**fallback**. A field with no description and no help draws only its label row and control.
With `issuePlacement` `below` the issues are **issue lines** under the control in place of the mark:
each its icon and text in the tone's ink (`critical-ink`, `warning-ink`) at `text.help`, its detail
and actions after it. The form then grows by those lines; it is for a narrow place, where the mark
has no room.

## Options

`label` (required), `hint` and `keyHint`, `description`, `help`, `fallback`, `required` with
`requiredMark` (`star` or `word`), `error` (one critical issue) or `issues` (each
`{ tone: critical | warning, text, detail?, actions? }`), `issueOpen`, `mono`, `monoLabel`,
`numeric`, `multiline` with `rows` and `maxRows`, `placeholder`, `readOnly`, `disabled`.

The `issues` shape is sokkel-api's issue shape too: `text`, `detail`, and a `tone` where `critical`
stops and `warning` does not. A server's refusal maps onto the field without being reshaped.

Made explicit (rule 2): `inRow` stands for Field inside `Columns` with `fields`. The field then
shares four rows (label, description, control, help) with its neighbors, so their controls stand
level. sokkel-ui does this with the `FieldRows` context and CSS subgrid.

- `reason`: Why it cannot be used now, in the app's words: the field is shut as disabled, yet stays in the tab order as one group named by its label, and says the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues are said: mark, the issue mark at the control's end with its popover, so a form never changes height; below, each issue a line under the control, its icon and text in the tone's ink (critical-ink, warning-ink) at text.help, its detail and actions after it, for a narrow place where the mark has no room.

## Sizes

| | Value |
|---|---|
| Control height | `density.control`: 32 regular, 28 compact; at least `spacing-finger` (44) below 768 |
| Control padding | 10 x, 4 y; text area 10 x, 8 y, at least 112 tall, growing to `maxRows` lines |
| Text | `text.body` (15/22); 16px below 768, so a phone does not zoom the page on focus |
| Corners | `radius-control` |
| Gaps | 6 between label row, description, control and help; label row 8 across, 2 down; 2 between help lines |
| Issue mark | square at `density.control-sm` (28 / 24), 4 from the end, icon 16; the control pads its end 36 while it shows |
| Issue popover | `min(320, window - 32)` wide, below the mark at its end, 6 away; padding 12 |

## States

| State | Reached by | Control paint |
|---|---|---|
| rest | | ground `field`, edge `input`, ink `foreground`, placeholder `muted-foreground` |
| hover | pointer | no change today |
| focus (`on: any`) | Tab or a press | edge `ring`; effect: a 1px `ring` ring on the control |
| pressed | | a press focuses it, no look of its own |
| disabled | `disabled` | ground `input/50` (dark `input/80`), opacity `disabled-opacity` (0.5), out of the tab order |
| readOnly | `readOnly` | no look of its own today |
| invalid | `error` or a critical issue | edge `critical/80`, no ring at rest; mark in `critical-ink` |
| invalid+focus | focus on an invalid control | edge `critical`; effect: the invalid ring, `invalid-ring` (`critical` at 20 percent, 40 in dark) `invalid-ring-width` (3) wide, on the control, only while it has focus |
| warning | a warning issue | edge `warning/80`; mark in `warning-ink` |
| warning+focus | focus with a warning | edge `warning`; effect: a 1px `warning/25` ring |
| issueOpen | a press on the mark, Enter or Space, or `issueOpen` | mark ground `hover`; popover on `popover` / `popover-foreground`, corners `radius-surface` |
| busy (proposed) | | text held read only, a spinner at the control's end, focus kept |

`busy` is not in `TextField` today. `QuickAdd` (a spinner while the app's add runs) and the inline
edit cycle in `lib/edit` (a spinner while the save runs) draw it, each on its own. The spec proposes
the field frame owns it.

Other pieces: label `text.label` (15/20/500) in the ink around it; star `critical-ink`; the required
word, the hint and the help and fallback in `text.help` (13/20/400), the hint in `muted-foreground` and the
others in `muted-foreground`; a `keyHint` in the code face in `muted-foreground`; description
`text.body` in `muted-foreground`.

## Keyboard

- Tab focuses the control. When there is an issue, the next Tab reaches the issue mark, a button.
- Enter calls `onEnter` and Escape calls `onEscape` (one-line input only).
- Keyboard focus on the mark draws the focus outline in `ring`, `focus-ring-width` wide, `focus-ring-offset` inside it (`outline-offset-focus-inset`, `IssueMark.tsx`), as the filter chip's remove draws it inside its chip.
- On the mark, Enter or Space opens the popover. Escape closes it, and focus stays where it was.
- A press on the label focuses the control, even a control a label does not focus by itself (an
  editor drawn as text).

## Words

| Key | Default | Said |
|---|---|---|
| `required` | required | After a star to a screen reader, or drawn as the word |
| `issueCritical` | `Error: ` | Before a critical issue in the mark's name |
| `issueWarning` | `Warning: ` | Before a warning |
| `errors` | `{count} error` / `{count} errors` | The form's issue count beside its verb |
| `warnings` | `{count} warning` / `{count} warnings` | |

In sokkel-ui, `FieldWords` (`Field.tsx`, defaults in `FIELD_WORDS`) holds `required` and extends
`IssueWords` (`IssueMark.tsx`, defaults in `ISSUE_WORDS`), so a field hands `issueCritical` and
`issueWarning` to its mark. `errors` and `warnings` are `IssueCount`'s. The app gives the label,
hint, description, help, fallback, placeholder and every issue's text.

## In cells

Drawn bare, as a schema form's inline row draws it: the control's one row alone, its issue mark at
its end, its label naming it in the status line (proposal c46).

## Renderer-specific

- **sokkel-ui:** the popover is Base UI's. The mark's accessible name is all issues said as one
  sentence. `describedBy()` points the control at its description, help and fallback. A row of
  fields lines up through CSS subgrid.
- **sokkel-egui:** the widget draws the frame and centers `TextEdit` in the control height. The
  16px phone text is a browser zoom guard that a native renderer may skip. Lining fields up in a row
  needs every field's label and description measured first.

## Where the renderers differ from the spec today

sokkel-egui, as of ebf2a56, partial: Label, input (control tall, finger tall on a phone), placeholder,
help, error and a growing text area; mono, readOnly and disabled only on Input; hint, description,
required and issues only through Field. keyHint, fallback, the word mark, numeric, rows and maxRows
not drawn yet.

- **Width:** It fills the room down a column, but in a horizontal row it is 280 unless set.
- **Missing:** TextField itself takes only a label, a placeholder, help, an error, a width and
  multiline (at least 112 tall, growing). mono, read_only and enabled are on Input alone. Hint,
  description, the required star and issues (tone and text) are on Field, which an app wraps round an
  Input. Not built: keyHint, monoLabel, fallback, requiredMark word, an issue's detail and actions,
  issueOpen held from outside, numeric, rows and maxRows, readOnly that stays focusable (Input's
  read_only is not interactive and sits on muted), and the warning+focus ring (warning/25, 1px).
- **Error and issue mark:** TextField says its error under the input in place of the help. Field with
  an error alone draws a 20 mark 18 from the end that says it on hover; only with issues does it draw
  the button and popover. Input keeps no room at its end for the mark.

Since d163191 the field draws through `Field`: the required mark, the hint, the description, the
help and the issue mark at the control's end, and fields line up across a `Columns` row. Inputs are
32 tall with their edge since 68c156c, as `density.control` says.

Its invalid focus ring (3px, `critical` at 20 / 40
percent, on focus only) is the spec's.

sokkel-ui itself: its height reads `density.control`, an invalid control draws its edge alone at
rest and the 3px ring only on focus (`src/rules.test.ts` fails a ring drawn at rest), and the spoken
prefixes are words. Every invalid control, `Field`'s and a bare primitive alike, takes its tints
from one place (`lib/issue-edge.ts`): the edge `critical/80` at rest and `critical` on focus, the
invalid ring (`invalid-ring`, `invalid-ring-width`) on focus only, in both schemes. No difference is left.

## Where sokkel-tui differs today

Built as of 248f24e: the frame, the issue mark and its popover, multiline, `inRow`, busy (its spinner
in `text-field.base.rest.spinner`, Enter and Escape calling nothing until it is done) and read only.
A masked control is parts/secret-field's.
