# Shell panel

The side panel of a screen. While the screen is mounted, it gives the panel to the shell, in place
of the app's own panel. A screen draws its own top bar in the same way. The screen keeps its detail
with its state. From `lg`, the shell shows the panel as its right column. Below `lg`, it shows the
panel as its sheet.

The toggle is in the corner of the window. With `panelStrip`, the tabs of the panel are in the strip
([shell](../patterns/shell.md)). The screen can keep the open state of the panel. The words of the
toggle name what the panel contains. The structured spec is [`shell-panel.json`](shell-panel.json).

Sources: sokkel-ui `packages/core/src/components/Shell.tsx` (`ShellPanel`), `Shell.shared.ts`, `shell-context.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| panel | The [side panel](side-panel.md) of the screen, where the shell draws its panel. If more than one screen gives a panel, the shell draws the latest one. When no such screen is mounted, the app's own panel is back. Outside a shell, it draws nothing. |
| toggle | The panel toggle of the shell. While this panel shows, the words of this part name the toggle: `hide` while open, `show` while closed. The press target beside the sheet has the name `hide`. |

## Options

- `children`: a side panel.
- `open`, `defaultOpen`, `onOpenChange`: the screen keeps the open state. If the screen gives none
  of them, the shell keeps the state as its own (open from `lg`, closed below).

## Keyboard

- Enter or Space on the toggle: opens or closes the panel.
- Escape while it is a sheet: closes it.

## Words

- `show` (`shellPanel.show`): "Show the details".
- `hide` (`shellPanel.hide`): "Hide the details".

## In cells

In a renderer that has no mounting, "while it is mounted" means "while it is given". The screen that
is shown gives its panel in each frame that it is drawn, with an id that names it. If the screen has
no panel, it gives none. While the screen gives the same id, it is one panel, as one mounted
`ShellPanel` is. A new id is a new panel.

If the shell keeps the open state, a new panel starts as the shell starts its own: open from lg (120
columns) and closed below. In the same way, the shell of sokkel-ui starts again when another
`ShellPanel` claims the box. While a panel is given, the toggle is drawn. Its name is `words.hide`
while the panel is open and `words.show` while it is closed.

With `open`, the screen keeps the open state. The toggle, Escape on the sheet, a press beside the
sheet and a strip tab then tell the screen through `onOpenChange`. `defaultOpen` is the screen's own
flag. As a column, the panel is 40 columns wide (sokkel-tui's proposal c72).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of d501ba6: built. ShellPanel is shown from the code of the screen, inside a
  Shell.
  - It claims the panel of the shell for the screen. It is drawn where the shell shows its panel
    (the column from 1024, the sheet below it), in place of the app's Shell::panel. The latest claim
    is drawn, and the app's own panel is back when no claim is shown.
  - The words of the part name the toggle of the shell (shellPanel.show and shellPanel.hide). A
    press beside the sheet and Escape close it.
  - The screen can keep the open state (&mut bool; the changed of ShellPanelResponse is its
    onOpenChange), or give default_open. If it gives neither, the shell keeps the state (open from
    1024, closed below). Outside a shell, it draws nothing.
  - Below 768 with the shell's panel_strip, the panel of the screen is drawn unseen while its sheet
    is down. Thus the tabs of its side panel get to the strip, and a tab there opens the panel as
    the sheet of the shell.
  - The shell lays out its frame before the page, so a new or changed claim makes the shell draw the
    frame again (proposal f14).
- sokkel-tui, as of d7c4a6c: built. It follows its cells note (c72).
  - It is a hook that the runtime asks in each frame (ShellApp::shell_panel). The screen that is
    shown answers with its panel, an id, open or none, its width and its words. While a panel is
    given, the toggle is drawn, with the name words.hide or words.show.
  - With open, the screen keeps the open state and gets onOpenChange. If not, the shell keeps the
    state, open from lg, while the screen gives the same id.
  - The column is 40 wide.
  - defaultOpen is the app's own flag.
- sokkel-gpui, as of e224d77: built.
