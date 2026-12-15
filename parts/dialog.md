# Dialog

A box over the page that asks or shows one thing. A title and an optional line under it, a body
that scrolls when it is taller than the window allows, and a footer with Cancel and the one
confirming verb at its end. The page under it is shaded and out of reach. From 768 it is a box
edged in `border-strong` on `elevation-dialog`; **below 768**, on a phone or a foldable, any other
dialog is a full-screen sheet, at the line the rest of the frame turns at. **ConfirmDialog** is
this dialog at its narrowest (`sm`, 384) and stays a box sized to its words at every width: its
title is the question, its line the detail, its confirm the answer. The
settings dialog ([`parts/settings-dialog`](settings-dialog.md)) and the command palette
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
| backdrop | The shade over the page, the dim alone. A press on it closes the dialog unless it is held or `closeOnOutsidePress` is false |
| box | Centered on the popover ground, a 1px `border-strong` edge and `elevation-dialog` under it, padded 16, its pieces 16 apart. As wide as its `width` allows, at most the window less 32 across and 64 down. Below 768 a sheet fills the screen with no edge or shadow |
| header | The title and the line under it, 8 apart; 32 kept at its end while the corner close is drawn |
| title, description | What the dialog is for, in the heading face; one line under it, muted. A ConfirmDialog's question and detail |
| close | The corner close, a ghost button square at `sm` 8 in from the top and the end, named "Close". Only in a dialog with nothing to confirm that can be dismissed |
| header bar | What the app holds under the title, outside the scroll: a step indicator, a tab bar |
| body | The app's content, scrolling inside the box, its children 16 apart. Opening focuses its first field; a renderer may give it the focus the frame after the dialog opens, its keys heard from then (sokkel-egui's proposal f5) |
| status | Between the body and the footer, outside the scroll: a refusal (a problem line), a status line |
| footer | A band on `muted/50` under a rule: the app's note, the form's issue count, then the verbs |
| verbs | Cancel (ghost), Back (outline), the app's actions, the confirm. One row while they fit, else a line each with the confirm on top. Once a busy confirm has run `busy-release`, Cancel says "Stop waiting" |
| confirm | The one confirming verb (`parts/button`), default or destructive; shut with a reason, or busy |
| nested shade | `shade/40` over the whole box while another dialog is open over it |

## Options

- `width`, from 768: `sm` 384, `md` 512 (default), `lg` 672, `xl` 896, or `full`, the window less
  32 across and down (a workbench). ConfirmDialog is always `sm`.
- `phone`, below 768: `sheet` (default) fills the screen with square corners, no edge and no
  shadow, and holds the footer to its foot, clear of the home indicator; `fit` stays a box at its
  width, at most the window less 32, sized to its content. ConfirmDialog is always `fit`.
- `title`, `description`, `header`, `confirm` (`{ label, onConfirm, why?, busy?, busyLabel?,
  destructive? }`), `back`, `actions`, `status`, `footer`, `count`, the body.
- `dismissible` (default true; false drops Cancel and the close, and Escape and the backdrop leave it
  open), `closeOnOutsidePress` (default true), `busyRelease` (ms a busy confirm holds the dialog;
  `busy-release`, 5000, by default), `initialFocus` (`confirm` focuses the confirm, so
  Enter confirms), `finalFocus`.
- Which parts are drawn follows from what was given (`shellParts`): a confirm brings Cancel and no
  corner close; a dialog with nothing to confirm closes from the corner, its actions standing alone.

## Sizes

| | Value |
|---|---|
| box | padded 16, 16 between its pieces, `radius-surface`, `text.body`; at most the window less 32 wide and less 64 tall |
| widths | from 768: `sm` 384, `md` 512, `lg` 672, `xl` 896, `full` the window less 32; a `fit` dialog keeps its width below 768 too, at most the window less 32 |
| header | 8 between the title (`text.detail-title`) and the description (`text.body`) |
| close | `density.control-sm` square, corners at most 12, a finger square below 768, 8 from the top and the end |
| body | 16 between its children |
| footer | 16 all round, 8 between its pieces: 65 tall at regular with a default verb (61 compact); the note `text.help` |

## States and tokens

