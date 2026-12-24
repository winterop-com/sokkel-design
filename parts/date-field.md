# Date field

A date typed in one format, with a calendar beside it to pick from. The value is a day with no time
and no zone, `YYYY-MM-DD`, whatever `format` the field is written in. What is typed is read by that
format alone (a pasted ISO date always reads) and written in it again once the field is left; text
that is not a date makes the value null and is said once the field is left. A date outside
`min` and `max` is kept and said at once, with an action that puts in the bound, and the calendar
offers none. An optional field that holds a date empties with a clear button. The label, help and
issue mark are [parts/text-field](text-field.md)'s, so the form never changes height (principle
12). The structured spec is [`date-field.json`](date-field.json).

Sources: sokkel-ui `packages/core/src/components/DateField.tsx` (`DateField`, `DateFieldProps`,
`DateFieldWords`), `entry.tsx` (`TypedField`, the frame and its buttons, `FRAME_BUTTON`),
`pickers.tsx` (`Picker`), `day-pick.tsx` (`DayPick`, `prefetchCalendar`), `ui/calendar.tsx`,
`Field.tsx`, `lib/dates.ts` and `lib/issue-edge.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| field | parts/text-field's frame: label, hint, required mark, description, help, fallback, issue mark |
| control | The frame: `density.control` tall, 10 across (4 at the end while it holds buttons), `radius-control`, on `field` with an `input` edge; buttons 4 apart |
| input | The date in the field's format, tabular figures; the format in lower case as its placeholder |
| clear | With an optional field that holds text: a control-xs square button with an x, `words.clear` |
| pick | A control-xs square button with a calendar, `words.pick`, opening the calendar |
| calendar | The popup under the frame, on the popup's look, padded 8: one month, the chosen day focused. Where the platform's popup takes no focus, the field may hold the calendar's place, the day it rings, while the focus stays on the input or the pick button (sokkel-egui's proposal f22) |
| day | A cell 28 square (32 below 768), `radius-md` |
| spinner | In the calendar's place while it loads the first time, 224 by 288 |

## Options

`value` with `onValueChange`, or `defaultValue` (`YYYY-MM-DD` or null); `format` (`YYYY-MM-DD` by
default, or such as `DD.MM.YYYY` and `MM/DD/YYYY`); `min` and `max`; `today`; `weekStartsOn` (1
Monday, the default, or 0 Sunday); `open` with `onOpenChange`, or `defaultOpen`; `placeholder`;
and parts/text-field's `label`, `hint`, `description`, `help`, `fallback`, `required`,
`requiredMark`, `error`, `issues`, `disabled`, `readOnly`, plus `onIssueChange` and `mono`.
`DateTimeField`, the same day with a time, shares the typed field and is not in this spec.

Where a renderer's parts hold no callbacks, the field gives its own issue out each frame it holds
it, and none once it is gone, in place of `onIssueChange` (sokkel-egui's proposal f20).

- `reason`: Why it cannot be used now, in the app's words: the field is shut as disabled, yet stays in the tab order as one group named by its label, and says the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues are said: mark, the issue mark at the control's end with its popover, so a form never changes height; below, each issue a line under the control, its icon and text in the tone's ink (critical-ink, warning-ink) at text.help, its detail and actions after it, for a narrow place where the mark has no room.

- `zone`: The IANA zone a day is read in when valueAs is instant: Europe/Oslo, UTC. A renderer that carries no zone database may be given the zone's rules by the app (sokkel-egui's proposal f21).
- `valueAs` (`day`, `instant`), `day` by default: What the value is: day, a day with no zone (2026-11-09); or instant, an ISO 8601 instant, read as the day it falls on in zone and given back as that day's first moment there (2026-11-08T23:00:00Z for 9 November in Oslo); value, min and max are then instants.

## States and tokens

| State | Paint |
|---|---|
| rest | `field` ground, `input` edge, `foreground` |
| focus (any) | `ring` edge and a 1px `ring` ring, focus anywhere in the frame |
| disabled | `input/50` ground at `disabled-opacity`, no buttons, cursor not-allowed |
| invalid | `critical/80` edge; with focus `critical` and the invalid ring |
| warning | `warning/80` edge; with focus `warning` and a 1px `warning/25` ring |
| frame button | `muted-foreground`; hover on `hover` in `foreground`; keyboard focus the focus outline in `ring`, `focus-ring-width` wide, drawn `focus-ring-offset` inside the button (`outline-offset-focus-inset` on `FRAME_BUTTON`, `entry.shared.ts`); the pick button on `hover` while open |
| calendar | the popup's look: `popover`, a `border-strong` edge, `radius-surface` |
| chosen day | `primary` in `primary-foreground` |
| today | `muted` in `foreground` |
| shut day | `muted-foreground` at `disabled-opacity` |
| focused day | the focus outline in `ring`, `focus-ring-offset` off |

## Keyboard

- Tab reaches the input, the clear and the pick buttons, then the issue mark.
- Alt+ArrowDown in the input opens the calendar.
- In the calendar the arrows move by a day or a week, PageUp and PageDown by a month, Home and End to
  the week's ends; Enter or Space picks the day and closes it; Escape closes it, focus back on the
  pick button.

## Words

parts/text-field's words, then `unreadable` Enter a date, `example` As in {sample}., `under`
Enter {min} or later, `over` Enter {max} or earlier, `use` Use {bound}, `pick` Choose a date,
`clear` Clear. Each bound and example is written in the field's format.

## Where sokkel-egui differs today

As of ff63c38, built. DateField over the typed field (entry.rs): the day typed in its format
(YYYY-MM-DD by default, or DD.MM.YYYY, MM/DD/YYYY and the like) and written again in it once the
field is left, or picked from the calendar under the frame, lined up with its start, its weeks from
week_start; valueAs instant through DateField::instant with a Zone (proposal f21), its bounds
instants too; min and max, a day outside them kept and said with the action that puts the bound in,
the calendar shutting the days beyond; text that does not read kept and said once the field is left;
the field's own issue answered each frame in DateFieldResponse (proposal f20); the frame's buttons
control-xs square, 4 apart and 4 inside its end past the mark's room, the clear button while an
optional field holds text and the pick button; required with the star or the word, hint,
description, help, fallback, error and issues with the issue mark or issues below, issue_open held
from outside; mono; read_only, with no buttons, focusable and selectable; enabled; reason; open held
from outside; Alt+ArrowDown opening the calendar, and the calendar's keys (the arrows, PageUp,
PageDown, Home, End, Enter, Space, and Escape closing it with the focus on the pick button) taken by
the field while the focus stays where it was (proposal f22). The calendar draws on the frame it
opens, with no spinner (proposal f23).

## Where sokkel-gpui differs today

As of 07075b4: partial.

- A shut field's name and reason: the tooltip shows the reason, but the keyboard stop around the
  field has neither a role nor a name, so a screen reader that lands on it hears neither the label
  nor the reason.
