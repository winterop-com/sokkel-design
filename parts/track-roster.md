# Track roster

The tracks a console watches as one list: a table's list (parts/table) of track-card rows gathered under their affiliations' heads, friend first, each head with its count and folding its group; its bar holds a search, filters on the affiliation, the kind and the states, and a sort menu, the list having no column heads. The track picked is drawn as chosen and shared with a map; one picked from outside unfolds its group and comes into view without taking the focus. The structured spec is [`track-roster.json`](track-roster.json).

Sources: sokkel-ui `packages/core/src/components/TrackRoster.tsx`, `packages/core/src/components/DataTable.tsx`, `packages/core/src/components/TrackCard.tsx`, `packages/core/src/components/FilterBar.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A table in its list look (parts/table), rows as tall as their cards, never stacking. |
| bar | The search (placeholder Search), the count, the sort menu (Name, Affiliation, Kind, Last heard: the freshest first) and, under them, the filter bar (parts/filter-bar) on the affiliation (each value with its dot), the kinds there are (each with its shape) and, when a track has one, the states, labeled words.affiliation, words.kind and words.state. |
| groupHead | A dot in the affiliation's color and its name, the count after it; a press folds the group. Order: friend, hostile, neutral, unknown, pending. |
| row | A track card unframed (parts/track-card), padded 6 across the row's own inset; the picked track's row drawn as the table's chosen row. |

## Options

- `tracks`: The tracks: id, name, kind, affiliation, and what the card shows.
- `selected`: The id of the track picked.
- `onSelect`: Hears the track pressed.
- `onAffiliationChange`: Makes each card's affiliation a menu.
- `filters`: The filters, held by the app or by the roster.
- `sort`: The order: name (the default), affiliation, kind or updated.
- `foldedGroups`: The affiliations folded.
- `framed`: false for a panel that draws its own frame.

## States

- rest: The tracks under their heads, sorted by name.
- selected: A track picked: its row drawn as the table's chosen row.
- empty: No tracks, or none kept: No tracks.

## Keyboard

- /: Focuses the search.
- ArrowUp, ArrowDown: Moves the active row, as the table does; the group heads are no stops of theirs.
- Enter (the list has focus): Picks the active track (onSelect).

## Words

- `search` (`trackRoster.search`): "Search"
- `affiliation` (`trackRoster.affiliation`): "Affiliation"
- `kind` (`trackRoster.kind`): "Kind"
- `state` (`trackRoster.state`): "State"
- `name` (`trackRoster.name`): "Name"
- `freshest` (`trackRoster.freshest`): "Last heard"
- `empty` (`trackRoster.empty`): "No tracks."

## Where each renderer stands

- sokkel-egui, as of cc609fb: built. TrackRoster after sokkel-ui's: a DataTable in its list look
  with no column heads, its rows unframed TrackCards as tall as their cards (6 over and under each,
  inside the row's 8), under the affiliations' heads friend, hostile, neutral, unknown, pending,
  each head a dot 8 across in track-<affiliation>, its name and its count, a press folding the
  group. The bar holds the search over names and ids (placeholder Search, reached by /), the count
  and the sort menu (the table's SortChoices: As given, Name, Affiliation, Kind, Last heard: the
  freshest first, from three hidden columns only the sort reads, then Ascending and Descending;
  names sorted without case, figures by their value; the count the filtered tracks' before the
  search while a filter is set), and under them the FilterBar on the affiliation (each option with
  its dot), the kinds there are (each with its glyph) and the states (track_filter_fields).
  selected() is drawn as the table's chosen row and said as selected; a press or Enter reports
  another; one changed from outside unfolds its group and scrolls into view, the focus staying where
  it was. affiliation_menu() makes each card's affiliation a menu. TrackRosterState holds the
  search, filters, sort and folded groups. Once a row is pressed or reached by Tab, ArrowUp and
  ArrowDown move the active row past the heads and folded rows, the keyboard focus following it.
- sokkel-tui, as of 08d710e: built. As proposals c17 and c31 read it: its own list in the table's
  look (a card is two rows), the bar with search, count and sort, and under them the filter bar
  (FilterBar, after sokkel-ui's FilterBar and FilterChip) on the affiliation (each value with its
  dot), the kinds there are (each with its shape) and, when a track has one, the states: a chip a
  filter (the field's control while nothing is ticked; set, the facet and operator in
  muted-foreground and the value on accent, its edge primary, with a remove), Filter or plus (Add
  filter) and Clear all, wrapping onto more rows; the fields menu and each filter's editor (is any
  of, is none of, then the values ticked) are dropdown menus over the list. Tab goes the search, the
  sort, the bar's stops, the list. The group heads fold. RosterState holds the search, the filters,
  the sort and the folded groups. Where its filter bar differs from parts/filter-bar is that part's
  drift.
- sokkel-gpui, as of 07075b4: built.
