# Pane tabs

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A pane's own tab strip, for any side of a workspace: the tabs in small capitals, the shown one in the
foreground over a line in the primary ink, then at the strip's end an add button, a more button with
the pane's menu, and the app's own end controls. It holds which tab shows, and either draws the shown
tab's content under it as their tabpanel or composes with a panel the app draws.
[`side-panel`](side-panel.md) heads its tabs with it, and a dock's tabs form is it at the bottom. The
structured spec is [`pane-tabs.json`](pane-tabs.json).

Sources: sokkel-ui `packages/core/src/components/PaneTabs.tsx` (`PaneTabs`, `PaneTabsProps`,
`PaneTab`, `PaneSide`, `PaneTabsSize`), `PaneTabs.shared.ts` (`PANE_TABS_WORDS`, `paneTabId`),
`SidePanel.tsx` and `Dock.tsx`. Stories: Patterns/Pane tabs (Tabs, Add and close, Sizes, In a dock)
and Patterns/Shell's Editor frame.

## Anatomy

| Piece | What it is |
|---|---|
| strip | The row of the tabs and the end, the size's height, a 1px `border` rule under it, 4 in at its start and end. No ground of its own: it stands on the pane's |
| tabs | The tablist, taking the room before the end, the tabs 2 apart and the strip's full height. When the labels do not fit and every tab has an icon, each tab stands as its icon, named by its label, which its tooltip shows; otherwise the tabs keep their labels and scroll sideways with no scroll bar |
| tab | Its label on one line in the size's text at 450, uppercase, tracked wide; as its icon, the icon at 16 |
| line | Under the shown tab: 2 tall in `primary` along the strip's bottom edge, 6 in from each side |
| close | On a closable tab with `onRemove`: a 16 square button 4 from the tab's end, the x at 12, named by the close word; the tab keeps 24 at its end for it. Out of the tab order |
| end | The shown tab's `actions`, the add button (`onAdd`, or a menu of `addMenu`), the more button (`menu`), then `end`, 2 apart |
| add, more | Ghost square buttons (parts/button), the plus and the more icon, named by the add and menu words. The more button opens the pane's menu (parts/dropdown-menu) toward the workspace's middle |
| panel | With tabs that carry content: the shown tab's content under the strip, filling the rest and scrolling, the tabpanel labelled by the shown tab; it lays its content out as a column, so content that grows fills the pane's height. Without, the app draws the panel and names it with `panelId` |

## Options

- `tabs` (`{ id, label, icon?, closable?, count?, disabled?, hint?, content?, actions? }`). `actions` are buttons that act on what the tab shows, at the strip's end while it is shown.
- `value` with `onValueChange`, or `defaultValue` (the first tab unless it says otherwise).
- `onAdd`, `onRemove(id)`, `menu` (dropdown menu items), `end` (controls after them).
- `side`: `left` (the default), `right` or `bottom`. The menu and the icon tabs' tooltips open up
  from a bottom pane and down from a side one, and the menu aligns to the strip's start on a left
  pane and its end otherwise.
- `size`: `xs`, `sm` or `md` (the default).
- `label` (the tablist's name), `panelId` (the app's panel, whose tabs' ids `paneTabId(panelId, id)`
  gives).

## Sizes

| Size | Strip | Tab padding | Text | End's buttons |
|---|---|---|---|---|
| xs | 28 | 6 | `text.2xs` | button xs, square |
| sm | 32 | 8 | `text.2xs` | button xs, square |
| md | 36 | 10 | `text.xs` | button sm, square |

## States and tokens

| State | Paint |
|---|---|
| rest | A tab in `muted-foreground` on no ground of its own; the strip's rule in `border` |
| hover | A tab not shown: `foreground` |
| selected | The shown tab: `foreground`, over the `primary` line |
| focus (keyboard) | A tab: the button's focus look, a `focus-ring-width` outline in `ring`, drawn inside the tab |
| icon only | The labels do not fit and every tab has an icon: each tab its icon, its label in a tooltip |

The close button is `muted-foreground`, on `hover` with `foreground` under the pointer, `radius-sm`.

## Keyboard

- On a tab: ArrowLeft and ArrowRight move focus to the tab before or after (wrapping), Home and End
  to the first or the last, without showing it. Enter or Space shows it.
- On a closable tab: Delete or Backspace closes it (`onRemove`). A middle click on it does the same.

## Words

`add` Add a tab (`paneTabs.add`), `menu` More actions (`paneTabs.menu`), `close` Close {label}
(`paneTabs.close`).

## In cells

Two rows at every size: the tabs' row, then a `rule` row, a column in at each end and no ground of
its own. A tab has a column of padding each end, its label in upper case in the help role, then a
column and the count in the tab's own ink; tabs a column apart. The line under the shown tab is
`rule-heavy` in `primary`, a column in from each side. A closable tab keeps three columns for `x`;
Delete or Backspace closes it, and so does a middle click where the terminal reports the middle
button (proposal c79). Focus is `focus-ring-start` and
`focus-ring-end` in the tab's own end columns. Where labels do not fit and every tab has an icon,
tabs are their icons; otherwise the labels scroll sideways. The end holds the actions, add (`plus`)
and more (`ellipsis`), three columns each; the menu is at least 23 columns. Tooltips are the
status line's (proposal c49). `renderTab` hands the app each tab drawn with its cells, to draw over,
and a drag that starts on a tab while it moves and where it is let go, the strip keeping it until
the release; the drag is what wraps the tabs' to make, as parts/dock-layout's tabs drag on the web
(proposal c80).

## Where the other renderers differ today

- sokkel-egui, as of 0bab1c0: built. PaneTabs draws the strip and its rule, small-capital tabs over
  the primary line, counts, disabled tabs with their hints, tabs standing as their icons (the label
  in a tooltip) when the labels do not fit, close by the button, a middle click, Delete or
  Backspace, the arrows (wrapping), Home, End, Enter and Space, the shown tab's actions (PaneAction,
  xs ghost squares) then the add button or add menu, the more menu and the app's own controls at the
  end, menus opening up from a bottom pane, the three sizes, and the shown tab's content under the
  strip (show_with) or the strip alone for a panel the app draws (show). renderTab is each tab's
  egui Response in PaneTabsResponse::tabs, which the app wraps (a drag, a context menu).
- sokkel-tui, as of 9a69666: built. Strip and heavy rule, counts, close, icons mode, actions, add,
  more, end columns. As its cells note reads them: a middle click on a closable tab, or its x,
  closes it where the terminal reports the middle button (c79); renderTab (c80) as render_with, each
  tab drawn handed to the app with its cells, and a drag that starts on a tab handed out once the
  pointer leaves the pressed cell (Carry while it moves, Drop where it is let go), the strip keeping
  it until the release. The drag is the wrapper's to make: parts/dock-layout carries a tab by it
  (c84).
