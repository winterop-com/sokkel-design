# Dashboard arrange

A dashboard whose panels the reader arranges, and its edit mode. While the reader arranges, every panel
is in a dashed outline. Its head has the tools of the arranged grid (parts/dashboard-panel's anatomy and
paints). They are a grip, configure where the app gives it, a menu of widths, and remove. A dragged panel fades in
its place, and a card with its name follows the pointer. A line at a panel's side shows where the dragged
panel lands.

A palette of widgets above the grid adds a panel. A dashed place after the last panel takes a drop at the
end. After every change, the part gives the app the layout, an order of `{ id, span }` to keep. Edit mode
keeps the changes in a draft behind the page's Edit button. The structured spec is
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
| palette | A row of widgets that wraps, 8 apart, named `words.palette` |
| widget | A chip 32 tall, 10 across, its icon (16, `muted-foreground`) 6 before its label in `text.sm`, `border-strong` on `card`, `radius-control`; its title is `words.add` |
| place | A panel's place by its span (third by default). While the reader arranges, it has a dashed 1px outline in `border-strong`, 2 out at `radius-surface`. While the panel is dragged, it is at 40 percent |
| tools | In the head after the panel's own tools, 2 apart: grip, configure, size, remove |
| tool | An icon button `density.control-xs` square, its icon 12, `radius-control` at most 10 |
| size menu | parts/dropdown-menu at the tool's end: the available spans as radio items, `words.spans.*` |
| aim | A 2 wide `primary` line, round ends, 6 outside the start or end of the panel that the dragged panel lands beside |
| end | While the reader arranges with a palette: across the grid, at least 56 tall, with a dashed `border-strong` edge at `radius-surface`. It has a plus 6 before `words.end` in `text.sm` and `muted-foreground`. When a drag aims at it, it is `primary` on `primary/5` in `foreground` |
| preview | The dragged panel's card: its name in `text.sm` at 450, 12 across and 10 down, at least 40 tall, `border-strong` on `card` at `radius-surface`, `elevation-pop` |
| announcement | A screen reader reads `words.moved` after a keyboard move |
| edit actions | Edit (outline, pencil). While editing: Reset (ghost), Cancel (outline), Done (default, check). While the layout is the default, Reset is disabled with the reason `words.isDefault`. The size is sm, or md |

## Options

`layout`, `onLayoutChange`, `renderPanel`, `label`, `arranging` (true by default), `palette`,
`onAdd`, `spans` (every width by default; false for none), `removable` (true), `onConfigure` (with
`configurable`), `dense`, `words`.

Edit mode has two pieces. `useDashboardEdit` takes `layout`, `defaultLayout`, `onSave` (which may return a
promise) and `same`. `DashboardEditActions` takes `edit`, `size` (sm or md, `editSize` in the JSON), `children` before Edit and
`primary` after it (both hidden while editing), and `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | not arranging: a plain grid |
| arranging | each place has a dashed outline in `border-strong`; the tools are in the heads; the palette and the end show |
| hover | a widget on `hover` |
| focus (keyboard) | a widget: the focus outline in `ring`, `focus-ring-width`, `focus-ring-offset` off |
| dragging | the place of the carried panel is at 0.4, and the preview follows |
| aimed | the line beside a panel, or the end in `primary` on `primary/5` |
| editing | Reset, Cancel and Done in place of Edit |
| isDefault | Reset is disabled, its reason `words.isDefault` |

## Keyboard

- Tab reaches the palette's widgets, then each head's tools.
- On a grip, the arrows move the panel one place (Left and Up earlier, Right and Down later). Focus
  stays on the grip, and a screen reader reads `words.moved`. Enter or Space picks the panel up, the
  arrows carry it, and Enter or Space puts it down. Escape puts a carried panel back.
- On a widget, Enter adds a panel at the end. Space picks the widget up, to carry it onto the grid.
- On the size tool, Enter, Space or ArrowDown opens the size menu.

## In cells

The cells note of parts/dashboard-panel gives the arranged tools in a panel's head (C35). The
palette, the end, the outline and the pick-up by keyboard follow sokkel-tui's proposals c124 and c125. See
`renderers` in the JSON.

## Words

`move` Move {panel}, `size` Size of {panel}, `remove` Remove {panel}, `configure` Configure
{panel}, `spans.*` Sixth, Quarter, Third, Half, Two thirds, Full width, `palette` Widgets, `add`
Add {widget}, `end` Drop here to add at the end, `moved` {panel} moved to {place} of {count};
`edit` Edit, `done` Done, `cancel` Cancel, `reset` Reset, `isDefault` The dashboard is as it
comes. Message ids `dashboardArrange.*` and `dashboardEdit.*`.

## Where sokkel-egui differs today

Built as of ed5558c: the keyboard pick-up on a grip and a widget, and the message after a move. See
`renderers` in [`dashboard-arrange.json`](dashboard-arrange.json).

## Where sokkel-tui differs today

Partial as of 86b0984; see `renderers` and `drift` in
[`dashboard-arrange.json`](dashboard-arrange.json). These are left:

- **The Edit and Reset icons:** words only, because glyphs.json has no pencil and no rotate-ccw.
- **The drag's preview:** there is none. A pointer drag moves the panel live.

## Where sokkel-gpui differs today

As of e224d77: built.
