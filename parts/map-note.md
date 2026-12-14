# Map note

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A short instruction or state over a map, in a corner: on the card's ground with the shadow the map's own controls have, so it reads over any basemap, and announced as a status as it changes. A note under the map, out of the way, is the map's own notes. The structured spec is [`map-note.json`](map-note.json).

Sources: sokkel-ui `packages/maps/src/MapNote.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| note | A box in its corner, the top left by default: card ground, rounded by radius-control, padded 8 across and 4 down, the surface's elevation and a 1 ring in foreground at 10 percent; the app's words in text.xs in card-foreground, wrapping. |
| icon | The app's mark before the words, 14 square in muted-foreground, 6 apart; hidden from a screen reader. |

## Options

- `children`: What the note says: a short instruction or state.
- `icon`: A mark before the words.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): Where it stands.

## Sizes

- note: padX `8`, padY `4`, gap `6`, icon `14`, text `text.xs`, radius `radius-control`. 

## States

- rest: The note is shown.

## Where each renderer stands

- sokkel-egui: As of 9bb6d83: no such part.
- sokkel-tui: As of 3c101e9: no such part.
