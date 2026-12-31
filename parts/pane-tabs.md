# Pane tabs

A pane's own tab strip, for any side of a workspace. The tabs are in small capitals, and the shown
one is in the foreground over a line in the primary ink. At the strip's end are an add button, a more
button with the pane's menu, and the app's own end controls. The part keeps which tab shows. It draws
the shown tab's content under it as their tabpanel, or it works with a panel that the app draws.

[`side-panel`](side-panel.md) has it as the head of its tabs, and a dock's tabs form is this part at
the bottom. The structured spec is [`pane-tabs.json`](pane-tabs.json).

Sources: sokkel-ui `packages/core/src/components/PaneTabs.tsx` (`PaneTabs`, `PaneTabsProps`,
`PaneTab`, `PaneSide`, `PaneTabsSize`), `PaneTabs.shared.ts` (`PANE_TABS_WORDS`, `paneTabId`),
`SidePanel.tsx` and `Dock.tsx`. Stories: Patterns/Pane tabs (Tabs, Add and close, Sizes, In a dock)
and Patterns/Shell's Editor frame.

## Anatomy

| Piece | What it is |
|---|---|
| strip | The row of the tabs and the end, as tall as the size says. It has a 1px `border` rule under it and 4 in at its start and end. It has no ground of its own, so the pane's ground shows |
| tabs | The tablist, which takes the room before the end. The tabs are 2 apart and have the strip's full height. If the labels do not fit and every tab has an icon, each tab shows as its icon. Its label then names it, and its tooltip shows the label. Otherwise the tabs keep their labels and scroll sideways with no scroll bar |
| tab | Its label on one line in the size's text at 450, uppercase, tracked wide. As its icon, the icon at 16 |
| line | Under the shown tab: 2 tall in `primary` along the strip's bottom edge, 6 in from each side |
| close | On a closable tab with `onRemove`: a 16 square button 4 from the tab's end, with the x at 12, named by the close word. The tab keeps 24 at its end for it. It is out of the tab order |
| end | The shown tab's `actions`, the add button (`onAdd`, or a menu of `addMenu`), the more button (`menu`), then `end`, 2 apart |
| add, more | Ghost square buttons (parts/button) with the plus and the more icon, named by the add and menu words. The more button opens the pane's menu (parts/dropdown-menu) toward the workspace's middle |
| panel | With tabs that have content: the shown tab's content under the strip, which fills the rest and scrolls. It is the tabpanel, labelled by the shown tab. It lays out its content as a column, so content that grows fills the pane's height. Without content, the app draws the panel and names it with `panelId` |

## Options

- `tabs` (`{ id, label, icon?, closable?, count?, disabled?, hint?, content?, actions? }`). `actions` are buttons that act on what the tab shows. They are at the strip's end while the tab is shown.
- `value` with `onValueChange`, or `defaultValue` (the first tab unless the app gives another).
- `onAdd`, `onRemove(id)`, `menu` (dropdown menu items), `end` (controls after them).
- `side`: `left` (the default), `right` or `bottom`. The menu and the icon tabs' tooltips open up
  from a bottom pane and down from a side one. The menu aligns to the strip's start on a left
  pane and to its end otherwise.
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
| rest | A tab in `muted-foreground` on no ground of its own. The strip's rule is in `border` |
| hover | A tab not shown: `foreground` |
| selected | The shown tab: `foreground`, over the `primary` line |
| focus (keyboard) | A tab: the button's focus look, a `focus-ring-width` outline in `ring`, drawn inside the tab |
| icon only | The labels do not fit and every tab has an icon. Each tab shows as its icon, with its label in a tooltip |

The close button is `muted-foreground`. Under the pointer, it is on `hover` with `foreground`, `radius-sm`.

## Keyboard

- On a tab: ArrowLeft and ArrowRight move the focus to the tab before or after (wrapping). Home and
  End move it to the first or the last. These keys do not show the tab. Enter or Space shows it.
- On a closable tab: Delete or Backspace closes it (`onRemove`). A middle click on it does the same.
  When the closed tab had the focus, the tab shown next gets it. If the app asks a question first, the
  focus stays in the question.
- A closable tab tells a screen reader that Delete closes it (`aria-keyshortcuts` on the web).

## Words

`add` Add a tab (`paneTabs.add`), `menu` More actions (`paneTabs.menu`), `close` Close {label}
(`paneTabs.close`).

## In cells

Two rows at every size: the tabs' row, then a `rule` row, a column in at each end and with no ground
of its own. A tab has a column of padding at each end and its label in upper case in the help role.
Then it has a column and the count in the tab's own ink. Tabs are a column apart. The line under the
shown tab is `rule-heavy` in `primary`, a column in from each side.

A closable tab keeps three columns for `x`. Delete or Backspace closes it, and so does a middle
click if the terminal reports the middle button (proposal c79). Focus is `focus-ring-start` and
`focus-ring-end` in the tab's own end columns. If the labels do not fit and every tab has an icon,
the tabs are their icons. Otherwise the labels scroll sideways.

The end has the actions, add (`plus`) and more (`ellipsis`), three columns each. The menu is at
least 23 columns. The status line shows the tooltips (proposal c49).

`renderTab` gives the app each drawn tab with its cells, to draw over. It also gives a drag that
starts on a tab, while it moves and where it is let go. The strip keeps the drag until the release.
The code that wraps the tabs decides what the drag does, as parts/dock-layout's tabs drag on the web
(proposal c80).

## Where the other renderers differ today

- sokkel-egui, as of 0bab1c0: built.
  - PaneTabs draws the strip and its rule, small-capital tabs over the primary line, counts, and
    disabled tabs with their hints. If the labels do not fit, the tabs show as their icons (the
    label in a tooltip).
  - The button, a middle click, Delete or Backspace closes a tab. It has the arrows (wrapping),
    Home, End, Enter and Space.
  - At the end are the shown tab's actions (PaneAction, xs ghost squares), then the add button or
    add menu. The more menu and the app's own controls come after them. Menus open up from a bottom
    pane. It has the three sizes.
  - It draws the shown tab's content under the strip (show_with), or the strip alone for a panel
    that the app draws (show).
  - renderTab is each tab's egui Response in PaneTabsResponse::tabs, which the app wraps (a drag, a
    context menu).
- sokkel-tui, as of 9a69666: built.
  - It has the strip and heavy rule, counts, close, icons mode, actions, add, more and end
    columns. It follows its cells note.
  - A middle click on a closable tab, or a press on its x, closes it. The middle click works if
    the terminal reports the middle button (c79).
  - renderTab (c80) is render_with, which gives the app each drawn tab with its cells. A drag that
    starts on a tab goes to the app after the pointer leaves the pressed cell. The drag is Carry
    while it moves, and Drop where it is let go. The strip keeps the drag until the release. The
    code that wraps the tabs decides what the drag does: parts/dock-layout moves a tab with it
    (c84).
