# Detection gallery

Each time that something was seen, as a tile. A tile has a square crop of its frame around what was found, and how sure the finder was. It also gives what was found, where and when. A short preview plays while the pointer is over the tile, and a press takes the player to that time. The structured spec is [`detection-gallery.json`](detection-gallery.json).

Sources: sokkel-ui `packages/core/src/components/DetectionGallery.tsx`, `packages/core/src/lib/detections.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A grid of equal columns (parts' Columns, fill), 8 apart. It has as many columns as fit with no tile narrower than min. |
| tile | A column 6 apart, padded 4, rounded by radius-surface: the crop, then the name line, then the place line. |
| crop | Square, on terminal, rounded by radius-control. The frame is scaled and placed so that the square around the box fills it. That square is 1.4 times the box's larger side, centered on the box and kept inside the frame. Without a box, it is the whole image. With alert: ringed 2 wide in critical. |
| confidence | Over the crop's top end, 4 in: the confidence at text.2xs 450 in terminal-foreground on terminal/75, padded 4 across, rounded by radius-mini. |
| preview | With a preview: its clip over the crop, which it covers. It is shown and played muted while the pointer is over the tile. |
| name | A dot 6 across in its affiliation's track color (primary without one). Then the label (or the id) at text.badge, cut with an ellipsis. |
| place | The place and the time, with a middle dot between them, at text.2xs in muted-foreground, cut with an ellipsis. |

## Options

- `sightings`: Each sighting: its id, label, affiliation, place, time, frame and box, confidence, preview and alert.
- `selected`: The sighting that is drawn as chosen.
- `onSelect`: Makes each tile a button that picks its sighting.
- `format`: Writes a confidence; a whole percent by default.
- `min` (`xs`, `sm`, `md`): The least width of a tile: 7.5, 10 or 14rem.

## Sizes

- container: gap `8`. 
- tile: padX `4`, padY `4`, gap `6`, radius `radius-surface`. 
- name: text `text.badge`. 

## States

- rest: Each sighting's tile.
- hover: The pointer is over a tile. The tile has a wash if it is a button, and its preview plays.
- selected: The chosen sighting: on primary at 10 percent, ringed 1 wide in primary.
- alert: A sighting that a person must look at: its crop is ringed in critical.
- focus: Keyboard focus on a tile: the focus outline in ring, focus-ring-width wide, focus-ring-offset outside it, beside a chosen tile's ring. (sokkel-ui: `focus-visible:outline-focus outline-offset-focus outline-ring` on a pressable tile, `DetectionGallery.tsx`.)

## Keyboard

- Tab: Reaches each tile in turn if a press on a tile picks it (onSelect).
- Enter (a tile has focus): Picks the tile's sighting.

## Words

- `open` (`detectionGallery.open`): "Go to {name} at {when}"

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-tui, as of d7948e8 (built): It follows its cells note. The square crops are given to the
  app.
  - It draws the confidence, and the name and place rows.
  - A selected tile is on its flat ground with focus-mark, and alert has critical rules. Keyboard
    focus is focus-ring-start and focus-ring-end beside the name and place rows (sokkel-tui's
    reading; the note names none).
  - The hover wash is under the rows below the crop, and a selected tile keeps its own ground. In
    sixteen colors, the hover wash is reverse video.
  - The app draws the crop and its preview while it plays.
- sokkel-gpui, as of e224d77: built. The clip that shows on hover is the frame that the app
  gives as `preview`.
