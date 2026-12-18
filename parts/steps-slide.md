# Steps slide

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

Numbered steps revealed one by one, as a broadcast explainer walks through them: each step's number in a square tile and its text large beside it, the current step's tile in the accent and the others on a raised neutral ground, the steps done shown in full and the ones to come dimmed or hidden. In a deck it follows the slide's step, so a slide of four steps takes four presses; outside one it shows every step. The structured spec is [`steps-slide.json`](steps-slide.json).

Sources: sokkel-ui `packages/presentation/src/StepsSlide.tsx`, `packages/presentation/src/StepsSlide.shared.ts`, `packages/presentation/src/slide-look.ts`, `packages/presentation/src/slide-step.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, filling the stage, padded 48 on every side, on the terminal ground. A column: the header, then the list centered in the rest, 32 apart. |
| kicker | The small line over the headline, the app's: a kicker part, in the accent, in capitals. |
| headline | The large line, the app's: text.display (48) at 700 in terminal-foreground, balanced. |
| item | A step: its tile, then its text, 24 apart (20 past four steps); the items 16 apart (12 past four). |
| tile | The step's number, drawn for the eye alone: a square 56 (44 past four steps), rounded by radius-surface, the number at 700 in tabular figures at text.page (text.base past four). |
| text | The step's words, the app's: text.stat (32) at 600 (text.page past four) in terminal-foreground. |

## Options

- `items`: The steps' words, in order.
- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The slide's large line.
- `step`: The current step, from 0; left out, the deck's step for the slide, and every step shown outside a deck.
- `later` (`dimmed`, `hidden`): How the steps to come show: dimmed to 40%, or hidden in their places (out of the reading order) so the list does not move as they come in.

## States

- rest: The slide with its steps.
- done: A step before the current one: its tile raised, its text in full.
- current: The step being told: its tile in the accent, and marked as the current step for a screen reader (aria-current step on the web, the platform's own mark for the current item elsewhere), not by its color alone.
- later: A step to come: dimmed, or hidden in its place.

## Words

None of its own: its lines are the app's.

## In cells

On parts/slide's stage and canvas. A tile is one row of number cells, 56 px of the canvas across (44
past four steps) and at least a column each side of the number, on the item's middle row: done on
the raised tile, the current on the accent (reverse video without color). The text is bold, 24 px
(20) on. Steps to come take their faded `later` forms (dim without color), or with `later` hidden
keep their rows undrawn. Where the stage is short the rows between steps go first (sokkel-tui's
proposal c110).

The current step is marked for a reader in words, not by its tile alone: in a deck the status line
says it while the deck has focus, deck's `stepOf` after the slide (`Slide 3 of 8: The plan. Step 2
of 4`), the terminal's form of `aria-current`; a steps slide given its own step outside a deck
offers the same words for the status line, which the app says while what shows the slide has focus.

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of 24bf3bd: built. StepsSlide::new(items) with kicker, headline, step and later
  (StepsLater::Dimmed or Hidden): each step a tile 56 square (44 past four steps, ROOMY_STEPS)
  rounded by radius-surface at the canvas's scale, its number at 700 in tabular figures at text.page
  (text.base past four), the words 24 after it (20) at text.stat at 600 (text.page past four), the
  steps 16 apart (12); the steps done raised and in full, the current one's tile in
  steps-slide.base.current.tile's accent, those to come at 40% or hidden in their places; opacity,
  ground and ink eased over motion-base, at once with motion off. It follows the SlideView's step in
  a deck, or its own step, and shows every step outside one (step_states). The list is centered in
  the rest of the slide, 32 under the header at the least. A screen reader reads the kicker and the
  headline, then the steps as a list inside the stage's group, each item its words (the tile's
  number is the list's own), the current one marked as the current step (AccessKit's aria-current
  step); steps to come hidden in their places are left out.
- sokkel-tui, as of 7f5db81: partial. As its cells note reads it (c110): StepsSlide, the header, then
  each step's tile a row of number cells (56 px of the canvas, 44 past four steps, and a column each
  side of the number at least) on the item's middle row, done on steps-slide.base.rest.tile and the
  current on steps-slide.base.current.tile, its text bold 24 px (20) on in
  steps-slide.base.rest.text, wrapped; steps to come in the paints' faded later forms, or hidden in
  their places (StepsLater::Hidden); without color the current tile in reverse video and steps to
  come dim; the items 16 px (12) apart, none where the stage is short; the step from the deck, or
  step(); outside a deck every step done. In a deck the current step is said in the status line by
  the deck (Deck::tip, Step 2 of 4). Not yet: a slide given its own step outside a deck offers no
  words for it.

## Where sokkel-tui differs today

- **The current step outside a deck:** As of 7f5db81, a StepsSlide given its own step (step())
  outside a deck marks the current step by its accent tile (reverse video without color) alone, and
  offers no words for the status line; in a deck Deck::tip says it (Step 2 of 4).
