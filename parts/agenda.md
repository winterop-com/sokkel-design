# Agenda

Several days' events as one list, a calendar's agenda: each day under a head that stays at the top while its events scroll under it, Today or Tomorrow said beside the date, then its events as a day's list draws them (all-day ones first, then each timed one with its times, its calendar's color bar, title and detail, the line at now on today). Days with nothing on them are left out, or listed and said to be empty; when no day has anything, one line says so. The structured spec is [`agenda.json`](agenda.json).

Sources: sokkel-ui `packages/core/src/components/calendar/Agenda.tsx`, `packages/core/src/components/calendar/DayAgenda.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The days in order, one section each, as wide as its container; the app scrolls it. |
| head | A day's head: the date in the action text, with Today or Tomorrow after it in muted-foreground, over a rule in border; it sticks to the top of the scrolling container on the background while its day's events pass under it. Today's date is in primary-ink. |
| events | The day's events as a day's list draws them: each row its times in a column, its calendar's color as a bar, its title and its detail, pressable when the app gives details. Each day's events are the calendar's day list, with its words (calendar.allDay for All day), not a part of their own. |
| now | On today, a line in critical at the place of now among the events, the time in critical-ink before it. |
| empty | A line in muted-foreground, centered: the empty word for the whole list, or for a day listed with nothing on it. |

## Options

- `days`: The days it lists, in order.
- `events`: The events, each with a start and an end, all day or timed.
- `now`: The current time, for Today, Tomorrow and the line at now.
- `emptyDays` (`hide` or `show`; `"hide"` by default): Days with nothing on them: left out, or listed with a line saying so.
- `renderDetail`: What an event's popover holds; pressing an event opens it.
- `openEvent`: The id of the event whose details are open, held from outside with onOpenEventChange.
- `onSelectEvent`: Hears an event pressed, without details.

## States

- rest: The days and their events.
- today: Today's head: its date in primary-ink, Today after it, the line at now among its events. Reached by now on a listed day.
- empty: No day has anything: the one empty line. Reached by no events on any day, with emptyDays hide.

## Paints

- head at rest: ground `background`, ink `foreground`, rule `border`.
- head at today: ink `primary-ink`.
- empty at rest: ink `muted-foreground`.

## Keyboard

- Tab: Reaches each event in turn; Enter or Space opens its details.

## Words

- `day`: "Thursday 3 December" (formats; no catalog message)
- `today`: "Today" (`agenda.today`)
- `tomorrow`: "Tomorrow" (`agenda.tomorrow`)
- `empty`: "Nothing scheduled" (`agenda.empty`)

## Cells

A head is a row, its rule the row under it, days a blank row apart at regular. An event is a row: the focus mark's column, the times (24-hour, or All day), rule-start in the calendar's color as the bar, the title, two columns, the detail. The line at now is a row: the time in critical-ink, then rule in critical. The heads stay at the top as two rows drawn over the list; the container's scroll keys move it.

## Where each renderer stands

- sokkel-egui: As of 5532f68: no such part.
- sokkel-tui, as of edd2ec6: built. All day from calendar.allDay; the details popover is the app's,
  anchored by Agenda::event_area.
