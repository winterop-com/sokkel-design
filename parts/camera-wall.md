# Camera wall

Cameras side by side, as a watch room shows them. Each feed is in a tile of the video's shape, with its name, its state, and how many things the finder sees in it. A camera that needs a look has a critical ring. The focused camera is first and two tiles across, so that the reader can watch one feed closely and still see the others. The structured spec is [`camera-wall.json`](camera-wall.json).

Sources: sokkel-ui `packages/core/src/components/CameraWall.tsx`, `packages/core/src/components/Layout.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A grid of equal columns (parts' Columns, fill), 8 apart, with its rows packed dense. It has as many columns as fit with no tile narrower than min. |
| tile | 16:9, on terminal, rounded by radius-surface, in terminal-foreground, with its picture clipped to it. With alert: a ring 2 wide in critical. Focused: first in the grid, and two columns wide and two rows tall when the wall is 42rem wide or more. |
| picture | The feed, contained in the tile. It is the camera's src, played muted and in a loop (playing is on by default). If there is no src, it is the poster. It can also be the app's picture. A player in the app's picture leaves out its own controls, because the tile gives the name and state of the feed itself. Offline: no picture, and a camera-off icon 24 square in terminal-foreground at 50 percent in the middle. |
| state | At the top start, 8 in: a chip on terminal/70, padded 6 across and 2 down, rounded by radius-mini, at text.2xs 450. It has a dot 6 across, then the word of the state. The dot is good for live, critical and breathing for recording, and faint for offline. For connecting, a spinner 12 square replaces the dot. |
| detections | A chip at the top end, if the count is more than none and the camera is not offline. It is like the state's chip, with an eye-scan icon 12 square and the phrase for the count. |
| enlarge | With onFocusChange, on a tile that draws the app's picture: an icon button (extra small) at the top end on terminal/70. It has an enlarge or shrink icon, and enlarge names it. |
| fact | After the name at the foot of the tile: the camera's facts (its battery, its signal, how far it is behind live). Each is a chip on terminal/70, padded 6 across and 2 down, rounded by radius-mini, at text.2xs 450 in tabular figures. Its icon, 12 square, is before the value. A screen reader reads its label, and the label shows on hover. The facts take the room that the name leaves. Only whole chips show, and the last facts are left out first. |
| wake | Asleep: the camera's poster at 60 percent, with a button in the middle. The button is on terminal/75, rounded by radius-control, padded 12 across and 6 down, at text.sm, with a moon 16 square and words.wake. Without onWake, only a moon 24 square is there, in terminal-foreground at 60 percent. |
| name | At the foot: the camera's name at text.xs 450, cut with an ellipsis, padded 8 across, 16 above and 6 below. It is on a fade from terminal/85 up to nothing. |

## Options

- `onWake`: Wakes an asleep camera, by its id. The camera's tile shows a button for this over its last picture.
- `cameras`: Each camera: its id, name and state, its src, poster or picture, its detection count, its alert, and its facts. Each fact is an id, a label, a value and an icon.
- `focused`: The camera that is shown large.
- `onFocusChange`: Makes each tile a button. A press makes the tile large, or puts the large one back.
- `playing`: Whether the tiles' own videos play.
- `min` (`xs`, `sm`, `md`, `lg`): The narrowest that a tile becomes before the wall removes a column: 7.5, 10, 14 or 18rem.

## Sizes

- container: gap `8`. 
- state: padX `6`, padY `2`, text `text.2xs`, radius `radius-mini`. 
- name: padX `8`, text `text.xs`. 

## States

- asleep: A camera on a battery that rests until someone asks to see it. It shows its last picture dimmed, a faint dot in the state chip, and a button that wakes it.
- rest: Each camera's tile in its state.
- hover: The pointer is over a tile that is a button. The tile has a wash of terminal-foreground at 5 percent.
- focused: The camera that is shown large. It is first, and is two tiles across and two down where there is room.
- alert: A camera that needs a look. It has a ring in critical.
- focus: Keyboard focus is on a tile's button. The focus outline is in ring, focus-ring-width wide. It is drawn focus-ring-offset inside the edge of the tile, because the button fills the tile. On the wake, it is focus-ring-offset outside the edge. (sokkel-ui: `outline-offset-focus-inset` on the tile's button, `outline-offset-focus` on the wake, `CameraWall.tsx`.)

## Keyboard

- Tab: Reaches each tile's button in turn when the wall has onFocusChange, and the wake of an asleep tile when the wall has onWake. Where the tile draws the app's picture, the tile's enlarge button comes after the wake.
- Enter (a tile's button has focus): Makes the tile large, or puts the large one back.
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

The cells note in `camera-wall.json` reads the tiles, chips, name row and rings (c10). It also reads the
asleep state, its wake and the facts, from sokkel-tui's proposal c38 (open questions, C38):

- **The asleep picture:** it is the app's, given back to the app as any other picture. The app also dims
  it to 60 percent (principle 20). The dot of the state chip is in `terminal-faint`.
- **The wake:** with `onWake`, it is one row in the middle of the picture cells. It is clear of the row of
  the chips and the row of the name.
  - It is a pad column, `moon`, a column, the wake's words cut with an ellipsis, and a pad column. It is
    at most nine tenths of the tile, on the wake's flat ground.
  - Over the app's picture it is a band of `terminal`. With no picture it blends into the tile, as on the
    web. Under the pointer it takes the tile's hover flat ground, because its own hover flattens to its
    rest.
  - It is in reverse video in sixteen colors and without color.
- **The wake's keys:** the wake is a Tab stop in place of the tile's. It is one with `onFocusChange` on
  the wall or without it. Enter or a press wakes the camera. The status line shows its words, and its
  focus is the ring beside each end. In a wall with `onFocusChange`, a tile that draws the app's picture
  keeps enlarge as a stop of its own after the wake. The web does the same.
- **Without `onWake`:** only `moon` is in the middle, in `terminal-faint`, as `video-off` is for offline.
- **The facts:** they are chips after the name on the foot row, a column apart, on the fact's flat ground.
  Each chip has a pad column on each side, the app's icon and a column, and the value. The name keeps its
  width, and the facts fill the room that is left from the end of the row. Only whole chips are drawn, and
  the last one is removed first. The icon is the app's glyph (`glyphs.json` names none for facts). The
  status line shows the label when the pointer is over the chip.

## Where each renderer stands

- sokkel-egui: built as of cc609fb, with the asleep state, the facts and the controls. An asleep camera shows its poster (Camera::poster) at 60 percent under the wake. If it has no poster, it shows the picture that its feed draws, dimmed the same.
- sokkel-tui, as of 83a2c31: built. It is drawn as its cells note says.
  - The tiles are 16:9 at min, and the focused one is two by two from 80 columns. It draws the state and
    detections chips (only the count if there is no room for the phrase) and the name row. It also draws
    enlarge, the alert and focus rings, and offline's video-off.
  - When the pointer is over the tile, the hover wash (base.hover.tile's flat form over terminal) is on
    the tile's cells where no picture is drawn. In sixteen colors it is reverse video.
  - Each picture is given to the app. The poster of an asleep camera, and its dimming, are the app's
    too.
  - Asleep with onWake, the wake is one row in the middle of the picture. It is a pad column, moon from
    glyphs.json, a column, the words cut with an ellipsis, a pad column. The wake is at most nine tenths
    of the tile, on wake's flat ground. Under the pointer it is on the tile's hover flat ground (reverse
    video in sixteen colors and without color).
  - The wake is the tile's one stop, in place of the tile's own, and Enter or a press wakes the camera.
    Its ring is beside its ends in wake's flat ring.
  - On a tile that draws the app's picture with onFocusChange, enlarge is a Tab stop of its own after
    the wake. Its ring is beside its three columns in the button's flat ring (reverse video without
    color), and its words are in the status line.
  - Without onWake, only moon is there, in terminal-faint.
  - The facts are chips after the name on the foot row. Only whole ones are drawn, and the last is
    removed first. A fact has the app's icon where given, and its label is in the status line under the
    pointer (C38).
- sokkel-gpui, as of e224d77: built. The video is an image that the app gives, a new one for each
  frame. If no tile is beside the lower half of the large tile, the two rows are as tall as that tile.
