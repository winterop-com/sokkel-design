# Camera control

The controls of a camera that turns and zooms. A pad has eight directions around a home button, with a zoom in and out beside it and the camera's presets under them. A direction or a zoom acts for as long as it is held. The structured spec is [`camera-control.json`](camera-control.json).

Sources: sokkel-ui `packages/core/src/components/CameraControl.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A column 12 apart: the pad and the zoom in a row 12 apart, then the presets. |
| pad | A grid of three by three icon buttons (parts' button, secondary, square at md) 4 apart on muted/60, padded 6, rounded by radius-surface. The rows are: up and left, up, up and right; left, home (ghost), right; down and left, down, down and right. Each direction is an arrow that points its way, and is named by its word. |
| zoom | With onZoom: a column of two icon buttons (secondary) 4 apart, zoom in over zoom out. |
| presets | With presets: a row of small buttons 4 apart, which wraps. Each button is the preset's name, in outline. The preset that the camera is at is in secondary. |

## Options

- `onMove`: Called with a direction (pan and tilt, each -1, 0 or 1) while one is held, and with nothing when it is released.
- `onZoom`: Called with 1 or -1 while a zoom is held, and with 0 when it is released.
- `onHome`: Called by the home button, and by Home while the pad has focus. It sends the camera to its home place, zoomed out to the start.
- `presets`: The places the camera keeps, each with its id and name.
- `preset`: The preset that the camera is at.
- `onPreset`: Called with a preset's id when it is pressed.
- `disabled`: Turns every control off.

## Sizes

- container: gap `12`. 
- pad: padX `6`, padY `6`, gap `4`, radius `radius-surface`. 

## States

- rest: Every control ready.
- held: A direction or a zoom is held. The camera gets the order to turn or zoom until it is released.
- disabled: Every control off.
- focus: Keyboard focus on the pad or a button. The focus outline is in ring, focus-ring-width wide, focus-ring-offset outside it. (sokkel-ui: `focus-visible:outline-focus outline-offset-focus outline-ring` on the pad, `CameraControl.tsx`.)

## Keyboard

- Tab: Reaches the pad, the home button, the zoom and each preset in turn.
- ArrowUp, ArrowDown, ArrowLeft, ArrowRight (the pad has focus): Turns the camera that way while held, and stops it when every arrow is released. Two arrows held together turn it on the diagonal between them (ArrowUp with ArrowLeft is up and left). Opposite arrows cancel each other.
- Home (the pad has focus, with onHome): Sends the camera to its home place, zoomed out to the start, as the home button does.
- Enter, Space (a zoom button has focus): Zooms that way while held, and stops when released, as a press does.

In sokkel-ui (`CameraControl.tsx`), the pad keeps the held arrows in the order pressed. It tells `onMove` the move that they add up to, once for each change. It calls `onMove(null)` when the last arrow is released or the pad loses focus. A pointer press on a pad button controls the camera alone, and the keys wait until the button is released.

`Home` calls `onHome` once per press. Each zoom button takes Enter and Space down as a press (`onZoom(1)` or `onZoom(-1)`), and ignores the key's repeats. The release of the key, or the button losing focus, ends the press (`onZoom(0)`).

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

- sokkel-egui, as of 6bfea0d: built. CameraControl has the pad, the home button, the zoom and the
  wrapping presets.
  - The presets are a group named by words.presets, with the pressed one marked.
  - The keys are as the spec reads them. The pad is one stop, and its direction buttons are out of
    the Tab order. An arrow held on it turns the camera that way, and two held together turn it on
    the diagonal between them. Opposite arrows cancel, the release of every arrow stops the camera,
    and a key's repeats do not count.
  - Home on the pad sends the camera home, as the home button does (off without home). Enter or
    Space held on a zoom button zooms until it is released.
- sokkel-tui, as of 6e84d0f (built): The pad, the zoom and the wrapping presets are drawn as its
  cells note gives.
  - A key holds a control until 500 ms after the last press, or until a reported release (kitty).
    The pointer holds a control until its release, and the keys wait for it as the web's do.
  - The next points are as proposal c107 reads the keys.
  - Home on the focused pad sends the camera home, as the home button does, on each press. A
    terminal's repeats count as presses, because nothing tells them apart. Without onHome
    (`home(false)`), the home button is off and is not a stop, and Home does nothing.
  - Enter or Space on a zoom button zooms while its presses continue to come.
  - A held button is drawn in its hover paint; without color, the held state does not show.
- sokkel-gpui, as of e224d77: built.
