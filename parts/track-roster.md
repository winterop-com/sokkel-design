# Track roster

The tracks that a console watches, as one list. It is a table's list (parts/table) of track-card rows, gathered under their affiliations' heads, friend first. Each head has its count and folds its group. The list's bar has a search, filters on the affiliation, the kind and the states, and a sort menu. It has the sort menu because the list has no column heads.

The picked track is drawn as chosen and shared with a map. A track that is picked from outside unfolds its group and comes into view, but does not get the focus. The structured spec is [`track-roster.json`](track-roster.json).

Sources: sokkel-ui `packages/core/src/components/TrackRoster.tsx`, `packages/core/src/components/DataTable.tsx`, `packages/core/src/components/TrackCard.tsx`, `packages/core/src/components/FilterBar.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A table in its list look (parts/table). Its rows are as tall as their cards, and it never stacks. |
| bar | The search (placeholder Search), the count, and the sort menu (Name, Affiliation, Kind, Last heard: the freshest first). Under them is the filter bar (parts/filter-bar). It filters on the affiliation (each value with its dot) and the kinds there are (each with its shape). When a track has a state, it also filters on the states. Its filters are labeled words.affiliation, words.kind and words.state. |
| groupHead | A dot in the affiliation's color and its name, with the count after it. A press folds the group. Order: friend, hostile, neutral, unknown, pending. |
| row | A track card unframed (parts/track-card), padded 6 across the row's own inset. The picked track's row is drawn as the table's chosen row. |

## Options

- `tracks`: The tracks: each has an id, a name, a kind, an affiliation, and what the card shows.
- `selected`: The id of the picked track.
- `onSelect`: Tells the app the track that is pressed.
- `onAffiliationChange`: Makes each card's affiliation a menu.
- `filters`: The filters, which the app or the roster keeps.
- `sort`: The order: name (the default), affiliation, kind or updated.
- `foldedGroups`: The affiliations that are folded.
- `framed`: false for a panel that draws its own frame.

## States

- rest: The tracks are under their heads, sorted by name.
- selected: A track is picked: its row is drawn as the table's chosen row.
- empty: There are no tracks, or none is kept: No tracks.

## Keyboard

- /: Focuses the search.
- ArrowUp, ArrowDown: Moves the active row, as the table does. The group heads are not stops of their own.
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

- sokkel-egui, as of cc609fb: built. TrackRoster follows sokkel-ui's. It is a DataTable in its list look
  with no column heads.
  - Its rows are unframed TrackCards as tall as their cards (6 over and under each, inside the row's 8).
    They are under the affiliations' heads friend, hostile, neutral, unknown, pending. Each head has a dot
    8 across in track-<affiliation>, its name and its count, and a press folds the group.
  - The bar has the search over names and ids (placeholder Search, reached by /), the count and the sort
    menu.
  - The sort menu is the table's SortChoices: As given, Name, Affiliation, Kind, Last heard: the freshest
    first, then Ascending and Descending. They come from three hidden columns that only the sort reads.
    Names are sorted without case, and figures by their value.
  - While a filter is set, the count is the filtered tracks' before the search.
  - Under the search, the count and the sort menu is the FilterBar. It filters on the affiliation (each
    option with its dot), the kinds there are (each with its glyph) and the states (track_filter_fields).
  - selected() is drawn as the table's chosen row, and a screen reader reads it as selected. A press or
    Enter reports another. A selected track that is changed from outside unfolds its group and scrolls
    into view, and the focus stays where it was.
  - affiliation_menu() makes each card's affiliation a menu.
  - TrackRosterState keeps the search, filters, sort and folded groups.
  - After a row is pressed or reached by Tab, ArrowUp and ArrowDown move the active row past the heads and
    folded rows. The keyboard focus follows it.
- sokkel-tui, as of 08d710e: built. It follows proposals c17 and c31.
  - It has its own list in the table's look (a card is two rows), and the bar with search, count and sort.
  - Under the search, the count and the sort is the filter bar (FilterBar, after sokkel-ui's FilterBar and
    FilterChip). It filters on the affiliation (each value with its dot) and the kinds there are (each
    with its shape). When a track has a state, it also filters on the states.
  - Each filter is a chip. While nothing is ticked, the chip is the field's control. When it is set, the
    facet and operator are in muted-foreground and the value is on accent. It then has its edge in
    primary, and a remove.
  - Filter or plus (Add filter) and Clear all are after the chips, and the bar wraps onto more rows. The
    fields menu and each filter's editor (is any of, is none of, then the values ticked) are dropdown
    menus over the list.
  - Tab goes to the search, the sort, the bar's stops, then the list. The group heads fold.
  - RosterState keeps the search, the filters, the sort and the folded groups.
  - Where its filter bar differs from parts/filter-bar, the difference is that part's drift.
- sokkel-gpui, as of e224d77: built.
