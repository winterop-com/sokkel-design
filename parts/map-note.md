# Map note

A short instruction or state over a map, in a corner. It is on the card's ground, with the shadow of the map's own controls, so a user can read it over any basemap. It is announced as a status when it changes. A note under the map, out of the way, is one of the map's own notes. The structured spec is [`map-note.json`](map-note.json).

Sources: sokkel-ui `packages/maps/src/MapNote.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| note | A box in its corner, the top left by default. It has the card ground, is rounded by radius-control, and is padded 8 across and 4 down. It has the surface's elevation and a 1 ring in foreground at 10 percent. The app's words are in text.xs in card-foreground, wrapping. |
| icon | The app's mark before the words, 14 square in muted-foreground, 6 apart. It is hidden from a screen reader. |

## Options

- `children`: The note's words: a short instruction or state.
- `icon`: A mark before the words.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): The note's corner.

## Sizes

- note: padX `8`, padY `4`, gap `6`, icon `14`, text `text.xs`, radius `radius-control`. 

## States

- rest: The note is shown.

## In cells

The note is in its corner, a column in from the side and no row from the edge, as the map's controls are.
Each line of its words is one row. The words wrap at the map's width less two columns; otherwise the note
is as wide as its words on one line. It is padded a column across and no row down. The app's icon is in
`muted-foreground`, a column before the words. The words are in `card-foreground` on the note's flat
`card` ground.

Its 1 px ring is the one-row edge in its pad cells, down every row, in the ring's flat color. The shadow
is not drawn. A terminal has no live region, so the app announces the words by its own means
(sokkel-tui's proposal c73).

## Where each renderer stands

- sokkel-egui, as of 586f905: built. MapNote is shown each frame after MapView::show.
  - It is in its corner (the top left by default) in the corner's stack. It is on card with
    elevation-surface and a 1 ring of foreground at 10 percent. It has radius-control and is padded 8
    across and 4 down.
  - Its words are in text.xs in card-foreground and wrap within the corner. The icon is 14 in
    muted-foreground, 6 before them.
  - It is in the scheme of a dark basemap when the map has one.
  - It is a status that a screen reader reads when it changes (polite). A press on it does not reach the
    map.
- sokkel-tui, as of d7c4a6c: built. It follows its cells note (c73). It is in its corner, one row for
  each line of its words, which wrap at the map's width less two columns. It has a column of pad across,
  and the app's icon a column before the words. It is on the note's flat ground, with its ring as the
  one-row edge down every row, and no shadow. The app announces its words by its own means.
- sokkel-gpui, as of e224d77: built.
