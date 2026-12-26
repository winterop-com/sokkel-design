# Departure board

A station's departures as its board shows them. A head has the title and the clock. Then there is one row for each departure, with its time, line, destination, status, track and the stops that it calls at. The structured spec is [`departure-board.json`](departure-board.json).

Sources: sokkel-ui `packages/core/src/components/DepartureBoard.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A card rounded by radius-surface. Its head and rows are on one grid, so each column is aligned down the board. |
| head | A band in primary. It has the title in semibold, and a second title beside it that is lighter (such as the same word in another language). The track column's head is over the track column, and the clock is at the end in tabular figures. |
| row | One departure, with a rule between the rows, the time first (a late one is struck through over its new time). The line's badge (parts/line-badge) and the destination (struck through when cancelled) are next, then the status in warning-ink with its mark. Last are the track and the stops that it calls at, in muted-foreground. For a troubled departure, its note in warning-ink takes the place of the stops. If a renderer cannot give a row's pieces nodes of their own, a screen reader may read the row as one. Its name is then the row's words in the web's order, joined by commas (open questions, decision 14). |
| mark | A round mark in warning-ink, with its glyph in background, beside a status that changes the journey. It is a triangle when cancelled, a bus when replaced, and an i when the track changed. |
| empty | Under the head, words in muted-foreground when nothing leaves. |
| status | The status in warning-ink in its own column, before its mark. In a narrow room, only a screen reader reads it. |
| via | The stops that it calls at, after the word via, joined by middle dots, in muted-foreground. |

## Options

- `departures`: The departures, in the order shown. Each has its time, an expected time when late, its line, destination, stops, track and status. It also has a note on what the status means, an operator's mark, and its own statusWord for the status column. Its tone (warning or critical) draws its time, mark and note in that ink.
- `subtitle`: A second title beside the first, lighter.
- `clock`: The time, at the head's end.
- `showVia`: Whether the stops are shown. A troubled departure's note takes their place either way.
- `size` (`md`, `lg`): md is for a board in a page. lg is for a screen on a wall, with rows 56 tall in the page title's text.
- `fit`: Fills the height that it is given and draws only the rows that fit it. Then a line says how many more there are, as on a board on a wall that never scrolls.
- `more`: The number of departures that the app leaves out beyond those given. The last line counts them.

## Sizes

- md: height `40`, padX `12`, gap `12`, text `text.body`.
- lg: height `56`, padX `12`, gap `12`, text `text.page-title`.

## States

- rest: A departure on time.
- delayed: Late: its planned time is struck through over the new one in warning-ink, with the status New time.
- cancelled: Cancelled: its destination is struck through, Cancelled is shown with its mark, and its note is in place of the stops.
- replaced: Replaced, such as by a bus: shown with its mark, and its note is in place of the stops.
- changed: Leaves from another track: the track is in warning-ink, shown with its mark.
- empty: Nothing to leave: the words are under the head.
- narrow: Under 42rem, each row's stops or note go under its destination, and the track is at its end. Only a screen reader reads the status.

## Paints

- container at rest: ground `card`, ink `card-foreground`, radius `radius-surface`.
- head at rest: ground `primary`, ink `primary-foreground`.
- row at rest: rule `border`.
- status at rest: ink `warning-ink`.
- mark at rest: ground `warning-ink`, ink `background`.
- via at rest: ink `muted-foreground`.
- empty at rest: ink `muted-foreground`.

## Cells

Side padding 1 column, pieces 1 column apart. Glyphs: `box`, `triangle-alert`, `info`, `replacement-bus`, `middle-dot`.

The board is a box in radius-surface's corners with its edge in border, so it shows without color, on the container's ground. The head is one row on primary inside it. It has the title in the section-title role (lg page-title) and the subtitle a column after it in the body role. The track column's head is centered over it in the help role, and the clock is at the end.

Each departure is one row, padded a column across, with its columns a column apart and aligned down the board. The columns are time, badge, destination, the status word and its mark, the track (bold, centered), the stops or note, and the operator. The destination and the stops share what is left 1 to 1.2. If no row has stops, the destination takes it all. Departures are a rule apart: a row of the box's tees and rule, which stays on a short screen. Stops are joined by middle-dot.

A late departure takes a second row: its planned time is struck through in muted-foreground over its new time in warning-ink. The mark is one cell on warning in the background ink: triangle-alert for cancelled, info for a changed track, replacement-bus for a replacement bus.

If the board's own width is below 80 columns, the stops or note go on a second row under the destination. The mark and the track are then at the row's end. The status word is left out, and the mark, the strike and the note show the status. When the board is empty, the words are centered between two blank rows.

A tone (tone) draws the time, the status word, the mark's ground and the note in warning-ink or critical-ink. The mark is info for warning and triangle-alert for critical (a replacement bus keeps replacement-bus). An on-time departure with a tone has the mark and its note. The critical mark does not pulse.

With fit, the board's box fills the rows that it is given and draws only the departures that fit whole. Then it draws a rule and one row in muted-foreground, padded a column, in the stops' role. That row is the more word, and it counts those left out and more. If more is above 0, that row shows without fit too. This comes from sokkel-tui's proposal, section c41.

## Words

- `title` (`departureBoard.title`): "Departures"
- `track` (`departureBoard.track`): "Track"
- `cancelled` (`departureBoard.cancelled`): "Cancelled"
- `replaced` (`departureBoard.replaced`): "Replacement bus"
- `changed` (`departureBoard.changed`): "New track"
- `delayed` (`departureBoard.delayed`): "New time {time}"
- `via` (`departureBoard.via`): "via"
- `empty` (`departureBoard.empty`): "No departures"
- `more` (`departureBoard.more`): "and {count} more"

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. DepartureBoard follows sokkel-ui's layout.
  - One grid has the head and rows, with 7 columns from 672 of its own width and 4 below it. The
    sides are 12 and widen to 16 from 768.
  - The board is a region, its rows are a list, and each row is one list item that gives the whole
    departure. A screen reader reads it as it reads the web's row. The order is time (a late one's
    planned time, then its new one), line, destination, the track's number, stops or note, operator,
    then the status.
  - The badge shows its line's name on hover.
  - A departure's tone draws its time, mark, word and note in warning-ink or critical-ink, and gives
    on-time rows the mark. The critical mark pulses with the live pulse, and does not move with
    reduced motion (the app's or the system's). status_word replaces the board's word.
  - fit fills the height given and draws the rows that fit (rows_that_fit), then 'and N more'
    (words.more), which counts more.
- sokkel-tui, as of 1ede106: built. It follows its cells note, with the replacement-bus and
  middle-dot glyphs. A tone draws the time, word, mark and note in warning-ink or critical-ink (info
  or triangle-alert). The critical pulse does not move (principle 21). statusWord takes the word's
  place. fit draws the rows that fit, then a rule and a row 'and N more' in muted-foreground, which
  counts more (proposal c41).
- sokkel-gpui, as of e224d77: built. `Departure::operator_mark` draws a mark in place of the
  operator's name; it is as wide as the app says.
