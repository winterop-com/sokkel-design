# Time range picker

The range that a dashboard covers. A trigger names the current range and opens a popover, with a
column of presets beside a calendar for a custom span. A preset applies immediately. A custom span
applies with Apply. With `times`, a custom span starts and ends at a time of day.

`min`, `max` and `maxDays` keep a range to the days that an app can show. The structured spec is
[`time-range-picker.json`](time-range-picker.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/TimeRange.tsx` (`TimeRangePicker`,
`RangePreset`, `TimeRangeValue`, `TimeRangeWords`), `TimeRange.shared.ts` (`DEFAULT_PRESETS`,
`TIME_RANGE_WORDS`, `rangeLabel`, `presetSpan`, `presetFits`, `rangeFits`, `closedDays`),
`range-times.tsx` (`RangeTimes`), `ui/calendar.tsx`, `ui/popover.tsx`,
`ui/popover-engine.ts`, `TimeField.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| trigger | parts/button outline at sm: calendar-range, the name of the range, a chevron in `muted-foreground`, 6 apart |
| popover | The look of the popup, at the end of the trigger, no padding: presets, then the custom column |
| presets | 160 wide, padded 6, 2 apart, a `border` rule at its end |
| preset | 32 tall, 8 across, `radius-md`, `text.sm`. When selected, it is on `secondary` at 450. When the pointer is over it, it is on `hover`. When it is off, it is at `disabled-opacity` |
| custom | Beside the presets from sm (640) |
| heading | `words.custom` at 450, and with `maxDays` `words.longest` at its end, 12 apart, `text.xs`, `muted-foreground`, 12 across and 10 over |
| calendar | The calendar of parts/date-field over two months (side by side from md): the ends of the span filled `primary`, the days between on `muted` |
| times | With `times`: two parts/time-field fields 12 apart, `words.start` and `words.end`, 12 across and 10 down under a `border` rule |
| foot | A `border` rule, then Apply at its end, padded 8 |
| apply | parts/button default at sm. It waits, faded, until a span is in the limits |
| spinner | In the place of the calendar while it loads: 424 by 288, `muted-foreground` |

## The presets and the limits

- A relative preset (`days`, or a default one's own: the last hour is `1 / 24`) ends on `today`. If
  `max` is before today, it ends on `max`. It keeps its length (`presetSpan`).
- An absolute preset (`from` and `to`) covers its own days.
- A preset is off if it would include a day before `min`, a day after `max`, or more days than
  `maxDays` (`presetFits`). It is never made shorter. Tab can still move to it. If it is longer than
  `maxDays`, `words.longest` describes it.
- In the calendar, the reader cannot select the days outside `min` and `max`. When only a first day
  is selected, the reader also cannot select a day that is further from it than `maxDays` allows
  (`closedDays`).
- With `times`, a custom span is the whole of its days (00:00 to 23:59) until the reader changes a
  time. Apply waits for an end that is after the start.

## Options

`value` (the id of a preset, or `from` and `to`), `onValueChange`, `presets` (if it is not given,
the default presets), `defaultMonth`, `today`, `times`, `clock` (24 or 12), `min`, `max`, `maxDays`,
`open` (with `defaultOpen` and `onOpenChange`), `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | the trigger |
| open | the popover. The selected preset has the focus, or the first preset while the range is a custom span |
| hover | a preset on `hover` |
| focus (keyboard) | a preset: the focus outline in `ring`, `focus-ring-width`, no offset |
| chosen | the preset on `secondary` at 450 |
| off | a preset at `disabled-opacity`, the cursor not-allowed |
| waiting | Apply at `disabled-opacity`, the cursor not-allowed |
| picked | the ends of the span on `primary` in `primary-foreground`, the days between on `muted` |
| loading | the spinner in the place of the calendar |

## Keyboard

- Enter or Space on the trigger opens the popover. The selected preset gets the focus, or the first
  preset while the range is a custom span.
- Tab moves through the presets, the calendar, the time fields and Apply.
- Enter or Space on a preset applies it and closes the popover. On a preset that is off, they do
  nothing.
- The arrows move the day in the calendar, and Enter or Space selects it (the calendar of
  parts/date-field).
- Enter or Space on Apply applies the span and closes the popover. While Apply waits, they do
  nothing.
- Escape closes the popover and applies nothing. The trigger gets the focus again.

## In cells

The form in cells follows sokkel-tui's proposals c130 to c133. See `renderers` in the JSON.

## Words

`custom` Custom range, `apply` Apply, `start` Start time, `end` End time, `between` {from} to {to},
`lastHours` Last hour, Last {count} hours, `lastDays` Last day, Last {count} days, `longest` At most
{count} day(s). Message ids `timeRange.*`. `rangeLabel` writes a custom span in the locale of the
app (Oct 3 to Oct 17, 2026; with times Oct 3, 09:00 to Oct 17, 2026, 17:30). `between` joins its
ends.

## Where sokkel-egui differs today

Partial as of ed5558c: the trigger, the presets, the calendar over two months, times, limits and
words are built. These are not built:

- **The calendar's arrow keys:** the reader can select a day only with the pointer.
- **Loading:** there is no loading state. The calendar is always drawn.

## Where sokkel-tui differs today

Built as of a68d7cd. It is read in cells as its proposals c130 to c133 say. See `renderers` in
[`time-range-picker.json`](time-range-picker.json).

## Where sokkel-gpui differs today

As of e224d77: built.

- The calendar is in the crate. Thus only an app that itself waits for something sets `loading`.
