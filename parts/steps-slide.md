# Steps slide

Numbered steps that show one by one, as a broadcast explainer goes through them. Each step has its number in a square tile and its text large beside it. The current step's tile is in the accent, and the others are on a raised neutral ground. The done steps show in full, and the later ones are dimmed or hidden. In a deck, the slide follows the slide's step, so a slide with four steps needs four presses. Outside a deck, it shows every step.

The structured spec is [`steps-slide.json`](steps-slide.json).

Sources: sokkel-ui `packages/presentation/src/StepsSlide.tsx`, `packages/presentation/src/StepsSlide.shared.ts`, `packages/presentation/src/slide-look.ts`, `packages/presentation/src/slide-step.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, which fills the stage, padded 48 on every side, on the terminal ground. It is a column: the header, then the list centered in the rest, 32 apart. |
| kicker | The small line over the headline, the app's: a kicker part, in the accent, in capitals. |
| headline | The large line, the app's: text.display (48) at 600 in terminal-foreground, balanced. |
| item | A step: its tile, then its text, 24 apart (20 past four steps). The items are 16 apart (12 past four). |
| tile | The step's number, drawn for the eye only: a square 56 (44 past four steps), rounded by radius-surface. The number is at 600 in tabular figures at text.page (text.base past four). |
| text | The step's words, the app's: text.stat (32) at 500 (text.page past four) in terminal-foreground. |

## Options

- `items`: The steps' words, in order.
- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The slide's large line.
- `step`: The current step, from 0. When it is left out, it is the deck's step for the slide, and outside a deck every step shows.
- `later` (`dimmed`, `hidden`): How the later steps show: dimmed to 40%, or hidden in their places (out of the reading order). Thus the list does not move when they come in.

## States

- rest: The slide with its steps.
- done: A step before the current one: its tile is raised and its text is in full.
- current: The step that the speaker is at. Its tile is in the accent. It is also marked as the current step for a screen reader, not by its color only. The mark is aria-current step on the web, and the platform's own mark for the current item elsewhere.
- later: A step after the current one: dimmed, or hidden in its place.

## Words

None of its own: its lines are the app's.

## In cells

The slide is on parts/slide's stage and canvas. A tile is one row of number cells on the item's middle
row. It is 56 px of the canvas across (44 past four steps), and at least a column each side of the
number. A done tile is on the raised tile, and the current one is on the accent (reverse video without
color).

The text is bold, 24 px (20) on. Later steps use their faded `later` forms (dim without color). With
`later` hidden, they keep their rows, and the rows are not drawn. If the stage has no room, the rows
between steps are removed first (sokkel-tui's proposal c110).

Words mark the current step for a reader, not only its tile. In a deck, the status line shows it while
the deck has focus: deck's `stepOf` after the slide (`Slide 3 of 8: The plan. Step 2 of 4`). This is the
terminal's form of `aria-current`. Outside a deck, a steps slide with its own step offers the same words
for the status line. The app shows them while the part that shows the slide has focus.

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of 4b5ff68: built. StepsSlide::new(items) has kicker, headline, step and later
  (StepsLater::Dimmed or Hidden).
  - Each step has a tile 56 square (44 past four steps, ROOMY_STEPS), rounded by radius-surface at the
    canvas's scale. Its number is at 600 in tabular figures at text.page (text.base past four). The
    words are 24 after it (20) at text.stat at 500 (text.page past four). The steps are 16 apart (12).
  - The done steps are raised and in full. The current one's tile is in steps-slide.base.current.tile's
    accent. The later ones are at 40% or hidden in their places.
  - Opacity, ground and ink are eased over motion-base, or change at once with reduced motion (the app's
    or the system's).
  - The slide follows the SlideView's step in a deck, or its own step, and shows every step outside a
    deck (step_states).
  - The list is centered in the rest of the slide, at least 32 under the header.
  - A screen reader reads the kicker and the headline, then the steps as a list inside the stage's
    group. Each item is its words (the tile's number is the list's own), and the current one is marked
    as the current step (AccessKit's aria-current step). Later steps that are hidden in their places are
    left out.
- sokkel-tui, as of c92d0cf: built. StepsSlide follows its cells note (c110). It has the header, then the
  steps.
  - Each step's tile is a row of number cells on the item's middle row. It is 56 px of the canvas (44
    past four steps), and at least a column each side of the number. A done tile is on
    steps-slide.base.rest.tile and the current one is on steps-slide.base.current.tile.
  - The text is bold, 24 px (20) on, in steps-slide.base.rest.text, wrapped.
  - Later steps are in the paints' faded later forms, or hidden in their places (StepsLater::Hidden).
    Without color, the current tile is in reverse video and later steps are dim.
  - The items are 16 px (12) apart, and have no room between them if the stage is short.
  - The step is from the deck, or step(). Outside a deck, every step is done.
  - In a deck, the deck shows the current step in the status line (Deck::tip, Step 2 of 4). Outside a
    deck, a slide with its own step gives it for the status line (StepsSlide::tip, the stepOf words, Step
    2 of 4). This is as the cells note reads it.
- sokkel-gpui, as of e224d77: built.
