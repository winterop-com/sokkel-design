# Board item panel

One work item of a board in a side panel's tab, in two parts that work together. `BoardItemPanel` draws a
head: the item's code over its title, then a line with its column's chip and its labels. Its description,
fields, checklist and activity follow. Each is a section of its own (as parts/detail-pane draws them),
drawn only when it is given.

`BoardChecklist` is the checklist as such a section. Its heading shows the number of steps done and the
number of steps in all, and a bar fills to the same share. Each step is a checkbox field
([parts/checkbox-field](checkbox-field.md)) that ticks it. The words of a done step are struck through
and quiet. The app keeps the checklist: a tick calls `onStepChange`, and without it the steps are read
only. The structured spec is [`board-item-panel.json`](board-item-panel.json).

Sources: sokkel-ui `packages/core/src/components/board/BoardItemPanel.tsx` (`BoardItemPanel`,
`BoardChecklist`, `ChecklistStep`, their props and words), `PaneHeader.tsx` (`size="lg"`),
`SidePanel.tsx` (`PanelSection`), `CheckboxField.tsx` (`quiet="checked"`), `ui/checkbox-look.tsx`,
`ui/progress.tsx` and `ui/badge.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| head | Padded 16 by 12, at least `density.panel-head` tall, with a 1px `border` rule under it. The code, title and chips are 8 apart |
| code | `text.xs` in the code face, `muted-foreground` |
| title | `text.detail-title` in the heading face, `section-head-ink`, wrapping |
| chips | The column's chip, then the labels, 6 apart, wrapping |
| state chip | A secondary badge: 20 tall, 6 across, the icon 12 and 4 before the label, `radius-chip`, `text.badge` |
| section | Description, Fields, Checklist, Activity: parts/detail-pane's section |
| description | `text.sm` on lines 24 tall |
| progress | A track 4 tall in `muted`, fully round, named `words.checklist.progress` |
| fill | The track's fill in `primary`, as far as the share of steps done |
| step | [parts/checkbox-field](checkbox-field.md)'s row with quiet checked: 8 across, 6 down and up, 10 between box and words, `radius-control`, `text.sm`. The steps go 4 into the padding |
| box | 16 square, `radius-sm`, an `input` edge. When checked, `primary` with a 14 check in `primary-foreground` |

## Options

`BoardItemPanel`: `code`, `title`, `state` (`{ label, icon? }`), `labels`, `description`, `fields`,
`checklist` (`{ text, done }`), `onChecklistChange`, `activity`, `words`. `BoardChecklist`: `steps`,
`onStepChange`, `words`.

## States and tokens

| State | Paint |
|---|---|
| hover | A step's row on `hover` |
| focus (keyboard) | A step's box: the focus outline in `ring`, `focus-ring-width`, `focus-ring-offset` off |
| checked | The box is `primary` with its check in `primary-foreground`. The words are `muted-foreground`, struck through |
| read only | No `onChecklistChange`: the row and its box are at `disabled-opacity`, with the cursor not-allowed |

In dark, the empty box has a wash of `input/30`.

## Keyboard

- Tab moves from box to box. Space or Enter ticks the step or clears the tick.

## Words

`description` Description, `fields` Fields, `activity` Activity, `checklist.title` Checklist
{done}/{total} (`Checklist 2/4`, a function of the steps done and the steps in all), `checklist.progress`
Checklist done.

## Where sokkel-egui differs today

As of 8aa9603, built. BoardItemPanel follows sokkel-ui's. It stands on the side panel's sidebar and has
no ground of its own. Its head (PaneHeader at PaneHeaderSize::Lg) is padded 16 across and 12 down. It is
at least density.panel-head tall, with a 1 rule in border under it. The head has these pieces in a
column, 8 apart:

- the code in the code face at text.xs in muted-foreground, cut with an ellipsis
- the title in the detail-title role in section-head-ink, wrapping
- with state or labels, a line that wraps, its pieces 6 apart. They are the column's chip, then the
  app's labels (a closure, as the web's labels node). The chip is Badge secondary: 20 tall, 6 across,
  its 12 icon 4 before the label, radius-chip, text.badge, secondary ground and secondary-foreground
  ink.

Then come description, fields, checklist and activity. Each is a panel section, drawn only when it is
given and not empty. A section is 16 by 12, with its pieces 8 apart and a 1 rule in border under each
section but the last. Its heading is in text.xs at font-weight-medium (450), uppercase, tracked 0.025em,
in board-item-panel's heading ink (faint).

The description is in text.sm on lines 24 tall in foreground, and wraps as text-pretty does. The fields
are a DescriptionList with its term column as wide as the longest term. The activity is a Timeline,
oldest first as given.

BoardChecklist is also its own widget. Its heading is words.title (Checklist 2/4, thousands grouped). Its
Progress is 4 tall in muted, fully round, filled in primary as far as the share done. It is named
words.progress, and a screen reader reads it as a progress indicator with its percent. The bar shows no
tooltip.

Then come the steps, which go 4 past the section's padding on each side. Each is a Checkbox field, and
the whole row is its label. The row is 8 across and 6 down, with 10 between box and words, and
radius-control. Its label is in the body role on lines 20 tall.

The 16 box is radius-sm, 2 under the row's top, with an input edge, and input/30 in dark. When
checked, it is primary with a 14 check in primary-foreground. A done step's words are in
muted-foreground and struck through (Checkbox::quiet_checked). On hover, the row has a wash in hover.

With on_step_change (on the panel, on_checklist_change), a press anywhere on the row ticks the step or
clears the tick. Space or Enter on a box that Tab reached does the same. The change is returned
(ChecklistChange { index, done } in BoardItemPanelResponse::checklist_change) for the app to keep, as
onChecklistChange. The focus ring (ring, 2 wide, 2 off) shows from the keyboard only, because a press
gives no focus. Without on_step_change, every step is read only. Its row, box and words together are at
disabled-opacity once, Tab does not reach it, and the cursor is not-allowed.

Every word is a field of BoardItemPanelWords (description, fields, activity, checklist) and
BoardChecklistWords (title a closure of done and total, progress). Nothing differs.

## Where sokkel-tui differs today

As of f137bfe: built. It follows proposal c13. The sections are as parts/detail-pane's, and the bar is one row
of rule-heavy. When read only, the box is in faint and the words are in muted-foreground, because the step's
faded.readOnly has no colors.

## Where sokkel-gpui differs today

As of e224d77: built.
