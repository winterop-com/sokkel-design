# Key caps

The keys to press, each as a small cap: the keys of one press side by side, and the presses of a
sequence with "then" between them. For a row of a list, a foot that says what a key does, a tooltip
or a help page. The structured spec is [`key-caps.json`](key-caps.json).

Sources: sokkel-ui `packages/core/src/components/KeyCaps.tsx` (`KeyCaps`) and `ui/kbd.tsx` (`Kbd`,
`KbdGroup`).

## Anatomy

| Piece | What it is |
|---|---|
| container | The caps in a row, 4 apart, never wrapping and never shrinking |
| cap | One key: 20 tall and at least as wide, 4 across, its name centered |
| then | "then" between two presses of a sequence, 6 from each |

An app gives the names of one press, one cap each, as any text (`⌥`, `Space`, `↑`); or a shortcut as
the renderer writes one (`mod-k`, `g d`; in sokkel-ui a binding, `{ key: 'k', mod: true }`), which is named as the platform's keyboard writes its keys.

## States and tokens

Only at rest: `muted` ground, `muted-foreground`, `radius-sm`, `text.badge`; "then" in
`muted-foreground` at `text.help`. It is never pressed and takes no focus.

## Where sokkel-ui differs today

As of 1c0e458: built. The shortcuts dialog and the command palette draw their keys with `KeyCaps`.

## Where sokkel-gpui differs today

As of 2416157: built.
