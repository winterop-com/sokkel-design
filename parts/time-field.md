# Time field

A time of day typed on a 24 or a 12-hour clock, with a list of times beside it to pick from. The
value is a time on the wall clock with no zone, `HH:mm` (or `HH:mm:ss` with `seconds`), on either
clock. `930`, `9.30` and `9:30 pm` all read: hours, minutes and seconds split by `:` or `.`, or typed
as digits in a row, and a period word at the end (or its first letter) reads the hour on a 12-hour
clock whichever clock the field writes. What reads is written again on the field's clock once the
field is left; text that is not a time makes the value null and is said once the field is left.
A time outside `min` and `max` is kept and said at once, with an action that puts in the bound, and
the list offers only the times between them, every `step` minutes from midnight. `zone` names the
zone after the input, as words only. An optional field that holds a time empties with a clear
button. The label, help and issue mark are [parts/text-field](text-field.md)'s, and the frame is
[parts/date-field](date-field.md)'s, so the form never changes height (principle 12). The structured
spec is [`time-field.json`](time-field.json).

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
| clear | With an optional field that holds text: a control-xs square button with an x, `words.clear` |
| pick | A control-xs square button with a clock, `words.pick`, opening the list |
| list | The popup under the frame, on the popup's look: 128 wide, padded 6, at most 256 tall, the times 2 apart. Where the platform's popup takes no focus, the field may hold the list's place, the time it rings, while the focus stays on the input or the pick button (sokkel-egui's proposal f22) |
| time | One time without seconds: 32 tall, 8 across, `text.sm`, `radius-md`; the chosen one on `secondary` at 450 |

## Options

`value` with `onValueChange`, or `defaultValue`; `clock` (24, the default, or 12); `seconds` (off);
`step` (30 minutes); `zone`; `min` and `max`; `open` with `onOpenChange`, or `defaultOpen`;
`placeholder`; and parts/text-field's `label`, `hint`, `description`, `help`, `fallback`,
`required`, `requiredMark`, `error`, `issues`, `disabled`, `readOnly`, plus `onIssueChange` and
`mono`.

Where a renderer's parts hold no callbacks, the field gives its own issue out each frame it holds
it, and none once it is gone, in place of `onIssueChange` (sokkel-egui's proposal f20).

- `reason`: Why it cannot be used now, in the app's words: the field is shut as disabled, yet stays in the tab order as one group named by its label, and says the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.
- `issuePlacement` (`mark`, `below`), `mark` by default: Where the issues are said: mark, the issue mark at the control's end with its popover, so a form never changes height; below, each issue a line under the control, its icon and text in the tone's ink (critical-ink, warning-ink) at text.help, its detail and actions after it, for a narrow place where the mark has no room.

## States and tokens

| State | Paint |
|---|---|
| rest | `field` ground, `input` edge, the page's ink |
| focus (any) | `ring` edge and a 1px `ring` ring, focus anywhere in the frame |
| disabled | `input/50` ground at `disabled-opacity`, no buttons, cursor not-allowed |
| invalid | `critical/80` edge; with focus `critical` and the invalid ring |
| warning | `warning/80` edge; with focus `warning` and a 1px `warning/25` ring |
| frame button | `muted-foreground`; hover on `hover` in `foreground`; keyboard focus the focus outline in `ring`, `focus-ring-width` wide, drawn `focus-ring-offset` inside the button (`outline-offset-focus-inset` on `FRAME_BUTTON`, `entry.shared.ts`); the pick button on `hover` while open |
| list | the popup's look: `popover`, a `border-strong` edge, `radius-surface` |
| time | hover on `hover`; chosen on `secondary` at 450; keyboard focus the outline in `ring`, `focus-ring-width` |

## Keyboard

- Tab reaches the input, the clear and the pick buttons, then the issue mark.
- Alt+ArrowDown in the input opens the list.
- In the list ArrowUp and ArrowDown move to the time before or after, stopping at the ends, Home and
  End go to the first and the last; Enter or Space picks the time (with `:00` when the field takes
  seconds) and closes the list; Escape closes it, focus back on the pick button.

## Words

parts/text-field's words, then `unreadable` Enter a time, `example` As in {sample}. (14:30, or
14:30:00, written on the field's clock), `under` Enter {min} or later, `over` Enter {max} or earlier,
`use` Use {bound}, `pick` Choose a time, `clear` Clear, and the 12-hour clock's period words
`periods.am` AM and `periods.pm` PM (catalog ids `timeField.periods.0` and `.1`).

## In cells

The control is one row with parts/text-field's edge glyphs, the zone after the input, then the clear
(`x`) and the pick (the clock icon), one column each, their words said in the status line while
they have focus. The list is a box under the control, 16 columns inside its edge and at most 8 rows,
one time a row, the chosen one bold on its flat ground, the focused one with `focus-mark` at its
start.

## Where sokkel-egui and sokkel-tui differ today

- sokkel-egui, as of ff63c38: built. TimeField over the typed field (entry.rs): hh:mm on the 24-hour
  clock, or the 12-hour clock with the words' periods (twelve_hour), and seconds; 930, 9.30 and 9:30
  pm read, and what reads written on the field's clock once the field is left; zone written after
  the input; min and max, a time outside them kept and said with the action that puts the bound in,
  the list offering none beyond them; the clear button and the pick button control-xs square, 4
  apart; the list lined up with the frame's start, 128 wide, padded 6, its times 32 tall in text.sm
  2 apart, the chosen one on secondary at 450, at most 256 tall, opening on the chosen time or the
  first after it; the field's own issue answered each frame in TimeFieldResponse (proposal f20);
  required with the star or the word, hint, description, help, fallback, error and issues with the
  issue mark or issues below, issue_open held from outside; mono, read_only, enabled, reason, open
  held from outside; Alt+ArrowDown opening the list, and its keys taken by the field while the focus
  stays on the input or the pick button (proposal f22).
- sokkel-tui, as of f137bfe: built. As its cells note says, the zone a column before the buttons; Down
  opens the list (c12).

## Where sokkel-gpui differs today

As of 07075b4: partial.

- A shut field's name and reason: the tooltip shows the reason, but the keyboard stop around the
  field has neither a role nor a name, so a screen reader that lands on it hears neither the label
  nor the reason.
