# Dropdown menu

A menu of actions that opens from a trigger. Its rows are as tall as a control, and each has an icon, a
label and the keys that do the same. It can have:

- groups under labels, and separators
- check and radio rows, with their marks in a gutter at the start
- rows that open a submenu beside them
- destructive rows in the destructive ink.

The menu is as wide as its widest row. On a phone, every row is a finger tall. The arrows stop at the
first and last rows. The structured spec is [`dropdown-menu.json`](dropdown-menu.json).

Sources: sokkel-ui `packages/core/src/components/ui/dropdown-menu.tsx` (`DropdownMenu`,
`DropdownMenuTrigger`, `DropdownMenuContent`, `DropdownMenuItem` with `variant` and `inset`,
`DropdownMenuCheckboxItem`, `DropdownMenuRadioGroup`, `DropdownMenuRadioItem`, `DropdownMenuLabel`,
`DropdownMenuSeparator`, `DropdownMenuShortcut`, `DropdownMenuSub`, `DropdownMenuSubTrigger`,
`DropdownMenuSubContent`, `GUTTER`, `ROW_HEIGHT`), `ui/deferred-menu.tsx`, `ui/deferred-menu.shared.ts`
and `ui/menu-engine.ts` (Base UI's menu, fetched after the page is drawn, and the trigger's stand-in
until then), `ui/deferred.tsx` and `ui/deferred.shared.ts` (the fetching and the stand-in's handover,
which the menus share with the popover),
`lib/popup.ts` (`POPUP`, the look of every popup), `lib/finger.ts` and `lib/focus.ts`. sokkel-egui: `crates/core/src/widgets/menu.rs`
(`DropdownMenu`, `MenuItem`, `action_row`).

## Anatomy

