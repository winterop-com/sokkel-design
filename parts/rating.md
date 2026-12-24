# Rating

A rating in stars: chosen as a radio group, or shown, filled to the fraction an average has. The structured spec is [`rating.json`](rating.json).

Sources: sokkel-ui `packages/core/src/components/Rating.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A row of max stars, 2 apart; as a choice below md, a finger apart (layout.phonePitch). |
| star | A star outline (md 20 square, sm 14): given, filled and stroked in warning; not given, stroked in muted-foreground at 40 percent. As a choice each star is a radio button padded 2, rounded by radius-mini. |
| fraction | Shown, each star filled from its start to the part of it the value covers, so 3.6 fills three and three fifths. |

## Options

- `label`: What the stars rate: the group's name.
- `value`: The stars given, from 0; shown, it may be a fraction.
- `onValueChange`: Makes it a choice: called with the stars picked, or 0 when the picked count is pressed again.
- `max`: How many stars there are.
- `size` (`sm`, `md`): Stars 14 or 20 square.
- `disabled`: Turns the choice off.

## Sizes

- sm: width `14`, height `14`, phoneHitArea `spacing-finger`. As a choice, below md a star takes a finger-square hit area centered on its pad (FINGER_HIT in lib/finger), drawn no larger.
- md: width `20`, height `20`, phoneHitArea `spacing-finger`. As a choice, below md a star takes a finger-square hit area centered on its pad (FINGER_HIT in lib/finger), drawn no larger.

## Layout

- phonePitch: `spacing-finger`. As a choice, below md each star and the room after it are a finger wide, so the finger squares meet rather than overlap: 26 between stars at sm (a 14 star padded 2), 20 at md (20 padded 2). A row wider than its room wraps, the rows as far apart, so the squares meet across rows as well (ten stars on a folded phone). Shown, the stars stay 2 apart. (sokkel-ui: `PHONE_GAP` and `FINGER_HIT` in `Rating.tsx`.)

## States

- rest: The stars given filled.
- hover: The pointer over a star of a choice: it and those before it filled at 70 percent.
- focus: Keyboard focus on a star: the focus outline in ring, focus-ring-width wide, focus-ring-offset outside its pad. (sokkel-ui: `has-focus-visible:outline-focus outline-offset-focus outline-ring` on each star's label, `Rating.tsx`.)
- disabled: Turned off: at the disabled opacity.

## Keyboard

- Tab: Reaches the stars given, or the first.
- ArrowRight, ArrowLeft (a star has focus): Gives one star more or one fewer, as a radio group moves.

## Words

- `star` (`rating.star`): "{'one': '{count} of {total} star', 'other': '{count} of {total} stars'}"
- `rated` (`rating.rated`): "Rated {stars} of {total}"

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-gpui, as of 07075b4: built.
