# Badge

A short value as a chip: a state, a version, a count, a tag. Its variants set how strong it looks. With kind, it is in one of the six kind colors: a wash with a faint edge in the color, and the color's ink. Use kind for a categorical value that a reader learns to recognize quickly (what sort of form a card is, or which domain a code belongs to). The same value has the same color in every place. The structured spec is [`badge.json`](badge.json).

Sources: sokkel-ui `packages/core/src/components/ui/badge.tsx`, `packages/core/src/lib/kind.ts (KIND_CHIP, kindOf)`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The chip: 20 tall, padded 6 across and 2 down, rounded by radius-chip, text.badge, on one line. It has a 1px edge (none, except where a variant or kind draws one). An icon, 12, is before or after the words, 4 apart. The chip is as wide as its words. |

## Options

- `variant` (`default`, `secondary`, `destructive`, `outline`, `ghost`, `link`; `default` by default): How strong it looks: default on primary, secondary on secondary, destructive on a destructive wash, outline with only an edge, ghost bare, link in primary.
- `kind` (`blue`, `green`, `jade`, `pink`, `teal`, `violet`): One of the kind colors, laid over the variant: the color's wash at 12 percent, its edge at 30, its ink. kindOf(name) always picks the same color for a name, so the same value always has the same color. The paints are the same as those of a chip's kind hue (`KIND_CHIP`, [chip](chip.md)), but a badge is not a chip.
- `children`: The words, with an icon before or after them.

## Sizes

- container: height `20`, padX `6`, padY `2`, gap `4`, radius `radius-chip`, text `text.badge`. Its icon 12 square.

## States and tokens

- rest: The chip as drawn.
- hover: The pointer is over it. Only ghost and link change, and a badge drawn as a link (then default, secondary, destructive and outline show a wash too).
- focus: Keyboard focus on a badge drawn as a link: the focus outline.
- default at rest: ground `primary`, edge `none`, ink `primary-foreground`.
- secondary at rest: ground `secondary`, edge `none`, ink `secondary-foreground`.
- destructive at rest: ground `destructive/10`, edge `none`, ink `destructive`, dark `{"ground": "destructive/20"}`.
- outline at rest: edge `border`, ink `foreground`.
- ghost at rest: edge `none`.
- ghost at hover: ground `hover`, ink `muted-foreground`.
- link at rest: edge `none`, ink `primary`.
- link at hover: underline `True`.
- kind-blue at rest: ground `kind-blue/12`, edge `kind-blue/30`, ink `kind-blue-ink`.
- kind-green at rest: ground `kind-green/12`, edge `kind-green/30`, ink `kind-green-ink`.
- kind-jade at rest: ground `kind-jade/12`, edge `kind-jade/30`, ink `kind-jade-ink`.
- kind-pink at rest: ground `kind-pink/12`, edge `kind-pink/30`, ink `kind-pink-ink`.
- kind-teal at rest: ground `kind-teal/12`, edge `kind-teal/30`, ink `kind-teal-ink`.
- kind-violet at rest: ground `kind-violet/12`, edge `kind-violet/30`, ink `kind-violet-ink`.

## Keyboard

- Tab: Reaches a badge drawn as a link (render). A plain badge does not get the focus.

## Words

None: every word is the app's.

## Where each renderer stands

- sokkel-egui: As of fc9d27e: There is no kind on the badge (its paints are on Chip as ChipTone::Kind). There is no ghost or link hover. It is never drawn as a link. There is no icon after the words. The six variants and their sizes match.
- sokkel-tui, as of f137bfe: built. It follows proposal c11: one row, with the edge in the pad cells, and
  a link badge is a tab stop. kindOf is a 32-bit FNV-1a hash of the name modulo six (blue, green, jade,
  pink, teal, violet). The spec does not name this hash.
- sokkel-gpui, as of e224d77: built.
