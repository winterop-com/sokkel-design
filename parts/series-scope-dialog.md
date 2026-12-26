# Series scope dialog

The question that the app asks before it changes a repeating event. The change can be for this event, for this and the following events, or for all of them. It is a small dialog (parts/dialog). It names the event in its title and asks the question under it. The scopes that the app offers are a choice list, with the first scope selected.

The dialog confirms with Save, or with Delete in the critical tone for a delete. Cancel makes no change. The structured spec is [`series-scope-dialog.json`](series-scope-dialog.json).

Sources: sokkel-ui `packages/core/src/components/calendar/SeriesScopeDialog.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| dialog | parts/dialog at its small width. On a phone, it is a box with the size of its content. |
| choices | A choice list. Each scope is a row with its radio and its name, and the selected scope is filled. |
| confirm | The confirming verb of the dialog: Save for a change, Delete in the destructive variant for a delete. |

## Options

- `open`: Whether the dialog is open. The app keeps this and changes it with onOpenChange.
- `action` (`change` or `delete`): What the app does to the event.
- `event`: The title of the event, which the title of the dialog names.
- `scopes`: The scopes that the app offers, in order, of this, following and all. The default is all three.
- `defaultScope` (`this` or `following` or `all`): The scope that is selected when the dialog opens. The default is the first scope that is offered.
- `onSelect`: Tells the app the selected scope when the reader presses the verb.

## States

- rest: The dialog is open, and the first scope is selected.
- delete: The action is a delete. Its verb is Delete in the destructive variant. Reached by action delete.

## Keyboard

- ArrowDown, ArrowUp (the choices have focus): Selects the next or the previous scope.
- Enter (the choices have focus, in a change): Confirms a change, as Save does. A delete needs a press on Delete.
- Escape: Closes the dialog and makes no change.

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

The dialog is at sm, and is a box at every width. The choices are a choice list without descriptions, one row for each, on the ground of the popover.

## Where each renderer stands

- sokkel-egui, as of eb82f0a: built. SeriesScopeDialog follows the part of sokkel-ui, on DialogShell
  at sm (384, at most the window less 32). It is also a box on a phone (fit_on_phone, the web's
  phone="fit").
  - The title is in the detail-title role and names the event (words.title, a closure of the action
    and the event: Change Planning?, Delete Planning?). The question is under it in the body role in
    muted-foreground, 8 over the choices.
  - The choices are a ChoiceList that the question names. It has a row for each scope that is
    offered, with its radio and its name. The scopes are This event, This and the following events,
    All events (all three by default). The selected scope is on the secondary ground.
  - default_scope is selected, or the first scope offered if default_scope is not offered.
  - When the dialog opens, the selected choice gets the focus. The arrows select the next or the
    previous choice, and wrap.
  - The footer band has Cancel (ghost) and the verb at its end: Save, or Delete in the destructive
    variant for a delete. Save or Delete answers Choose(scope). Enter on a choice answers
    Choose(scope) in a change and nothing in a delete. Cancel, Escape and the shade answer Cancel.
  - The app keeps the open state: it draws the dialog while it is open and closes it on an answer.
    Each time it opens, it starts again from default_scope.
  - Every word is a field of SeriesScopeDialogWords, and the words of Cancel are also there.
- sokkel-tui, as of edd2ec6: built. Enter on a choice confirms a change, never a delete.
- sokkel-gpui, as of e224d77: built.
