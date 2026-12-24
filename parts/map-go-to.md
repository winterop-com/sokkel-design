# Map go to

A small field over a map that takes a position as latitude, longitude (decimal degrees, with or without hemisphere letters) and flies there on Enter, holding the camera from then on. What does not read as a position is marked and said under the field. The structured spec is [`map-go-to.json`](map-go-to.json).

Sources: sokkel-ui `packages/maps/src/MapGoTo.tsx`, `packages/maps/src/geodesy.ts (parseCoordinates)`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A card in its corner, the top left by default: 224 wide at most, card at 95 percent, padded 4, rounded by radius-surface, with the surface's elevation and a 1 ring of foreground at 10 percent. |
| field | A text field (parts/text-field's input) in tabular figures, words.placeholder while empty, beside a ghost icon button (words.go, a return arrow), 4 apart. |
| issue | Under the field while what it holds is not a position: words.invalid in text.help in critical-ink, padded 4 across and 4 above; the field takes its invalid edge. |

## Options

- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where it stands.
- `zoom`: The zoom it flies to, unless the map is in closer already.
- `onGo`: Called with each position it goes to.
- `parse`: Reads what is written into a position in place of latitude, longitude, such as an MGRS reference through the tracking add-on's parseMgrs; nothing for text that is no position.

## Sizes

- container: width `224`, padX `4`, padY `4`, gap `4`, radius `radius-surface`. 

## States

- rest: The field, empty or holding a position.
- invalid: What it holds is not a position: marked and said.

## Keyboard

- Enter (the field has focus): Flies to the position, or marks the field when it is not one.

## Words

- `label` (`mapGoTo.label`): "Go to coordinates"
- `placeholder` (`mapGoTo.placeholder`): "Lat, lon"
- `go` (`mapGoTo.go`): "Go"
- `invalid` (`mapGoTo.invalid`): "Write a position as latitude, longitude."

## Where each renderer stands

- sokkel-egui, as of f150db6: built. MapGoTo after sokkel-ui's, shown each frame after MapView::show
  over a MapGoToState the app keeps (the text, and whether it was marked): a card in its corner (top
  left by default) 12 in from the map's edges and stacked as the map's other overlays, 224 wide at
  most, card at 95% with the elevation-surface shadow and a 1 ring of foreground at 10% outside it,
  padded 4, rounded by radius-surface; the text field's input in tabular figures (Input::tabular,
  added for it), named words.label, words.placeholder while empty, beside a ghost icon button
  (words.go, a return arrow) control-sm square, 4 apart. Enter in the field, or the button, reads
  the text with parse_coordinates (60.39, 5.32; -33.9 18.4; 60.39 N, 5.32 E; 60.39° N; 5.32° E; past
  90 or 180 is no position) or the app's parse, flies there over 900 ms, slow at both ends and
  straight (not out and back in as maplibre's flyTo arcs), to zoom (10) unless the map is in closer
  already, holds the camera, keeps the keyboard in the field and returns the position as (lat, lon).
  What is no position takes the field's invalid edge and words.invalid under it in the help role in
  critical-ink, 4 in and 4 down, wrapping; typing clears it.
- sokkel-tui, as of f137bfe: built. As proposal c17 reads it: one row, the card's 1 px ring left out
  beside the field's own edge, the issue a second row in critical-ink.
- sokkel-gpui, as of 07075b4: built.
