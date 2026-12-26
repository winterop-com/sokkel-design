# Side panel

The panel beside a page. It is at the end of the window, in the panel region of the shell
([`patterns/shell`](../patterns/shell.md): `panel`, `panelToggle`, `panelStrip`), or at the start
with `side="left"`. Its head is as tall as the top bar and level with it. The head contains the tabs
of the panel as the tab strip of a pane ([`pane-tabs`](pane-tabs.md), with its add and more
buttons). If the panel has one tab, the head contains its title.

The content of the shown tab scrolls under the head. A drag on the inner edge of the panel resizes
it. The panel has no close button of its own. In the panel of the shell, the shell's toggle in the
end corner of the head shows and hides it.

`PanelSection` is the titled section that a tab contains. It is a quiet uppercase heading over its
content, with optional actions at the end of the line of the heading. The structured spec is
[`side-panel.json`](side-panel.json).

PanelSection is specified here as a piece of the panel, not as a part of its own. It has no frame,
words or keys of its own. [`detail-pane`](detail-pane.md) (and `BoardItemPanel`) draw their sections
with it.

Sources: sokkel-ui `packages/core/src/components/SidePanel.tsx` (`SidePanel`, `SidePanelProps`,
`SidePanelTab`, `SIDE_PANEL_WORDS`; `PanelSection`, `PanelSectionProps`), `PaneTabs.tsx` (the head's
tabs), `Shell.tsx` (`panel`,
`panelOpen`, `onPanelOpenChange`, `panelStrip`), `panel-strip.tsx`, `ResizeHandle.tsx`,
`hooks/use-panel-size.ts` and `GroupLabel.tsx`. Stories: Patterns/Side panel (Tabs, One tab, Sole
tab, Left) and the Shell's Panel tabs and Editor frame stories.

## Anatomy

| Piece | What it is |
|---|---|
| panel | An `aside` on `sidebar`, with the full height that it is given and a 1px `border-strong` edge on its inner side. The inner side is the start of a right panel and the end of a left panel. It is 352 wide by default (`defaultSize`, or `width`), kept between `minSize` 280 and `maxSize` 640 |
| edge | The resize edge (`ResizeHandle`, `grows={-1}` on a right panel, `1` on a left panel): an 8 wide touch target across the inner edge. A 2 wide line in `primary` shows while the pointer is over it, or while it is focused or dragged. A double click sets the default width again |
| head | `h-shell-top`, the height of the top bar, with a `border-strong` rule under it. It is padded 8 at its start. In the shell's `panel`, it is padded 48 at its end, which leaves room for the shell's toggle. The end padding is 8 in the sheet, on a left panel and in a panel placed in the page. In a desktop shell, a drag on the head moves the window |
| title | With one tab, `soleTab="title"` and neither `onAdd` nor `menu`, or in the sheet: an `h2` with the label of the shown tab. It is `text.sm` at 450, padded 6 across and cut with an ellipsis. It is the label of the panel |
| tabs | In all other cases, [`pane-tabs`](pane-tabs.md) at `md`, which fill the height of the head (the rule of the head is under them). The tabs are 2 apart, in the room before the add and more buttons and the toggle. The content is their tabpanel. If the labels do not fit that room and every tab has an `icon`, each tab is drawn as its icon. Its label is then its name, and a tooltip shows the label below it. If a tab has no icon, the tabs keep their labels and scroll sideways. A tab never goes under the toggle |
| tab | As tall as the head, padded 10 across, `text.xs` at 450, uppercase and tracked wide, in `muted-foreground`, on one line. When it is drawn as its icon, the icon is at 16. The shown tab is in `foreground` over a 2 tall `primary` line along the rule of the head. A closable tab draws the close button of pane-tabs |
| actions | With `onAdd` and `menu`: the add and more buttons of pane-tabs at the end of the tabs. The more button opens the menu of the panel |
| content | The rest of the height, scrolling |
| section | `PanelSection`: padded 16 by 12, its pieces 8 apart, with a 1px `border` rule under every section except the last |
| heading | `GroupLabel` as an `h3`: `text.xs` at 450, uppercase, tracked wide, in `muted-foreground` |
| heading row | With the `actions` of the section: at least 28 tall, the actions at its end, 4 apart |

## Options

`tabs` (`{ id, label, icon?, closable?, content }`), `active` with `onActiveChange` or
`defaultActive`, `soleTab` (`title` by default, or `tab`; with `onAdd` or `menu`, the head shows one
tab as a tab in both cases), `side` (`right` by default, or `left`), `onAdd`, `onRemove(id)`,
`menu`, `resizable` (on), `defaultSize` (352), `width`, `size` with `onSizeChange`, `minSize` (280),
`maxSize` (640), `words`. PanelSection takes `title`, `actions` and its content
(`sectionTitle` and `sectionActions` in the JSON).

## In the shell

From `breakpoint-lg` (1024), the panel is the end column of the content, open at the start. The
column eases between no width and the width of the panel over `motion-base`. Up to 1280 (`ROOMY` in
`Shell.tsx`), the rail narrows to its icons while the panel is open. It does not narrow if the app
or a screen asks for a rail mode.

Below `breakpoint-lg`, the panel is the sheet of the shell over the content, 48 short of the far
edge of the window. In the sheet, the panel takes the width of the sheet and draws no start edge and
no resize edge. Its head names the shown tab. With `panelStrip`, below `breakpoint-md` the tabs move
to the strip at the foot of the screen (`PanelTabStrip`), and the sheet rises from the strip.

