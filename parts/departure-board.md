# Departure board

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A station's departures as its board shows them: a head with the title and the clock, then one row a departure with its time, line, destination, status, track and the stops it calls at. The structured spec is [`departure-board.json`](departure-board.json).

Sources: sokkel-ui `packages/core/src/components/DepartureBoard.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A card rounded by radius-surface, its head and rows on one grid so each column lines up down the board. |
| head | A band in primary: the title in semibold, a second title beside it lighter (such as the same word in another language), the track column's head over the track column, and the clock at the end in tabular figures. |
| row | One departure, the rows a rule apart: the time (a late one struck through over its new time), the line's badge (parts/line-badge), the destination (struck through when cancelled), the status said in warning-ink with its mark, the track, and the stops it calls at in muted-foreground, which a troubled departure's note takes the place of, in warning-ink. A renderer that cannot give a row's pieces nodes of their own may say a row as one, its name the row's words in the web's order, joined by commas (open questions, decision 14). |
| mark | A round mark in warning-ink, its glyph in background, beside a status that changes the journey: a triangle when cancelled, a bus when replaced, an i when the track changed. |
| empty | Under the head, said in muted-foreground when nothing leaves. |
| status | The status said in warning-ink in its own column, before its mark; in a narrow room said only to a screen reader. |
| via | The stops it calls at, after the word via, joined by middle dots, in muted-foreground. |

## Options

- `departures`: The departures, in the order shown: each with its time, an expected time when late, its line, destination, stops, track, status, a note on what the status means, an operator's mark, a tone (warning or critical) drawing its time, mark and note in that ink, and its own statusWord for the status column.
- `subtitle`: A second title beside the first, lighter.
- `clock`: The time, at the head's end.
- `showVia`: Whether the stops are shown; a troubled departure's note takes their place either way.
- `size` (`md`, `lg`): md for a board in a page; lg for a screen on a wall, its rows 56 tall in the page title's text.
- `fit`: Fills the height it is given and draws only the rows that fit it, then the line saying how many more, as a board on a wall that never scrolls.
- `more`: Departures the app leaves out beyond those given, counted in the last line.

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

## Cells

Side padding 1 column, pieces 1 column apart. Glyphs: `box`, `triangle-alert`, `info`, `replacement-bus`, `middle-dot`. A box in radius-surface's corners with its edge in border, so the board shows without color, on the container's ground. The head is one row on primary inside it: the title in the section-title role (lg page-title), the subtitle a column after it in the body role, the track column's head centered over it in the help role, the clock at the end. Each departure is one row, padded a column across and its columns a column apart, lined up down the board: time, badge, destination, the status word and its mark, the track (bold, centered), the stops or note, the operator. The destination and the stops share what is left 1 to 1.2, or the destination takes it all when no row has stops. Departures are a rule apart, a row of the box's tees and rule, kept on a short screen. A late departure takes a second row: its planned time struck through in muted-foreground over its new time in warning-ink. The mark is one cell on warning in the background ink: triangle-alert cancelled, info a changed track, replacement-bus a replacement bus. Below 80 columns of the board's own width the stops or note go on a second row under the destination, the mark and the track at the row's end, and the status word is left out, the mark, the strike and the note carrying it. Empty: the words centered between two blank rows. Stops are joined by middle-dot. A tone (tone) draws the time, the status word, the mark's ground and the note in warning-ink or critical-ink, the mark info for warning and triangle-alert for critical (a replacement bus keeps replacement-bus); an on-time departure with a tone has the mark and its note; the critical mark's pulse is held still. With fit the board's box fills the rows it is given and draws only the departures that fit whole, then a rule and one row in muted-foreground, padded a column, in the stops' role: the more word, counting those left out and more; a more above 0 says that row without fit too. From sokkel-tui's proposal, section c41.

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

- sokkel-egui, as of 4b5ff68: built. DepartureBoard after sokkel-ui's layout: one grid for the head
  and rows, 7 columns from 672 of its own width and 4 below it, sides 12 widening to 16 from 768.
  The board is a region, its rows a list, and each row one list item that says the whole departure:
  time (a late one's planned time, then its new one), line, destination, the track's number, stops
  or note, operator, then the status, as the web's row reads; the badge shows its line's name on
  hover. A departure's tone draws its time, mark, word and note in warning-ink or critical-ink (the
  critical mark pulsing with the live pulse, still with motion reduced (the app's or the system's)),
  giving on-time rows the mark; status_word replaces the board's word. fit fills the height given
  and draws the rows that fit (rows_that_fit), then 'and N more' (words.more) counting more.
- sokkel-tui, as of 1ede106: built. As its cells note says, with the replacement-bus and middle-dot
  glyphs. A tone inks the time, word, mark and note in warning-ink or critical-ink (info or
  triangle-alert; the critical pulse drawn still, principle 21); statusWord takes the word's place;
  fit draws the rows that fit, then a rule and a row 'and N more' in muted-foreground, counting more
  (proposal c41).