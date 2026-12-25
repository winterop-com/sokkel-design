# Map follow

Keeps a map centered on one moving thing, such as the selected track, while it is drawn: each new position is eased to and the camera is held, and a banner in a corner says what is followed, with a button that lets it go. Dragging the map lets it go too. A map without its size yet is gone in to once it has it, and when the follow ends the map eases back to its bounds or its layers, unless the reader moved it meanwhile. The structured spec is [`map-follow.json`](map-follow.json).

Sources: sokkel-ui `packages/maps/src/MapFollow.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| banner | A chip in its corner, the top left by default: card at 95 percent, padded 8 before and 2 after, 2 down, rounded by radius-control, with the surface's elevation and a 1 ring in map-selection; a crosshair icon 14 square in map-selection, then words.following with the name in text.xs at 450, cut with an ellipsis, then an icon button (words.release, a cross) control-xs square, 6 apart. |

## Options

- `position`: Where the followed thing is now: longitude, latitude.
- `name`: What is followed, as the banner names it.
- `onRelease`: Called when the reader lets it go, by the button or by dragging the map.
- `zoom`: The zoom it goes to when it starts, unless the map is in closer already.
- `duration`: How long each step after the followed thing takes, easing out, as a track layer's transition does.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where the banner stands.

## Sizes

- banner: padX `8`, padY `2`, gap `6`, icon `14`, text `text.badge`, radius `radius-control`. 

## States

- rest: The map follows. Its first move, to the zoom, waits for the map to have a size; when the follow ends, the map frames its bounds or its layers again unless the reader (or another part) moved it while it followed. Where the map's layers report no extent, it eases back to what its fit frames: the bounds the app gave, else the markers', else the areas'; the reader moved it once a drag, the wheel or a zoom button has, the follow's own moves not counting (sokkel-egui's proposal f81).

## Words

- `following` (`mapFollow.following`): "Following {name}"
- `release` (`mapFollow.release`): "Stop following"

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. MapFollow after sokkel-ui's, shown each frame after
  MapView::show: the first move waits until the map has been laid out once, then goes to the
  position over 500 ms, slow at both ends, to zoom unless the map is in closer already; each new
  position after is eased to over duration (600) fast at first, slowing to its end, and the camera
  is held (the map no longer fits its data). With motion reduced (the app's or the system's) it goes
  at once. Dragging the map, or the banner's button, lets it go: show returns true and the app stops
  showing it. When the follow ends, by the button or by the app no longer drawing it, the map eases
  back over 0.4 s, in and out, to what its Fit button frames (the bounds the app gave, else the
  markers', else the areas'), unless the reader moved it meanwhile by a drag, the wheel or a zoom
  button. The banner stands in its corner (top left by default) 12 in from the map's edges, stacked
  8 apart under what stands there before it (in the top right under the map's controls; in a bottom
  corner over the credits): card at 95% with the elevation-surface shadow and a 1 ring in
  map-selection outside it, rounded by radius-control, padded 8 before, 2 after and 2 down; a
  LocateFixed icon 14 square in map-selection, words.following with the name in text.xs at the
  medium weight in card-foreground, cut with an ellipsis, then an icon button (words.release, a
  cross) control-xs square, 6 apart. Over a dark basemap in the light scheme it wears the dark
  scheme, as the map's other overlays do.
- sokkel-tui, as of f137bfe: built. As proposal c17 reads it: one row, the crosshair in map-selection,
  the release x; the view itself is the app's.
- sokkel-gpui, as of e224d77: built.
