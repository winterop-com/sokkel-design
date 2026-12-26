# Detection overlay

What a finder sees in a video, drawn over the picture. Each detection has its box at the moment shown, with a tag that gives what it is and how sure the finder was. The box is in its affiliation's track color, and moves with the video frame by frame. The app finds the detections and gives them as samples; the overlay never looks at the picture. The structured spec is [`detection-overlay.json`](detection-overlay.json).

Sources: sokkel-ui `packages/core/src/components/DetectionOverlay.tsx`, `packages/core/src/lib/detections.ts`, `packages/core/src/components/media/video-picture.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A layer over the area that the picture is drawn in, inside any bars that a picture of another shape leaves. It takes no presses itself. Inside a video player it is the player's picture layer, and stays in full screen. |
| mark | One for each detection shown at the moment. Its box is in shares of the picture (x and w of its width, y and h of its height). It is drawn as its look gives, in its color: track-<affiliation>, or primary without one. |
| box | With look box: the whole outline, 2 wide, rounded by radius-mini. |
| brackets | With look brackets: only the four corners. Each is an L 12 long (no longer than half the box) and 2 wide, rounded by radius-mini at its corner. |
| marker | With look marker: a dot 10 across at the box's center, with a ring 2 wide in terminal. The box is not drawn. |
| tag | At the box's top edge, outside above it. When the box touches the picture's top, the tag is inside, at the top of the box. It is a dot 6 across in its color, then its label, its id with ids, and its confidence as a whole percent, 4 apart. It is at text.2xs 450 in terminal-foreground on terminal/80, padded 4 across, rounded by radius-mini. With look marker it is centered under the dot. |
| trail | With trail: a line 2 wide through the centers that the detection passed in that many seconds. It ends at where the detection is. It is in its color at 60 percent, with round ends and joins. |

## Options

- `detections`: What was found. Each detection has its id, label, affiliation and samples (a time in seconds, the box, a confidence).
- `time`: The moment drawn, in seconds of the video. Inside a video player's picture, the overlay follows the video without it.
- `offset`: Seconds added to the time before the samples are read.
- `hold`: How long a box stays after its last sample, in seconds.
- `gap`: The longest gap between two samples that a box glides across, in seconds. Across a longer gap, the box holds and then goes.
- `trail`: How many seconds of each path are drawn behind its detection; none at 0.
- `look` (`box`, `brackets`, `marker`): The whole outline; only its corners, which hide less of what is inside; or a dot, for a crowd.
- `ids`: Each tag also shows the detection's id after its label.
- `format`: Writes a confidence; a whole percent by default.
- `selected`: The detection drawn as selected. The rest step back.
- `onSelect`: Makes each mark a button. A press selects it, and a press on the selected one clears the selection.

## Sizes

- box: width `2`, radius `radius-mini`. 
- brackets: width `12`, height `12`, radius `radius-mini`. 
- marker: width `10`, height `10`. 
- tag: padX `4`, gap `4`, text `text.2xs`, radius `radius-mini`. 

## States

- rest: Each detection is shown where it is at the moment.
- selected: The selected detection. Its outline or corners are 3 wide on a wash of its color at 15 percent. Its dot is 14 across, with a ring in its color at 50 percent. The rest step back to 45 percent, and their trails to 25.
- steppedBack: A detection while another is selected: its mark is at 45 percent and its trail at 25.
- focus: Keyboard focus on a mark. The focus outline is in ring, focus-ring-width wide, focus-ring-offset outside its box. Thus it covers nothing that the box frames. (sokkel-ui: `focus-visible:outline-focus outline-offset-focus outline-ring` on a mark, `DetectionOverlay.tsx`.)

## Keyboard

- Tab: Reaches each mark in turn when they are buttons.
- Enter (a mark has focus): Selects the mark, or clears the selection when the mark is the selected one.

## Words

- `detections` (`detectionOverlay.detections`): "Detections"
- `detection` (`detectionOverlay.detection`): "Detection"

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-tui, as of 31a6c59 (built): Drawn as its cells note gives, over the app's picture: box,
  brackets, marker and one-row tags. The selected mark is in box.heavy, with its wash where no
  picture is drawn. The rest are in steppedBack, and focus is the tag in reverse video. The trail is
  left out. A track color's stepped-back form and selected wash are primary's, as C10 decides.
- sokkel-gpui, as of e224d77: built.
