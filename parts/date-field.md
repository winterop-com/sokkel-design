# Date field

A date that a user types in one format, with a calendar beside it to pick from. The value is a day with
no time and no zone, `YYYY-MM-DD`, in all cases, also if `format` is different. The field reads the typed
text by that format only (it always reads a pasted ISO date). When the field loses the focus, it writes
the date in the format again. Text that is not a date makes the value null, and the field shows this as
an issue when it loses the focus.

A date outside `min` and `max` is kept, and the field shows the issue at once, with an action that puts
in the bound. The calendar offers no such date. An optional field with a date has a clear button that
empties it. The label, help and issue mark are [parts/text-field](text-field.md)'s, so the form never
changes height (principle 12). The structured spec is [`date-field.json`](date-field.json).

Sources: sokkel-ui `packages/core/src/components/DateField.tsx` (`DateField`, `DateFieldProps`,
`DateFieldWords`), `entry.tsx` (`TypedField`, the frame and its buttons, `FRAME_BUTTON`),
`pickers.tsx` (`Picker`), `day-pick.tsx` (`DayPick`, `prefetchCalendar`), `ui/calendar.tsx`,
`Field.tsx`, `lib/dates.ts` and `lib/issue-edge.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| field | parts/text-field's frame: label, hint, required mark, description, help, fallback, issue mark |
| control | The frame: `density.control` tall, 10 across (4 at the end while it has buttons), `radius-control`, on `field` with an `input` edge. The buttons are 4 apart |
| input | The date in the field's format, in tabular figures. Its placeholder is the format in lower case |
| clear | With an optional field that has text: a control-xs square button with an x, `words.clear` |
| pick | A control-xs square button with a calendar, `words.pick`, which opens the calendar |
| calendar | The popup under the frame, on the popup's look, padded 8: one month, with the focus on the chosen day. On some platforms, a popup does not get the focus. There, the field may keep the calendar's place (the day with the ring). The focus then stays on the input or the pick button (sokkel-egui's proposal f22) |
| day | A cell 28 square (32 below 768), `radius-md` |
| spinner | In the calendar's place while the calendar loads the first time, 224 by 288 |

## Options

The field has these options:

- `value` with `onValueChange`, or `defaultValue` (`YYYY-MM-DD` or null)
- `format` (`YYYY-MM-DD` by default, or such as `DD.MM.YYYY` and `MM/DD/YYYY`)
- `min` and `max`
- `today`
- `weekStartsOn` (1 Monday, the default, or 0 Sunday)
- `open` with `onOpenChange`, or `defaultOpen`
- `placeholder`
- parts/text-field's `label`, `hint`, `description`, `help`, `fallback`, `required`, `requiredMark`,
  `error`, `issues`, `disabled`, `readOnly`, plus `onIssueChange` and `mono`.

`DateTimeField` is the same day with a time. It shares the typed field and is not in this spec.

If a renderer's parts have no callbacks, the field returns its own issue in each frame while it has the
issue. When the issue is gone, it returns none. This is in place of `onIssueChange` (sokkel-egui's
proposal f20).

- `reason`: Why the field cannot be used now, in the app's words. The field is disabled, but it stays in the tab order as one group named by its label. It shows the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues are shown. mark: the issue mark at the control's end with its popover, so a form never changes height. below: each issue is a line under the control, for a narrow place where there is no room for the mark. The line has its icon and text in the tone's ink (critical-ink, warning-ink) at text.help, with its detail and actions after it.

- `zone`: The IANA zone in which a day is read when valueAs is instant: Europe/Oslo, UTC. If a renderer has no zone database, the app may give it the zone's rules (sokkel-egui's proposal f21).
- `valueAs` (`day`, `instant`), `day` by default: What the value is. day: a day with no zone (2026-11-09). instant: an ISO 8601 instant. The field reads it as the day that it falls on in zone. The field gives it back as that day's first moment there (2026-11-08T23:00:00Z for 9 November in Oslo). The value, min and max are then instants.

## States and tokens

| State | Paint |
|---|---|
| rest | `field` ground, `input` edge, `foreground` |
| focus (any) | `ring` edge and a 1px `ring` ring, when the focus is anywhere in the frame |
| disabled | `input/50` ground at `disabled-opacity`, no buttons, cursor not-allowed |
| invalid | `critical/80` edge. With focus, `critical` and the invalid ring |
| warning | `warning/80` edge. With focus, `warning` and a 1px `warning/25` ring |
| frame button | `muted-foreground`. On hover, `foreground` on `hover`. With keyboard focus, the focus outline in `ring`, `focus-ring-width` wide, drawn `focus-ring-offset` inside the button (`outline-offset-focus-inset` on `FRAME_BUTTON`, `entry.shared.ts`). The pick button is on `hover` while open |
| calendar | the popup's look: `popover`, a `border-strong` edge, `radius-surface` |
| chosen day | `primary` in `primary-foreground` |
| today | `muted` in `foreground` |
| shut day | `muted-foreground` at `disabled-opacity` |
| focused day | the focus outline in `ring`, `focus-ring-offset` off |

## Keyboard

- Tab reaches the input, the clear and the pick buttons, then the issue mark.
- Alt+ArrowDown in the input opens the calendar.
- In the calendar, the arrows move by a day or a week, and PageUp and PageDown by a month. Home and End
  move to the week's ends. Enter or Space picks the day and closes the calendar. Escape closes it, and the
  focus goes back to the pick button.

## Words

parts/text-field's words, then `unreadable` Enter a date, `example` As in {sample}., `under` Enter {min}
or later, `over` Enter {max} or earlier, `use` Use {bound}, `pick` Choose a date, `clear` Clear. Each
bound and example is in the field's format.

## Where sokkel-egui differs today

As of ff63c38, built. DateField is over the typed field (entry.rs).

- **The day.** A user types it in its format (YYYY-MM-DD by default, or DD.MM.YYYY, MM/DD/YYYY and the
  like). The field writes it in the format again when it loses the focus. A user can also pick it from
  the calendar under the frame. The calendar lines up with the frame's start, and its weeks start from
  week_start.
- **Instants.** valueAs instant is DateField::instant with a Zone (proposal f21). Its bounds are instants
  too.
- **Bounds.** A day outside min and max is kept. The field shows the issue with the action that puts the
  bound in. The calendar disables the days beyond the bounds.
- **Issues.** Text that does not read as a date is kept, and the issue shows when the field loses the
  focus. DateFieldResponse returns the field's own issue in each frame (proposal f20). The issues show in
  the issue mark or below, and the app keeps issue_open.
- **Buttons.** The frame's buttons are control-xs square, 4 apart and 4 inside its end, past the mark's
  room. They are the clear button, while an optional field has text, and the pick button.
- **Other options.** Required has the star or the word. There are also hint, description, help, fallback,
  error and issues, mono, enabled and reason. With read_only, there are no buttons, but a user can focus
  the field and select its text. The app keeps open.
- **Keys.** Alt+ArrowDown opens the calendar. The field takes the calendar's keys (the arrows, PageUp,
  PageDown, Home, End, Enter, Space, and Escape), while the focus stays where it was (proposal f22).
  Escape closes the calendar, and the focus is on the pick button.

The calendar draws on the frame in which it opens, with no spinner (proposal f23).

## Where sokkel-tui differs today

As of f137bfe: built. It follows proposal c12. The pick button is chevron-down (no calendar icon), and Down
opens the calendar. A disabled day is in faint. The month and weekday names are sokkel-tui's words, which
the spec does not have.

## Where sokkel-gpui differs today

As of e224d77: built.
