# Component section

One component of the thing that an inspector shows, such as a light or an audio source. A header is over the component's rows. The header has a chevron that folds the body, and an optional box that turns the component on and off. It also has the component's icon and title, and its more menu.

A press anywhere on the header folds the body, except a press on the box or the menu. While the component is off, its title is muted and its body is dimmed, but a user can still edit it. This is sokkel-ui's ComponentSection. It is beside InspectorSection, which stays a plain section with a title. The structured spec is [`component-section.json`](component-section.json).

Sources: sokkel-ui `packages/core/src/components/Inspector.tsx`, `packages/core/src/components/Inspector.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| header | One row density.control tall on panel-ground, 4 in at each side and 6 between its pieces. A press on it, outside the box and the menu, folds the body. |
| chevron | The fold button, 20 square, with corners radius-sm. Its chevron is 14 in muted-foreground. It points right while folded and down while open, and turns over motion-fast. The button is named by the title, and a screen reader reads whether the body is shown (aria-expanded). |
| box | With enabled or defaultEnabled: [parts/checkbox-field](checkbox-field.md)'s box, bare, named words.enabled. It is ticked while the component is on. |
| icon | The component's icon, 14, in muted-foreground. |
| title | The component's name on one line in text.xs at 450, cut with an ellipsis. It is in foreground while on and muted-foreground while off. |
| menu | With menu: a ghost icon button, square at xs, with a horizontal ellipsis, named words.menu. It opens parts/dropdown-menu, aligned to its end, 192 wide. The dropdown menu has the menu's entries and its separators. An entry is a label with its icon, destructive in the critical tone. A user cannot pick a disabled one. |
| body | The component's rows under the header, 8 in at the sides, 6 over and 8 under, 4 apart. It is at disabled-opacity while the component is off. It is hidden while folded. |
| section | The whole: the header over the body, with a border rule under it. |

## Options

- `title`: The component's name.
- `icon`: The component's icon, before its title.
- `open`: Whether the body shows, kept by the app with onOpenChange.
- `defaultOpen`, default `true`: Whether the body shows at the start, when open is not given.
- `onOpenChange`: Tells the app each time the body folds or unfolds, from the chevron or a press on the header.
- `enabled`: Whether the component is on, kept by the app with onEnabledChange. When it is given, the header draws the box.
- `defaultEnabled`: Whether the component is on at the start, when enabled is not given. When it is given, the header draws the box.
- `onEnabledChange`: Tells the app when the box turns the component on or off.
- `menu`: The entries of the header's more button, in the same form as a tree row's actions: { id, label, icon?, destructive?, disabled?, onSelect } or { id, separator }.

## Sizes

- header: height `density.control`, padX `4`, gap `6`.
- chevron: width `20`, height `20`, icon `14`, radius `radius-sm`.
- icon: icon `14`.
- body: padX `8`, padY `6`, gap `4`. 6 over and 8 under.

## States

- rest: Open and on: the header over the rows.
- folded: Only the header shows, and the chevron points right.
- off: The component is off: the title is muted and the body is at disabled-opacity.
- focus: Keyboard focus on the chevron: the focus outline around it.

## Paints

- header at rest: ground `panel-ground`.
- chevron at rest: ink `muted-foreground`.
- chevron at focus: ring `ring` focus-ring-width wide.
- icon at rest: ink `muted-foreground`.
- title at rest: ink `foreground`, text `text.xs`, weight `450`.
- title at off: ink `muted-foreground`.
- section at rest: rule `border`. 1 wide under the body, or under the header while folded.

## Keyboard

- Click (on the header): Folds or unfolds the body, except when the press is on the box or the menu.
- Enter, Space (the chevron has focus): Folds or unfolds the body.
- Space (the box has focus): Turns the component on or off.

## Words

- `menu` (`componentSection.menu`): "More actions"
- `enabled` (`componentSection.enabled`): "Enabled"

## In cells

The header is one row on its ground, a column in at each side. It has the chevron (`chevron-right`
folded, `chevron-down` open), the box (`checkbox-on` in `primary`, `checkbox-off` in `muted-foreground`),
the icon and the title. The more menu (`ellipsis`) is at the end. The body's rows are a column in at each
side, with no row between them. A `rule` row is under the body, or under the header while folded. When
off, the title is in its off ink and the body's inks are in `faint`, because a cell has no opacity
(proposal c45).

## Where each renderer stands

- sokkel-egui, as of 9bd58c9: built. ComponentSection draws the header with its fold. The chevron turns from right to down over motion-fast. It also draws the enabled box, the icon, the title, the more-actions menu and the rule under the section. The body is faded while the component is off.
- sokkel-tui, as of e996bdf: built. ComponentSection has the chevron, enabled box, icon, title, more
  menu, fold, body and rule. The off state is dimmed to faint.
- sokkel-gpui, as of e224d77: built.
