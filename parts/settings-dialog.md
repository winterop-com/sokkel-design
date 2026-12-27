# Settings dialog

An app's preferences as one large dialog over the page that it was opened from, on its own route
(principle 9). It has:

- a head with the title and a close
- the sections in a column under their group titles, with a search over every setting at the top
- the shown section's rows beside the column, which scroll on their own
- a footer with Reset to defaults for the shown section, a note that changes are kept as they are made,
  and Done.

Below 768, the dialog fills the screen, and the column is a list of sections to go into, at the dialog's
own line. It has the box and the footer of [`parts/dialog`](dialog.md), and its reset asks through a
ConfirmDialog. The structured spec is [`settings-dialog.json`](settings-dialog.json).

Sources: sokkel-ui `packages/core/src/components/SettingsDialog.tsx` (`SettingsDialog`,
`SETTINGS_DIALOG_WORDS`, `phoneStart`, `resetScope`), `settings-parts.tsx` (`SettingsGroup`,
`SettingsSection` with `reset`, `Setting`, `SETTINGS_WORDS`, `filterSettings`, `shownSettings`,
`SettingsNavList`, `SettingRows`, `SettingsReset`), `SettingRow.tsx` (`SettingRow`,
`SettingRowLayout`), `SearchField.tsx`, `DialogShell.tsx` (`NESTED`, `ConfirmDialog`),
`ui/dialog.tsx`, and the route, `hooks/use-overlay-route.ts`. sokkel-egui:
`crates/core/src/widgets/settings.rs` (`SettingsDialog`, `SettingsSection`, `SettingsWords`,
`SettingsOutcome`, `setting_row`, `setting_row_found_by`).

## Anatomy

| Piece | What it is |
|---|---|
| box | parts/dialog's box with no padding: 896 by 704, at most the window less 32 across and 64 down |
| head | 48 tall with a rule along its foot: the title, and the close at its end. On a phone in a section, Back is before the title |
| column | 224 wide with a rule at its end. It scrolls on its own: the search, then each group under its title, 16 apart |
| search | Over every setting. It narrows the column to the sections with a match, and the pane to the matching rows |
| group title | Small and muted over its sections; a group can have none |
| entry | A section: its icon and label, cut short. The shown one is marked. On a phone, it is a finger tall with a chevron, and none is marked |
| pane | The shown section, which scrolls on its own: its heading, its lead, its rows, its foot. When nothing is left, it shows "No setting matches the search." |
| row | One setting: its title, and what it does under the title. Its control is at the end while the row is 512 wide, else under its words. A note is under both. The rows have rules between them |
| part | Optional: a title of its own over more rows of the section, after the section's own rows. The title is a heading one level below the section's |
| footer | parts/dialog's band: Reset to defaults, the note, Done |
| reset | Reset to defaults, ghost. It asks once more before it resets the shown section (or every setting with `resetScope="all"`). It is not shown while the shown section has `reset: false` |
| saved | The note: "Changes are saved as you make them", or the app's own. A screen reader reads it as a status |
| done | Done, default; it closes the dialog |

**The search** keeps a setting that has every typed word in its title, its description, its keywords, or
its part's title, or its section's label or heading. Thus a search for a section's name keeps the whole
section, and a search for a part's title keeps the whole part. A part, section or group that is left
empty is dropped, with its title. When the chosen section has no match, the first section left is
shown.

## Options

