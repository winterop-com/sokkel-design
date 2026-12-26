# Period picker

The period that a report is made for. A select offers the recent periods of one type, the newest first.
Each row is the period's label, with its id after it in the code face. The last row is Other period,
which opens a text input where the reader can type any id.

The picker reads a typed id by its shape. The value changes only when the id names a period of the type.
Other text gets an issue at once: [parts/text-field](text-field.md)'s issue mark at the input's end, with
a sentence that shows what the type's ids look like. If the list does not have the value, the picker opens
on the typed input.

The trigger and the list are [parts/select](select.md)'s. As a field, the picker is in parts/text-field's
frame. The structured spec is [`period-picker.json`](period-picker.json).

Sources: sokkel-ui `packages/core/src/components/PeriodPicker.tsx` (`PeriodPicker`,
`PeriodPickerProps`, `PeriodPickerWords`, `PERIOD_PICKER_WORDS`), `lib/periods.ts`
(`recentPeriods`, `parsePeriod`, `periodIssue`, `PERIOD_TYPES`, `PERIOD_LABEL_WORDS`,
`PERIOD_ISSUE_WORDS`), `ui/select.tsx`, `ui/input.tsx`, `IssueMark.tsx` and `lib/issue-edge.ts`.

## Ids

| Type | Id | Label | Listed |
|---|---|---|---|
| daily | `20261108` | November 8, 2026 | 13 |
| weekly | `2026W45` | Week 45, 2026 (from Mon, Nov 2) | 13 |
| monthly | `202611` | November 2026 | 13 |
| bimonthly | `202611B` | November to December 2026 | 9 |
| quarterly | `2026Q4` | October to December 2026 | 9 |
| sixmonthly | `2026S2` | July to December 2026 | 9 |
| yearly | `2026` | 2026 | 6 |

## Anatomy

| Piece | What it is |
|---|---|
| picker | The select, and under it, while typing, the typed input, 6 apart |
| trigger | parts/select's field trigger at the default size. It fills the row and shows the chosen label and id, `words.other`, or `words.placeholder` |
| list | parts/select's list, opened under the trigger, at most 320 tall |
| row | parts/select's row: the label, then the id 8 after it |
| periodId | The id in the code face, `text.help`, `muted-foreground` (`accent-foreground` when highlighted) |
| separator | Before Other period |
| other | The last row, `words.other` |
| typed | parts/text-field's control in the code face, named `words.typed`, with the type's example id as placeholder |
| issueMark | parts/text-field's issue mark at the typed input's end, which keeps 36 for it |

## Options

`type` (daily, weekly, monthly, bimonthly, quarterly, sixmonthly, yearly); `value` (an id or null)
with `onValueChange`; `today` (YYYY-MM-DD, the clock's day otherwise); `count` (the type's own
number otherwise); `id` (the typed input takes `<id>-typed`); `onIssueChange`; `disabled`; `words`.

If a renderer's parts keep no callbacks, the picker replaces `onIssueChange` in this way. It returns the
typed id's issue in each frame that has the issue, and none when the issue is gone (sokkel-egui's proposal
f20).

## States and tokens

| State | Paint |
|---|---|
| rest, placeholder, focus, open | parts/select's field trigger: `field`, `input` edge, `foreground`; placeholder in `muted-foreground`; keyboard focus is the `ring` edge and a 1px ring |
| highlighted | the row on `accent` in `accent-foreground`, the id too |
| typing | the trigger shows Other period; the typed input shows |
| typedFocus (any) | the `ring` edge and a 1px `ring` ring |
| invalid | the typed input's `critical/80` edge and the issue mark; with focus `critical` and the invalid ring |
| disabled | trigger and input at `disabled-opacity`; the input on `input/50` (`input/80` in dark) |

## Keyboard

parts/select's keys apply to the trigger and the list. Other period opens the typed input, which keeps
the text that was typed there. Tab reaches the trigger, then the typed input and its issue mark.

## Words

The picker's own: `other` Other period, `typed` Period id, `placeholder` Choose a period.

The issue sentences (`periodIssue.*`): `empty` Type a period id., `otherType` {id} is a {its}
period. This one is {wanted}, such as {example}., `notPeriod` {text} is not a period id. A {wanted}
period is written like {example}.

The period labels (`periodLabel.*`): `monthNames.0` to `.11`, `shortMonthNames.0` to `.11`,
`types.daily` to `types.yearly`, `day`, `week`, `month`, `months` and `year`. The issue mark's
`issueCritical` and `issueWarning` (`issue.*`).

In sokkel-ui, the month names are lists and the type names are a record. The spec names each entry after
a dot, as the catalog does. The issue sentences name the types by `types` in lower case.

## Cells

The trigger is parts/select's, and the typed input is parts/text-field's control. Each is one row, with
its edges as `edge-start` and `edge-end`. Keyboard focus is `focus-ring-start` and `focus-ring-end`
beside the trigger. A row is its label, then its id 2 columns after it.

## Where sokkel-egui differs today

As of ff63c38, built. PeriodPicker shows the type's recent periods in parts/select, the newest first. It
shows count of them, or the type's own number (13 days, weeks or months, 9 two-month periods, quarters or
half years, 6 years). Each period is named, with its id after it in the code face. Then come a rule and
Other period, which opens the typed input under it, 6 apart, in the code face.

If a typed id names no period of the type, the value stays empty. The issue mark at the input's end shows
the issue. The input has the critical edge, with room kept for the mark. PeriodPickerResponse::issue
returns the issue in each frame, and None when the id can be read or the input is empty (proposal f20).

With enabled(false), both fade, and the pointer shows not allowed. It has width. Its words are by message
id (periodPicker.*), and the periods' labels and issues come from the catalog (PeriodWords).

## Where sokkel-tui differs today

As of f137bfe: built. It follows its cells note. The typed input's issue shows when the text
is not empty (c12).

## Where sokkel-gpui differs today

As of e224d77: built.
