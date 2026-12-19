# Component section

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

One component of the thing an inspector shows, such as a light or an audio source: a header with a chevron that folds the body, an optional box that turns the component on and off, the component's icon and title, and its more menu, over the component's rows. A press anywhere on the header folds it, save on the box and the menu. While the component is off its title is muted and its body dimmed, still there to edit. sokkel-ui's ComponentSection, beside InspectorSection, which stays a plain titled section. The structured spec is [`component-section.json`](component-section.json).

Sources: sokkel-ui `packages/core/src/components/Inspector.tsx`, `packages/core/src/components/Inspector.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| header | One row density.control tall on panel-ground, 4 in at each side and 6 between its pieces; a press on it, outside the box and the menu, folds the body. |
| chevron | The fold button, 20 square, corners radius-sm: a chevron 14 in muted-foreground pointing right while folded and down while open, turning over motion-fast. Named by the title; it says whether the body is shown (aria-expanded). |
| box | With enabled or defaultEnabled: [parts/checkbox-field](checkbox-field.md)'s box, bare, named words.enabled, ticked while the component is on. |
| icon | The component's icon, 14, in muted-foreground. |
| title | The component's name on one line in text.xs at 500, cut with an ellipsis; foreground while on, muted-foreground while off. |
| menu | With menu: a ghost icon button square at xs with a horizontal ellipsis, named words.menu, that opens parts/dropdown-menu with the menu's entries (a label with its icon, destructive in the critical tone, disabled shut) and its separators, aligned to its end, 192 wide. |
| body | The component's rows under the header, 8 in at the sides, 6 over and 8 under, 4 apart; at disabled-opacity while the component is off. Hidden while folded. |
| section | The whole: the header over the body, a border rule under it. |

## Options

- `title`: The component's name.
- `icon`: The component's icon, before its title.
- `open`: Whether the body shows, held from outside with onOpenChange.
- `defaultOpen`, default `true`: Whether the body shows at the start when open is not given.
- `onOpenChange`: Hears every fold and unfold, from the chevron or a press on the header.
- `enabled`: Whether the component is on, held from outside with onEnabledChange; given, the header draws the box.
- `defaultEnabled`: Whether the component is on at the start when enabled is not given; given, the header draws the box.
- `onEnabledChange`: Hears the box turning the component on or off.
- `menu`: What the header's more button offers, as a tree row's actions do: { id, label, icon?, destructive?, disabled?, onSelect } or { id, separator }.

## Sizes

- header: height `density.control`, padX `4`, gap `6`.
- chevron: width `20`, height `20`, icon `14`, radius `radius-sm`.
- icon: icon `14`.
- body: padX `8`, padY `6`, gap `4`. 6 over and 8 under.

## States

- rest: Open and on: the header over the rows.
- folded: Only the header shows; the chevron points right.
- off: The component turned off: the title muted and the body at disabled-opacity.
- focus: Keyboard focus on the chevron: the focus outline around it.

## Paints

- header at rest: ground `panel-ground`.
- chevron at rest: ink `muted-foreground`.
- chevron at focus: ring `ring` focus-ring-width wide.
- icon at rest: ink `muted-foreground`.
- title at rest: ink `foreground`, text `text.xs`, weight `500`.
- title at off: ink `muted-foreground`.
- section at rest: rule `border`. 1 wide under the body, or under the header while folded.

## Keyboard

- Click (on the header): Folds or unfolds the body, unless the press is on the box or the menu.
- Enter, Space (the chevron has focus): Folds or unfolds the body.
- Space (the box has focus): Turns the component on or off.

## Words

- `menu` (`componentSection.menu`): "More actions"
- `enabled` (`componentSection.enabled`): "Enabled"

## In cells

The header is one row on its ground, a column in at each side: the chevron (`chevron-right` folded,
`chevron-down` open), the box (`checkbox-on` in `primary`, `checkbox-off` in `muted-foreground`), the
icon, the title, and the more menu (`ellipsis`) at the end. The body's rows are a column in at each
side with no row between them, and a `rule` row under the body, or under the header while folded.
Off draws the title in its off ink and the body's inks in `faint`, as a cell has no opacity
(proposal c45).

## Where each renderer stands

- sokkel-egui, as of 9bd58c9: built. ComponentSection draws the header with its fold, the chevron turning from right to down over motion-fast, the enabled box, the icon, the title and the more-actions menu, the body faded while the component is off, and the rule under it.
- sokkel-tui, as of fb4d3f3: built. ComponentSection: chevron, enabled box, icon, title, more menu,
  folding, body and rule, off state dimmed to faint.