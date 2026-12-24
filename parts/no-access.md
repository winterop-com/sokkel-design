# No access

The full-window screen for an account that is signed in but cannot use the app, drawn outside the
shell: the app's bar with its mark and name, and under it, centered, an icon over the title ("No
access") and the reason why, a card saying who is signed in, and a row with Sign out and the app's
own way on, such as asking for access or a form. The structured spec is
[`no-access.json`](no-access.json).

Sources: sokkel-ui `packages/core/src/components/NoAccess.tsx`, `NoAccess.shared.ts`
(`NO_ACCESS_WORDS`, `initialOf`), `AppBar.tsx` for the bar, `ui/button.tsx` for Sign out.

## Why a part of its own

A page state says how a read landed inside a page; this screen stands in for the whole app, before
the shell is drawn, because the account cannot use any of it. It is not a dialog either: there is
nothing under it to go back to. What it must say is fixed (no access, why, who is signed in, how to
leave), so every app says it the same way and an app adds only its own way on.

## Anatomy

| Piece | What it is |
|---|---|
| screen | The whole window, at least as tall as it, on `background` in `foreground`. |
| bar | `parts/top-bar` as a screen without the shell draws it (`AppBar`): the mark, the app's name as the one crumb, no palette button; the window's title strip with `desktop`. |
| main | The rest of the window's height, padded 20 across and 40 down; the column at its center. |
| column | At most 448 wide, its pieces 24 apart, centered, their text centered. |
| icon | A 48 tile on `muted`, `radius-surface`, the icon at 24 in `muted-foreground`; a crossed shield by default. |
| heading | The title over the reason, 8 apart. |
| title | `words.title`, the page's h1, in `text.page-title`. |
| reason | `reason`, else `words.reason`, at `text.sm` in `muted-foreground`, its lines balanced. |
| account | A card as wide as the column: `card`, a `border` edge, `radius-surface`, padded 16 by 12, the avatar 12 before the account's lines, set from the start. |
| avatar | 36 round on `primary`: the account's initial in `primary-foreground` at `text.sm`, weight 500, the picture over it once loaded. |
| signedInAs | `words.signedInAs` in `text.help`, `muted-foreground`. |
| name | `account`, weight 450, cut short on one line. |
| detail | With `detail`: one line at `text.xs` in `muted-foreground`, cut short. |
| actions | A row as wide as the column (the card's width), 8 apart, wrapping and centered: the action, then Sign out. |
| action | The app's own way on, as given. |
| signOut | `parts/button`, outline at md, a log-out icon at its start, `words.signOut`; busy while `busy`. |

## Options

- `mark`, `name`: the app's mark and name, in its bar.
- `account`, `detail`, `image`: who is signed in, a line under the name, and the picture.
- `reason`: why, in place of `words.reason`.
- `onSignOut`: signs the account out; `busy`: a sign-out under way, Sign out waits.
- `action`: another way on beside Sign out. The row is the card's width, so an action that takes the
  full width (a form) is as wide as the card, with Sign out wrapping under it.
- `icon`: the icon over the title.
- `desktop`: a desktop window with its title bar hidden; the bar is the title strip.
- `words`: the screen's words over the catalog's.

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

- rest: Sign out ready to press.
- busy: a sign-out under way; Sign out waits as a busy button does.

## Keys

- Tab reaches the action's own controls, then Sign out, in the row's order.
- Enter or Space on Sign out signs out.

## Words

- `title` (`noAccess.title`): "No access".
- `reason` (`noAccess.reason`): "This account cannot use this app. Ask an administrator for access,
  or sign in with another account.", said when the app gives no `reason`.
- `signedInAs` (`noAccess.signedInAs`): "Signed in as".
- `signOut` (`noAccess.signOut`): "Sign out".

## Settled for this part

- **A form as the action.** The row is the column's width, so an action that takes the full width
  (a form that picks where to continue) is as wide as the account card over it, and Sign out wraps
  under it, centered. A button as the action stays its own width, beside Sign out.
- **Order.** The app's action comes first and Sign out last, in the row and in the tab order.
- **The bar.** The app's bar, not the shell's: no rail, no palette, the app's name as its one crumb.

## In cells

The bar on the first row, then the column centered under it, at most 54 columns wide, one blank row
between its pieces: the title, bold; the reason, wrapped; the account in a box (signed in as, the
name, the detail); then the action and Sign out on a row, an action that takes the full width on a
row of its own. The icon, the avatar and Sign out's icon are left out until `glyphs.json` has them.

## Where each renderer stands

- sokkel-ui, as of ae0a646: built (preview), `NoAccess`.
- sokkel-egui, as of 9938192: missing.
- sokkel-tui, as of 042d86b: missing.
- sokkel-gpui, as of 07075b4: partial. `desktop`: no desktop option: the screen's top bar neither
  moves the window nor leaves room for the traffic lights.
