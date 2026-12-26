# Map follow

Keeps a map centered on one moving thing, such as the selected track, while the part is drawn. The map eases to each new position, and the camera is held. A banner in a corner tells what the map follows, and its button stops the follow. A drag of the map also stops it. If the map has no size yet, it goes in to the position when it has one.

When the follow ends, the map eases back to its bounds or its layers, unless the reader moved it meanwhile. The structured spec is [`map-follow.json`](map-follow.json).

Sources: sokkel-ui `packages/maps/src/MapFollow.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| banner | A chip in its corner, the top left by default. It is card at 95 percent, padded 8 before and 2 after, 2 down. It is rounded by radius-control, with the surface's elevation and a 1 ring in map-selection. Its pieces are 6 apart, and first is a crosshair icon 14 square in map-selection. Then come words.following with the name in text.xs at 450, cut with an ellipsis. Last is an icon button (words.release, a cross), control-xs square. |

## Options

- `position`: The present position of the followed thing: longitude, latitude.
- `name`: The name of the followed thing, as the banner shows it.
- `onRelease`: Called when the reader stops the follow, by the button or by a drag of the map.
- `zoom`: The zoom that the map goes to at the start, unless it is in closer already.
- `duration`: How long each step after the followed thing takes. It eases out, as the transition of a track layer does.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): The corner of the banner.

## Sizes

- banner: padX `8`, padY `2`, gap `6`, icon `14`, text `text.badge`, radius `radius-control`. 

## States

- rest: The map follows. Its first move, to the zoom, waits until the map has a size.
  - When the follow ends, the map frames its bounds or its layers again. It does not do this if the reader (or another part) moved it while it followed. If the map's layers report no extent, it eases back to what its fit frames. This is the bounds that the app gave, else the markers', else the areas'.
  - The reader moved the map if a drag, the wheel or a zoom button did. The follow's own moves do not count (sokkel-egui's proposal f81).

## Words

- `following` (`mapFollow.following`): "Following {name}"
- `release` (`mapFollow.release`): "Stop following"

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. MapFollow is as sokkel-ui's, and is shown each frame after
  MapView::show.
  - The first move waits until the map has been laid out once. Then the map goes to the position over
    500 ms, slow at both ends, and to zoom unless it is in closer already. It eases to each new position
    after that over duration (600), fast at first and slower to its end. The camera is held (the map no
    longer fits its data). With reduced motion (the app's or the system's) the map moves at once.
  - A drag of the map, or the banner's button, stops the follow: show returns true and the app stops
    showing the part.
  - The follow ends by the button, or when the app no longer draws the part. The map then eases back
    over 0.4 s, in and out. It goes to what its Fit button frames (the bounds that the app gave, else
    the markers', else the areas'). It does not do this if the reader moved it meanwhile by a drag, the
    wheel or a zoom button.
  - The banner is in its corner (top left by default), 12 in from the map's edges, stacked 8 apart under
    what is there before it. In the top right it is under the map's controls, and in a bottom corner it
    is over the credits.
  - The banner is card at 95% with the elevation-surface shadow, and a 1 ring in map-selection outside
    it. It is rounded by radius-control, padded 8 before, 2 after and 2 down. Its pieces are 6 apart.
    They are a LocateFixed icon 14 square in map-selection, words.following with the name, and an icon
    button (words.release, a cross) control-xs square. The words are in text.xs at the medium weight in
    card-foreground, cut with an ellipsis.
  - Over a dark basemap in the light scheme, the banner uses the dark scheme, as the map's other
    overlays do.
- sokkel-tui, as of f137bfe: built. As proposal c17 reads it: one row, with the crosshair in
  map-selection and x for the release. The view itself is the app's.
- sokkel-gpui, as of e224d77: built.
