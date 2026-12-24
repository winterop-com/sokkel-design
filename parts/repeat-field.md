# Repeat field

How an event repeats, as an event's form asks it: a choice named from the event's first day (does not repeat, every day, every weekday, every week on its weekday, every month on its date, every year on its day, or custom); a custom rule's every so many days, weeks, months or years and, weekly, the weekdays toggled; then when it ends (never, on a last day, or after a number of times), and the rule said in a line under it. Its value is a rule, which the calendar's repeat module turns into the times it falls on. The structured spec is [`repeat-field.json`](repeat-field.json).

Sources: sokkel-ui `packages/core/src/components/calendar/RepeatField.tsx`, `packages/core/src/components/calendar/repeat.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| choice | A select field (parts/select) under the label, its options the ready rules named from the first day, and Custom. |
| every | With Custom: a number field (parts/text-field) of how many, 1 to 99, with its stepper, beside a select of the period (days, weeks, months, years, said in the count chosen), two columns from the small width and one under it. |
| weekdays | With Custom and weeks: On, then a toggle for each weekday from the week's first, round, 32 across, 6 apart, its short name in it; a toggle pressed is filled in primary, one not pressed is a field with its edge. The last weekday pressed stays pressed. |
| ends | Once it repeats: a select of how it ends beside, for On a day, a date field of the last day, no earlier than the first day, or, for After, a number field of the times, 1 to 999. |
| summary | Once it repeats: the rule in one line in muted-foreground (words.describe), its end after it in words.withEnd (words.endsCount, or words.endsUntil over words.lastDay), said again to a screen reader as it changes. |

## Options

- `value`: The rule (its frequency, interval, weekdays, last day or count), or null for an event that does not repeat; held from outside with onValueChange. A renderer holds the rule in its platform's own types (its last day and the first as days, the interval a whole number, 1 for every one), and its repeat module may give the days a rule falls on, the app putting the first start's time of day on them: the field a reader sees and what it can choose are the same (open questions, decision 15).
- `first`: The event's first start, which the ready rules are named from.
- `weekStartsOn` (`0` or `1`; `"1"` by default): The weekday the toggles and the last day's calendar start on: 1 for Monday, 0 for Sunday.
- `today`: The day the last day's calendar marks as today.
- `disabled` (`false` by default): Turns every field and toggle off.

## Layout

- gap: `12`
- toggle: `32`
- toggleGap: `6`

## States

- rest: The choice alone: it does not repeat.
- repeating: A ready rule chosen: the ends and the summary under the choice. Reached by a ready rule chosen, or value.
- custom: Custom chosen: every and the period, and the weekdays for weeks. Reached by Custom chosen, or a value no ready rule is.
- pressed: A weekday toggled on: filled in primary. Reached by pressing a weekday.
- disabled: Turned off. Reached by disabled.

## Paints

- weekdays at rest: ground `field`, edge `input`, ink `foreground`.
- weekdays at pressed: ground `primary`, edge `primary`, ink `primary-foreground`.
- summary at rest: ink `muted-foreground`.

## Keyboard

- Tab: Reaches the choice, then each field and weekday toggle in turn.
- Enter, Space (a weekday toggle has focus): Toggles the weekday.

## Words

- `label`: "Repeats" (`repeatField.label`)
- `never`: "Does not repeat" (`repeatField.never`)
- `daily`: "Every day" (`repeatField.daily`)
- `weekdays`: "Every weekday" (`repeatField.weekdays`)
- `weekly`: "Every week on Thursday" (`repeatField.weekly`)
- `monthly`: "Every month on the 3rd" (`repeatField.monthly`)
- `yearly`: "Every year on December 3" (`repeatField.yearly`)
- `custom`: "Custom" (`repeatField.custom`)
- `every`: "Every" (`repeatField.every`)
- `period`: "Period" (`repeatField.period`)
- `days`: one: "day", other: "days" (`repeatField.days`)
- `weeks`: one: "week", other: "weeks" (`repeatField.weeks`)
- `months`: one: "month", other: "months" (`repeatField.months`)
- `years`: one: "year", other: "years" (`repeatField.years`)
- `on`: "On" (`repeatField.on`)
- `weekday`: "Mo" (`repeatField.weekday`)
- `weekdayName`: "Monday" (`repeatField.weekdayName`)
- `ends`: "Ends" (`repeatField.ends`)
- `endsNever`: "Never" (`repeatField.endsNever`)
- `endsOn`: "On a day" (`repeatField.endsOn`)
- `endsAfter`: "After a number of times" (`repeatField.endsAfter`)
- `until`: "Last day" (`repeatField.until`)
- `count`: "Times" (`repeatField.count`)
- `describe`: "Every 2 weeks on Monday and Thursday" (`repeatField.describe`): given the rule worked out, its
  frequency (or `weekdays`), every so many, its weekdays already listed in the locale's conjunction list,
  the first day and its day of the month; sokkel-ui's `sayRepeat` works them out from a rule
- `endsCount`: one: "once", other: "3 times" (`repeatField.endsCount`)
- `endsUntil`: "until March 3, 2027" (`repeatField.endsUntil`)
- `lastDay`: "March 3, 2027" (`repeatField.lastDay`)
- `withEnd`: "Every 2 weeks on Monday and Thursday, 10 times" (`repeatField.withEnd`)

## Cells

Its select, number and date fields are those parts' cells. The number field's stepper has no cell form: Up and Down step it. A weekday toggle is a one-row control 4 columns wide between edge glyphs, a column apart; round has no cell form. Two columns of fields from the small width.

## Where each renderer stands

- sokkel-egui, as of 8aa9603: built. RepeatField after sokkel-ui's, its parts 12 apart: the choice,
  a Select in a Field under Repeats, its options the ready rules named from the first day (Does not
  repeat, Every day, Every weekday, Every week on Thursday, Every month on the 3rd, Every year on
  December 3) and Custom. With Custom, two Columns from 160 (min sm) as a fields grid: Every, a
  NumberField of 1 to 99 with its stepper (Minus and Plus, control-xs, 4 apart and 4 from the end,
  off at a bound, never taking the focus), beside a Select of the period said in the count chosen;
  for weeks, On (label role) 8 over a round toggle 32 across for each weekday from week_start, 6
  apart, its short name in the head role, painted from repeat-field.base.rest.weekdays and
  .pressed.weekdays (hover on the hover ground), focus ring around it, Enter and Space pressing it,
  said as a button with its full name and its pressed state; the last weekday pressed stays pressed.
  Once it repeats: Ends, a Select of Never, On a day and After a number of times, beside a DateField
  of the last day (min the first day, the calendar fading and shutting the days before it, weeks
  from week_start) or a NumberField of 1 to 999 times with its stepper; a ready rule keeps the end
  it had, On a day starts a month after the first day and After at 10. Under them the rule in one
  line in the body role, ink from repeat-field.base.rest.summary, words.describe then words.withEnd
  with endsCount or endsUntil over lastDay, a Status node with a polite live region. The weekday
  toggles are a group named by On. disabled fades the whole at disabled-opacity and takes no input,
  the number and date fields on the disabled ground. Every word is a field of RepeatFieldWords (the
  phrases as closures), with the number and date fields' own words inside. The repeat module comes
  with it: RepeatRule, repeat_line, describe_repeat, repeat_days and ordinal. The phrases in
  repeatField.*'s en-US words: Every year on December 3, March 3, 2027, and weekdays listed with a
  comma before and (Monday, Wednesday, and Friday).
- sokkel-tui, as of 248f24e: built. The end words: endsCount, endsUntil, lastDay and withEnd. The
  phrases in repeatField.*'s en-US words: Every year on December 3, March 3, 2027, and weekdays
  listed with a comma before and (Monday, Wednesday, and Friday).
- sokkel-gpui, as of 07075b4: partial. The rule said as it changes: gpui has no live region: the
  words stand on an element of the status role, which a screen reader does not say by itself. The
  weekdays in the rule are joined with an English "and", as no message holds a list.