| Piece | What it is |
|---|---|
| trigger | The control that opens the menu, most often a button or an icon button. Below 768, it has a finger's hit area, centered, and the menu is placed by the trigger as drawn. The hit area is the trigger's own. The part that draws the trigger gives it (parts/button), and the menu does not add it (sokkel-egui's proposal f46). In immediate mode, the menu comes after the trigger is sensed. There, a trigger that the app draws itself takes a hit area as the library's own triggers do (decision 15) |
| popup | The box under the trigger, 4 away, its start level with the trigger's; padded 4, in every popup's look. It is as wide as its widest row, at least the trigger and 128, at most the window less 32. It scrolls when it is taller than the room |
| item | An action: its icon, its label, and the keys that do the same at its end |
| check item | A check row or a radio row. While it is on, its check is in the gutter, 6 from its start |
| gutter | While the menu has a check or radio row, every other row, label and submenu row moves in 28. Thus all words start at one edge |
| label | A group's name, small and muted |
| separator | A rule between groups, the menu's full width |
| shortcut | The keys at a row's end, small, tracked wide, muted |
| submenu row | It has a chevron at its end, and the wash of a highlighted row while its submenu is open |
| submenu | A popup at its row's end, its first row level with it, in the menu's own look, at least 96 wide |

## Options

- `open` (off by default): the menu is open from the start, as a story shows it.
- `align` (`start` by default, `center`, `end`) and `side` (`bottom` by default). If there is no room, the
  menu moves to the other side.
- The rows: actions with `variant` (`default` or `destructive`), `disabled` and `inset`; labels;
  separators; check rows; radio groups; submenus.
- Context made explicit (rule 2): `inGutter`, which says that the menu has a check or radio row
  (`has-[[role=menuitemcheckbox],[role=menuitemradio]]` on the popup). It moves every other row
  in 28.

## Sizes

The rows follow the density.

| | Value |
|---|---|
| popup | 4 all round, `radius-surface` |
| item, submenu row | `density.control` tall on one line (32 / 28): 6 across, 2 down around a 22 line; icons 16, 6 before the label; `text.body`; `radius-md`; a finger tall below 768 |
| check item | 28 at its start (the gutter), 6 at its end, its check 16 at 6 from the start; otherwise as an item |
| label | 6 across, 4 down; `text.badge` |
| separator | 1, 4 above and below, across the popup's pad |
| shortcut | `text.help`, tracked 0.1em |
| trigger | a `spacing-finger` hit area below 768 |

## States and tokens

| State | Paint |
|---|---|
| rest | popup: every popup's look, `popover`, `popover-foreground`, `radius-surface`, a 1px `border-strong` edge, `elevation-pop` under it. A submenu has the same. rows: the menu's ink, their icons too. label and shortcut: `muted-foreground` |
| highlighted | row: `accent` ground, `accent-foreground` ink, its icon and keys too |
| destructive | ink `destructive`, its icon too; highlighted, ground `destructive/10` (`destructive/20` in dark) |
| checked | the check shows |
| subOpen | the submenu row has the wash of a highlighted row |
| disabled | the row at 0.5 |

## Keyboard

- Tab reaches the trigger. On the trigger, ArrowDown, ArrowUp, Enter and Space open the menu with its
  first row highlighted (its last on ArrowUp).
- In the menu: ArrowDown and ArrowUp move the highlight. They stop at the first and the last row, as in
  every list of choices. Home and End go to those rows. A character moves to the next row whose label
  starts with it.
- Enter or Space acts on the highlighted row. An action closes the menu. A check row toggles and a
  radio row is selected, and the menu stays open. A submenu row opens its submenu. ArrowRight opens
  a submenu and ArrowLeft closes it.
- Escape closes the menu, and focus goes back to the trigger.

## Words

None of its own. The app gives the label of every row, the keys that a shortcut shows, the labels of the
groups and the name of the trigger.

## Renderer-specific

- **sokkel-ui:** This is Base UI's Menu, which is fetched after the page is drawn. Until it arrives, the
  trigger is a stand-in that looks and reads the same.
  - A press or an arrow on the stand-in opens the menu when the menu arrives.
  - The menu is a portal. A submenu also opens when the pointer rests on its row. The menu and its
    submenus stop at their ends (Base UI's `loopFocus` off).
  - Focus goes back to the trigger only after a keyboard close. The trigger takes the finger hit area
    unless its `render` element places itself.
  - `AccountMenu` and `NavBar` draw their menus with Base UI's menu at once, in the same popup look
    (`lib/popup`), rows and highlight.
- **sokkel-egui:** `DropdownMenu::new(&items).show(&trigger)` returns the index of the pressed row.
  - `MenuItem` is an action, a label or a separator. `end()` lines up the menu's end with the trigger's.
    `tint`, `hint`, `id` and `keywords` are for the palette and the board.
  - The menu is shown for a trigger that is already sensed, and cannot make the trigger wider. Thus
    every trigger that the library draws takes a finger-sized area itself. These are `Button`,
    `IconButton`, and `finger_hit` for the triggers that its parts draw by hand. An app's own trigger
    uses `finger_hit` too.
  - The popup is placed by the trigger's drawn rect (proposal f46, decision 15).

## In cells

The cells of dropdown-menu.json give the popup, its rows, the gutter, labels, separators and submenus
(proposal c3). A disabled row can say why, as the disabled row action of parts/table does. Its reason is
on a row under its label, moved in to the label, in the help role in `muted-foreground`. The two rows
are one item (proposal c57).

## Where sokkel-egui differs today

As of 8bca380, built. These are drawn:

- Action rows as tall as a control (a finger on a phone), 6 in, with icon and label. The icon is in the
  row's ink. At the end are the keys, tracked 0.1em, or a hint.
- Labels, separators, and destructive and disabled rows (destructive/20 under a destructive row in the
  dark), the accent highlight and the popup look.
- Start, center or end alignment, and side (MenuSide: top, bottom, left, right, inline-start,
  inline-end).
- The width of the widest row (at least the trigger and 128, at most the window less 32; width sets a
  minimum). The menu scrolls when it is taller than the room on its side.
- Check rows (MenuItem::check) and radio rows (MenuItem::checked), which leave the menu open unless
  close_on_click sets otherwise. While the menu has one, every row, label and submenu row is past the 28
  gutter.
- inset on an action or a submenu row.
- Submenus at the row's end, with the selected value before the chevron (MenuItem::submenu).

ArrowDown, ArrowUp, Enter and Space on the trigger open the menu on its first (last) row. The arrows
stop at the ends. Home, End and typing move among the rows. ArrowRight and ArrowLeft go into and out of a
submenu. Escape gives the focus back to the trigger. Each row is one focus stop on egui's own menu focus
(proposal f45).

The trigger's finger hit area belongs to the trigger. Every trigger that the library draws takes one on a
phone (its buttons, and `finger_hit` for the triggers that its parts draw by hand). The menu is placed by
the trigger as drawn (proposal f46, decision 15).

A label can be inset on its own (MenuItem::label(..).inset(true), MenuItem::InsetLabel). It moves in 28,
as the gutter does (story Primitives/Menus/Dropdown menu/Inset).

## Where sokkel-tui differs today

As of f137bfe, built: Radio rows by status-dot, inset rows and labels, align, scrolling past the
window. It has one level of submenu, which the pointer opens too (c14). side is not read: as its cells
note says, a menu opens under its trigger, else over it.
