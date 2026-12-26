# Video follow

Keeps a video's view on one detection, as map-follow keeps a map on one track. The player zooms in on the part of the picture around the detection and moves with it. A banner in a corner shows what is followed, or that the finder has lost it, with a button that stops following it. The structured spec is [`video-follow.json`](video-follow.json).

Sources: sokkel-ui `packages/core/src/components/VideoFollow.tsx`, `packages/core/src/components/media/video-picture.tsx`, `packages/core/src/components/media/VideoPlayer.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The banner, in the player's top corner over the picture. It is a row 6 apart, padded 8 at its start, 2 at its end and 2 down. It is on terminal/80 with a blur behind, rounded by radius-control, in terminal-foreground at text.xs. |
| mark | A crosshair 14 square in the detection's color (track-<affiliation>, or primary without one). It is at half strength while the detection is lost. |
| name | Following and its name (its label and id, or its id alone) at 450, cut with an ellipsis. While the finder has lost it, Lost and its name. |
| release | An icon button (extra small) with an X that stops following the detection, named by its word. |
| view | The picture, with what the picture layer draws, scaled about its corner so that the region around the detection fills the player. The region is room times the detection's larger side, never less than a fifth of the picture or more than all of it. It is centered on the detection and kept inside the picture. The picture never leaves bare an edge of the player that it covered. Each step is eased. When following stops, the view is the whole picture again. |

## Options

- `detection`: The detection that is followed: its id, label, affiliation and samples, as detection-overlay takes them.
- `onRelease`: Called when the viewer stops following it with the banner's button.
- `room`: How many of the detection's own sizes the view has around it.
- `time`: The moment that is followed. Inside a video player, the view follows the video without it.
- `offset`: Seconds added to the time before the samples are read.
- `hold`: How long the detection counts as seen after its last sample, in seconds.
- `gap`: The longest gap between two samples that the view glides across, in seconds.

## Sizes

- container: padX `8`, gap `6`, text `text.xs`, radius `radius-control`. padX is the start. The end pads 2, beside the release button.
- mark: width `14`, height `14`. 

## States

- rest: Following: the view is on the detection, and the banner names it.
- lost: The finder has lost it. The view stays where it was last seen, the banner shows Lost, and its mark is at half strength.
- focus: Keyboard focus on the release button: the focus ring around it.

## Keyboard

- Tab: Reaches the release button.
- Enter (the release button has focus): Stops following the detection.

## Words

- `following` (`videoFollow.following`): "Following {name}"
- `lost` (`videoFollow.lost`): "Lost {name}"
- `release` (`videoFollow.release`): "Stop following"

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-tui, as of 31a6c59 (built): Drawn as its cells note gives: the banner is on the container's
  flat ground. The app gets the region in the picture's shares, eased over motion-base, and the
  overlay's marks are scaled to it. When lost, the crosshair takes primary's stepped-back form
  whatever the affiliation, as C10 decides.
- sokkel-gpui, as of e224d77: built. gpui blurs no part of a window, so the ground is drawn on its
  paint alone. The video is an image that the app gives, a new one for each frame.
