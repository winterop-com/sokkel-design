# Shell panel

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A screen's side panel handed to the shell while the screen is mounted, in place of the app's own
panel, as a screen draws its own top bar. The screen keeps its detail with its state, and the shell
stands it as its right column from `lg` and as its sheet below it, with the toggle in the window's
corner and, with `panelStrip`, the panel's tabs in the strip ([shell](../patterns/shell.md)). The
screen may hold whether it is open, and its toggle's words name what it holds. The structured spec is
[`shell-panel.json`](shell-panel.json).

Sources: sokkel-ui `packages/core/src/components/Shell.tsx` (`ShellPanel`), `Shell.shared.ts`, `shell-context.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| panel | The screen's [side panel](side-panel.md), where the shell draws its panel. The latest screen to hand one is drawn; the app's own is back once none is mounted. Outside a shell it draws nothing. |
| toggle | The shell's panel toggle, named by this part's words while its panel shows: `hide` while open, `show` while closed; the press beside the sheet says `hide`. |

## Options

- `children`: a side panel.
- `open`, `defaultOpen`, `onOpenChange`: held by the screen; with none of them the shell holds it as its own (open from `lg`, closed below).

## Keyboard

- Enter or Space on the toggle: opens or closes the panel.
- Escape while it is a sheet: closes it.

## Words

- `show` (`shellPanel.show`): "Show the details".
- `hide` (`shellPanel.hide`): "Hide the details".

## In cells

A renderer with no mounting reads "while it is mounted" as "while it is handed": the screen shown
hands its panel each frame it is drawn, with an id that names it, and none once it has none. While
the same id is handed it is one panel, as one mounted `ShellPanel` is; a new id is a new panel, and
one the shell holds starts again as the shell starts its own, open from lg (120 columns) and closed
below, as sokkel-ui's shell starts over when another `ShellPanel` claims the box. While one is
handed the toggle is drawn, named `words.hide` while the panel is open and `words.show` while it is
closed. With `open` the screen holds it, the toggle, Escape on the sheet, a press beside it and a
strip tab heard as `onOpenChange`; `defaultOpen` is the screen's own flag. The panel is 40 columns
as a column (sokkel-tui's proposal c72).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of d501ba6: built. ShellPanel, shown from the screen's code inside a Shell: it
  claims the shell's panel for the screen, drawn where the shell stands its panel (the column from
  1024, the sheet below it) in place of the app's Shell::panel, the latest claim drawn and the app's
  own back once none is shown; the shell's toggle named by its words (shellPanel.show and
  shellPanel.hide), a press beside the sheet and Escape closing it; open held by the screen (&mut
  bool, ShellPanelResponse's changed its onOpenChange), default_open, or neither and the shell holds
  it (open from 1024, closed below); outside a shell it draws nothing. Below 768 with the shell's
  panel_strip, the screen's panel is drawn unseen while its sheet is down, so its side panel's tabs
  reach the strip, and a tab there raises it as the shell's sheet. The shell lays its frame out
  before the page, so a claim new or changed has the frame drawn again (proposal f14).
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c72): a hook the runtime asks each
  frame (ShellApp::shell_panel), the screen shown answering with its panel, an id, open or none, its
  width and its words; while one is handed the toggle is drawn and named words.hide or words.show;
  with open the screen holds it and hears onOpenChange, else the shell holds it, open from lg, for
  as long as the same id is handed; the column 40 wide. defaultOpen is the app's own flag.