- `groups`: `[{ id, title?, sections: [{ id, label, icon?, heading?, lead?, foot?, settings, parts?, reset? }]
  }]`, each part `{ id, title, settings }`, each setting `{ id, title, description?, note?, control, layout?, keywords? }`. This is data, the
  same on every target. A setting's words are data beside its control. Thus a renderer can take them as
  data and find the rows that a search keeps without drawing them (sokkel-egui's proposal f6).
- `active` (the shown section), `search`, `phoneStart` (`list` by default, or `section`), `footer`
  (the app's note), `onReset` with `resetScope` (`section` by default, or `all`).
- A section's `reset: false` (`sectionReset` in the JSON) leaves out Reset to defaults while the section
  is shown.
- A section's `parts` divide a long list, such as the plugins of the user and the built-in plugins. A
  section can have parts and no settings of its own. A part without settings is not drawn.
- A setting's `layout`: `auto` (default; at the end while the row is 512 wide, else below),
  `trailing` or `below`.

## Sizes

| | Value |
|---|---|
| box | 896 by 704, `radius-surface` |
| head | 48, padded 16 across (8 at its start on a phone), with 4 between its pieces. The title is `text.detail-title`. The close is `density.control-sm` square, and a finger square below 768 |
| column | 224 (the whole width on a phone), padded 12, 16 between the search and each group |
| group title | 8 across, 4 under it, `text.badge` |
| entry | 8 across, 6 down; 10 between the icon (16) and the label; `radius-md`; `text.body`; 2 apart. It is 34 tall from 768. Below 768, where the column is a list, it is a finger tall |
| pane | 32 across (16 on a phone) and 20 down; the heading `text.detail-title`, 4 under it |
| part title | `text.badge`, 16 over it (8 where it is the first content under the heading or the lead) |
| row | 16 down, with 32 between the words and a trailing control. The title is `text.action`, and the description is `text.body` 2 under it. A control below its words is 12 under them. The note is 8 under, padded 10 by 6, `radius-control`, `text.help` |
| footer | parts/dialog's: 16 all round, 8 between its pieces, 65 tall at regular; the note `text.help` |

## States and tokens

| State | Paint |
|---|---|
| rest | box: parts/dialog's (`popover`, a 1px `border-strong` edge, `elevation-dialog` under it; below 768 a sheet with neither). head and column: `border` rules, no ground of their own. group title: `muted-foreground`, `text.badge`. entry: `muted-foreground`, `radius-md`. lead, description and part title: `muted-foreground`. note: `muted` ground, `muted-foreground`. rows: a `border` rule between each two. footer: `muted/50` under a `border` rule. saved: `muted-foreground`, `text.help` |
| hover | entry: `hover` ground, `foreground` ink |
| focus (keyboard) | entry: a 2px `ring` outline |
| shown | entry: `secondary` ground, `foreground`, `text.action` |
| searching | the column and the pane are narrowed, as above |
| noReset | no Reset to defaults in the footer |
| confirming | a ConfirmDialog over it ("Reset General to its defaults?", "Every setting in General goes back to its default.", a destructive Reset and Cancel). The settings dialog under it has the nested shade |
| phoneList | below 768: the column fills the screen. The entries are a finger tall with a `faint` chevron, in the box's ink, and none is marked. A section's reset is left out |
| phoneSection | below 768: the pane fills the screen, with Back in the head |

## Keyboard

- Tab moves from the search through the entries, the pane and the footer, and stays inside the dialog.
- Enter or Space on an entry shows that section (on a phone, goes into it).
- Escape closes the dialog: on `#/settings`, it goes back to the page that the dialog was opened from.

## Words

`SETTINGS_DIALOG_WORDS`: `title` "Settings", `search` "Search", `searchLabel` "Search the
settings", `clear` "Clear the search", `noMatch` "No setting matches the search.", `saved` "Changes
are saved as you make them", `done` "Done", `reset` "Reset to defaults", `resetSection` "Reset
{section} to its defaults?", `resetSectionDetail` "Every setting in {section} goes back to its
default.", `resetAll` "Reset every setting to its default?", `resetAllDetail` "Every setting in every
section goes back to its default.", `resetConfirm` "Reset", `cancel` "Cancel", `close` "Close",
`back` "Back". The app gives every group's, section's and setting's words and its own footer note.

## The route

`#/settings` draws the dialog over the page that it was opened from. Back, Done, the close or Escape goes
back there. The shell owns the route (`patterns/shell`), and in sokkel-ui `useOverlayRoute` draws it. A
renderer without routes (a native window, a terminal) keeps the dialog as open state over the page. Its
own back stack goes back to that page (principle 9, sokkel-egui's proposal f49).

## Renderer-specific

- **sokkel-ui:** The app keeps `open`, `active` and `search`.
  - From 768, the search gets the focus when the dialog opens. On a phone, the view in sight gets it, so
    no keyboard comes up.
  - The pane is keyed by the shown section, so a new section starts at its top.
  - A row's `auto` layout is a container query (`@lg`, 32rem).
  - On a phone, the footer pads its foot by the home indicator's inset. The sheet below 768 is
    parts/dialog's (`SHEET`).
  - `SettingsNavList` also draws the sections beside a settings page on the rail's ground; that page is
    not this part.
- **sokkel-egui:** `SettingsDialog::new(id, sections, &mut active).show(ctx, rows)` returns
  `SettingsOutcome { close, reset }`.
  - Its options are `phone_start`, `reset_scope` and `search` (the app's own).
  - `rows` draws a section with `setting_row` or `setting_row_found_by`.
  - If the app does not keep the search, the dialog keeps it and clears it when it closes.
  - A section's rows are the app's code. While the search has words, the dialog must learn which sections
    match. Thus it calls each section's rows once more, unseen, and counts the rows that the search keeps
    (proposal f6).
  - `theme_settings` draws the appearance rows that every app shares.

## Where sokkel-ui differs today

As of a906774: partial. It does not draw the parts of a section.

## Where sokkel-egui differs today

As of 9b53aef, partial. It does not draw the parts of a section. It draws the 896 by 704 box, limited to the window. The head has its close (and
Back) at density.control-sm, a finger on a phone. The column has the search, group titles and entries (a
focus ring, and the foreground under the pointer). The pane has headings, a section's lead and foot, and
rows (trailing from 512, else below; notes; rules between). It also draws the footer, and the phone list
and section with Back (phone_start).

The search narrows the column to the sections with a match and the pane to the shown section's matching
rows. The dialog or the app keeps the search (proposal f6). Reset to defaults asks through a ConfirmDialog
over a nested shade, for the shown section or every setting (reset_scope). It has every word that the spec
names. Settings is open state that the app keeps, not a route, and going back is the app's back stack
(proposal f49).

## Where sokkel-tui differs today

As of 86b0984: partial. It does not draw the parts of a section.

## Where sokkel-gpui differs today

As of 0d6643c: partial. It does not draw the parts of a section.

- The app's state gives the section that is open; there is no route.
