# Side panel

The panel beside a page at the window's end, as the shell's panel region holds it
([`patterns/shell`](../patterns/shell.md): `panel`, `panelToggle`, `panelStrip`), or at its start
with `side="left"`. It has a head as tall as the top bar and level with it, holding the panel's tabs
as a pane's tab strip ([`pane-tabs`](pane-tabs.md), with its add and more buttons), or its title
when it has one tab. The shown tab's content scrolls under the head, and the panel's inner edge
drags to resize it. The panel has no close of its own: in the shell's panel, the shell's toggle in
the head's end corner shows and hides it.
`PanelSection` is the titled section a tab holds: a quiet uppercase heading with optional actions at
the end of its line, over its content. The structured spec is [`side-panel.json`](side-panel.json).

PanelSection is kept here as a piece of the panel, not a part of its own. It has no frame, words or
keys of its own, and [`detail-pane`](detail-pane.md) (and `BoardItemPanel`) draw their sections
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
| panel | An `aside` on `sidebar`, the full height it is given, with a 1px `border-strong` edge on its inner side (its start for a right panel, its end for a left one). 352 wide by default (`defaultSize`, or `width`), held between `minSize` 280 and `maxSize` 640 |
| edge | The resize edge (`ResizeHandle`, `grows={-1}` on a right panel, `1` on a left one): an 8 wide hit area across the inner edge. A 2 wide line in `primary` shows while it is hovered, focused or dragged. A double click puts back the default width |
| head | `h-shell-top`, the top bar's height, with a `border-strong` rule under it. Padded 8 at its start and, in the shell's `panel`, 48 at its end, which leaves room for the shell's toggle; 8 in the sheet, on a left panel and in a panel placed in the page. It drags the window in a desktop shell |
| title | With one tab, `soleTab="title"` and neither `onAdd` nor `menu`, or in the sheet: an `h2` with the shown tab's label, `text.sm` at 450, padded 6 across and cut short. The panel is labelled by it |
| tabs | Otherwise [`pane-tabs`](pane-tabs.md) at `md`, filling the head's height (the head's rule is under it), tabs 2 apart, in the room before the add and more buttons and the toggle. The content is their tabpanel. When the labels do not fit that room and every tab has an `icon`, each tab stands as its icon, named by its label, which a tooltip shows below it; when a tab has no icon they keep their labels and scroll sideways. A tab never runs under the toggle |
| tab | As tall as the head, padded 10 across, `text.xs` at 450, uppercase and tracked wide, in `muted-foreground`, on one line; as its icon, the icon at 16. The shown tab is in `foreground` over a 2 tall `primary` line along the head's rule. A closable tab draws pane-tabs' close button |
| actions | With `onAdd` and `menu`: pane-tabs' add and more buttons at the tabs' end; the more button opens the panel's menu |
| content | The rest of the height, scrolling |
| section | `PanelSection`: padded 16 by 12, its pieces 8 apart, with a 1px `border` rule under every section but the last |
| heading | `GroupLabel` as an `h3`: `text.xs` at 450, uppercase, tracked wide, in `muted-foreground` |
| heading row | With the section's `actions`: at least 28 tall, the actions at its end, 4 apart |

## Options

`tabs` (`{ id, label, icon?, closable?, content }`), `active` with `onActiveChange` or
`defaultActive`, `soleTab` (`title` by default, or `tab`; a panel with `onAdd` or `menu` heads one
tab as tabs either way), `side` (`right` by default, or `left`), `onAdd`, `onRemove(id)`, `menu`, `resizable` (on), `defaultSize` (352), `width`, `size`
with `onSizeChange`, `minSize` (280), `maxSize` (640), `words`. PanelSection takes `title`,
`actions` and its content.

## In the shell

From `breakpoint-lg` (1024) the panel is the content's end column, open at the start. The column
eases between none and the panel's width over `motion-base`. Up to 1280 (`ROOMY` in `Shell.tsx`)
the rail narrows to its icons while the panel is open, unless the app or a screen asks for a rail
mode. Below `breakpoint-lg` the panel is the shell's sheet over the content, 48 short of the
window's far edge. In the sheet the panel takes the sheet's width, draws neither its start edge nor
its resize edge, and its head names the shown tab. With `panelStrip`, below `breakpoint-md` the tabs
move to the strip at the screen's foot (`PanelTabStrip`) and the sheet rises from it.

## States and tokens

