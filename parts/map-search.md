# Map search

A place search over a map, beside the go-to field. What the user types goes to the app's own search (the app brings the geocoder). The places that it finds are listed under the field. When the user chooses a place, the map flies there. It frames a place's bounds or goes to its position, and holds the camera from then on. The structured spec is [`map-search.json`](map-search.json).

Sources: sokkel-ui `packages/maps/src/MapSearch.tsx`, `packages/core/src/components/Search.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A card in its corner, the top left by default: 224 wide at most, card at 95 percent, padded 4, rounded by radius-surface. It has the surface's elevation and a 1 ring of foreground at 10 percent. |
| field | The page search's field (a glyph, the text, and a clear button when there is text). It shows words.placeholder while it is empty. |
| results | The page search's list under the field, drawn inside the map. It has one group, headed words.places. Each place is a row with its icon, its title with the typed words marked, and its line and fact. Searching, nothing matches and Retry are as the page search has them. |

## Options

- `search`: Answers what is typed with the places that it names, at once or later. It gets a signal that aborts when a newer query replaces it.
  - Each place is a result { id, title, detail?, meta?, icon? } with a position, bounds, or both.
  - A renderer whose parts own no tasks can give the query to the app. It takes the places, or the failure, back through state. An answer to a query that is no longer typed is then drawn as stale results are (sokkel-egui's proposal f12).
- `onSelect`: Called with each chosen place, when the map starts to move to it.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): The corner that it is in.
- `zoom`: The zoom that the map flies to for a place with a position alone, unless the map is in closer already. It is also the deepest zoom at which the map frames bounds.
- `debounce`: Milliseconds of quiet typing before the search is asked again. Without it, the page search's own value applies.
- `minQuery`: The number of characters needed before the search is asked.

## Sizes

- container: width `224`, padX `4`, padY `4`, radius `radius-surface`. 

## States

- rest: The field, empty or with the place that the user chose last.
- open: Places are listed under the field.

## Keyboard

- ArrowDown, ArrowUp (the field has focus): Moves through the listed places.
- Enter (the field has focus and places are listed): Chooses the highlighted place, and the map flies there.
- Escape (the field has focus): Closes the list; a second Escape clears the field.

## Words

- `placeholder` (`mapSearch.placeholder`): "Search places"
- `places` (`mapSearch.places`): "Places"

## In cells

The part has the go-to card's shape: 224 px (27 columns) at most, in its corner, on the container's flat
ground. The row has a column of padding, the field's one-row control, then a column of padding. The
control has `search` at its start and, when there is text, the clear (`x`) at its end. The card's ring is
not drawn beside the field's edge.

While the search is open, the places are under the field: `words.places` in the badge role, then a row for
each place. The row has the place's icon and its title with the typed words underlined. Its fact is at the
row's end in `muted-foreground` (a third of the row at most). The place's line is a second row in the help
role.

The highlighted place is on `accent` with `focus-mark` in `ring` in the pad column. Searching, nothing
matching, too short and the failed search with Retry are one row each.

The app runs the search. The part gives the app the query when typing has paused (`debounce`) and takes
its places. It drops an answer to an older query. A chosen place flies the map, with bounds framed with 48
px round them (sokkel-tui's proposal c75).

## Where each renderer stands

- sokkel-egui, as of 586f905: built. MapSearch is over a MapSearchState that the app keeps, in its corner
  (the top left by default).
  - It is a card 224 wide at most, card at 95 percent, padded 4. It has radius-surface, elevation-surface
    and a 1 ring of foreground at 10 percent. It holds the core's Search with words.placeholder and its /
    shortcut off.
  - The places are listed under words.places. Searching (after 300 ms), nothing matching, too short and
    failed with Retry are in the search's words (search.*). The list stays within the map.
  - The app runs the search through state (proposal f12). MapSearchResponse::ask gives the app the query
    when it has minQuery characters (2) and typing has paused for debounce (150 ms). The app answers with
    answer(query, places) or fail(reason). An answer to a query that is no longer typed stays, dimmed and
    out of reach.
  - Escape closes the list, and a second Escape clears the field.
  - When the user chooses a place (the arrows and Enter, or a press), the map flies there over 900 ms. It
    frames the place's bounds with 48 round them (no deeper than zoom, 12) or goes to its position. The
    field keeps the place's title, and the app gets the place (chosen, onSelect).
- sokkel-tui, as of d7c4a6c: built. It follows its cells note (c75).
  - It has the go-to card's shape, 27 columns at most, and the field with search and the clear.
  - Each place is a row under it with the typed words underlined, and the highlighted one is on accent
    with focus-mark. Searching, nothing matching, too short and failed with Retry are a row each.
  - The app runs the search. poll gives it the query when typing has paused, and answer takes the places
    and drops an older query's.
  - A chosen place flies the map, with bounds framed with 48 px round them.
- sokkel-gpui, as of e224d77: built.
