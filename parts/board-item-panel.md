# Board item panel

One work item of a board as a side panel's tab holds it, in two parts that work together.
`BoardItemPanel` draws a head with the item's code over its title and a line of its column's chip
and its labels. Its description, fields, checklist and activity follow, each a section of its own
(as parts/detail-pane draws them), drawn only when given. `BoardChecklist` is the checklist as such
a section: its heading says the steps done of the steps in all, a bar fills as far, and each step is
a checkbox field ([parts/checkbox-field](checkbox-field.md)) that ticks it, a done step's words struck through and quiet. The checklist is held
from outside: a tick calls `onStepChange`, and without it the steps are read only. The structured
spec is [`board-item-panel.json`](board-item-panel.json).

Sources: sokkel-ui `packages/core/src/components/board/BoardItemPanel.tsx` (`BoardItemPanel`,
`BoardChecklist`, `ChecklistStep`, their props and words), `PaneHeader.tsx` (`size="lg"`),
`SidePanel.tsx` (`PanelSection`), `CheckboxField.tsx` (`quiet="checked"`), `ui/checkbox-look.tsx`,
`ui/progress.tsx` and `ui/badge.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| head | Padded 16 by 12, at least `density.panel-head` tall, a 1px `border` rule under it; code, title and chips 8 apart |
| code | `text.xs` in the code face, `muted-foreground` |
| title | `text.detail-title` in the heading face, `section-head-ink`, wrapping |
| chips | The column's chip, then the labels, 6 apart, wrapping |
| state chip | A secondary badge: 20 tall, 6 across, the icon 12 and 4 before the label, `radius-chip`, `text.badge` |
| section | Description, Fields, Checklist, Activity: parts/detail-pane's section |
| description | `text.sm` on lines 24 tall |
| progress | A track 4 tall in `muted`, fully round, named `words.checklist.progress` |
| fill | The track's fill in `primary`, as far as the steps done |
| step | [parts/checkbox-field](checkbox-field.md)'s row with quiet checked: 8 across, 6 down and up, 10 between box and words, `radius-control`, `text.sm`; the steps reach 4 into the padding |
| box | 16 square, `radius-sm`, an `input` edge; checked, `primary` with a 14 check in `primary-foreground` |

## Options

`BoardItemPanel`: `code`, `title`, `state` (`{ label, icon? }`), `labels`, `description`, `fields`,
`checklist` (`{ text, done }`), `onChecklistChange`, `activity`, `words`. `BoardChecklist`: `steps`,
`onStepChange`, `words`.

## States and tokens

| State | Paint |
|---|---|
| hover | A step's row on `hover` |
| focus (keyboard) | A step's box: the focus outline in `ring`, `focus-ring-width`, `focus-ring-offset` off |
| checked | The box `primary` with its check in `primary-foreground`; the words `muted-foreground`, struck through |
| read only | No `onChecklistChange`: the row at `disabled-opacity`, its box with it, cursor not-allowed |

In dark the empty box is washed `input/30`.

## Keyboard

- Tab moves from box to box; Space or Enter ticks or unticks the step.

## Words

`description` Description, `fields` Fields, `activity` Activity, `checklist.title` Checklist {done}/{total} (`Checklist 2/4`, said as a function of the steps done
and in all),
`checklist.progress` Checklist done.

## Where sokkel-egui differs today

As of 8aa9603, built. BoardItemPanel after sokkel-ui's, standing on the side panel's sidebar with no
ground of its own: a head (PaneHeader at PaneHeaderSize::Lg) padded 16 across and 12 down, at least
density.panel-head tall, a 1 rule in border under it, holding in a column 8 apart the code in the
code face at text.xs in muted-foreground, cut short; the title in the detail-title role in
section-head-ink, wrapping; and, with state or labels, a line 6 apart that wraps: the column's chip
(Badge secondary: 20 tall, 6 across, its 12 icon 4 before the label, radius-chip, text.badge,
secondary ground and secondary-foreground ink), then the app's labels (a closure, as the web's
labels node). Then description, fields, checklist and activity, each a panel section (16 by 12, its
pieces 8 apart, the heading in text.xs at font-weight-medium (450), uppercase, tracked 0.025em, in
board-item-panel's heading ink (faint), a 1 rule in border under each but the last), drawn only when
given and not empty: the description in text.sm on lines 24 tall in foreground; the fields a
DescriptionList with its term column as wide as the longest term; the activity a Timeline, oldest
first as given. BoardChecklist (also its own widget): heading words.title (Checklist 2/4, thousands
grouped), a Progress 4 tall in muted, fully round, filled in primary as far as the share done, named
words.progress and said as a progress indicator with its percent; then the steps reaching 4 past the
section's padding on each side, each a Checkbox field (the whole row its label, 8 across, 6 down, 10
between box and words, radius-control, label in the body role on lines 20 tall, the 16 box radius-sm
2 under the row's top with an input edge, input/30 in dark, checked primary with a 14 check in
primary-foreground); a done step's words in muted-foreground and struck through
(Checkbox::quiet_checked). Hover washes the row in hover. With on_step_change (on the panel
on_checklist_change) a press anywhere on the row, or Space or Enter on a box reached by Tab, ticks
or unticks it and the change is returned (ChecklistChange { index, done } in
BoardItemPanelResponse::checklist_change) for the app to keep, as onChecklistChange; the focus ring
(ring, 2 wide, 2 off) from the keyboard only, as a press gives no focus. Without it every step is
read only: row, box and words once at disabled-opacity, out of Tab's reach, the cursor not-allowed.
Every word is a field of BoardItemPanelWords (description, fields, activity, checklist) and
BoardChecklistWords (title a closure of done and total, progress). The description wraps as
text-pretty does, and the bar shows no tooltip. Nothing differs.
