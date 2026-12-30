# Toast

The one toast of the library: a short card that tells what an action just did, and then goes away.
It is in the bottom corner of the window, or in the place that the app chooses, over the page. On
the popover ground, it has the mark of its type, a title, a description, at most one action and a close. It closes itself after a time,
unless the reader is on it. While the pointer is over the toasts, the focus is in them, or the
window is in the background, every timer is held.

New toasts are at the front of a stack, and the edges of the older toasts show behind them. The
stack opens into a column under the pointer or the focus. For a state that continues, use a
[banner](banner.md). For a failure that a person must act on, use a [problem](problem.md). Never use
a toast for these. The structured spec is [`toast.json`](toast.json).

Status: stable. Its words, options, keys, sizes, paints and layout are fixed.

Sources: sokkel-ui `packages/core/src/components/ui/toast.tsx` (`Toaster`, `toast`,
`createToastManager`, and the pieces `Toast`, `ToastContent`, `ToastTitle`, `ToastDescription`,
`ToastAction`, `ToastClose`, `ToastViewport`), on Base UI's toast.

## Anatomy

| Piece | What it is |
|---|---|
| region | The bottom end corner of the window, 16 in, at most 384 wide (below 640, the window less 16 at each side). `place` puts it in the middle, or at the top. It is named `words.region` and announced politely. F6 moves the focus to it |
| toast | One card on `popover` in `popover-foreground`, a 1px `border` edge, `radius-surface`, `elevation-pop` |
| mark | With a type, 16 square, in the ink of its type, as the tones of the banner: a circled check in `good-ink` (success), info in `info-ink` (info), a triangle in `warning-ink` (warning), an octagon with an x in `critical-ink` (error), or the spinner in the ink of the card (loading) |
| title | The title that the app gives, at weight 450 |
| description | The line that the app gives, under the title, 4 apart, in `muted-foreground` |
| action | With `actionProps`, one control after the words: parts/button, outline, sm |
| close | The last piece: an icon button, ghost, square at sm, with an x, named `words.close`. Its touch target goes 8 beyond it |

## Options

- `type`: `success`, `info`, `warning`, `error`, `loading`, or none for no mark. `loading` is an
  action that is still in progress. The app updates or closes the toast when the action ends.
- `title`, `description`, and one `action`.
- `timeout` (5000 ms; 0 keeps the toast until it is closed), held while the reader is on the toasts.
- `priority`: `low` (by default) is announced politely; `high` is announced immediately, as an
  alert. The two priorities have the same look.
- `limit` (3): a newer toast pushes the oldest toast out of view, where it waits for its turn.
- `place`: `bottom-end` (by default), `bottom`, `top-end` or `top`. It is one place for all the toasts
  of a window. Use the top when the bottom has controls that a toast must not cover, such as those of
  a video.
- `onOpenChange` tells the app that the toast closed, whatever closed it (sokkel-ui:
  `toast.add({ onClose })`).

## Layout and motion

In the open column, there is 12 between toasts. In the stack, each toast behind shows 12 above the
toast in front of it, and is drawn 10 percent smaller. A toast slides in from past the edge of the
window. It leaves in the same direction, or in the direction of the swipe, over 500 ms. With reduced
motion, nothing moves.

At the top, the newest toast is at the edge, and the older toasts show 12 below it. The open column
grows down.

## States

- rest: the toast is shown, and its timer runs.
- stacked: there is more than one toast, and the reader is not on them. The newest is in front, and
  the older toasts are behind it.
- expanded: the pointer is over the toasts, or the focus is in them. Each toast is shown in full,
  and every timer is held.
- hover: the pointer is over the close. Its ink changes from quiet to the foreground.
- swiped: a drag down (up at the top) or toward the end moves a toast. Past the threshold, the toast leaves and
  closes. Before the threshold, it springs back. A drag on the action or the close does not swipe.
- focus: the focus outline is outside the toast.

## Keyboard

| Keys | Does | When |
|---|---|---|
| F6 | Moves the focus into the toasts from anywhere and holds every timer. Tab past the last toast, or Shift Tab before the first, returns the focus. A dialog that an action opens keeps the focus | a toast is shown |
| Tab | Moves to each toast, then to its action and close, newest first | focus is in the toasts |
| Escape | Closes the toast that has the focus, or that contains the focus | focus is in a toast |
| Enter, Space | Presses the action or the close | it has focus |

## Cells

The toasts are over the page in its bottom end corner, 1 column in and 1 row above the status line.
They are at most 46 columns wide (the window less 2 where it is narrower). Each toast is a box in
`border-strong` on `popover` with no shadow.

The head row has the icon of the type (`circle-alert` for error), the title, the action at sm and
the close (3 columns). If the title does not fit, it is cut with an ellipsis. While the toast has
the focus, the note of the status line shows the whole title. The description is under the head row
in `muted-foreground`, up to 3 lines.

Stacked toasts are whole boxes, with the newest at the bottom. No edges show behind them. The
timeout is held while the focus is in the toasts. A terminal reports no hover and no swipe. The note
of the status line also shows a high priority toast.

## Words

| Key | English | Message id |
|---|---|---|
| close | Close toast | `toast.close` |
| region | Notifications | `toast.region` |

## Renderer-specific

sokkel-ui: Base UI's toast. `Toaster` keeps the manager and draws the region in a portal. A toast is
a dialog (an alertdialog at high priority) that its title names. While the focus is outside the
toasts, a hidden alert also announces a high priority toast. The stack is drawn with the custom
properties that Base UI sets on each toast.

sokkel-egui: `Toaster` in `crates/core/src/widgets/toast.rs`, through AccessKit. The region has the
region role with a polite liveness, named `words.region`. Each toast is a dialog node (an alert
dialog at high priority), named by its title and described by its description. While the focus
is outside the toasts, a hidden alert also announces a high priority toast.

egui moves the focus before a part gets the key. Thus Tab past the last toast (or Shift Tab before
the first) puts the focus on the next control for one frame. Then the focus goes back to where F6
took it from. The part gets Escape when the focus leaves the toast that it was in (proposal f3).

## Where sokkel-egui differs today

As of d501ba6, built. These are drawn:

- the five types with their marks in the ink of their type, the title, the description, one action
  and the close
- the limit of 3, the stack that shows 12 of each toast behind at 10 percent smaller, and the open
  column with toasts 12 apart
- the 500 ms motion, with no movement when motion is off, and the swipe
- a region named by words.region, F6 to the newest toast, Tab and Escape
- the priority (high is an alert dialog), and the timers held on hover and focus.

While the focus is outside the toasts, a hidden alert also announces a high priority toast, its
title and then its description.

## Where sokkel-gpui differs today

As of e224d77: built.

- The pointer swipes it away, past the edge or toward the end, because gpui does not tell a finger
  from a pointer.
