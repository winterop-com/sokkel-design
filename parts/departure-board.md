# Departure board

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A station's departures as its board shows them: a head with the title and the clock, then one row a departure with its time, line, destination, status, track and the stops it calls at. The structured spec is [`departure-board.json`](departure-board.json).

Sources: sokkel-ui `packages/core/src/components/DepartureBoard.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A card rounded by radius-surface, its head and rows on one grid so each column lines up down the board. |
| head | A band in primary: the title in semibold, a second title beside it lighter (such as the same word in another language), the track column's head over the track column, and the clock at the end in tabular figures. |
| row | One departure, the rows a rule apart: the time (a late one struck through over its new time), the line's badge (parts/line-badge), the destination (struck through when cancelled), the status said in warning-ink with its mark, the track, and the stops it calls at in muted-foreground, which a troubled departure's note takes the place of, in warning-ink. |
| mark | A round mark in warning beside a status that changes the journey: a triangle when cancelled, a bus when replaced, an i when the track changed. |
| empty | Under the head, said in muted-foreground when nothing leaves. |
| status | The status said in warning-ink in its own column, before its mark; in a narrow room said only to a screen reader. |
| via | The stops it calls at, after the word via, joined by middle dots, in muted-foreground. |

## Options

- `departures`: The departures, in the order shown: each with its time, an expected time when late, its line, destination, stops, track, status, a note on what the status means, and an operator's mark.
- `subtitle`: A second title beside the first, lighter.
- `clock`: The time, at the head's end.
- `showVia`: Whether the stops are shown; a troubled departure's note takes their place either way.
- `size` (`md`, `lg`): md for a board in a page; lg for a screen on a wall, its rows 56 tall in the page title's text.

## Sizes

- md: height `40`, padX `12`, gap `12`, text `text.body`.
- lg: height `56`, padX `12`, gap `12`, text `text.page-title`.

## States

- rest: A departure on time.
- delayed: Late: its planned time struck through over the new one in warning-ink, and New time said.
- cancelled: Cancelled: its destination struck through, Cancelled said with its mark, and its note in place of the stops.
- replaced: Replaced, such as by a bus: said with its mark, and its note in place of the stops.
- changed: Leaving from another track: the track in warning-ink, said with its mark.
- empty: Nothing to leave: said under the head.
- narrow: Under 42rem each row's stops or note go under its destination, the track at its end, and the status said only to a screen reader.

## Paints

- container at rest: ground `card`, ink `card-foreground`, radius `radius-surface`.
- head at rest: ground `primary`, ink `primary-foreground`.
- row at rest: rule `border`.
- status at rest: ink `warning-ink`.
- mark at rest: ground `warning`, ink `background`.
- via at rest: ink `muted-foreground`.
- empty at rest: ink `muted-foreground`.

## Words

- `title` (`departureBoard.title`): "Departures"
- `track` (`departureBoard.track`): "Track"
- `cancelled` (`departureBoard.cancelled`): "Cancelled"
- `replaced` (`departureBoard.replaced`): "Replacement bus"
- `changed` (`departureBoard.changed`): "New track"
- `delayed` (`departureBoard.delayed`): "New time {time}"
- `via` (`departureBoard.via`): "via"
- `empty` (`departureBoard.empty`): "No departures"

## Where each renderer stands

- sokkel-egui: As of 5532f68: no such part.
- sokkel-tui: As of b99664f its reports name no such part.
