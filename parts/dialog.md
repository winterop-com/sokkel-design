# Dialog

A box over the page that asks or shows one thing. It has a title with an optional line under it, and
a body that scrolls when it is taller than the window allows. Its footer has Cancel and the one
confirming verb at its end. The page under it is shaded and out of reach.

From 768 it is a box with an edge in `border-strong`, on `elevation-dialog`. **Below 768**, on a
phone or a foldable, any dialog but a ConfirmDialog is a full-screen sheet, unless its `phone` is `fit`. This is the same
breakpoint at which the rest of the frame changes.

**ConfirmDialog** is this dialog at its narrowest (`sm`, 384). It stays a box, sized to its words,
at every width. Its title is the question, its line is the detail, and its confirm is the answer.

The settings dialog ([`parts/settings-dialog`](settings-dialog.md)) and the command palette
([`parts/command-palette`](command-palette.md)) are drawn in this dialog's box. The structured spec
is [`dialog.json`](dialog.json).

Sources: sokkel-ui `packages/core/src/components/DialogShell.tsx` (`DialogShell`, `ConfirmDialog`,
`DialogConfirm`, `DialogShellWords`/`DIALOG_SHELL_WORDS`, `shellParts`, `NESTED`, `WIDTHS`),
`ui/dialog.tsx` (`Dialog`, `DialogContent` with `showCloseButton` and `closeLabel`, `DialogOverlay`,
`DialogHeader`, `DialogFooter`, `DialogTitle`, `DialogDescription`), `ui/button.tsx` (the verbs, a
confirm's `reason` and `busy`). sokkel-egui: `crates/core/src/widgets/overlay.rs` (`Dialog`,
`ConfirmDialog`, `ConfirmAnswer`).

## Anatomy

