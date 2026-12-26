# No access

The full-window screen for an account that is signed in but cannot use the app. It is drawn outside
the shell. At the top is the bar of the app, with its mark and name. Below it, centered, are:

- an icon over the title ("No access") and the reason
- a card that shows who is signed in
- a row with Sign out and the app's own way on, such as a request for access or a form.

The structured spec is [`no-access.json`](no-access.json).

Sources: sokkel-ui `packages/core/src/components/NoAccess.tsx`, `NoAccess.shared.ts`
(`NO_ACCESS_WORDS`, `initialOf`), `AppBar.tsx` for the bar, `ui/button.tsx` for Sign out.

## Why a part of its own

A page state shows how a read ended inside a page. This screen replaces the whole app, before the
shell is drawn, because the account cannot use any of it. It is also not a dialog, because there is
nothing under it to go back to. Its content is fixed: no access, the reason, who is signed in, and
how to leave. Thus every app shows it in the same way, and an app adds only its own way on.

## Anatomy

| Piece | What it is |
|---|---|
| screen | The whole window, and at least as tall as the window, on `background` in `foreground`. |
| bar | `parts/top-bar` as a screen without the shell draws it (`AppBar`): the mark, the name of the app as the one crumb, no palette button. With `desktop`, it is the title strip of the window. |
| main | The rest of the height of the window, padded 20 across and 40 down. The column is at its center. |
| column | At most 448 wide, its pieces 24 apart, centered, their text centered. |
| icon | A 48 tile on `muted`, `radius-surface`, the icon at 24 in `muted-foreground`; a crossed shield by default. |
| heading | The title over the reason, 8 apart. |
| title | `words.title`, the h1 of the page, in `text.page-title`. |
| reason | `reason`, else `words.reason`, at `text.sm` in `muted-foreground`, its lines balanced. |
| account | A card as wide as the column: `card`, a `border` edge, `radius-surface`, padded 16 by 12. The avatar is 12 before the lines of the account, which are aligned to the start. |
| avatar | 36 round on `primary`: the initial of the account in `primary-foreground` at `text.sm`, weight 500. When the picture is loaded, it is over the initial. |
| signedInAs | `words.signedInAs` in `text.help`, `muted-foreground`. |
| name | `account`, weight 450, cut with an ellipsis on one line. |
| detail | With `detail`: one line at `text.xs` in `muted-foreground`, cut with an ellipsis. |
| actions | A row as wide as the column (the width of the card), 8 apart. It wraps and is centered: the action, then Sign out. |
| action | The app's own way on, as the app gives it. |
| signOut | `parts/button`, outline at md, a log-out icon at its start, `words.signOut`; busy while `busy`. |

## Options

- `mark`, `name`: the mark and the name of the app, in its bar.
- `account`, `detail`, `image`: who is signed in, a line under the name, and the picture.
- `reason`: the reason, in place of `words.reason`.
- `onSignOut`: signs the account out; `busy`: a sign-out is in progress, and Sign out waits.
- `action`: another way on, beside Sign out. The row has the width of the card. Thus an action that
  takes the full width (a form) is as wide as the card, and Sign out wraps under it.
- `icon`: the icon over the title.
- `desktop`: a desktop window whose title bar is hidden. The bar is the title strip.
- `words`: the words of the screen, which replace the words of the catalog.

## Sizes and layout

- main: 20 across, 40 down.
- column: at most 448 wide (`layout.columnMaxWidth`), 24 between pieces.
- icon: 48 square, its icon 24, `radius-surface`.
- heading: 8 between the title and the reason.
- account: 16 across, 12 down, 12 between the avatar and its lines, `radius-surface`.
- avatar: 36 round.
- actions: 8 between items, across and between wrapped lines.
- Sign out: `parts/button` at md (`density.control`).

## States

- rest: Sign out is ready to press.
- busy: a sign-out is in progress. Sign out waits as a busy button does.

## Keys

- Tab moves to the controls of the action, then to Sign out, in the order of the row.
- Enter or Space on Sign out signs out.

## Words

- `title` (`noAccess.title`): "No access".
- `reason` (`noAccess.reason`): "This account cannot use this app. Ask an administrator for access,
  or sign in with another account.". It shows when the app gives no `reason`.
- `signedInAs` (`noAccess.signedInAs`): "Signed in as".
- `signOut` (`noAccess.signOut`): "Sign out".

## Settled for this part

- **A form as the action.** The row has the width of the column. Thus an action that takes the full
  width (a form that selects where to continue) is as wide as the account card over it. Sign out
  wraps under it, centered. A button as the action keeps its own width, beside Sign out.
- **Order.** The action of the app is first and Sign out is last, in the row and in the tab order.
- **The bar.** The app's bar, not the shell's: no rail, no palette, the app's name as its one crumb.

## In cells

The bar is on the first row. The column is centered under it, at most 54 columns wide, with one
blank row between its pieces:

- the title, bold
- the reason, wrapped
- the account in a box (signed in as, the name, the detail)
- the action and Sign out on a row. An action that takes the full width is on a row of its own.

The icon, the avatar and the icon of Sign out are left out until `glyphs.json` has them.

## Where each renderer stands

- sokkel-ui, as of ae0a646: built (preview), `NoAccess`.
- sokkel-egui, as of 9938192: missing.
- sokkel-tui, as of 042d86b: missing.
- sokkel-gpui, as of e224d77: built. The web's `desktop` is set by the window, not by the screen.
