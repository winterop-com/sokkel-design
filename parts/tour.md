# Tour

A guided tour of a page: one step at a time, each a card beside the part of the page it is about, that part cut out of a dimmed page and outlined. The structured spec is [`tour.json`](tour.json).

Sources: sokkel-ui `packages/core/src/components/Tour.tsx`, `packages/core/src/components/ui/popover.tsx`, `packages/core/src/components/ui/popover-engine.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| backdrop | Over the whole page, under the dim: takes every press outside the card, so the page under a tour takes none, and a press on it changes nothing. On an interactive step the spotlight is cut out of it (a clip path, `spotlightHole` in `Tour.shared.ts`), so the target takes presses; the rest of the page still takes none. |
| spotlight | Over the page: the step's target cut out of a dim in scrim, 4 around it, rounded by radius-control and outlined 2 in primary; it moves to each step's target. A step with no target, or one not on the page, dims the whole page. It takes no presses itself: the backdrop under it does. |
| card | A popover 320 wide, 12 from the target on its side (bottom by default, flipped where there is no room), or in the middle of the page without a target: a column 12 apart. |
| head | The step's title (the popover's title), and at the line's end where the tour is at text.xs in muted-foreground. |
| body | The step's words, as the popover's description. |
| actions | Skip tour (ghost, small) at the start; at the end Back (outline, small) from the second step, then Next (small), or Done on the last. |

## Options

- `steps`: Each step: its target's selector, title, words, side, and `interactive` (the target takes presses through the spotlight; off by default).
- `open`: Whether the tour is showing.
- `onOpenChange`: Called with false when the tour ends: done, skipped, or Escape; a press outside the card does not end it.
- `step`: The step shown, from 0.
- `onStepChange`: Called with the step moved to.

## Sizes

- card: width `320`, gap `12`. 

## States

- rest: A step shown beside its target.
- centered: A step with no target: the card in the middle, the whole page dimmed.
- interactive: A step marked interactive: its target takes presses through the spotlight, the rest of the page none; focus still stays in the card.

## Keyboard

- Tab (the card is open): Moves between the card's buttons and stays in the card: focus is trapped there while the tour is open (the popover's `modal="trap-focus"`), and goes back where it was when the tour ends.
- Enter (the card is open): Moves on, or ends the tour on the last step: the focus starts on Next.
- Escape (the card is open): Ends the tour, focus going back where it was before it began.

## Words

- `progress` (`tour.progress`): "{step} of {steps}"
- `back` (`tour.back`): "Back"
- `next` (`tour.next`): "Next"
- `done` (`tour.done`): "Done"
- `skip` (`tour.skip`): "Skip tour"

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-tui, as of f137bfe: built. As proposal c15 reads it: the dim the layers' scrim, the spotlight
  a box in primary round the target, the card 38 columns; Tab moves between its buttons.
- sokkel-gpui, as of e224d77: built.
