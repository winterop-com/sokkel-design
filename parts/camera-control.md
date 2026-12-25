# Camera control

The controls of a camera that turns and zooms: a pad of eight directions around a home button, a zoom in and out beside it, and the camera's presets under them. A direction or a zoom acts for as long as it is held. The structured spec is [`camera-control.json`](camera-control.json).

Sources: sokkel-ui `packages/core/src/components/CameraControl.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A column 12 apart: the pad and the zoom in a row 12 apart, then the presets. |
| pad | A grid of three by three icon buttons (parts' button, secondary, square at md) 4 apart on muted/60, padded 6, rounded by radius-surface: up and left, up, up and right; left, home (ghost), right; down and left, down, down and right, each an arrow pointing its way and named by its word. |
| zoom | With onZoom: a column of two icon buttons (secondary) 4 apart, zoom in over zoom out. |
| presets | With presets: a row of small buttons (outline; the one the camera stands at secondary) 4 apart, wrapping, each the preset's name. |

## Options

- `onMove`: Called with a direction (pan and tilt, each -1, 0 or 1) while one is held, and nothing once it is let go.
- `onZoom`: Called with 1 or -1 while a zoom is held, and 0 once it is let go.
- `onHome`: Called by the home button, and by Home while the pad has focus: sends the camera to its home place, zoomed out to the start.
- `presets`: The places the camera keeps, each with its id and name.
- `preset`: The preset the camera stands at.
- `onPreset`: Called with a preset's id when it is pressed.
- `disabled`: Turns every control off.

## Sizes

- container: gap `12`. 
- pad: padX `6`, padY `6`, gap `4`, radius `radius-surface`. 

## States

- rest: Every control ready.
- held: A direction or a zoom held: the camera told to turn or zoom until it is let go.
- disabled: Every control off.
- focus: Keyboard focus on the pad or a button: the focus outline in ring, focus-ring-width wide, focus-ring-offset outside it. (sokkel-ui: `focus-visible:outline-focus outline-offset-focus outline-ring` on the pad, `CameraControl.tsx`.)

## Keyboard

- Tab: Reaches the pad, the home button, the zoom and each preset in turn.
- ArrowUp, ArrowDown, ArrowLeft, ArrowRight (the pad has focus): Turns the camera that way while held, and stops it when every arrow is let go. Two arrows held together turn it on the diagonal between them (ArrowUp with ArrowLeft is up and left); opposite arrows cancel each other.
- Home (the pad has focus, with onHome): Sends the camera to its home place, zoomed out to the start, as the home button does.
- Enter, Space (a zoom button has focus): Zooms that way while held, and stops when let go, as a press does.

In sokkel-ui (`CameraControl.tsx`) the pad keeps the arrows held in the order pressed and tells `onMove` the move they add up to, each change once, and `onMove(null)` when the last is let go or the pad loses focus; a pointer press on a pad button holds the camera alone, and the keys wait until it is let go. `Home` calls `onHome` once per press. Each zoom button takes Enter and Space down as a press (`onZoom(1)` or `onZoom(-1)`, the key's repeats ignored) and their release, or the button losing focus, as the press let go (`onZoom(0)`).

## Words

- `pad` (`cameraControl.pad`): "Pan and tilt"
- `up` (`cameraControl.up`): "Tilt up"
- `down` (`cameraControl.down`): "Tilt down"
- `left` (`cameraControl.left`): "Pan left"
- `right` (`cameraControl.right`): "Pan right"
- `upLeft` (`cameraControl.upLeft`): "Up and left"
- `upRight` (`cameraControl.upRight`): "Up and right"
- `downLeft` (`cameraControl.downLeft`): "Down and left"
- `downRight` (`cameraControl.downRight`): "Down and right"
- `home` (`cameraControl.home`): "Home"
- `zoomIn` (`cameraControl.zoomIn`): "Zoom in"
- `zoomOut` (`cameraControl.zoomOut`): "Zoom out"
- `presets` (`cameraControl.presets`): "Presets"

## Where each renderer stands

- sokkel-egui, as of 6bfea0d: built. CameraControl: the pad, the home button, the zoom and the
  wrapping presets, a group named by words.presets, the pressed one marked. The keys as the spec
  reads them: the pad is one stop, its direction buttons out of the Tab order; an arrow held on it
  turns the camera that way, two held together on the diagonal between them, opposite arrows
  cancelling, every arrow let go stopping it, a key's repeats not counted; Home on the pad sends the
  camera home, as the home button does (off without home); Enter or Space held on a zoom button
  zooms until it is let go.
- sokkel-tui, as of 6e84d0f (built): Drawn as its cells note says: the pad, the zoom and the
  wrapping presets. Held from the keyboard until 500 ms after the last press, or at a reported
  release (kitty); by the pointer until its release, the keys waiting for it as the web's do. As
  proposal c107 reads the keys: Home on the focused pad sends the camera home, as the home button
  does, each press of it (a terminal's repeats among them, which nothing tells apart); without
  onHome (`home(false)`) the home button is off and no stop, and Home does nothing; Enter or Space
  on a zoom button zooms while its presses keep coming. A held button is drawn in its hover paint;
  without color the held state does not show.
- sokkel-gpui, as of e224d77: built.
