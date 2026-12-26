# Map compass

A compass among a map's buttons. Its needle points north when the map turns, and a press turns the map back to north. A map turns only when it is made with rotate. Without rotate, the needle stays up.

A map engine that cannot turn makes no map with rotate. Thus its compass's needle stays up, and a press leaves it north (open questions, decision 14). The structured spec is [`map-compass.json`](map-compass.json).

Sources: sokkel-ui `packages/maps/src/MapCompass.tsx`, `packages/maps/src/control.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| button | One of the map's buttons (control-sm square, outline, card ground), in a corner. By default, it is at the top right under the map's own buttons. Its tooltip opens away from the corner. |
| needle | An arrow filled and stroked in critical. It is turned against the map's bearing, so it points north. |

## Options

- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): The corner that it is in.

## Sizes

- button: height `density.control-sm`, width `density.control-sm`, radius `radius-control`, radiusMax `12`. 

## States

- rest: The compass shows the bearing.
- hover: The pointer is over it.

## Keyboard

- Enter, Space (the button has focus): Turns the map back to north.

## Words

- `resetNorth` (`mapCompass.resetNorth`): "Reset to north (bearing {bearing})"

## Where each renderer stands

- sokkel-egui, as of d9bd396: built. MapCompass follows sokkel-ui-maps'. It is drawn after MapView::show
  in the map's layer and in the map's scheme.
  - It is an IconButton on_card, control-sm square, a finger tall on a phone, on a card ground. It has a 1
    edge in border (input in dark), the hover ground under the pointer, elevation-surface under it, and
    radius-control at most 12.
  - It is in its corner (MapCorner, the top right by default). It is 12 in from the map's edge and 8 under
    the map's own buttons (MapView::corner_place). Its name is in the library's tooltip. The tooltip opens
    away from the corner (to the left in the right corners, to the right in the left ones).
  - The needle is Lucide's navigation-2, painted in place of the icon. It is filled and stroked in
    critical and turned against MapView::bearing.
  - The button is named words.reset_north, with the bearing as format_bearing writes it (Reset to north
    (bearing 000°)).
  - Enter, Space or a press reports it as the button's Response. MapCompassWords has reset_north as a
    closure of the bearing.
- sokkel-tui, as of f137bfe: built. It follows proposal c17: a one-row button three columns wide, with the
  needle as one of eight arrows in critical.
- sokkel-gpui, as of e224d77: built.
