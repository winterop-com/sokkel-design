# Segmented

A choice from a small fixed set, drawn as one control with every option in view. It is a group of pressed
buttons, and the variant's look marks the chosen one. Every option takes an equal share, as wide as the
widest label. With `optionWidth="content"`, each option is as wide as its own label, and every label has
the same padding.

`fill` stretches the control to its container. Where the room is narrower than the options, they wrap onto
more lines, and the options share each line evenly. Thus the control never overflows.

An option can have a dot, an icon, a count and a hint. It can be its icon alone, or be off on its own.
`sm` is a settings row's or a toolbar's control. `md` is beside a form field at its height, and becomes a
grid two wide on a phone. The structured spec is [`segmented.json`](segmented.json).

Sources: sokkel-ui `packages/core/src/components/Segmented.tsx` (`Segmented`, `SegmentedProps`,
`Segment`, `SegmentedVariant`, `SegmentedOptionWidth`), `ui/tooltip.tsx` and `lib/finger.ts` (the hint's tooltip and its
finger hit area); stories in Patterns/Controls.

## Anatomy

| Piece | What it is |
|---|---|
| frame | The group, named by `label` (role group), in the variant's frame. track: `muted` with a 1px `border` edge (`background` and `border-strong` in dark), `radius-control`, 1 inside its edge. tint: no frame, the options 2 apart. outline: a 1px `border-strong` edge and dividers, `radius-control`, clipping. solid: a 1px `border` edge, `radius-control`, clipping. At sm, it is as wide as its options, or as its container with `fill`. At md, it is a row at least `density.control` tall from breakpoint-md; below that, it is a grid two wide that fills the row |
| option | A button, pressed while it is the value, with its face centered. At sm, every labeled option is as wide as the widest labeled face. The faces are laid over each other in one cell, and nothing is measured. With `optionWidth` `content`, each is as wide as its own face and its padding. With `fill`, or on a wrapped line, every option grows by the same amount, so the room around every label stays equal. Below breakpoint-md, an option is at least a finger tall. From it, an option is at least `density.control-sm` tall less the frame's edge and inset. At md, the options share the row from breakpoint-md, at least `density.control-sm` tall. Below it, each cell is a finger tall, and an odd last option spans both |
| face | Its dot, its icon, its label, its count, 6 apart; with `iconOnly` the icon alone |
| dot | parts/dot at sm (6 across) in the option's `dot` color, before the label |
| icon | The option's icon at 14, in its ink |
| iconOnly | The icon alone, 6 each side. It is as wide as its icon and does not take a share. Below breakpoint-md, it is at least a finger wide, so its hit area stays inside the control. A screen reader reads its label as its name, and its tooltip shows the label |
| count | After the label: the count in the mono face at 400, tabular, in the option's ink at 70 percent |
| hint | A tooltip on hover and focus: the option's `hint`, else an icon-only option's label. Below breakpoint-md, the trigger has a finger-square hit area, an invisible `::after` centered on it |

## Options

`label`, `id`, `value` with `onValueChange`, `options` (`{ value, label, disabled?, hint?, count?, dot?,
icon?, iconOnly? }`), `size` (`sm` default, `md`), `variant` (`track` default, `tint`, `outline`,
`solid`), `optionWidth` (`equal` default, `content`), `fill` (off), `disabled` (off).

With `optionWidth` `equal`, every labeled option is as wide as the widest label. With `content`, each is
as wide as its own label with the same padding, for labels of very different lengths.

## Sizes

- sm: frame `density.control-sm` from breakpoint-md, option padX `10` (`6` icon-only), `text.xs`,
  icon `14`, gap `6`; a finger tall below breakpoint-md, an icon-only option a finger wide.
- md: frame at least `density.control`, options at least `density.control-sm`, padX `12`,
  `text.sm`, icon `14`, gap `6`; below breakpoint-md a grid two wide, each cell a finger tall.

## States and tokens

| State | Paint |
|---|---|
| rest | An option that is not the value: `muted-foreground`, no ground |
| hover | track: `foreground/5`; tint, outline, solid: `hover`; the ink `foreground` |
| chosen | track: `card` (`input/50` in dark), `foreground`, a 1px `border-strong` ring (`input` in dark), the node shadow in light. tint: `primary/15`, `primary-ink`. outline: `secondary`, `foreground`. solid: `primary`, `primary-foreground`. Each at 450 |
| off | An option that the user cannot choose: `faint`, no hover, the not-allowed pointer. It can still get the focus, so its hint can tell why |
| disabled | The whole control at `disabled-opacity`, with its options out of the tab order |
| keyFocus | The focus outline in `ring`, `focus-ring-width`, 1 off, drawn over the neighbors |

## Keyboard

- Tab moves to the next option. Every option is in the tab order, and an off one is too.
- Enter or Space chooses the focused option. On an off option, it does nothing.

## Words

None of its own: the label and each option's label, hint and count are the app's.

## In cells

Each line is one row, at `sm` and `md` alike. There is a cell at each end of the frame and one between two
options. `track` draws `edge-start` and `edge-end` in the frame's edge on its ground. `outline` draws the
ends, and the box's `down` between options, in `border-strong`. `solid` draws the ends in `border`. `tint`
draws no ends, and has a blank column between options.

An option is its face with a column each side. The dot (`status-dot`), the icon, the label and the count
are a column apart. The chosen option is on its variant's chosen ground, or in reverse video without color
(450 is not bold in a cell). Disabled draws the frame in its faded paint and every option in
parts/text-field's disabled ink, and the chosen one keeps its chosen ground. Focus is `focus-ring-start`
and `focus-ring-end` on either side of the option. The status line shows the hint.

Where the room is narrower than the options, they wrap onto even rows, each with its own frame (proposal
c43). `md` below breakpoint-md is the grid two options wide across the given width. An odd last option
spans both, each row has its own frame, and the options share it evenly. The app gives the part the
window's width class, as it gives a dialog's phone fit. Without it, the part reads the window as wide
(proposal c77).

The width class stays the cell renderer's own. sokkel-ui reads the window by a media query, and
sokkel-egui reads it by the window's width. Thus only a renderer that never sees the window gets the class
from the app. `breakpoint-md` names the line, and index.json has no width class of its own.

## Where each renderer stands

- sokkel-egui, as of 8aa9603: built. Segmented draws the four variants, sm and md (a grid two wide below
  breakpoint-md), dots, icons and icon-only options, and counts. Any option can have a hint on hover and
  keyboard focus, and off options can still get the focus. It has fill and wrapping, disabled on the whole
  control, and the group's name. It has the track thumb's node shadow, the focus outline over its
  neighbors, and optionWidth content (SegmentedOptionWidth::Content).
- sokkel-tui, as of e996bdf: built.
  - Segmented has track, tint, outline and solid at sm and md, dots, counts, icons, an icon alone, and off
    options. It has fill, wrapping onto even rows, the focus ring and disabled.
  - md below breakpoint-md follows its cells note (c77): the app gives the window's width class. In a
    narrow window, md is a grid two options wide across the width that it is given. An odd last option
    spans both, each row has its own frame, and the options share a row evenly. Without the width class,
    the part reads the window as wide.
  - With optionWidth content, each labelled option is as wide as its own face. Every option grows by the
    same amount with fill, or where the options wrap (Segmented::option_width).
- sokkel-gpui, as of e224d77: built.
