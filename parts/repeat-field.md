# Repeat field

How an event repeats, as the form of an event asks it. The reader first selects a rule, which is named from the first day of the event. The rules are:

- does not repeat
- every day
- every weekday
- every week on its weekday
- every month on its date
- every year on its day
- custom

A custom rule repeats after a number of days, weeks, months or years. For weeks, the reader also toggles the weekdays. Then the reader selects when the rule ends: never, on a last day, or after a number of times. A line under the fields gives the rule in words.

The value of the field is a rule. The repeat module of the calendar makes the times of the event from it. The structured spec is [`repeat-field.json`](repeat-field.json).

Sources: sokkel-ui `packages/core/src/components/calendar/RepeatField.tsx`, `packages/core/src/components/calendar/repeat.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| choice | A select field (parts/select) under the label. Its options are the ready rules, named from the first day, and Custom. |
| every | With Custom: a number field (parts/text-field) for the number, 1 to 99, with its stepper. Beside it is a select of the period (days, weeks, months, years, in the word form for the selected number). There are two columns from the small width, and one below it. |
| weekdays | With Custom and weeks: On, then a toggle for each weekday, from the first day of the week. A toggle is round, 32 across, 6 apart, with its short name in it. A pressed toggle is filled in primary. A toggle that is not pressed is a field with its edge. The last pressed weekday stays pressed. |
| ends | When the event repeats: a select of how it ends. For On a day, a date field of the last day is beside it, no earlier than the first day. For After, a number field of the times, 1 to 999, is beside it. |
| summary | When the event repeats: the rule in one line in muted-foreground (words.describe). Its end comes after it in words.withEnd (words.endsCount, or words.endsUntil over words.lastDay). A screen reader reads the line again when it changes. |

## Options

- `value`: The rule (its frequency, interval, weekdays, last day or count), or null for an event that does not repeat. The app keeps the value and changes it with onValueChange.
  - A renderer keeps the rule in the types of its platform. Its last day and the first day are days, and the interval is a whole number, 1 for every one. Its repeat module may give the days that a rule falls on. The app then puts the time of day of the first start on them.
  - The field that a reader sees and its choices are the same (open questions, decision 15).
- `first`: The first start of the event. The ready rules are named from it.
- `weekStartsOn` (`0` or `1`; `"1"` by default): The weekday that the toggles and the calendar of the last day start on: 1 for Monday, 0 for Sunday.
- `today`: The day that the calendar of the last day marks as today.
- `disabled` (`false` by default): Turns every field and toggle off.

## Layout

- gap: `12`
- toggle: `32`
- toggleGap: `6`

## States

- rest: There is only the choice: the event does not repeat.
- repeating: A ready rule is selected. The ends and the summary are under the choice. Reached by a selected ready rule, or value.
- custom: Custom is selected. The part shows every and the period, and the weekdays for weeks. Reached by a selection of Custom, or a value that is no ready rule.
- pressed: A weekday is toggled on. It is filled in primary. Reached by pressing a weekday.
- disabled: The part is off. Reached by disabled.

## Paints

- weekdays at rest: ground `field`, edge `input`, ink `foreground`.
- weekdays at pressed: ground `primary`, edge `primary`, ink `primary-foreground`.
- summary at rest: ink `muted-foreground`.

## Keyboard

- Tab: Moves to the choice, then to each field and weekday toggle in sequence.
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
- `describe`: "Every 2 weeks on Monday and Thursday" (`repeatField.describe`). It gets the parts of
  the rule: its frequency (or `weekdays`), its interval, its weekdays, the first day and its day of
  the month. The weekdays are already in the conjunction list of the locale. In sokkel-ui,
  `sayRepeat` makes these from a rule
- `endsCount`: one: "once", other: "3 times" (`repeatField.endsCount`)
- `endsUntil`: "until March 3, 2027" (`repeatField.endsUntil`)
- `lastDay`: "March 3, 2027" (`repeatField.lastDay`)
- `withEnd`: "Every 2 weeks on Monday and Thursday, 10 times" (`repeatField.withEnd`)

## Cells

Its select, number and date fields use the cells of those parts. The stepper of the number field has no cell form: Up and Down step the field. A weekday toggle is a one-row control 4 columns wide between edge glyphs, with a column between toggles. The round shape has no cell form. There are two columns of fields from the small width.

## Where each renderer stands

- sokkel-egui, as of 8aa9603: built. RepeatField follows the part of sokkel-ui, with its parts 12
  apart.
  - The choice is a Select in a Field under Repeats. Its options are the ready rules, named from the
    first day, and Custom. The ready rules are Does not repeat, Every day, Every weekday, Every week
    on Thursday, Every month on the 3rd, Every year on December 3.
  - With Custom, there are two Columns from 160 (min sm) as a fields grid. Every is a NumberField of
    1 to 99 with its stepper, beside a Select of the period, in the word form for the selected
    number.
  - The stepper is Minus and Plus, control-xs, 4 apart and 4 from the end. It is off at a bound and
    never takes the focus.
  - For weeks, On (label role) is 8 over a round toggle for each weekday from week_start. The
    toggles are 32 across and 6 apart, each with its short name in the head role. A toggle is
    painted from repeat-field.base.rest.weekdays and .pressed.weekdays (hover on the hover ground),
    with the focus ring around it. Enter and Space press it. A screen reader gets it as a button
    with its full name and its pressed state. The last pressed weekday stays pressed.
  - When the event repeats, there is Ends, a Select of Never, On a day and After a number of times.
    Beside it is a DateField of the last day, or a NumberField of 1 to 999 times with its stepper.
  - The first day is the min of the DateField: the calendar fades the days before it, and the reader
    cannot select them. Its weeks start from week_start.
  - A ready rule keeps the end that it had. On a day starts a month after the first day, and After
    starts at 10.
  - Under the fields is the rule in one line in the body role, with its ink from
    repeat-field.base.rest.summary. It is words.describe, then words.withEnd with endsCount or
    endsUntil over lastDay, in a Status node with a polite live region.
  - The weekday toggles are a group that On names.
  - disabled fades the whole part at disabled-opacity, and the part takes no input. The number and
    date fields are then on the disabled ground.
  - Every word is a field of RepeatFieldWords (the phrases as closures), which also contains the
    words of the number and date fields.
  - The part includes the repeat module: RepeatRule, repeat_line, describe_repeat, repeat_days and
    ordinal.
  - The phrases are the en-US words of repeatField.*: Every year on December 3, March 3, 2027.
    Weekdays are listed with a comma before and (Monday, Wednesday, and Friday).
- sokkel-tui, as of 248f24e: built. It has the end words: endsCount, endsUntil, lastDay and withEnd.
  The phrases are the en-US words of repeatField.*: Every year on December 3, March 3, 2027.
  Weekdays are listed with a comma before and (Monday, Wednesday, and Friday).
- sokkel-gpui, as of e224d77: built. The weekdays in the line of the rule are joined with an English
  "and", because no message contains a list.
