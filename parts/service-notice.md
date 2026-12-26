# Service notice

A notice of trouble on a line, as a traffic page lists them: an incident, work under way or work planned. It shows its stretch and its times. It unfolds into what happens, the lines and stations that it may touch, and links out. The structured spec is [`service-notice.json`](service-notice.json).

Sources: sokkel-ui `packages/core/src/components/ServiceNotice.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | parts/unfoldable. Its heading is the kind's mark and the stretch. Its summary is the times while it is folded. |
| mark | A dot 10 across in the kind's color: critical for an incident, warning for work under way, info for planned work. A screen reader reads the kind's name before the stretch. |
| times | From, To and Updated. Each word is in muted-foreground before its value in tabular figures. They wrap as the room needs. When the notice is unfolded, they are first. |
| body | What happens, at most a reading measure wide. |
| lines | Under its head in muted-foreground, each line has its badge (parts/line-badge) and where it runs. |
| stations | Under its head, the stations that it may touch, joined by commas. |
| links | Under its head, each link out in primary-ink with an external mark. A screen reader reads that it opens another site. |
| head | The head of each section (the lines, the stations, the links) in muted-foreground, in the help text. |
| link | A link out in primary-ink with an external mark. It is underlined while the pointer is over it. |

## Options

- `title`: The stretch or the station it is about.
- `kind` (`incident`, `work`, `planned`): What the notice is about.
- `from`: When it starts, as the app writes it.
- `to`: When it ends. An incident may have no end yet.
- `updated`: When it was last changed.
- `lines`: The lines that it may touch. Each has a code, a hue and where it runs.
- `stations`: The stations that it may touch.
- `links`: Links out. Each has a label and an address, and opens another site.
- `open`: Whether it is unfolded. The app keeps this state, with onOpenChange.
- `defaultOpen`: Whether it starts unfolded.

## States

- rest: Folded: the mark, the stretch and the times.
- open: Unfolded: the times, what happens, the lines, the stations and the links.
- incident: Something that happened: the mark in critical.
- work: Work under way: the mark in warning.
- planned: Work planned ahead: the mark in info.
- hover: The pointer is over a link out, which is underlined.

## Paints

- mark at rest: mark `info`.
- mark at incident: mark `critical`.
- mark at work: mark `warning`.
- times at rest: ink `muted-foreground`, text `text.help`.
- head at rest: ink `muted-foreground`, text `text.help`.
- link at rest: ink `primary-ink`.
- link at hover: underline `True`.

## Cells

Pieces 1 column apart. Glyphs: `status-dot`, `arrow-up-right`. The notice is an unfoldable. Its row is the kind's mark (status-dot in the mark paint), a column, then the stretch. Tab reaches the row, then each link while the notice is open. The kind's name is the row's tip.

Folded, the times are under the row at the indent. Each time is its word in muted-foreground, a column, and its value in the foreground. There are two columns between times, and each time wraps whole.

Unfolded, what the notice holds starts at the indent. The times come first, in the help role, then what happens, wrapped at 65 columns. The lines, the stations and the links follow, each under its head in the help role and muted-foreground. Sections are a blank row apart at regular, and none at compact.

A line is its md badge, as wide as the widest, and a column before where it runs. The stations are joined by commas and wrapped. The links are in a row that wraps, two columns apart. Each link is its label in primary-ink, a column, then arrow-up-right, underlined while the pointer is over it. A link with focus has focus-ring-start and focus-ring-end in ring beside it, as a one-row control does. The tip of a link says its address and that it opens another site.

## Keyboard

- Enter, Space (its row has focus): Unfolds or folds the notice, as parts/unfoldable does.
- Tab: Reaches its row, then each link while the notice is unfolded.

## Words

- `from` (`serviceNotice.from`): "From"
- `to` (`serviceNotice.to`): "To"
- `updated` (`serviceNotice.updated`): "Updated"
- `lines` (`serviceNotice.lines`): "Lines that may be affected"
- `stations` (`serviceNotice.stations`): "Stations that may be affected"
- `links` (`serviceNotice.links`): "More about your journey"
- `leaves` (`serviceNotice.leaves`): "Opens another site"
- `incident` (`serviceNotice.incident`): "Incident"
- `work` (`serviceNotice.work`): "Work under way"
- `planned` (`serviceNotice.planned`): "Planned work"

## Where each renderer stands

- sokkel-egui, as of fbe73ef: built. It is built on Unfoldable. A screen reader reads the kind's
  name before the stretch, and the times are the summary. What happens is plain text, and a link's
  tooltip gives its address.
- sokkel-tui, as of c927669: built. It is as its cells note says. The times are two columns apart, a
  focused link has its ring in ring, and the external mark is arrow-up-right.
- sokkel-gpui, as of e224d77: built.
