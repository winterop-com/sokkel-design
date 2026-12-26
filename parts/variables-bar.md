# Variables bar

The bar across a dashboard's top. Its variables filter every panel. Each variable is a chip with a label,
and is a dropdown of choices or a toggle. At the bar's end are the app's controls, such as the time range
(parts/time-range-picker) and the refresh control (parts/refresh-control). The bar wraps on a narrow
screen. The structured spec is [`variables-bar.json`](variables-bar.json).

Sources: sokkel-ui `packages/core/src/components/dashboard/VariablesBar.tsx` (`VariablesBar`,
`Variable`, `VariableOption`), `ui/select.tsx`, `ui/switch.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| bar | The variables, then the end, 6 apart. The bar wraps |
| variable | A chip `density.control-sm` tall (a finger below md), 1px `border` on `field`, `radius-control`, `text.xs` |
| label | The name: 8 across on `secondary`, `muted-foreground` at 450, a `border` rule after it |
| select | parts/select's trigger at sm, bare, at least 96 wide, 8 before and 6 after; focus is a 1px `ring` inside |
| choices | The select's popup at the trigger's start, items in `text.xs` |
| toggle | A small switch, 8 in from either side |
| end | At the end of the last line, 6 apart |

## Options

`variables` (each a `select` with `id`, `label`, `value`, `options` and `onValueChange`, or a
`toggle` with `id`, `label`, `checked` and `onCheckedChange`), `end`.

## States and tokens

| State | Paint |
|---|---|
| rest | the chip on `field` in `border`, the label on `secondary` |
| focus (keyboard) | a select: a 1px `ring` inside the chip; a switch: its own outline |
| open | the choices under the select |

## Keyboard

- Tab reaches each select or switch, then the end's controls.
- Enter, Space or ArrowDown on a select opens its choices (parts/select's keys).
- Space on a switch turns it on or off.

## In cells

The form in cells comes from sokkel-tui's proposal c123. See `renderers` in the JSON.

## Words

None of its own: the labels and choices are the app's.

## Where sokkel-egui differs today

Built as of 4f501a1: `VariablesBar`, with the end's controls. See `renderers` in
[`variables-bar.json`](variables-bar.json).

## Where sokkel-tui differs today

Built as of 61a05d1: it follows its proposal c123 in cells. See `renderers` in
[`variables-bar.json`](variables-bar.json).
