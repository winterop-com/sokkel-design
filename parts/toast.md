# Toast

The library's one toast: a short card that says what an action just did and passes, in the window's
bottom corner over the page. It has its type's mark, a title, a description, at most one action and
a close, on the popover ground. It closes itself after a while unless the reader is on it: the
pointer over the toasts, focus in them, or the window in the background holds every timer. New
toasts stack in front with the older ones peeking behind, and open into a column under the pointer
or focus. A state that holds is a [banner](banner.md), and a failure a person must act on a
[problem](problem.md), never a toast. The structured spec is [`toast.json`](toast.json).

Status: preview. Its words, options and keys are held; its sizes and paints may still move.

Sources: sokkel-ui `packages/core/src/components/ui/toast.tsx` (`Toaster`, `toast`,
`createToastManager`, and the pieces `Toast`, `ToastContent`, `ToastTitle`, `ToastDescription`,
`ToastAction`, `ToastClose`, `ToastViewport`), on Base UI's toast.

## Anatomy

| Piece | What it is |
|---|---|
| region | The window's bottom end corner, 16 in, at most 384 wide (below 640 the window less 16 at each side); named `words.region`, announced politely, reached with F6 |
| toast | One card on `popover` in `popover-foreground`, a 1px `border` edge, `radius-surface`, `elevation-pop` |
| mark | With a type, 16 square: a circled check (success), info (info), a triangle (warning), an octagon with an x (error, in `destructive`) or the spinner (loading) |
| title | The app's title, at weight 500 |
| description | The app's line under it, 4 apart, in `muted-foreground` |
| action | With `actionProps`, one control after the words: parts/button, outline, sm |
| close | Last: an icon button, ghost, square at sm, with an x, named `words.close`, its hit area 8 beyond it |

## Options

- `type`: `success`, `info`, `warning`, `error`, `loading`, or none for no mark. `loading` is an
  action still running, which the app updates or closes when it ends.
- `title`, `description`, and one `action`.
- `timeout` (5000 ms; 0 keeps it until closed), held while the reader is on the toasts.
- `priority`: `low` (by default) is announced politely; `high` at once, as an alert. Neither
  changes the look.
- `limit` (3): a newer toast pushes the oldest out of view, where it waits its turn.
- `onOpenChange` hears the toast close, whoever closed it (sokkel-ui: `toast.add({ onClose })`).

## Layout and motion

12 between toasts in the open column; in the stack each toast behind peeks 12 above the one in
front and is drawn 10 percent smaller. A toast slides in from under the window's edge and leaves the
way it goes (or the way it was swiped) over 500 ms, and all of it is stilled when motion is reduced.

## States

- rest: shown, its timer running.
- stacked: more than one, the reader not on them; the newest in front, the older behind it.
- expanded: the pointer over the toasts or focus in them; each in full, every timer held.
- hover: the pointer on the close, its ink from quiet to the foreground.
- swiped: a drag down or toward the end carries a toast; past the threshold it leaves and closes,
  short of it it springs back. A drag on the action or the close does not swipe.
- focus: the focus outline outside the toast.

## Keyboard

| Keys | Does | When |
|---|---|---|
| F6 | Moves focus into the toasts from anywhere and holds every timer; Tab past the last, or Shift Tab before the first, returns it | a toast is shown |
| Tab | Reaches each toast, then its action and close, newest first | focus is in the toasts |
| Escape | Closes the toast that has focus, or holds it | focus is in a toast |
| Enter, Space | Presses the action or the close | it has focus |

## Words

| Key | English | Message id |
|---|---|---|
| close | Close toast | `toast.close` |
| region | Notifications | `toast.region` |

## Renderer-specific

sokkel-ui: Base UI's toast. `Toaster` holds the manager and draws the region in a portal; a toast is
a dialog (an alertdialog at high priority) named by its title, and a high priority toast is also said
through a hidden alert while focus is outside the toasts. The stack is drawn with the custom
properties Base UI sets on each toast.
