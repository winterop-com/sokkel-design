# Map note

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

## In cells

In its corner, a column in from the side and no row from the edge, as the map's controls stand: one
row a line of its words, wrapping at the map's width less two columns, as wide as its words on one
line otherwise. Padded a column across and no row down; the app's icon in `muted-foreground` a
column before the words, which are in `card-foreground` on the note's flat `card` ground. Its 1 px
ring is the one-row edge in its pad cells, down every row, in the ring's flat color; the shadow is
not drawn. A terminal has no live region, so the words are said by the app's own means (sokkel-tui's
proposal c73).

## Where each renderer stands

- sokkel-egui, as of 586f905: built. MapNote, shown each frame after MapView::show: in its corner
  (the top left by default) in the corner's stack, on card with elevation-surface and a 1 ring of
  foreground at 10 percent, radius-control, padded 8 across and 4 down, its words in text.xs in
  card-foreground wrapping within the corner, the icon 14 in muted-foreground 6 before them; in the
  scheme a dark basemap wears; a status a screen reader hears as it changes (polite); a press on it
  does not reach the map.
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c73): in its corner, one row a line
  of its words wrapping at the map's width less two columns, a column of pad across, the app's icon
  a column before the words, on the note's flat ground with its ring as the one-row edge down every
  row; no shadow. Its words are said by the app's own means.
- sokkel-gpui, as of 07075b4: partial. Announced as it changes: gpui has no live region: the words
  stand on an element of the status role, which a screen reader does not say by itself.
