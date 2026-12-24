# Camera wall

Cameras side by side, as a watch room shows them: each feed in a tile of the video's shape with its name, its state, how many things the finder sees in it and a critical ring on one that calls for a look; the focused camera first and two tiles across, so one feed is watched closely with the rest in view. The structured spec is [`camera-wall.json`](camera-wall.json).

Sources: sokkel-ui `packages/core/src/components/CameraWall.tsx`, `packages/core/src/components/Layout.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A grid of equal columns (parts' Columns, fill), as many as fit with no tile narrower than min, 8 apart, rows packed dense. |
| tile | 16:9, on terminal, rounded by radius-surface, its picture clipped to it, in terminal-foreground. With alert: ringed 2 wide in critical. Focused: first in the grid, and two columns wide and two rows tall once the wall is 42rem wide. |
| picture | The feed contained in the tile: the camera's src played muted and looping (playing on by default), its poster without one, or the app's picture, a player in which leaves out its own controls, since the tile names and states the feed itself. Offline: no picture, a camera-off icon 24 square in terminal-foreground at 50 percent in the middle. |
| state | At the top start, 8 in: a chip on terminal/70, padded 6 across and 2 down, rounded by radius-mini, at text.2xs 450: a dot 6 across (live good; recording critical, breathing; offline faint; connecting a spinner 12 square in its place) then the state's word. |
| detections | At the top end with more than none and not offline: a chip like the state's with an eye-scan icon 12 square and the count's phrase. |
| enlarge | With onFocusChange on a tile that draws the app's picture: an icon button (extra small) at the top end on terminal/70 with an enlarge or shrink icon, named by enlarge. |
| fact | After the name at the tile's foot, the camera's facts (its battery, signal, how far behind live): each a chip on terminal/70 padded 6 across and 2 down, rounded by radius-mini, at text.2xs 450 in tabular figures, its icon 12 square before the value and its label said to a screen reader and shown on hover. They take the room the name leaves, clipped from the end. |
| wake | Asleep, the camera's poster at 60 percent with, in the middle, a button on terminal/75 rounded by radius-control, padded 12 across and 6 down, at text.sm: a moon 16 square and words.wake; without onWake, a moon 24 square in terminal-foreground at 60 percent alone. |
| name | At the foot: the camera's name at text.xs 450, cut with an ellipsis, padded 8 across, 16 above and 6 below, on a fade from terminal/85 up to nothing. |

## Options

- `onWake`: Wakes an asleep camera, by its id: its tile shows a button for it over its last picture.
- `cameras`: Each camera: its id, name, state, and its src, poster or picture, with a detection count and alert.
- `focused`: The camera taken large.
- `onFocusChange`: Makes each tile a button that takes it large, or puts the large one back.
- `playing`: Whether the tiles' own videos play.
- `min` (`xs`, `sm`, `md`, `lg`): The narrowest a tile gets before a column goes: 7.5, 10, 14 or 18rem.

## Sizes

- container: gap `8`. 
- state: padX `6`, padY `2`, text `text.2xs`, radius `radius-mini`. 
- name: padX `8`, text `text.xs`. 

## States

- asleep: A camera on a battery resting until someone asks to see it: its last picture dimmed, the state chip's dot faint, and a button that wakes it.
- rest: Each camera's tile in its state.
- hover: The pointer over a tile that is a button: washed in terminal-foreground at 5 percent.
- focused: The camera taken large: first, two tiles across and two down where there is the room.
- alert: A camera that calls for a look: ringed in critical.
- focus: Keyboard focus on a tile's button: the focus outline in ring, focus-ring-width wide, drawn focus-ring-offset inside the tile's edge, which fills it; on the wake, focus-ring-offset outside it. (sokkel-ui: `outline-offset-focus-inset` on the tile's button, `outline-offset-focus` on the wake, `CameraWall.tsx`.)

## Keyboard

- Tab: Reaches each tile's button in turn when the wall has onFocusChange, and an asleep tile's wake when it has onWake, the tile's enlarge button following the wake where the tile draws the app's picture.
- Enter (a tile's button has focus): Takes the tile large, or puts the large one back.
- Enter (an asleep tile's wake has focus): Wakes the camera.

## Words

- `live` (`cameraWall.live`): "Live"
- `recording` (`cameraWall.recording`): "Recording"
- `offline` (`cameraWall.offline`): "Offline"
- `connecting` (`cameraWall.connecting`): "Connecting"
- `detections` (`cameraWall.detections`): "{'one': '{count} detection', 'other': '{count} detections'}"
- `enlarge` (`cameraWall.enlarge`): "Show {name} large"
- `asleep` (`cameraWall.asleep`): "Asleep"
- `wake` (`cameraWall.wake`): "View {name} live"

## In cells

The cells note in `camera-wall.json` reads the tiles, chips, name row and rings (c10), and the asleep
state, its wake and the facts from sokkel-tui's proposal c38 (open questions, C38):

- **The asleep picture:** the app's, handed back as any other, its dimming to 60 percent the app's
  too (principle 20); the state chip's dot in `terminal-faint`.
- **The wake:** with `onWake`, one row in the middle of the picture cells, clear of the chips' row
  and the name's row: a pad column, `moon`, a column, the wake's words cut with an ellipsis, a pad
  column, at most nine tenths of the tile, on the wake's flat ground. Over the app's picture it is a
  band of `terminal`; with no picture it sinks into the tile, as the web's does. Under the pointer it
  takes the tile's hover flat ground, since its own hover flattens to its rest; reverse video in
  sixteen colors and without color.
- **The wake's keys:** a Tab stop whether or not the wall has `onFocusChange`, in place of the
  tile's; Enter or a press wakes, the status line says its words, its focus the ring beside each
  end. A tile drawing the app's picture in a wall with `onFocusChange` keeps enlarge as a stop of its
  own after the wake, as the web does.
- **Without `onWake`:** `moon` alone in the middle in `terminal-faint`, as offline's `video-off`.
- **The facts:** chips after the name on the foot row, a pad column each side, the app's icon and a
  column, the value, a column apart, on the fact's flat ground; the name keeps its width and the
  facts fill what is left from the row's end, whole chips only, the last going first. The icon is
  the app's glyph (none named for facts in `glyphs.json`); the label is said in the status line
  under the pointer.

## Where each renderer stands

- sokkel-egui: built as of cc609fb, the asleep state, facts and controls included. An asleep camera shows its poster (Camera::poster) at 60 percent under the wake; without one, the picture its feed draws, dimmed the same.
- sokkel-tui, as of 83a2c31: built. Drawn as its cells note says: 16:9 tiles at min, the focused two
  by two from 80 columns, the state and detections chips (the count alone where the phrase has no
  room), enlarge, the name row, the alert and focus rings, offline's video-off, and the hover wash
  (base.hover.tile's flat form over terminal) under the pointer on the tile's cells where no picture
  is drawn, reverse video in sixteen colors; each picture handed to the app, an asleep one's poster
  and dimming the app's too. Asleep with onWake: the wake one row in the middle of the picture (a
  pad column, moon from glyphs.json, a column, the words cut with an ellipsis, a pad column, at most
  nine tenths of the tile) on wake's flat ground, on the tile's hover flat ground under the pointer
  (reverse video in sixteen colors and without color), the tile's one stop in place of its own,
  Enter or a press waking it, its ring beside its ends in wake's flat ring; on a tile drawing the
  app's picture with onFocusChange, enlarge a Tab stop of its own after the wake, its ring beside
  its three columns in the button's flat ring, reverse video without color, enlarge's words in the
  status line. Without onWake, moon alone in terminal-faint. The facts as chips after the name on
  the foot row, whole ones only, the last going first, the app's icon where given, the label in the
  status line under the pointer (C38).
- sokkel-gpui, as of 07075b4: partial. A fact's label: the label is in the tooltip on hover alone; a
  screen reader hears the value without it. Video is an image the app hands in, a new one for each
  frame.
