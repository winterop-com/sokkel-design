# Settings page

An app's settings filling the room they are given, such as a window of their own.
[`parts/settings-dialog`](settings-dialog.md)'s sections, search, rows and reset, with no box and no
backdrop: a dialog that fills a small window is a box in a box, dimmed around nothing. The app gives
the same groups either way. The structured spec is [`settings-page.json`](settings-page.json).

A window of its own is something a program on the desktop has: sokkel-gpui's apps, and sokkel-ui's in a
desktop shell.

## Anatomy

| Piece | What it is |
|---|---|
| head | Optional: 48 tall under a rule, the title in it. It moves the window and makes room for the window's own buttons |
| column | The search over the sections under their group titles, 224 wide, as the dialog's |
| pane | The shown section's heading, lead, rows and foot, scrolling on its own |
| card | A section's rows on one quiet card, ruled apart inside it |
| row | A dense setting: title, description and error at the start, the control in the middle of the row's height at the end |
| footer | Reset to defaults for the shown section, the note, and Done where the app gives it |

## Dense rows

The dialog's rows stand 16 apart from their rules at every density and write what they do at body
size. **The page's rows follow the density**: a title alone is as tall as `density.row` (40 at
regular, 34 at compact), and the description is `text.help`. It is an option, not a new default: the
dialog's rows stay as they are, and `rows: ruled` gives the page the dialog's.

A setting, a dense row and the card can each be drawn by themselves, so what makes settings for a
dialog (a theme picker) can stand on any page.

A setting may have an **error**: what stands in its way, in `critical-ink` under its words. The foot
has one too, in its note's place, for settings that could not be kept.

## Narrow

Under 560 of its own width the page shows the list of sections or one section, with Back in the
head. This goes by the page's width and not by the window's, and a small window is not a phone:
targets are a finger tall only where the window is a phone's.

## States and tokens

| State | Paint |
|---|---|
| rest | the page on `background`; head and foot under `border` rules, the foot with no ground of its own; the card `card` with a `border` edge, `radius-surface`; descriptions and the note `muted-foreground`, errors `critical-ink`, all `text.help` |
| confirming | the dialog's ConfirmDialog, over the window |
| narrowList, narrowSection | the list as the dialog's on a phone; a section with Back in the head |

The column, its entries and the pane wear parts/settings-dialog's paints.

## Keyboard

Tab moves from the search through the entries, the pane and the foot. Escape clears the search; with
nothing in it the key is the app's, to close the window with.

## Where sokkel-ui differs today

As of f342624: built. It is `SettingsPage`, with `SettingCard` and `SettingRow`'s `dense` and `error`. A
finger's height goes by the window's width (below 768), so a small desktop window has it too.

## Where sokkel-gpui differs today

As of 2416157: built.