## States and tokens

| State | Paint |
|---|---|
| rest | Panel on `sidebar`, edge and head rule `border-strong`; the title and the content of the panel in `sidebar-foreground`. That is the ink of the ground that they stand on |
| hover | A tab that is not shown: `foreground` ink. The edge: its line |
| focus (keyboard) | A tab: the focus look of the button, a `focus-ring-width` outline in `ring`, drawn inside the tab. The edge: its line |
| selected | The shown tab: `foreground` over the `primary` line |
| dragging | The edge: its line |
| titled | One tab, `soleTab="title"`, no `onAdd`, no `menu`: the heading in the place of the tabs |
| sheet | In the sheet of the shell: no start edge, no resize edge, head padded 8 at its end |

## Keyboard

- On a tab: ArrowLeft and ArrowRight move the focus to the tab before or after (wrapping), and Home
  and End to the first or the last. They do not show the tab. Enter or Space shows it. Delete or
  Backspace closes a closable tab.
- On the edge: ArrowLeft makes a right panel 16 wider, and ArrowRight makes it 16 narrower. On a
  left panel, these two keys do the opposite. Home and End go to `minSize` and `maxSize`, and Enter
  sets the default width again.

## Words

`resize` Resize the side panel (`sidePanel.resize`), the name of the edge.

## In cells

From lg (120 columns), the panel is a column at the end of the content: 42 columns by default, kept
between 33 and 76. It stands on `sidebar`, behind a column of the box glyphs' `down` in
`border-strong`. That column is also its resize edge, drawn in `primary` while focused or dragged.
Below lg, the panel is drawn over the page from the end of the window, and keeps that column as its
edge.

The head is one row (tabs or title, 1 column in, 6 kept at its end for the toggle), then a rule row.
A tab is one row padded 1, with keyboard focus as `focus-ring-start` and `focus-ring-end` in the gap
column. A section is padded 2 columns, with a blank row at its top and bottom at regular only. Its
title is one row in `muted-foreground`, with its actions at the end of the row.

A closable tab has `x` one column after its label, inside its end pad, in the close ink of pane
tabs. A press on the `x` closes the tab, and so does Delete or Backspace on the tab. With `onAdd`
and `menu`, add (`plus`) and more (`ellipsis`) are at the end of the head, before the 6 columns of
the toggle. Each is three columns, with a column between them. The menu of the app opens under more.

In the panel that is drawn over the page below lg, add, more and the tabs stay, as in sokkel-ui's
SidePanel. Only the sheet of the shell's panel strip, below md, has the title alone in its head.
With `side` left, the edge is the end column of the panel, and the rule of the head meets it in
`teeEnd`. The head then keeps 1 column at its end (sokkel-tui's proposal c60).

## Where the other renderers differ today

- sokkel-egui, as of d501ba6: built. The head of SidePanel has the height of the top bar and its
  rule.
  - It has a title for one tab, or the pane's own tab strip (PaneTabs). The tabs are in small
    capitals, and the shown tab is over the primary line. The arrows, Home and End move between the
    tabs, and the focus ring shows. The tabs are drawn as icons when they do not fit.
  - There is sole_tab (SoleTab::Title or Tab). The strip has its add button, menu and closable tabs,
    and SidePanelResponse gives the answers.
  - The content scrolls.
  - PanelSection and GroupLabel are built.
  - panel_section_last is for the last section, which draws no rule under it.
  - panel_section_actions has actions at the end of its heading.
  - In the column of the shell, the start edge drags. It takes the arrows by 16, and Home, End and
    Enter, and a double press sets the width again. A 2 primary line shows while the pointer is over
    it, or while it is focused or dragged.
  - min_size and max_size (280 and 640 by default) limit the width. default_size is the width that
    the panel opens at and returns to.
  - With size(&mut f32), the app keeps the width, and resizable(false) draws no resize edge.
  - The panel gives these to the shell in each pass, and the shell lays out its column with those of
    the last pass (proposal f55).
  - Below 1024, the panel is a sheet from the end of the window on the scrim, and its head names the
    shown tab. Below 768 with the shell's panel_strip, its tabs are in the strip at the foot of the
    window.
  - Outside the shell, side (SidePanelSide::Left or Right) places it beside the page at its own
    width on the sidebar ground. Its edge and resize edge are then on its inner side, and its head
    keeps 8 at its end.
- sokkel-tui, as of 0b8d41c: built.
  - It has the head with its tabs or title, level with the top bar from lg. The end of the head
    keeps 6 columns for the panel toggle of the shell (1 in the sheet).
  - It has the resize edge with its keys and drag, the sheet over the page below lg, and its words
    by message id (c14, c25).
  - The tabs of the head are pane tabs (c60): upper case, with the shown tab underlined in primary.
    It has closable tabs (x, Delete, Backspace), the add and more buttons, and a left side.
  - The runtime of the shell connects add and more (ShellApp::panel_add and add_panel_tab,
    panel_menu and panel_menu_row, the menu a dropdown under more). The status line shows their
    names while they have focus.
  - Over the page below lg, the sheet keeps the tabs, add and more. Only the sheet that the panel
    strip opens below md has the title of the shown tab alone in its head.