# Task card

One task on a board. Its head gives what it is, its state as a chip in its tone, and its elapsed time at the end. Under the head is a line from who does it to what it is done to, with their glyphs. Then come optional facts and a row of actions. A destructive action asks first. The structured spec is [`task-card.json`](task-card.json).

Sources: sokkel-ui `packages/core/src/components/TaskCard.tsx`, `packages/core/src/components/StatusChip.tsx`, `packages/core/src/components/DescriptionList.tsx`, `packages/core/src/components/DialogShell.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A column 8 apart on card with a border edge, rounded by radius-surface, padded 12, in card-foreground. |
| head | The title, the id and the state, 8 apart. The title is at 450, cut with an ellipsis. The id is in the code face at text.help in muted-foreground. The state is a status chip with its dot. The elapsed time is at the line's end in the code face at text.help, muted-foreground, as a clock (4:07, 1:04:07). |
| line | With from or to: each end's glyph and name, 6 apart. An arrow 14 square in muted-foreground is between them, 8 apart. |
| facts | With facts: a description list in its row layout at size sm (parts/description-list). |
| actions | With actions: small buttons in a wrapping row, 8 apart, with 4 more above it. They are outline, but a primary one is drawn filled and a destructive one is in the destructive variant. |
| confirm | An action with confirm opens a confirm dialog (parts/dialog) with its question and detail. Its Cancel shows Keep, and its answer is drawn destructive for a destructive action. |
| title | The task's name (investigate, follow, report), then its id in the code face. |
| elapsed | How long it has run, at the head's end, in tabular figures. |

## Options

- `title`: What the task is: Follow, Investigate, Report. A renderer may take it as text, and each end's name too. The spec names no control in them (Tab reaches the actions alone). Thus a reader sees the same words, and a screen reader reads the same words (open questions, decision 15).
- `code`: Its id.
- `state` (`pending`, `executing`, `paused`, `done`, `failed`): Its state, as a chip in its tone.
- `startedAt`: When it started, an instant. The elapsed time counts from here. An instant is absolute time, read as each platform keeps one (open questions, decision 15). On the web, it is a Date, milliseconds since the epoch or an ISO 8601 instant. In egui, it is milliseconds since the epoch.
- `endedAt`: When it ended, an instant. The elapsed time stops here.
- `now`: The instant that it counts to while it runs. Without it, a shared clock is used while executing.
- `elapsed`: Its elapsed time in ms, in place of startedAt.
- `from`: Who or what does it: a name and a glyph.
- `to`: What it is done to: a name and a glyph.
- `facts`: Facts in one wrapping line.
- `actions`: Buttons: label, icon, primary, destructive, confirm, reason, busy.
- `selected`: Draws it as the chosen task.

## Sizes

- container: padX `12`, padY `12`, gap `8`, radius `radius-surface`. 
- line: gap `8`, icon `14`. 

## States

- rest: The card as drawn.
- selected: It has an edge and a ring in primary.
- pending: It waits to start: the chip is in status-pending.
- executing: It runs: the chip is in status-running with its dot pulsing, and the elapsed time ticks.
- paused: It is held: the chip is in warning.
- done: It is finished: the chip is in good.
- failed: It was given up: the chip is in critical.

## Keyboard

- Tab: Reaches each action.
- Enter, Space (an action has focus): Runs the action, or opens its confirm.

## Words

- `pending` (`taskCard.pending`): "pending"
- `executing` (`taskCard.executing`): "executing"
- `paused` (`taskCard.paused`): "paused"
- `done` (`taskCard.done`): "done"
- `failed` (`taskCard.failed`): "failed"
- `elapsed` (`taskCard.elapsed`): "Elapsed"
- `to` (`taskCard.to`): "to"
- `keep` (`taskCard.keep`): "Keep"

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. TaskCard is laid out as sokkel-ui's, from task-card.base.*
  paints.
  - It has the head (title, id, a status Chip with its dot, the elapsed clock at the end) and the
    line. It has the facts as a DescriptionList in its row layout at sm, and small Buttons in a
    wrapping row.
  - A ConfirmDialog has a Cancel that shows Keep.
  - The executing dot breathes with the shared live pulse, and does not move with reduced motion
    (the app's or the system's).
  - Without now, the clock ticks each second on the system clock.
  - TaskCardResponse::chosen gives the action that was run.
  - The card is an article named by its title, and the title is a heading. A screen reader reads the
    line as one label (Patrol 7 to Contact 14), and the elapsed time with its word (Elapsed 18:00).
    It reads the facts as a description list.
  - Each end's glyph is a TrackGlyph (TaskEnd::track) or a Lucide icon.
- sokkel-tui, as of ebfa6e0: built. It is as proposal c13 reads it, with the actions and the confirm
  (Keep).
  - The state is a status chip (Chip::status), on card's flatOn ground. It is the chip variant that
    its color names in index.json's statuses. The state pending is chip.status-pending, and
    executing is chip.status-running. The states paused, done and failed are the chips of their
    tones.
  - The state's status dot is before its word (Chip::dot), and executing's dot is drawn still
    (principle 21).
- sokkel-gpui, as of e224d77: built.