| State | Paint |
|---|---|
| rest | Panel on `sidebar`, edge and head rule `border-strong`; title and its content in `sidebar-foreground`, the ink of the ground it stands on |
| hover | A tab that is not shown: `foreground` ink. The edge: its line |
| focus (keyboard) | A tab: the button's focus look, a `focus-ring-width` outline in `ring`, drawn inside the tab. The edge: its line |
| selected | The shown tab: `foreground` over the `primary` line |
| dragging | The edge: its line |
| titled | One tab, `soleTab="title"`, no `onAdd`, no `menu`: the heading in the tabs' place |
| sheet | In the shell's sheet: no start edge, no resize edge, head padded 8 at its end |

## Keyboard

- On a tab: ArrowLeft and ArrowRight move focus to the tab before or after (wrapping), and Home and
  End to the first or the last, without showing it. Enter or Space shows it. Delete or Backspace
  closes a closable tab.
- On the edge: ArrowLeft makes a right panel 16 wider and ArrowRight 16 narrower (the other way
  round on a left panel). Home and End go to
  `minSize` and `maxSize`, and Enter puts back the default width.

## Words

`resize` Resize the side panel (`sidePanel.resize`), the edge's name.

## In cells

A column at the content's end from lg (120 columns): 42 columns by default, held between 33 and 76.
It stands on `sidebar` behind a column of the box glyphs' `down` in `border-strong`, which is also
its resize edge, drawn in `primary` while focused or dragged. Below lg it is drawn over the page
from the window's end, keeping that column as its edge. The head is one row (tabs or title, 1
column in, 6 kept at its end for the toggle), then a rule row. A tab is one row padded 1, with
keyboard focus as `focus-ring-start` and `focus-ring-end` in the gap column. A section is padded 2
columns, with a blank row at its top and bottom at regular only. Its title is one row in `faint`,
with its actions at the row's end.

A closable tab keeps `x` a column after its label inside its end pad, in pane tabs' close ink; a
press on it, or Delete or Backspace on the tab, closes it. With `onAdd` and `menu`, add (`plus`) and
more (`ellipsis`) stand at the head's end before the toggle's 6 columns, three columns each and a
column apart; the app's menu opens under more. They stay, with the tabs, in the panel drawn over the
page below lg, as sokkel-ui's SidePanel keeps them; only the shell's panel strip's sheet, below md,
heads it with the title alone. With `side` left the edge is the panel's end column, the head's rule
meeting it in `teeEnd`, and the head keeps 1 column at its end (sokkel-tui's proposal c60).

## Where the other renderers differ today

- sokkel-egui, as of d501ba6: built. SidePanel's head at the top bar's height with its rule, a title
  for one tab or the pane's own tab strip (PaneTabs): small capitals, the shown one over the primary
  line, the arrows, Home and End between the tabs and the focus ring, the tabs standing as icons
  when they do not fit; sole_tab (SoleTab::Title or Tab); the strip's add button, menu and closable
  tabs, answered in SidePanelResponse; the content scrolling; PanelSection (panel_section_last for
  the last, which draws no rule under it, and panel_section_actions with actions at its heading's
  end) and GroupLabel. The shell's column: its start edge drags, takes the arrows by 16, Home, End
  and Enter, a double press puts back the width, and a 2 primary line shows while it is hovered,
  focused or dragged; min_size and max_size (280 and 640 by default) hold it, default_size is the
  width it opens at and goes back to, size(&mut f32) holds it in the app, and resizable(false) draws
  no resize edge; the panel hands these to the shell each pass, which lays its column out with the
  last pass's (proposal f55). Below 1024 the panel is a sheet from the window's end on the scrim,
  its head naming the shown tab; below 768 with the shell's panel_strip its tabs stand in the strip
  at the window's foot. Outside the shell, side (SidePanelSide::Left or Right) places it beside the
  page at its own width on the sidebar ground, its edge and resize edge on its inner side, its head
  keeping 8 at its end.
- sokkel-tui, as of 0b8d41c: built. The head with its tabs or title, level with the top bar from lg,
  its end keeping 6 columns for the shell's panel toggle (1 in the sheet); the resize edge with its
  keys and drag, the sheet over the page below lg, its words by message id (c14, c25). The head's
  tabs as pane tabs (c60): upper case, the shown one underlined in primary; closable tabs (x,
  Delete, Backspace); the add and more buttons; a left side. The shell's runtime wires add and more
  (ShellApp::panel_add and add_panel_tab, panel_menu and panel_menu_row, the menu a dropdown under
  more), their names said while they have focus; over the page below lg the sheet keeps the tabs,
  add and more, and only the sheet the panel strip raises below md heads the panel with the shown
  tab's title alone.