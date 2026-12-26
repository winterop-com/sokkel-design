# Map middle

Sets a place on a map without a pointer: a cross stands in the map's middle, the reader moves the map under it, and a button takes the position it stands on. With a pointer or a finger it is the steadier way too, as nothing covers the place being set. The structured spec is [`map-middle.json`](map-middle.json).

It is a `preview` part that starts in sokkel-gpui; sokkel-ui does not draw it yet.

## Anatomy

| Piece | What it is |
|---|---|
| cross | In the middle of the map, over every layer and under the corners: four arms 10 long, 2 wide in map-selection over a casing 4 wide in card at 80 percent, both with round ends. They leave the middle open, 4 from it, so the place itself is seen. It takes no press: what is under it is pressed as if it were not there. A screen reader is not told of it. |
| button | In its corner, stacked as the map's other overlays: a crosshair 16 square and the app's words, 6 apart, on card, control-sm tall, with the surface's elevation. The words are always written, not only in a tooltip, as they say what the place will be. |

## Options

- `label`: What taking the place does, on the button, such as Moor here.
- `onTake`: Called with the position in the map's middle as the button is pressed, longitude from -180 to 180. The part keeps nothing and draws no mark there: the app does, as a point of its own.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where the button stands.

## Sizes

- cross: 28 square; an arm is 10, and the middle is open 4 to each side.
- button: height `density.control-sm` (a finger's 44 on a phone), padX `10`, gap `6`, icon `16`, text `text.action`, radius `radius-control`.

## States

- rest: The cross in the middle and the button in its corner.
- hover: The pointer over the button.
- focus: Keyboard focus on the button.

## Keyboard

- Arrows, with the map in focus: move the map under the cross, as they move any map.
- `+` and `-`, with the map in focus: go in and out round the cross.
- Tab, with the map in focus: moves from the map to the button, among the map's other controls.
- Enter or Space, with the button in focus: takes the place.

## Words

None of its own: the button's words are the app's, as only the app knows what the place is for.

## Where each renderer stands

- sokkel-ui, sokkel-tui: missing.
- sokkel-egui: missing; it is deprecated and gets no new parts.
- sokkel-gpui: built in the same round; recorded built once it has landed.
