# Settings page

The settings of an app, which fill the room that they are given, such as a window of their own. It has
[`parts/settings-dialog`](settings-dialog.md)'s sections, search, rows and reset, without a box and
without a backdrop. In a small window, a dialog that fills the window is a box in a box, and it dims an
area where there is nothing. The app gives the same groups to the page and to the dialog. The structured
spec is [`settings-page.json`](settings-page.json).

Only a program on the desktop has a window of its own: sokkel-gpui's apps, and sokkel-ui's apps in a
desktop shell.

## Anatomy

| Piece | What it is |
|---|---|
| head | Optional: 48 tall under a rule, the title in it. It moves the window and makes room for the window's own buttons |
| column | The search over the sections under their group titles, 224 wide, as the dialog's |
| pane | The shown section's heading, lead, rows and foot. It scrolls on its own |
| card | A section's rows on one quiet card, with rules between them inside it. Each part has a card of its own, 8 under its title |
| row | A dense setting: title, description and error at the start, the control in the middle of the row's height at the end |
| footer | Reset to defaults for the shown section, the note, and Done where the app gives it |

## Options

- `groups`: the sections under their group titles, in the form that parts/settings-dialog takes. Each
  setting can have an `error`: the thing that blocks it, under its words.
- `active` (the id of the shown section) and `search` (the text in the search).
- `phoneStart` (`list` by default, or `section`): the view that a phone opens on.
- `rows`: `card` (the default) is dense rows in a card. `ruled` is the rows of the dialog, 16 from their
  rules, on the page itself.
- `head` (off by default): a head with the title over the page, for a window of its own.
- `footer`: the note of the foot. It replaces `words.saved`.
- `footError`: in the place of the note of the foot, in `critical-ink`. It says that the app could not keep
  the settings.
- `onReset`: adds Reset to defaults. The page asks for confirmation. Then the function gets the id of the
  shown section, or nothing when `resetScope` is `all`.
- `resetScope` (`section` by default, or `all`): what Reset to defaults resets. With `all`, the button also
  shows on the list of a phone.
- `sectionReset` (on by default): `false` hides Reset to defaults while the section is shown. It is for a
  section with nothing to reset.
- `keywords`: more words by which the search finds a setting. They are never drawn.
- `onDone`: adds Done at the end of the foot. It closes the window that the page fills.

## Dense rows

The dialog's rows are 16 from their rules at every density, and their descriptions are at body size.
**The page's rows follow the density**: a row with only a title is as tall as `density.row` (40 at
regular, 34 at compact). The description is `text.help`. This is an option, not a new default. The
dialog's rows stay as they are, and `rows: ruled` gives the page the dialog's rows.

A setting, a dense row and the card can each be drawn alone. Thus the thing that makes settings for a
dialog (a theme picker) can be on any page.

A setting can have an **error**: the thing that blocks the setting, in `critical-ink` under its words. The
foot has an error too, in the place of its note, for settings that the app could not keep.

## Narrow

Under 560 of its own width, the page shows the list of sections or one section, with Back in the
head. This depends on the width of the page and not on the width of the window. A small window is not a
phone: targets are a finger tall only where the window is a phone's.

## States and tokens

| State | Paint |
|---|---|
| rest | the page on `background`; head and foot with `border` rules, the foot without a ground of its own; the card `card` with a `border` edge, `radius-surface`; descriptions and the note `muted-foreground`, errors `critical-ink`, all `text.help` |
| confirming | the dialog's ConfirmDialog, over the window |
| narrowList, narrowSection | the list as the dialog's on a phone; a section with Back in the head |

The column, its entries and the pane use parts/settings-dialog's paints.

## Keyboard

Tab moves from the search through the entries, the pane and the foot. Escape clears the search. If the
search is empty, the key is the app's, to close the window.

## Where sokkel-ui differs today

As of a906774: partial. It does not draw the parts of a section. It is `SettingsPage`, with `SettingCard` and `SettingRow`'s `dense` and `error`. The
finger's height depends on the window's width (below 768), so a small desktop window has it too.

## Where sokkel-gpui differs today

As of 0d6643c: partial. It does not draw the parts of a section.
