# Service notice

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A notice of trouble on a line, as a traffic page lists them: an incident, work under way or work planned, its stretch and times, unfolding into what happens, the lines and stations it may touch, and links out. The structured spec is [`service-notice.json`](service-notice.json).

Sources: sokkel-ui `packages/core/src/components/ServiceNotice.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | parts/unfoldable: its heading the kind's mark and the stretch, its summary the times while folded. |
| mark | A dot 10 across in the kind's color: critical for an incident, warning for work under way, info for planned work. The kind's name is said before the stretch to a screen reader. |
| times | From, To and Updated, each word in muted-foreground before its value in tabular figures, wrapping as the room needs; unfolded, they stand first. |
| body | What happens, at most a reading measure wide. |
| lines | Under its head in muted-foreground, each line its badge (parts/line-badge) and where it runs. |
| stations | Under its head, the stations it may touch, joined by commas. |
| links | Under its head, each link out in primary-ink with an external mark, saying to a screen reader that it opens another site. |
| head | Each section's head (the lines, the stations, the links) in muted-foreground, in the help text. |
| link | A link out in primary-ink with an external mark, underlined under the pointer. |

## Options

- `title`: The stretch or the station it is about.
- `kind` (`incident`, `work`, `planned`): What it tells of.
- `from`: When it starts, as the app writes it.
- `to`: When it ends; an incident may have none yet.
- `updated`: When it was last changed.
- `lines`: The lines it may touch, each a code, a hue and where it runs.
- `stations`: The stations it may touch.
- `links`: Links out, each a label and an address, opening another site.
- `open`: Whether it is unfolded, held from outside with onOpenChange.
- `defaultOpen`: Whether it starts unfolded.

## States

- rest: Folded: the mark, the stretch and the times.
- open: Unfolded: the times, what happens, the lines, the stations and the links.
- incident: Something that happened: the mark in critical.
- work: Work under way: the mark in warning.
- planned: Work planned ahead: the mark in info.
- hover: The pointer over a link out: underlined.

## Paints

- mark at rest: mark `info`.
- mark at incident: mark `critical`.
- mark at work: mark `warning`.
- times at rest: ink `muted-foreground`, text `text.help`.
- head at rest: ink `muted-foreground`, text `text.help`.
- link at rest: ink `primary-ink`.
- link at hover: underline `True`.

## Cells

Pieces 1 column apart. Glyphs: `status-dot`, `arrow-up-right`. An unfoldable whose row is the kind's mark (status-dot in the mark paint), a column, then the stretch. Folded, the times stand under it at the indent: each its word in muted-foreground, a column, its value in the foreground, two columns between times, wrapping whole. Unfolded, what it holds starts at the indent: the times in the help role, what happens wrapped at 65 columns, then the lines, the stations and the links, each under its head in the help role and muted-foreground, sections a blank row apart at regular and none at compact. A line is its md badge, as wide as the widest, a column before where it runs; the stations joined by commas and wrapped; the links in a row two columns apart, wrapping, each its label in primary-ink, a column, then arrow-up-right, underlined under the pointer. Tab reaches the row, then each link while open; a link with focus takes focus-ring-start and focus-ring-end in ring beside it, as a one-row control does. The kind's name is the row's tip; a link's tip says its address and that it opens another site.

## Keyboard

- Enter, Space (its row has focus): Unfolds or folds it, as parts/unfoldable does.
- Tab: Reaches its row, then each link while unfolded.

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

- sokkel-egui, as of fbe73ef: built. Built on Unfoldable, with the kind's name said before the
  stretch and the times as its summary. What happens is plain text, and a link's tooltip gives its
  address.
- sokkel-tui, as of c927669: built. As its cells note says: times two columns apart, a focused link's
  ring in ring, arrow-up-right.
