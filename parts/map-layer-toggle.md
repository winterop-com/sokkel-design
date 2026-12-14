# Map layer toggle

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A button among a map's controls that shows or hides one layer: the layer's icon on the controls' card ground and shadow, pressed while the layer is shown, so its state reads at a glance over any basemap, the layer's name as its tooltip. For many layers with their opacity, a layer list is the panel. The structured spec is [`map-layer-toggle.json`](map-layer-toggle.json).

Sources: sokkel-ui `packages/maps/src/MapLayerToggle.tsx`, `packages/maps/src/control.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| button | One of the map's buttons (control-sm square, outline, card ground), in a corner, the top right under the map's own by default, named by the layer and its tooltip opening away from the corner. |
| icon | The layer's mark, the app's, in the button's ink. |

## Options

- `label`: What the layer is, as the button's name and its tooltip.
- `icon`: The layer's mark, drawn in the button.
- `visible`: Whether the layer is shown, when the app holds it; the app hands the same to the layer.
- `defaultVisible`: Whether the layer is shown at first, when the toggle holds it.
- `onVisibleChange`: Called with whether the layer is to be shown, at every press.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where it stands.

## Sizes

- button: height `density.control-sm`, width `density.control-sm`, radius `radius-control`, radiusMax `12`. 

## States

- rest: The layer is hidden: the button not pressed.
- on: The layer is shown: the button pressed.
- hover: The pointer is over it.

## Keyboard

- Enter, Space (the button has focus): Shows the layer if it is hidden, hides it if it is shown.

## Where each renderer stands

- sokkel-egui: As of 9bb6d83: no such part.
- sokkel-tui: As of 3c101e9: no such part.
