# Key caps

The keys to press, each as a small cap. The keys of one press stand side by side. The presses of a
sequence have "then" between them. Use it in a row of a list, in a foot that says what a key does,
in a tooltip or in a help page. The structured spec is [`key-caps.json`](key-caps.json).

Sources: sokkel-ui `packages/core/src/components/KeyCaps.tsx` (`KeyCaps`) and `ui/kbd.tsx` (`Kbd`,
`KbdGroup`).

## Anatomy

| Piece | What it is |
|---|---|
| container | The caps in a row, 4 apart. The row never wraps and never shrinks |
| cap | One key: 20 tall and at least as wide, 4 across, its name centered |
| then | "then" between two presses of a sequence, 6 from each |

An app gives the names of one press, one cap for each name, as any text (`⌥`, `Space`, `↑`). Or it
gives a shortcut in the form that the renderer uses (`mod-k`, `g d`). In sokkel-ui, that form is a
binding, `{ key: 'k', mod: true }`. The caps then name the keys as the keyboard of the platform
does.

## Options

- `names`: the names of the keys of one press, from the app, one cap for each name. `next` gives the
  names of a second press, after `words.then`.
- `keys`: a shortcut in the form that the renderer uses, in place of `names`. The caps then name the keys
  as the keyboard of the platform does: `⌘` on a Mac and `Ctrl` elsewhere.

## States and tokens

There is only the rest state: `muted` ground, `muted-foreground`, `radius-sm`, `text.badge`. "then"
is in `muted-foreground` at `text.help`. The part cannot be pressed and never gets the focus.

## Where sokkel-ui differs today

As of 1c0e458: built. The shortcuts dialog and the command palette draw their keys with `KeyCaps`.

## Where sokkel-gpui differs today

As of 2416157: built.
