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

## In cells

A map button: one row three columns wide, the layer's icon between the edge's glyphs, in its corner,
on `map-layer-toggle.<rest|hover|on>.button`. Shown is the `on` paint, which sixteen colors draw in
reverse video. Without color a shown toggle draws its face in reverse video, as a segmented's chosen
option, and keyboard focus is then the ring's typed glyphs beside it rather than reverse video, so
shown and focused stay apart; parts/map-area's button reads pressed so too. Enter or Space turns it;
its name is said in the status line under focus or the pointer. `defaultVisible` is the app's own
flag (sokkel-tui's proposal c74).

## Where each renderer stands

- sokkel-egui, as of 586f905: built. MapLayerToggle: one of the map's control buttons (control-sm
  square, a finger on a phone) in its corner, the top right by default, the layer's icon on card,
  pressed (the accent ground, a primary edge) while the layer is shown; its label is its tooltip,
  opening away from the corner, and its name, a screen reader hearing it pressed or not
  (IconButton's pressed, as of 586f905); a press, Enter or Space turns it. visible is the app's
  (&mut bool, egui's form of visible and onVisibleChange; the app's first value stands for
  defaultVisible).
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c74): a map button three columns
  wide, the layer's icon between the edge's glyphs, in its corner; shown on the on paint, reverse
  video in sixteen colors, and without color its face in reverse video with focus the ring's typed
  glyphs beside it; Enter or Space turns it, its name said in the status line. visible is the app's
  to hold.
