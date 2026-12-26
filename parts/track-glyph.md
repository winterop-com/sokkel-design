# Track glyph

What a tracked thing is, as a map draws it: its kind's shape, filled in its affiliation's color and turned to its heading. Thus a list, a card and a task's line show a track as the map does. The structured spec is [`track-glyph.json`](track-glyph.json).

Sources: sokkel-ui `packages/core/src/components/TrackGlyph.tsx`, `packages/core/src/lib/tracks.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A square, 48 units on a side in its own space, drawn at its size, and nothing else. |
| shape | The kind's outline pointing north, filled. Vessel: a hull with a pointed bow. Aircraft: an arrowhead with a notched tail. Vehicle: a box with a point on its front. Satellite: a body 10 wide with a pointed nose, between two solar panels 12 wide and 16 tall. Each panel is on an arm 5 long and 4 thick. Other: a triangle. A sensor is a ring 5 wide of radius 14 around a dot of radius 4.5, and never turns. |
| heading | With heading: the shape is turned that many degrees clockwise from north about its center. |

## Options

- `kind` (`vessel`, `aircraft`, `vehicle`, `sensor`, `satellite`, `other`): Which shape.
- `affiliation` (`friend`, `hostile`, `neutral`, `unknown`, `pending`): Fills it in track-<affiliation>. Without one, it is in the ink around it.
- `heading`: The degrees from north that it points to.
- `size` (`sm`, `md`, `lg`): 14, 16 or 20 square.
- `label`: Names it as an image. true names it by its affiliation and kind (Hostile vessel). Without it, the glyph is decoration.

## Sizes

- sm: width `14`, height `14`. 
- md: width `16`, height `16`. 
- lg: width `20`, height `20`. 

## States

- rest: Drawn.

## Words

- `friend` (`trackNames.friend`): "Friend"
- `hostile` (`trackNames.hostile`): "Hostile"
- `neutral` (`trackNames.neutral`): "Neutral"
- `unknown` (`trackNames.unknown`): "Unknown"
- `pending` (`trackNames.pending`): "Pending"
- `vessel` (`trackNames.vessel`): "Vessel"
- `aircraft` (`trackNames.aircraft`): "Aircraft"
- `vehicle` (`trackNames.vehicle`): "Vehicle"
- `sensor` (`trackNames.sensor`): "Sensor"
- `satellite` (`trackNames.satellite`): "Satellite"
- `other` (`trackNames.other`): "Other"

## Where each renderer stands

- sokkel-egui, as of 137b0f5: built. TrackGlyph is drawn as sokkel-ui's TrackGlyph: the outlines of
  TRACK_OUTLINES in a 48 square, drawn at 14, 16 or 20 (sm, md, lg).
  - The outlines are filled by ear clipping with a feathered edge, and turned clockwise by heading
    about the center. A sensor is a ring 5 wide of radius 14 around a dot of 4.5, and never turns.
  - Friend is from track-glyph.base.rest.shape, and the others are from track-<affiliation>. Without
    an affiliation, the glyph is in the ink around it.
  - With label, it is an image of that name. named() gives its affiliation and kind (Hostile vessel)
    from TrackNameWords (trackNames.*). Without one, it is decoration with no node.
  - TaskEnd::track draws one at an end of a task card's line.
  - Its story is Patterns/Track card/Glyphs, as sokkel-ui groups it.
- sokkel-tui, as of f137bfe: built. As proposal c17 reads it, it is one cell at every size, and an
  aircraft's triangle turns in eight ways.
- sokkel-gpui, as of e224d77: built.