| Piece | What it is |
|---|---|
| backdrop | The shade over the page: the dim alone. A press on it closes the dialog, unless the dialog is held or `closeOnOutsidePress` is false |
| box | Centered on the popover ground, with a 1px `border-strong` edge and `elevation-dialog` under it. It is padded 16, with its pieces 16 apart. It is as wide as its `width` allows, at most the window less 32 across and 64 down. Below 768 a sheet fills the screen, with no edge or shadow |
| header | The title and the line under it, 8 apart. 32 is kept free at its end while the corner close is drawn |
| title, description | What the dialog is for, in the heading face, with one muted line under it. In a ConfirmDialog, these are the question and the detail |
| close | The corner close: a ghost button, square at `sm`, 8 in from the top and the end, named "Close". It shows only in a dialog that has nothing to confirm and that can be dismissed |
| header bar | What the app puts under the title, outside the scroll: a step indicator, a tab bar |
| body | The app's content, which scrolls inside the box, its children 16 apart. When the dialog opens, its first field gets the focus. A renderer may give it the focus in the frame after the dialog opens, and act on its keys from then (sokkel-egui's proposal f5) |
| status | Between the body and the footer, outside the scroll: a refusal (a problem line), a status line |
| footer | A band on `muted/50` under a rule: the app's note, the form's issue count, then the verbs |
| verbs | Cancel (ghost), Back (outline), the app's actions, the confirm. They are in one row while they fit, else on a line each with the confirm on top. When a busy confirm has run for `busy-release`, Cancel shows "Stop waiting" |
| confirm | The one confirming verb (`parts/button`), default or destructive. It can be shut with a reason, or busy |
| nested shade | `shade/40` over the whole box while another dialog is open over it. Some renderers know which dialog is on top only from the frame before. Such a renderer may draw the shade from the frame after the dialog over it opens (sokkel-egui's proposal f48) |

## Options

- `open` with `onOpenChange`: the dialog is shown over the page. `children` is the body.
- `width`, from 768: `sm` 384, `md` 512 (default), `lg` 672, `xl` 896, or `full`, the window less 32
  across and down (a workbench). ConfirmDialog is always `sm`.
- `phone`, below 768: `sheet` (default) or `fit`. `sheet` fills the screen with square corners, no
  edge and no shadow. It keeps the footer at its foot, clear of the home indicator. `fit` stays a
  box at its width, at most the window less 32, sized to its content. ConfirmDialog is always `fit`.
- `title`, `description`, `header`, `confirm`
  (`{ label, onConfirm, why?, busy?, busyLabel?, destructive? }`), `back`, `actions`, `status`,
  `footer`, `count`, the body.
- `dismissible` (default true; false removes Cancel and the close, and Escape and the backdrop leave
  the dialog open), `closeOnOutsidePress` (default true), `busyRelease` (how many ms a busy confirm
  holds the dialog; `busy-release`, 5000, by default), `initialFocus` (`confirm` focuses the
  confirm, so Enter confirms), `finalFocus`.
- What the app gives sets which parts are drawn (`shellParts`). A confirm brings Cancel and no
  corner close. A dialog with nothing to confirm closes from the corner, and its actions are alone.

## Sizes

| | Value |
|---|---|
| box | padded 16, 16 between its pieces, `radius-surface`, `text.body`; at most the window less 32 wide and less 64 tall |
| widths | from 768: `sm` 384, `md` 512, `lg` 672, `xl` 896, `full` the window less 32; a `fit` dialog keeps its width below 768 too, at most the window less 32 |
| header | 8 between the title (`text.detail-title`) and the description (`text.body`) |
| close | `density.control-sm` square, corners at most 12, a finger square below 768, 8 from the top and the end |
| body | 16 between its children |
| footer | 16 on every side, 8 between its pieces: 65 tall at regular with a default verb (61 compact); the note `text.help` |

## States and tokens

| State | Paint |
|---|---|
| rest | backdrop: `shade/10`, the dim alone. box: `popover`, `popover-foreground`, `radius-surface`, a 1px `border-strong` edge, `elevation-dialog` under it (`elevation-pop`'s layers until a theme sets its own). description: `muted-foreground`. footer: `muted/50`, a `border` rule along its top. note: `muted-foreground` |
| nested | `shade/40` over the whole box |
| shut | the confirm at 0.5, `not-allowed`, and it can still get the focus. Its reason is in the library's tooltip on hover and on keyboard focus (principle 13) |
| busy | the confirm's spinner is before its busy label, at full strength and `progress`. Cancel and Back are disabled. Escape and the backdrop do nothing |
| released | the confirm has been busy for `busy-release` (5 seconds). Cancel shows "Stop waiting" and closes the dialog, and Escape closes it. The backdrop still does nothing, and the confirm stays busy until the work settles. When the reader stops waiting, the confirm's `onStopWaiting` is called. There, the app stops the work if it can, and shows elsewhere how it ended |
| held | `dismissible` false: no Cancel, no close; Escape and the backdrop do nothing |
| phone | below 768, `sheet`: the box fills the screen with square corners, no edge and no shadow |

**No blur.** Every renderer draws the same backdrop: the dim (`shade/10`) alone. Nothing blurs what
is under it.

## Keyboard

- Tab moves through the dialog's controls, and stays inside the dialog.
- Escape closes the dialog, and what opened it gets the focus again. Escape does nothing while the
  dialog is held, or while it is busy and `busy-release` has not yet passed.
- Enter on the confirm confirms. With `initialFocus="confirm"`, the dialog opens with the focus on
  it.

## Words

`DIALOG_SHELL_WORDS`: `cancel` "Cancel", `back` "Back", `close` "Close" (the corner close's name),
`stopWaiting` "Stop waiting" (Cancel's word when a busy confirm has run for `busy-release`). The app
gives the title or question, the description or detail, and the body. It also gives the confirm's
label, busy label and reason.

## Renderer-specific

- **sokkel-ui:** It uses Base UI's Dialog, a portal on `layer-dialog` over the page, which it makes
  inert. The focus stays inside, and goes back when the dialog closes. Below `breakpoint-md`
  (`max-md`), a sheet fills the screen (`SHEET`) and a fit dialog keeps its width (`FIT_WIDTHS`).
  From that breakpoint, the width applies.

  When the dialog opens, the first field in the body gets the focus, after the body is drawn. The
  box fades and zooms in from 95 percent over `motion-fast` (100 ms), as far as motion allows. The
  verbs wrap in reverse, and each one grows, so the confirm is on top.
- **sokkel-egui:** `Dialog::new(id, title)` has `description`, `width`, `header`, `note`, `count`,
  `corner_close`, `dismissible` and `close_on_outside_press`. It is drawn with
  `show(ctx, body, footer)`, and returns true when it asks to close. The footer is laid out from the
  end, so the app adds the confirm first.

  `DialogShell`, with `back`, `other`, `why`, `focus_confirm` and `fit_on_phone`, answers `Confirm`,
  `Other`, `Back` or `Cancel` (`ShellAnswer`). `ConfirmDialog::new(id, question, confirm)`, with
  `detail`, `destructive`, `busy` and `cancel`, answers `Confirm` or `Cancel`.

  egui's `Modal` blocks the page, and its backdrop is the dim alone. egui moves the focus among the
  controls that asked for it in the frame before. The modal layer is known only after the frame that
  opened it. Thus the first control gets the focus in the frame after the dialog opens. Escape, Tab
  and Enter work from then (proposal f5).

## Where sokkel-egui differs today

As of e209f1d, built. Drawn: the box at sm to xl widths held to the window, the edge and
elevation-dialog, title and description. The header bar under the title, a body that scrolls and the
status line are drawn too. The footer band has its note at the start and the issue count before the
verbs. The phone sheet (fit_on_phone keeps a DialogShell a box), the corner close, dismissible and
close_on_outside_press are drawn too.

The body's first control gets the focus in the frame after the dialog opens (proposal f5). With
focus_confirm, the confirm gets it. When the dialog closes, the focus goes back to the opener, or
where final_focus gives (a widget, or nowhere with None). While a dialog that it opened is over it,
the nested shade (shade/40) is over the box. The shade starts in the frame after that dialog opens
(proposal f48).

DialogShell has Cancel, Back, an other answer, and as many actions as are given (ShellAnswer::Action
by place). The confirm can be shut with why. It can also be busy, with busy-release and Stop waiting
(ShellAnswer::StopWaiting). The verbs are in one row while they fit, else on a line each with the
confirm's on top.

ConfirmDialog has busy-release. initialFocus can be one of the app's own controls.
Dialog::initial_focus and DialogShell::initial_focus take its id. That control gets the focus when
the dialog opens, in place of the first control or the confirm.

## Where sokkel-tui differs today

Built as of 64f4b19, with the header bar, the status row and the nested shade.
