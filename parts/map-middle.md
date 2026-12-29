# Map middle

Sets a place on a map without a pointer. A cross is in the middle of the map, the reader moves the map under it, and a button takes the position under the cross. It is also the steadier way with a pointer or a finger, because nothing covers the place that is set. The structured spec is [`map-middle.json`](map-middle.json).

It is a `preview` part. sokkel-ui and sokkel-gpui build it.

## Anatomy

| Piece | What it is |
|---|---|
| cross | In the middle of the map, over every layer and under the corners. It has four arms 10 long, 2 wide in map-selection over a casing 4 wide in card at 80 percent, both with round ends. They leave the middle open, 4 from it, so that the place itself can be seen. The cross takes no press: a press goes to what is under it. A screen reader does not read it. |
| button | In its corner, stacked as the map's other overlays. It is a crosshair 16 square and the app's words, 6 apart, on card, control-sm tall, with the surface's elevation. The words are always shown, not only in a tooltip, because they tell what the place will be. |

## Options

- `label`: The words on the button, which tell what it does with the place, such as Moor here.
- `onTake`: Called with the position in the middle of the map when the button is pressed, with a longitude from -180 to 180. The part keeps nothing and draws no mark there. The app does this, with a point of its own.
- `takenMessage`: The words that a screen reader says after each press, such as The mooring is set. It says them politely, and also when the same words come again. A person who does not see the new point needs them. They are not on the screen. Without them, the part says nothing.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): The corner of the button.

## Sizes

- cross: 28 square. An arm is 10, and the middle is open 4 to each side.
- button: height `density.control-sm` (a finger's 44 on a phone), padX `10`, gap `6`, icon `16`, text `text.action`, radius `radius-control`.

## States

- rest: The cross is in the middle and the button is in its corner.
- hover: The pointer is over the button.
- focus: Keyboard focus is on the button.

## Keyboard

- Arrows, with the map in focus: move the map under the cross, as they move any map.
- `+` and `-`, with the map in focus: zoom in and out round the cross.
- Tab, with the map in focus: moves the focus from the map to the button, among the map's other controls.
- Enter or Space, with the button in focus: takes the place. A screen reader says `takenMessage`, if there is one.

## Words

None of its own: the app gives the button's words and `takenMessage`, because only the app knows the purpose of the place.

## Where each renderer stands

- sokkel-ui: built, as of 9f37bc2.
- sokkel-tui: missing.
- sokkel-egui: missing. It is deprecated and gets no new parts.
- sokkel-gpui: built, as of 203d6db.
