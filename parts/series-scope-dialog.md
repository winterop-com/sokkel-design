# Series scope dialog

The question a change to a repeating event asks before it is made: does it reach this event, this and the following ones, or all of them. A small dialog (parts/dialog) names the event in its title, asks under it, lists the scopes offered as a choice list with the first chosen, and confirms with Save, or with Delete in the critical tone for a delete; Cancel makes no change. The structured spec is [`series-scope-dialog.json`](series-scope-dialog.json).

Sources: sokkel-ui `packages/core/src/components/calendar/SeriesScopeDialog.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| dialog | parts/dialog at its small width, a box sized to its content on a phone. |
| choices | A choice list: each scope a row with its radio and its name, the chosen one filled. |
| confirm | The dialog's confirming verb: Save for a change, Delete in the destructive variant for a delete. |

## Options

- `open`: Whether it is open, held from outside with onOpenChange.
- `action` (`change` or `delete`): What is being done to the event.
- `event`: The event's title, named in the title.
- `scopes`: The scopes offered, in order, of this, following and all; all three by default.
- `defaultScope` (`this` or `following` or `all`): The scope chosen when it opens; the first offered by default.
- `onChoose`: Hears the scope chosen once the verb is pressed.

## States

- rest: Open, the first scope chosen.
- delete: A delete: its verb Delete in the destructive variant. Reached by action delete.

## Keyboard

- ArrowDown, ArrowUp (the choices have focus): Chooses the next or the previous scope.
- Enter (the choices have focus, in a change): Confirms a change, as Save does; a delete takes a press on Delete.
- Escape: Closes it, making no change.

## Words

- `title`: "Change {event}?" (`seriesScopeDialog.title`)
- `titleDelete`: "Delete {event}?" (`seriesScopeDialog.title`)
- `question`: "It repeats. Which of its events?" (`seriesScopeDialog.question`)
- `this`: "This event" (`seriesScopeDialog.this`)
- `following`: "This and the following events" (`seriesScopeDialog.following`)
- `all`: "All events" (`seriesScopeDialog.all`)
- `change`: "Save" (`seriesScopeDialog.change`)
- `delete`: "Delete" (`seriesScopeDialog.delete`)

## Cells

The dialog at sm, a box at every width; the choices a choice list without descriptions, a row each, on the popover's ground.

## Where each renderer stands

- sokkel-egui, as of ebf2a56: no such part.
- sokkel-tui, as of edd2ec6: built. Enter on a choice confirms a change, never a delete.
