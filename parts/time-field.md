# Time field

A time of day typed on a 24 or a 12-hour clock, with a list of times beside it to pick from. The value is
a time on the wall clock with no zone, `HH:mm` (or `HH:mm:ss` with `seconds`), on either clock.

`930`, `9.30` and `9:30 pm` all read. Hours, minutes and seconds are split by `:` or `.`, or typed as
digits in a row. A period word at the end (or its first letter) reads the hour on a 12-hour clock,
whichever clock the field writes. A period word can be in any script. Its case, dots and spaces have no
effect. The first letter counts only when the two words start with different letters. When the user leaves the field, a time that reads is written again on
the field's clock. Text that is not a time makes the value null, and the field shows the issue when the
user leaves it.

A time outside `min` and `max` is kept, and the field shows the issue at once, with an action that puts in
the bound. The list offers only the times between them, every `step` minutes from midnight. `zone` names
the zone after the input, as words only. An optional field that has a time also has a clear button, which
empties it.

The label, help and issue mark are [parts/text-field](text-field.md)'s, and the frame is
[parts/date-field](date-field.md)'s, so the form never changes height (principle 12). The structured spec
is [`time-field.json`](time-field.json).

Sources: sokkel-ui `packages/core/src/components/TimeField.tsx` (`TimeField`, `TimeFieldProps`,
`TimeFieldWords`, `TIME_FIELD_WORDS`), `entry.tsx` (`TypedField`, `FRAME_BUTTON`), `pickers.tsx`
(`Picker`, `TimeList`), `Field.tsx`, `lib/dates.ts` (`readTime`, `formatTime`, `timesOfDay`,
`fitSeconds`) and `lib/issue-edge.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| field | parts/text-field's frame: label, hint, required mark, description, help, fallback, issue mark |
| control | parts/date-field's frame: `density.control` tall, 10 across (4 at the end while it holds buttons), `radius-control`, on `field` with an `input` edge |
| input | The time on the field's clock, tabular figures; `hh:mm`, `hh:mm:ss` or `h:mm AM` as its placeholder |
| zone | With `zone`: its name after the input in `muted-foreground` |
| clear | With an optional field that has text: a control-xs square button with an x, `words.clear` |
| pick | A control-xs square button with a clock, `words.pick`; it opens the list |
| list | The popup under the frame, on the popup's look: 128 wide, padded 6, at most 256 tall, the times 2 apart. Where the platform's popup does not get the focus, the field can keep the list's place, the time with the ring. The focus then stays on the input or the pick button (sokkel-egui's proposal f22) |
| time | One time without seconds: 32 tall, 8 across, `text.sm`, `radius-md`; the chosen one on `secondary` at 450 |

## Options

`value` with `onValueChange`, or `defaultValue`; `clock` (24, the default, or 12); `seconds` (off);
`step` (30 minutes); `zone`; `min` and `max`; `open` with `onOpenChange`, or `defaultOpen`;
`placeholder`; and parts/text-field's `label`, `hint`, `description`, `help`, `fallback`,
`required`, `requiredMark`, `error`, `issues`, `disabled`, `readOnly`, plus `onIssueChange` and
`mono`.

In some renderers, the parts hold no callbacks. There, the field gives its own issue in each frame while
it has it, in place of `onIssueChange`. It gives none when the issue is gone (sokkel-egui's proposal f20).

- `reason`: Why it cannot be used now, in the app's words. The field is disabled, but stays in the tab order as one group named by its label. It shows the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues show. With mark, the issue mark is at the control's end with its popover, so a form never changes height. With below, each issue is a line under the control, for a narrow place where the mark has no room. Its icon and text are in the tone's ink (critical-ink, warning-ink) at text.help, with its detail and actions after it.

## States and tokens

| State | Paint |
|---|---|
| rest | `field` ground, `input` edge, the page's ink |
| focus (any) | `ring` edge and a 1px `ring` ring, focus anywhere in the frame |
| disabled | `input/50` ground at `disabled-opacity`, no buttons, cursor not-allowed |
| invalid | `critical/80` edge; with focus `critical` and the invalid ring |
| warning | `warning/80` edge; with focus `warning` and a 1px `warning/25` ring |
| frame button | `muted-foreground`; hover on `hover` in `foreground`; the pick button on `hover` while open. Keyboard focus is the focus outline in `ring`, `focus-ring-width` wide, drawn `focus-ring-offset` inside the button (`outline-offset-focus-inset` on `FRAME_BUTTON`, `entry.shared.ts`) |
| list | the popup's look: `popover`, a `border-strong` edge, `radius-surface` |
| time | hover on `hover`; chosen on `secondary` at 450; keyboard focus the outline in `ring`, `focus-ring-width` |

## Keyboard

- Tab reaches the input, the clear and the pick buttons, then the issue mark.
- Alt+ArrowDown in the input opens the list.
- In the list, ArrowUp and ArrowDown move to the time before or after, and stop at the ends. Home and End
  go to the first and the last. Enter or Space picks the time (with `:00` when the field takes seconds)
  and closes the list. Escape closes the list, and the focus goes back to the pick button.

## Words

parts/text-field's words, then `unreadable` Enter a time, `example` As in {sample}. (14:30, or 14:30:00,
written on the field's clock), `under` Enter {min} or later, `over` Enter {max} or earlier, `use` Use
{bound}, `pick` Choose a time, `clear` Clear. The 12-hour clock's period words are `periods.am` AM and
`periods.pm` PM (catalog ids `timeField.periods.0` and `.1`).

## In cells

The control is one row with parts/text-field's edge glyphs. The zone is after the input, then the clear
(`x`) and the pick (the clock icon), one column each. While they have the focus, the status line shows
their words. The list is a box under the control, 16 columns inside its edge and at most 8 rows, with one
time a row. The chosen time is bold on its flat ground, and the focused one has `focus-mark` at its start.

## Where sokkel-egui and sokkel-tui differ today

- sokkel-egui, as of ff63c38: built.
  - TimeField is over the typed field (entry.rs): hh:mm on the 24-hour clock, or the 12-hour clock with
    the words' periods (twelve_hour), and seconds. The field reads 930, 9.30 and 9:30 pm. When the user
    leaves the field, a time that reads is written on the field's clock. zone is written after the input.
  - With min and max, a time outside them is kept, and the field shows the issue with the action that puts
    the bound in. The list offers no time beyond them.
  - The clear button and the pick button are control-xs square, 4 apart.
  - The list is aligned with the frame's start, 128 wide, padded 6 and at most 256 tall. Its times are 32
    tall in text.sm, 2 apart, with the chosen one on secondary at 450. The list opens on the chosen time
    or the first after it.
  - TimeFieldResponse gives the field's own issue in each frame (proposal f20).
  - It has required with the star or the word, hint, description, help, fallback, and error and issues
    with the issue mark or issues below. The app can hold issue_open and open from outside. It also has
    mono, read_only, enabled and reason.
  - Alt+ArrowDown opens the list. The field takes the list's keys while the focus stays on the input or
    the pick button (proposal f22).
- sokkel-tui, as of f137bfe: built. As its cells note gives it, with the zone a column before the buttons.
  Down opens the list (c12).

## Where sokkel-gpui differs today

As of e224d77: built.
