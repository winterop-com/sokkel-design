# Rating

A rating in stars. The reader selects it as in a radio group, or the part only shows it. When it is shown, the stars are filled to the fraction of an average. The structured spec is [`rating.json`](rating.json).

Sources: sokkel-ui `packages/core/src/components/Rating.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A row of max stars, 2 apart. As a choice below md, the stars are a finger apart (layout.phonePitch). |
| star | A star outline (md 20 square, sm 14). A star that is given is filled and stroked in warning. A star that is not given is stroked in muted-foreground at 40 percent. As a choice, each star is a radio button padded 2, rounded by radius-mini. |
| fraction | When the rating is shown, each star is filled from its start to the part of it that the value covers. Thus 3.6 fills three stars and three fifths of a star. |

## Options

- `label`: What the stars rate: the name of the group.
- `value`: The number of stars given, from 0. When the rating is shown, it can be a fraction.
- `onValueChange`: Makes it a choice. It is called with the number of stars that the reader selects, or with 0 when the reader presses the selected number again.
- `max`: The number of stars in the row.
- `size` (`sm`, `md`): Stars 14 or 20 square.
- `disabled`: Turns the choice off.

## Sizes

- sm: width `14`, height `14`, phoneHitArea `spacing-finger`. As a choice, below md a star takes a finger-square touch target centered on its pad (FINGER_HIT in lib/finger). The star is not drawn larger.
- md: width `20`, height `20`, phoneHitArea `spacing-finger`. As a choice, below md a star takes a finger-square touch target centered on its pad (FINGER_HIT in lib/finger). The star is not drawn larger.

## Layout

- phonePitch: `spacing-finger`.
  - As a choice, below md each star and the room after it are a finger wide. Thus the finger squares meet and do not overlap: 26 between stars at sm (a 14 star padded 2), 20 at md (20 padded 2).
  - If a row is wider than its room, it wraps. Its rows are the same distance apart, so the squares also meet across rows (ten stars on a folded phone).
  - When the rating is shown, the stars stay 2 apart.
  - (sokkel-ui: `PHONE_GAP` and `FINGER_HIT` in `Rating.tsx`.)

## States

- rest: The stars that are given are filled.
- hover: The pointer is over a star of a choice. That star and the stars before it are filled at 70 percent.
- focus: A star has keyboard focus. It shows the focus outline in ring, focus-ring-width wide, focus-ring-offset outside its pad. (sokkel-ui: `has-focus-visible:outline-focus outline-offset-focus outline-ring` on each star's label, `Rating.tsx`.)
- disabled: The choice is off, at the disabled opacity.

## Keyboard

- Tab: Moves to the star that is given, or to the first star.
- ArrowRight, ArrowLeft (a star has focus): Gives one star more or one star fewer, as a radio group moves.

## Words

- `star` (`rating.star`): "{'one': '{count} of {total} star', 'other': '{count} of {total} stars'}"
- `rated` (`rating.rated`): "Rated {stars} of {total}"

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-gpui, as of e224d77: built.
