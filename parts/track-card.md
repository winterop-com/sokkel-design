# Track card

One tracked thing, in little room. Its head has its glyph, name and id, with its freshness at the end. Under the head are its affiliation as a chip, the states that it is in as chips, and a quiet line of what it does. The affiliation chip is a menu of the affiliations when it can be changed.

A thumbnail can be at the start. Framed, it is a card; unframed, it is a list's row. The structured spec is [`track-card.json`](track-card.json).

Sources: sokkel-ui `packages/core/src/components/TrackCard.tsx`, `packages/core/src/components/TrackGlyph.tsx`, `packages/core/src/components/Freshness.tsx`, `packages/core/src/components/Chip.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A row 10 apart: the thumbnail, then a column of two lines 4 apart. When framed, it is on card with a border edge, rounded by radius-surface, padded 10, in card-foreground. |
| thumbnail | With thumbnail: 40 square, rounded by radius-control, on muted. Its picture covers it. |
| head | The glyph, the name and the id, 8 apart. The glyph is parts/track-glyph (md, named). The name is at 450, cut with an ellipsis. The id is in the code face at text.help in muted-foreground. If there is no room, the id is cut first. The freshness (parts/freshness) is at the line's end. |
| chips | The affiliation as a chip with a dot in its color (parts/chip), which is a menu of the five affiliations with onAffiliationChange. Then each state as an outline chip, or in its tone, and the detail at text.help in muted-foreground. They are 6 apart and wrap. |
| name | The track's name, cut with an ellipsis. |
| code | The track's id after its name, in the code face. |
| detail | A line under the chips: speed and heading, or what the app gives. |

## Options

- `name`: Its name.
- `code`: Its id, after the name.
- `kind` (`vessel`, `aircraft`, `vehicle`, `sensor`, `satellite`, `other`): Its glyph.
- `affiliation` (`friend`, `hostile`, `neutral`, `unknown`, `pending`): Its color and its chip.
- `heading`: Turns the glyph.
- `thumbnail`: A picture at the start. A renderer that clips only to rectangles may round the picture's corners by painting the ground beneath over them (open questions, decision 14).
- `states`: Chips for its states: a word, or a word in a tone.
- `detail`: One quiet line, such as speed and heading. A renderer may take it as text, drawn in the detail's look. The line that a reader sees is the same (open questions, decision 14).
- `updatedAt`: When it was last heard from. The freshness is drawn only with it.
- `onAffiliationChange`: Makes the affiliation chip a menu of the affiliations.
- `onSelect`: Makes the whole card one control.
- `selected`: Draws it as the chosen card.
- `framed`: false removes the edge, ground and padding, for a list's row.

## Sizes

- container: padX `10`, padY `10`, gap `10`, radius `radius-surface`. 
- thumbnail: width `40`, height `40`, radius `radius-control`. 
- head: gap `8`, text `text.body`. 

## States

- rest: The card as drawn.
- hover: The pointer is over a card that is a control, which has a wash.
- selected: The card is chosen, with an edge and a ring in primary.
- focus: Keyboard focus on the card: the focus outline around it.

## Keyboard

- Tab: Reaches the card when it is a control, then the affiliation chip's menu.
- Enter (the card has focus): Calls onSelect.

## Words

- `changeAffiliation` (`trackCard.changeAffiliation`): "Affiliation: {affiliation}. Change"

## Where each renderer stands

- sokkel-egui, as of cc609fb: built. TrackCard is laid out as sokkel-ui's, from track-card.base.*
  paints.
  - It is a row 10 apart of the optional 40 square thumbnail and two lines 4 apart. The head has the
    TrackGlyph (md, named), the name and the id 8 apart, with Freshness at the line's end. The id is
    left out where it is the name.
  - Under the head are the affiliation Chip with its dot, the state chips and the detail, 6 apart
    and wrapping.
  - The option onSelect is selectable(), and onAffiliationChange is affiliation_menu(). This is a
    DropdownMenu of the five with their dots (MenuItem::dot), which reports the new affiliation in
    its response.
  - The card is an article named by its track. Tab reaches the card, then the affiliation chip.
- sokkel-tui, as of f137bfe: built. As proposal c17 reads it, it is two rows, framed or not. The
  thumbnail is the app's picture, and the affiliation menu is a dropdown of the five.
- sokkel-gpui, as of e224d77: built.
