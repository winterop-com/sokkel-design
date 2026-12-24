# Dashboard arrange

A dashboard whose panels the reader arranges, and its edit mode. While arranging, every panel
stands in a dashed outline, and its head holds the arranged grid's tools (parts/dashboard-panel's
anatomy and paints): a grip, configure where the app gives it, a menu of widths and remove. A
dragged panel fades in its place under a card of its name, and a line at a panel's side shows where
it lands. A palette of widgets above the grid adds a panel, and a dashed place after the last panel
takes a drop at the end. Every change comes back as the layout, an order of `{ id, span }` to keep.
Edit mode holds the changes in a draft behind the page's Edit button. The structured spec is
[`dashboard-arrange.json`](dashboard-arrange.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/DashboardArrange.tsx`
(`DashboardArrange`, `DashboardLayoutItem`, `DashboardWidget`, `PaletteChip`, `ArrangedPanel`,
`PanelPreview`), `DashboardArrange.shared.ts` (`DASHBOARD_ARRANGE_WORDS`, `arrangedIndex`),
`DashboardEdit.tsx` (`useDashboardEdit`, `DashboardEditActions`), `panel-tools.tsx`,
`DragDrop.tsx`, `DragSource.tsx` (`DragGrip`).

## Anatomy

| Piece | What it is |
|---|---|
| arrange | The palette over the grid (parts/dashboard-grid), 12 apart |
| palette | A wrapping row of widgets, 8 apart, named `words.palette` |
| widget | A chip 32 tall, 10 across, its icon (16, `muted-foreground`) 6 before its label in `text.sm`, `border-strong` on `card`, `radius-control`; titled `words.add` |
| place | A panel's place by its span (third by default); while arranging a dashed 1px outline in `border-strong` 2 out at `radius-surface`; dragged, at 40 percent |
| tools | In the head after the panel's own tools, 2 apart: grip, configure, size, remove |
| tool | An icon button `density.control-xs` square, its icon 12, `radius-control` at most 10 |
| size menu | parts/dropdown-menu at the tool's end: the spans offered as radio items, `words.spans.*` |
| aim | A 2 wide `primary` line, round ends, 6 outside the start or end of the panel it lands beside |
| end | While arranging with a palette: across the grid, at least 56 tall, a dashed `border-strong` edge at `radius-surface`, a plus 6 before `words.end` in `text.sm` and `muted-foreground`; aimed, `primary` on `primary/5` in `foreground` |
| preview | The dragged panel's card: its name in `text.sm` at 450, 12 across and 10 down, at least 40 tall, `border-strong` on `card` at `radius-surface`, `elevation-pop` |
| announcement | `words.moved` to a screen reader after a keyboard move |
| edit actions | Edit (outline, pencil); while editing Reset (ghost; shut with `words.isDefault` while the layout is the default), Cancel (outline), Done (default, check); sm, or md |

## Options

`layout`, `onLayoutChange`, `renderPanel`, `label`, `arranging` (true by default), `palette`,
`onAdd`, `spans` (every width by default; false for none), `removable` (true), `onConfigure` (with
`configurable`), `dense`, `words`. Edit mode: `useDashboardEdit` (`layout`, `defaultLayout`,
`onSave`, which may answer a promise, and `same`) and `DashboardEditActions` (`edit`, `size` sm or
md, `children` before Edit and `primary` after it, both hidden while editing, `words`).

## States and tokens

| State | Paint |
|---|---|
| rest | not arranging: a plain grid |
| arranging | each place outlined, dashed, in `border-strong`; the tools in the heads; the palette and the end |
| hover | a widget on `hover` |
| focus (keyboard) | a widget: the focus outline in `ring`, `focus-ring-width`, `focus-ring-offset` off |
| dragging | the carried panel's place at 0.4, the preview following |
| aimed | the line beside a panel, or the end in `primary` on `primary/5` |
| editing | Reset, Cancel and Done in place of Edit |
| isDefault | Reset shut, its reason `words.isDefault` |

## Keyboard

- Tab reaches the palette's widgets, then each head's tools.
- On a grip, the arrows move the panel a place (Left and Up earlier, Right and Down later), focus
  staying on it and `words.moved` said; Enter or Space picks it up to carry by the arrows, and puts
  it down; Escape puts back what is carried.
- On a widget, Enter adds a panel at the end, and Space picks it up to carry onto the grid.
- On the size tool, Enter, Space or ArrowDown opens the size menu.

## In cells

The arranged tools in a panel's head are read in parts/dashboard-panel's cells note (C35). The
palette, the end and the outline have no cells reading yet; they wait for sokkel-tui's proposal.

## Words

`move` Move {panel}, `size` Size of {panel}, `remove` Remove {panel}, `configure` Configure
{panel}, `spans.*` Sixth, Quarter, Third, Half, Two thirds, Full width, `palette` Widgets, `add`
Add {widget}, `end` Drop here to add at the end, `moved` {panel} moved to {place} of {count};
`edit` Edit, `done` Done, `cancel` Cancel, `reset` Reset, `isDefault` The dashboard is as it
comes. Message ids `dashboardArrange.*` and `dashboardEdit.*`.

## Where sokkel-egui differs today

Built as of ed5558c: the keyboard pick-up on a grip and a widget, and the move said. See
`renderers` in [`dashboard-arrange.json`](dashboard-arrange.json).

## Where sokkel-tui differs today

Partial as of 86b0984; see `renderers` and `drift` in
[`dashboard-arrange.json`](dashboard-arrange.json). Left:

- **The Edit and Reset icons:** words only, as glyphs.json has no pencil and no rotate-ccw.
- **The drag's preview:** a pointer drag moves the panel live, with none.

## Where sokkel-gpui differs today

As of 07075b4: partial.

- The drag preview: a card of the panel's name follows the pointer, not of its size.
- A move said: gpui has no live region: the words stand on an element of the status role, which a
  screen reader does not say by itself.
