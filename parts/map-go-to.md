# Map go to

A small field over a map that takes a position as latitude, longitude (decimal degrees, with or without hemisphere letters). On Enter the map flies to the position, and the camera is held from then on. Text that is not a position is marked, and a message under the field says so. The structured spec is [`map-go-to.json`](map-go-to.json).

Sources: sokkel-ui `packages/maps/src/MapGoTo.tsx`, `packages/maps/src/geodesy.ts (parseCoordinates)`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A card in its corner, the top left by default. It is 224 wide at most, card at 95 percent, padded 4. It is rounded by radius-surface, with the surface's elevation and a 1 ring of foreground at 10 percent. |
| field | A text field (parts/text-field's input) in tabular figures, with words.placeholder while it is empty. A ghost icon button (words.go, a return arrow) is beside it, 4 apart. |
| issue | Under the field, while its text is not a position: words.invalid in text.help in critical-ink, padded 4 across and 4 above. The field shows its invalid edge. |

## Options

- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): The corner of the field.
- `zoom`: The zoom that the map flies to, unless it is in closer already.
- `onGo`: Called with each position that the map goes to.
- `parse`: Reads the text into a position, in place of latitude, longitude. For example, it reads an MGRS reference with parseMgrs of the tracking add-on. It gives nothing for text that is not a position.

## Sizes

- container: width `224`, padX `4`, padY `4`, gap `4`, radius `radius-surface`. 

## States

- rest: The field is empty or has a position.
- invalid: The text is not a position. The field is marked, and the message shows.

## Keyboard

- Enter (the field has focus): Flies to the position, or marks the field if the text is not a position.

## Words

- `label` (`mapGoTo.label`): "Go to coordinates"
- `placeholder` (`mapGoTo.placeholder`): "Lat, lon"
- `go` (`mapGoTo.go`): "Go"
- `invalid` (`mapGoTo.invalid`): "Write a position as latitude, longitude."

## Where each renderer stands

- sokkel-egui, as of f150db6: built. MapGoTo is as sokkel-ui's, and is shown each frame after
  MapView::show. The app keeps its MapGoToState (the text, and whether it was marked).
  - It is a card in its corner (top left by default), 12 in from the map's edges and stacked as the map's
    other overlays. The card is 224 wide at most, card at 95% with the elevation-surface shadow, and a 1
    ring of foreground at 10% outside it. It is padded 4 and rounded by radius-surface.
  - The text field's input is in tabular figures (Input::tabular, added for it). words.label names it, and
    it shows words.placeholder while it is empty.
  - Beside the field, 4 apart, is a ghost icon button (words.go, a return arrow) control-sm square. Enter
    in the field, or the button, reads the text with parse_coordinates or the app's parse.
  - parse_coordinates reads 60.39, 5.32; -33.9 18.4; 60.39 N, 5.32 E; 60.39° N; 5.32° E. A value past 90
    or 180 is not a position.
  - The map flies there over 900 ms, slow at both ends and straight (not out and back in, as maplibre's
    flyTo arcs). It goes to zoom (10) unless it is in closer already. The camera is held, the keyboard
    stays in the field, and the position is returned as (lat, lon).
  - If the text is not a position, the field has its invalid edge. words.invalid is then under it in the
    help role in critical-ink, 4 in and 4 down, and wraps. Typing clears it.
- sokkel-tui, as of f137bfe: built. As proposal c17 reads it: one row. The card's 1 px ring is left out
  beside the field's own edge, and the issue is a second row in critical-ink.
- sokkel-gpui, as of e224d77: built.
