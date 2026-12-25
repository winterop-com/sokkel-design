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
- `onSelect`: Hears the scope chosen once the verb is pressed.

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

- sokkel-egui, as of eb82f0a: built. SeriesScopeDialog after sokkel-ui's, on DialogShell at sm (384,
  at most the window less 32) and a box on a phone too (fit_on_phone, the web's phone="fit"): the
  title in the detail-title role naming the event (words.title, a closure of the action and the
  event: Change Planning?, Delete Planning?), the question under it in the body role in
  muted-foreground, 8 over the choices: a ChoiceList named by the question, a row for each scope
  offered (This event, This and the following events, All events; all three by default) with its
  radio and its name, the chosen one on the secondary ground, default_scope chosen or the first
  offered when it is not. The chosen choice takes the focus as it opens, and the arrows choose the
  next or the one before, wrapping. The footer band holds Cancel (ghost) and the verb at its end:
  Save, or Delete in the destructive variant for a delete. Save or Delete answers Choose(scope);
  Enter on a choice answers Choose(scope) in a change and nothing in a delete; Cancel, Escape and
  the shade answer Cancel. Open is held from outside: the app draws it while open and closes it on
  an answer; every opening starts over from default_scope. Every word is a field of
  SeriesScopeDialogWords, Cancel's among them.
- sokkel-tui, as of edd2ec6: built. Enter on a choice confirms a change, never a delete.
- sokkel-gpui, as of e224d77: built.
