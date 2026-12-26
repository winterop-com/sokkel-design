# Map layer toggle

A button among a map's controls that shows or hides one layer. It has the layer's icon on the controls' card ground and shadow, and the layer's name as its tooltip. It is pressed while the layer is shown, so its state is clear at a glance over any basemap. For many layers with their opacity, the panel to use is a layer list. The structured spec is [`map-layer-toggle.json`](map-layer-toggle.json).

Sources: sokkel-ui `packages/maps/src/MapLayerToggle.tsx`, `packages/maps/src/control.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| button | One of the map's buttons (control-sm square, outline, card ground), in a corner. By default this is the top right corner, under the map's own buttons. It is named by the layer, and its tooltip opens away from the corner. |
| icon | The layer's mark, which the app gives, in the button's ink. |

## Options

- `label`: What the layer is, as the button's name and its tooltip.
- `icon`: The layer's mark, drawn in the button.
- `visible`: Whether the layer is shown, when the app keeps it. The app gives the same value to the layer.
- `defaultVisible`: Whether the layer is shown at first, when the toggle keeps it.
- `onVisibleChange`: Called at every press, with whether the layer is to be shown.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where the button is.

## Sizes

- button: height `density.control-sm`, width `density.control-sm`, radius `radius-control`, radiusMax `12`. 

## States

- rest: The layer is hidden, and the button is not pressed.
- on: The layer is shown, and the button is pressed.
- hover: The pointer is over it.

## Keyboard

- Enter, Space (the button has focus): Shows the layer if it is hidden, and hides it if it is shown.

## In cells

A map button: one row, three columns wide, with the layer's icon between the edge's glyphs, in its
corner. It is on `map-layer-toggle.<rest|hover|on>.button`. The state shown is the `on` paint, which
sixteen colors draw in reverse video.

Without color, the toggle draws its face in reverse video while the layer is shown, as a segmented's
chosen option. Keyboard focus is then the ring's typed glyphs beside it, not reverse video. Thus
shown and focused stay different. parts/map-area's button shows pressed in the same way.

Enter or Space changes it. The status line shows its name while it has focus or the pointer is over
it. `defaultVisible` is the app's own flag (sokkel-tui's proposal c74).

## Where each renderer stands

- sokkel-egui, as of 586f905: built. MapLayerToggle is one of the map's control buttons (control-sm
  square, a finger on a phone) in its corner, the top right by default.
  - It has the layer's icon on card. It is pressed (the accent ground, a primary edge) while the
    layer is shown. Its label is its name and its tooltip, which opens away from the corner.
  - A screen reader reads it as pressed or not (IconButton's pressed, as of 586f905). A press, Enter
    or Space changes it.
  - The app keeps visible (&mut bool, egui's form of visible and onVisibleChange), and its first
    value is the defaultVisible.
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c74), it is a map button in its
  corner, three columns wide.
  - The layer's icon is between the edge's glyphs. While shown, it is on the on paint, in reverse
    video in sixteen colors. Without color, its face is then in reverse video, and focus is the
    ring's typed glyphs beside it.
  - Enter or Space changes it, and the status line shows its name. The app keeps visible.
- sokkel-gpui, as of e224d77: built.
