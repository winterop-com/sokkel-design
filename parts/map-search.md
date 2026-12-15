# Map search

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A place search over a map, beside the go-to field: what is typed goes to the app's own search (the app brings the geocoder), the places it finds are listed under the field, and choosing one flies the map there, framing a place's bounds or going to its position, holding the camera from then on. The structured spec is [`map-search.json`](map-search.json).

Sources: sokkel-ui `packages/maps/src/MapSearch.tsx`, `packages/core/src/components/Search.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A card in its corner, the top left by default: 224 wide at most, card at 95 percent, padded 4, rounded by radius-surface, with the surface's elevation and a 1 ring of foreground at 10 percent. |
| field | The page search's field (a glyph, the text, a clear button once there is text), words.placeholder while empty. |
| results | The page search's list under the field, drawn inside the map: one group headed words.places, each place a row with its icon, its title with the words typed marked, and its line and fact; Searching, nothing matches and Retry as the page search says them. |

## Options

- `search`: Answers what is typed with the places it names, at once or later, given a signal that aborts when a newer query replaces it. Each place a result { id, title, detail?, meta?, icon? } with a position, bounds, or both.
- `onSelect`: Called with each place chosen, as the map starts toward it.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where it stands.
- `zoom`: The zoom it flies to for a place with a position alone, unless the map is in closer already; the deepest it frames bounds at.
- `debounce`: Milliseconds of quiet typing before the search is asked again; the page search's own otherwise.
- `minQuery`: Characters needed before the search is asked.

## Sizes

- container: width `224`, padX `4`, padY `4`, radius `radius-surface`. 

## States

- rest: The field, empty or holding the place last chosen.
- open: Places are listed under the field.

## Keyboard

- ArrowDown, ArrowUp (the field has focus): Moves through the places listed.
- Enter (the field has focus and places are listed): Chooses the highlighted place and flies there.
- Escape (the field has focus): Closes the list; a second Escape clears the field.

## Words

- `placeholder` (`mapSearch.placeholder`): "Search places"
- `places` (`mapSearch.places`): "Places"

## In cells

The go-to card's shape: 224 px (27 columns) at most, in its corner, on the container's flat ground,
a column of padding, the field's one-row control with `search` at its start and the clear (`x`) at
its end once there is text, then a column of padding; the card's ring is left out beside the field's
edge. While it is open the places stand under the field: `words.places` in the badge role, then a
row each place, its icon, its title with the words typed underlined, its fact at the row's end in
`muted-foreground` (a third of the row at most), its line a second row in the help role. The
highlighted place is on `accent` with `focus-mark` in `ring` in the pad column. Searching, nothing
matching, too short and the failed search with Retry are one row each. The app runs the search: the
part hands it the query once typing has paused (`debounce`) and takes its places, an older query's
answer dropped. A chosen place flies the map, bounds framed with 48 px round them (sokkel-tui's
proposal c75).

## Where each renderer stands

- sokkel-egui: As of 9bb6d83: no such part.
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c75): the go-to card's shape, 27
  columns at most, the field with search and the clear; the places a row each under it with the
  words typed underlined, the highlighted one on accent with focus-mark; searching, nothing
  matching, too short and failed with Retry a row each. The app runs the search: poll hands it the
  query once typing has paused, answer takes the places, an older query's dropped. A place chosen
  flies the map, bounds framed with 48 px round them.