| State | Paint |
|---|---|
| rest | backdrop: `shade/10`, the dim alone. box: `popover`, `popover-foreground`, `radius-surface`, a 1px `border-strong` edge, `elevation-dialog` under it (`elevation-pop`'s layers until a theme sets its own). description: `muted-foreground`. footer: `muted/50`, a `border` rule along its top. note: `muted-foreground` |
| nested | `shade/40` over the whole box |
| shut | the confirm at 0.5, `not-allowed`, still focusable; its reason in the library's tooltip on hover and on keyboard focus (principle 13) |
| busy | the confirm's spinner before its busy label, at full strength and `progress`; Cancel and Back disabled; Escape and the backdrop do nothing |
| released | after `busy-release` (5 seconds) busy: Cancel says "Stop waiting" and closes, and Escape closes; the backdrop still holds, the confirm stays busy until the work settles; letting it go calls the confirm's `onStopWaiting`, where the app stops the work if it can and says how it ended elsewhere |
| held | `dismissible` false: no Cancel, no close; Escape and the backdrop do nothing |
| phone | below 768, `sheet`: the box fills the screen with square corners, no edge and no shadow |

**No blur.** Every renderer draws the same backdrop, the dim (`shade/10`) alone; nothing blurs what
is under it.

## Keyboard

- Tab moves through the dialog's controls, held inside it.
- Escape closes it, focus back on what opened it, unless it is held, or busy and not yet past
  `busy-release`.
- Enter on the confirm confirms; `initialFocus="confirm"` opens on it.

## Words

`DIALOG_SHELL_WORDS`: `cancel` "Cancel", `back` "Back", `close` "Close" (the corner close's name),
`stopWaiting` "Stop waiting" (Cancel's word once a busy confirm has run `busy-release`).
The app gives the title or question, the description or detail, the confirm's label, busy label and
reason, and the body.

## Renderer-specific

- **sokkel-ui:** Base UI's Dialog, a portal on `layer-dialog` over the page it makes inert; focus held
  inside and given back on close. Below `breakpoint-md` (`max-md`) a sheet fills the screen
  (`SHEET`) and a fit dialog keeps its width (`FIT_WIDTHS`); from it the width holds. Opening
  focuses the first field in the body, once the body is drawn. The box fades and zooms in from 95 percent over `motion-fast` (100 ms), as far as
  motion allows. The verbs wrap in reverse, each growing, so the confirm stands on top.
- **sokkel-egui:** `Dialog::new(id, title)` with `description`, `width`, `header`, `note`, `count`,
  `corner_close`, `dismissible` and `close_on_outside_press`, drawn with `show(ctx, body, footer)`,
  returns true when it asks to close; the footer is laid out from the end, so the app adds the
  confirm first. `DialogShell` with `back`, `other`, `why`, `focus_confirm` and `fit_on_phone`
  answers `Confirm`, `Other`, `Back` or `Cancel` (`ShellAnswer`). `ConfirmDialog::new(id,
  question, confirm)` with `detail`, `destructive`, `busy` and `cancel` answers `Confirm` or
  `Cancel`. egui's `Modal` blocks the page; its backdrop is the dim alone. egui moves the focus
  among the controls that asked for it on the frame before, and the modal layer is known only
  after the frame that opened it, so the first control takes the focus the frame after opening,
  and Escape, Tab and Enter are heard from then (proposal f5).

## Where sokkel-egui differs today

As of 7cd68d3, partial. Drawn: the box at sm to xl widths held to the window, the edge and
elevation-dialog, title and description, the header bar under the title, a body that scrolls, the
status line, the footer band with its note at the start and the issue count before the verbs, the
phone sheet (fit_on_phone keeps a DialogShell a box), the corner close, dismissible and
close_on_outside_press; the body's first control takes the focus the frame after opening (proposal
f5), or the confirm with focus_confirm, and the focus goes back to the opener on closing;
DialogShell (Cancel, Back, an other answer, a shut confirm with why) and ConfirmDialog with
busy-release. Not yet: more than one other answer, the verbs wrapping a line each, busy on
DialogShell's confirm, finalFocus given or false, and the nested shade (settings-dialog draws its
own).

- **Verbs:** The app's footer closure, laid out from the end in one row; DialogShell places Cancel,
  Back, one other answer and the confirm, and never wraps them.
- **Story path:** The egui stories are at Primitives/Overlays/Dialog and
  Primitives/Overlays/Dialog/Parts.
- **Not built yet:** Dialog draws the box (512 by default, at most the window less 32 across and 64
  down, a border-strong edge on elevation-dialog), the title and description 8 apart, the header
  under them, a body that scrolls, the status line, the footer band under its rule with its note and
  count, the corner close, and below 768 a full-screen sheet; it is held with dismissible false and
  keeps open on an outside press with close_on_outside_press false; the focus goes to the first
  control and back to the opener. DialogShell gives Cancel, Back, an other answer and a confirm shut
  with its reason, focus_confirm, and a box on a phone with fit_on_phone; ConfirmDialog stays a 384
  box with busy and Stop waiting after busy-release. Not yet: more than one action, busy on
  DialogShell, finalFocus given or false, and the nested shade.

## Where sokkel-tui differs today

Built as of 64f4b19, with the header bar, the status row and the nested shade.
