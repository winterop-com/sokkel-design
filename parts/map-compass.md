# Map compass

A compass among a map's buttons: its needle points north as the map is turned, and a press turns the map back to north. A map turns only when it is made with rotate; without it the needle stays up. A map engine that cannot turn makes no map with rotate, so its compass's needle stays up and a press leaves it north (open questions, decision 14). The structured spec is [`map-compass.json`](map-compass.json).

Sources: sokkel-ui `packages/maps/src/MapCompass.tsx`, `packages/maps/src/control.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| button | One of the map's buttons (control-sm square, outline, card ground), in a corner, the top right under the map's own by default, its tooltip opening away from the corner. |
| needle | An arrow filled and stroked in critical, turned against the map's bearing so it points north. |

## Options

- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where it stands.

## Sizes

- button: height `density.control-sm`, width `density.control-sm`, radius `radius-control`, radiusMax `12`. 

## States

- rest: The bearing shown.
- hover: The pointer is over it.

## Keyboard

- Enter, Space (the button has focus): Turns the map back to north.

## Words

- `resetNorth` (`mapCompass.resetNorth`): "Reset to north (bearing {bearing})"

## Where each renderer stands

- sokkel-egui, as of d9bd396: built. MapCompass after sokkel-ui-maps', drawn after MapView::show in
  the map's layer and the scheme the map wears: an IconButton on_card (control-sm square, a finger
  tall on a phone; card ground, a 1 edge in border, input in dark, the hover ground under the
  pointer, elevation-surface under it, radius-control at most 12), in its corner (MapCorner, the top
  right by default) 12 in from the map's edge and 8 under the map's own buttons
  (MapView::corner_place), its name in the library's tooltip opening away from the corner (to the
  left in the right corners, to the right in the left ones). The needle is Lucide's navigation-2
  painted in place of the icon, filled and stroked in critical, turned against MapView::bearing.
  Named words.reset_north with the bearing as format_bearing writes it (Reset to north (bearing
  000°)); Enter, Space or a press reports it as the button's Response. MapCompassWords holds
  reset_north as a closure of the bearing.
- sokkel-tui, as of f137bfe: built. As proposal c17 reads it: a one-row button three columns wide, the
  needle one of eight arrows in critical.
- sokkel-gpui, as of 07075b4: built.
