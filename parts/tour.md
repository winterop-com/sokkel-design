# Tour

A guided tour of a page, one step at a time. Each step is a card beside the part of the page that it is about. That part is outlined and cut out of a dimmed page. The structured spec is [`tour.json`](tour.json).

Sources: sokkel-ui `packages/core/src/components/Tour.tsx`, `packages/core/src/components/ui/popover.tsx`, `packages/core/src/components/ui/popover-engine.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| backdrop | Over the whole page, under the dim. It takes every press outside the card. Thus the page under a tour takes no presses, and a press on the backdrop changes nothing. On an interactive step, the spotlight is cut out of it (a clip path, `spotlightHole` in `Tour.shared.ts`), so the target takes presses. The rest of the page still takes none. |
| spotlight | Over the page: the target of the step, cut out of a dim in scrim, 4 around it. It is rounded by radius-control and outlined 2 in primary. It moves to the target of each step. If a step has no target, or its target is not on the page, the whole page is dimmed. The spotlight takes no presses itself: the backdrop under it does. |
| card | A popover 320 wide, 12 from the target on its side (bottom by default, on the opposite side if there is no room). Without a target, it is in the middle of the page. It is a column with a gap of 12. |
| head | The title of the step (the title of the popover). At the end of the line is the progress of the tour, at text.xs in muted-foreground. |
| body | The words of the step, as the description of the popover. |
| actions | Skip tour (ghost, small) at the start. At the end, Back (outline, small) from the second step, then Next (small), or Done on the last step. |

## Options

- `steps`: The steps. Each one has the selector of its target, its title, words and side, and `interactive` (the target takes presses through the spotlight; off by default).
- `open`: Whether the tour is shown.
- `onOpenChange`: Called with false when the tour ends: done, skipped, or Escape. A press outside the card does not end it.
- `step`: The step that is shown, from 0.
- `onStepChange`: Called with the step that the tour moves to.

## Sizes

- card: width `320`, gap `12`. 

## States

- rest: A step is shown beside its target.
- centered: The step has no target. The card is in the middle, and the whole page is dimmed.
- interactive: The step is marked interactive. Its target takes presses through the spotlight, and the rest of the page takes none. The focus still stays in the card.

## Keyboard

- Tab (the card is open): Moves between the buttons of the card and stays in the card. While the tour is open, the focus is trapped there (the popover's `modal="trap-focus"`). When the tour ends, the focus goes back to where it was.
- Enter (the card is open): Moves to the next step, or ends the tour on the last step. Next has the focus at the start.
- Escape (the card is open): Ends the tour. The focus goes back to where it was before the tour started.

## Words

- `progress` (`tour.progress`): "{step} of {steps}"
- `back` (`tour.back`): "Back"
- `next` (`tour.next`): "Next"
- `done` (`tour.done`): "Done"
- `skip` (`tour.skip`): "Skip tour"

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-tui, as of f137bfe: built. It follows proposal c15. The dim is the scrim of the layers, the
  spotlight is a box in primary around the target, and the card is 38 columns. Tab moves between its
  buttons.
- sokkel-gpui, as of e224d77: built.
