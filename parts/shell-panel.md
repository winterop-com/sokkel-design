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

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
