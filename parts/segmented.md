# Segmented

A choice from a small fixed set, drawn as one control with every option in view: a group of
pressed buttons, the chosen one marked by the variant's look. Every option takes an equal share, as
wide as the widest label, or with `optionWidth="content"` is as wide as its own label, every label
with the same padding; `fill` stretches the control to its container, and where the room is
narrower than the options they wrap onto more lines, each shared out evenly, so the control never
overflows. An option may carry a dot, an icon, a count and a hint, stand as its icon alone, or be
off on its own. `sm` is a settings row's or a toolbar's control; `md` stands beside a form field at
its height and becomes a grid two wide on a phone. The structured spec is
[`segmented.json`](segmented.json).

Sources: sokkel-ui `packages/core/src/components/Segmented.tsx` (`Segmented`, `SegmentedProps`,
`Segment`, `SegmentedVariant`, `SegmentedOptionWidth`), `ui/tooltip.tsx` and `lib/finger.ts` (the hint's tooltip and its
finger hit area); stories in Patterns/Controls.

## Anatomy

| Piece | What it is |
|---|---|
| frame | The group, named by `label` (role group), in the variant's frame. track: `muted` with a 1px `border` edge (`background` and `border-strong` in dark), `radius-control`, 1 inside its edge. tint: no frame, the options 2 apart. outline: a 1px `border-strong` edge and dividers, `radius-control`, clipping. solid: a 1px `border` edge, `radius-control`, clipping. At sm as wide as its options, or its container's width with `fill`; at md a row at least `density.control` tall from breakpoint-md, and below it a grid two wide filling the row |
| option | A button, pressed while it is the value, its face centred. At sm every labelled option is as wide as the widest labelled face (the faces laid over each other in one cell, nothing measured); with `optionWidth` `content` each is as wide as its own face and its padding, and with `fill` or on a wrapped line every option grows by the same amount, so the room around every label stays equal; at least a finger tall below breakpoint-md and from it `density.control-sm` less the frame's edge and inset. At md the options share the row from breakpoint-md, at least `density.control-sm` tall; below it each cell is a finger tall, an odd last option spanning both |
| face | Its dot, its icon, its label, its count, 6 apart; with `iconOnly` the icon alone |
| dot | parts/dot at sm (6 across) in the option's `dot` color, before the label |
| icon | The option's icon at 14, in its ink |
| iconOnly | The icon alone, 6 each side, as wide as its icon rather than taking a share, and at least a finger wide below breakpoint-md so its hit area stays inside the control. Its label names it to a screen reader and shows in its tooltip |
| count | After the label: the count in the mono face at 400, tabular, in the option's ink at 70 percent |
| hint | A tooltip on hover and focus: the option's `hint`, else an icon-only option's label. Below breakpoint-md the trigger carries a finger-square hit area, an invisible `::after` centred on it |

## Options

`label`, `id`, `value` with `onValueChange`, `options` (`{ value, label, disabled?, hint?, count?,
dot?, icon?, iconOnly? }`), `size` (`sm` default, `md`), `variant` (`track` default, `tint`,
`outline`, `solid`), `optionWidth` (`equal` default: every labelled option as wide as the widest
label; `content`: each as wide as its own label with the same padding, for labels of very different
lengths), `fill` (off), `disabled` (off).

## Sizes

- sm: frame `density.control-sm` from breakpoint-md, option padX `10` (`6` icon-only), `text.xs`,
  icon `14`, gap `6`; a finger tall below breakpoint-md, an icon-only option a finger wide.
- md: frame at least `density.control`, options at least `density.control-sm`, padX `12`,
  `text.sm`, icon `14`, gap `6`; below breakpoint-md a grid two wide, each cell a finger tall.

## States and tokens

| State | Paint |
|---|---|
| rest | An option not the value: `muted-foreground`, no ground |
| hover | track: `foreground/5`; tint, outline, solid: `hover`; the ink `foreground` |
| chosen | track: `card` (`input/50` in dark), `foreground`, a 1px `border-strong` ring (`input` in dark), the node shadow in light. tint: `primary/15`, `primary-ink`. outline: `secondary`, `foreground`. solid: `primary`, `primary-foreground`. Each at 450 |
| off | An option that cannot be chosen: `faint`, no hover, the not-allowed pointer; still focusable so its hint can say why |
| disabled | The whole control at `disabled-opacity`, its options out of the tab order |
| keyFocus | The focus outline in `ring`, `focus-ring-width`, 1 off, drawn over the neighbours |

## Keyboard

- Tab moves to the next option; every option is in the tab order, an off one included.
- Enter or Space chooses the focused option; on an off option it does nothing.

## Words

None of its own: the label and each option's label, hint and count are the app's.

## In cells

One row a line at `sm` and `md` alike. A cell at each end of the frame and one between two options:
`track` draws `edge-start` and `edge-end` in the frame's edge on its ground, `outline` the ends and
the box's `down` between options in `border-strong`, `solid` the ends in `border`, and `tint` no ends,
a blank column between options. An option is its face with a column each side; the dot
(`status-dot`), the icon, the label and the count a column apart. The chosen option is on its
variant's chosen ground, in reverse video without color (450 is not bold in a cell). Disabled draws
the frame in its faded paint and every option in parts/text-field's disabled ink, the chosen one
keeping its chosen ground. Focus is `focus-ring-start` and `focus-ring-end` either side of the
option; the hint is said in the status line. Where the room is narrower than the options they wrap
onto even rows, each its own frame (proposal c43). `md` below breakpoint-md is the grid two options
wide across the width given, an odd last option spanning both, each row its own frame and the
options sharing it evenly; the app gives the part the window's width class, as it gives a dialog's
phone fit, and given none the part reads the window as wide (proposal c77). The width class stays the
cell renderer's own: sokkel-ui reads the window by a media query and sokkel-egui by the window's
width, so only a renderer that never sees the window takes it from the app; `breakpoint-md` names
the line, and index.json carries no width class of its own.

## Where sokkel-egui and sokkel-tui differ today

- sokkel-egui, as of 8aa9603: built. Segmented draws the four variants, sm and md (a grid two
  wide below breakpoint-md), dots, icons and icon-only options, counts, a hint on any option on
  hover and keyboard focus, off options that stay focusable, fill and wrapping, disabled on the
  whole control, the group's name, the track thumb's node shadow and the focus outline over its
  neighbours, and optionWidth content (SegmentedOptionWidth::Content).
- sokkel-tui, as of e4527df: built. Segmented: track, tint, outline and solid at sm and md, dots,
  counts, icons, an icon alone, off options, fill, wrapping onto even rows, focus ring, disabled. md
  below breakpoint-md as its cells note reads it (c77): the app gives the window's width class, and
  md in a narrow window is a grid two options wide across the width it is given, an odd last option
  spanning both, each row its own frame, the options sharing a row evenly; without it the part reads
  the window as wide.
