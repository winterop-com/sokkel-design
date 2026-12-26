# Tooltip

The library's one tooltip: a short line about a control, in a small inverted box beside it with an arrow
toward it. It shows when the pointer has rested on the control for 500 ms, or at once while the control
has keyboard focus. It closes when both leave.

It names an icon button, tells why a control is off (a button's `reason`), and names a collapsed rail's
entries. It can add the key that does the same. A touch screen has no hover: there, a tap on a disabled
button shows its reason (`tap`). The structured spec is [`tooltip.json`](tooltip.json).

Sources: sokkel-ui `packages/core/src/components/ui/tooltip.tsx` (`Tooltip`, `TooltipTrigger`,
`TooltipContent`, `TooltipProvider`), `ui/kbd.tsx` (`Kbd`, the key cap inside the box) and
`lib/finger.ts` (`FINGER_HIT`, `takesFinger`) and `lib/tap-tip.ts` (`tapTip`, what a tap does). sokkel-egui: `crates/core/src/widgets/overlay.rs`
(`tooltip`, `tooltip_shown`).

## Anatomy

| Piece | What it is |
|---|---|
| trigger | The control that the tooltip is about. Below 768, it has a finger's hit area, centered, and keeps its drawn size. The hit area is the trigger's own. The part that draws the trigger gives it (parts/button and the other parts that draw a trigger), and the tooltip does not add it. The web's `TooltipTrigger` gives one to an element that the app gives it. In immediate mode, a tooltip is laid on its trigger after the trigger was drawn and sensed, so there it cannot give one. A trigger that the app draws itself takes its finger hit area as the library's own controls do (open questions, decision 15) |
| box | The line on the `foreground` ground in the `background` ink. It is as wide as its words up to 320, then it wraps. By default, it is above the trigger, 6 away, centered, so the arrow clears the trigger |
| arrow | A 10 square turned 45 degrees at the box's edge toward the trigger, in the box's ground |
| keys | A key cap after the words, on a wash of the background over the box |

## Options

- `side` (`top` by default, then `bottom`, `left`, `right`, `inline-start`, `inline-end`) and `align`
  (`center` by default, `start`, `end`). The box moves to the other side when there is no room.
- `sideOffset` (6), `delay`, `open`, and keys (`Kbd`) after the words.
- `tap`: a tap by touch or pen on the trigger shows the box too. It is for a trigger where a tap does
  nothing else, such as a disabled button that tells why. The box stays for `tip-hold` (4000 ms), until
  the next press anywhere, or until the next tap on the trigger. A mouse press does nothing more; hover
  and focus show the box as always. A button with a `reason` sets it (parts/button).
- **Delay:** a tooltip waits 500 ms under a resting pointer. This is the primitive's own default, so it
  applies with or without a `TooltipProvider`. A provider's tooltips share one delay group: after one has
  shown, a neighbor shows at once. Keyboard focus shows the tooltip at once.

## Sizes

| | Value |
|---|---|
| box | 12 across, 6 down, 6 between the words and the keys; `text.help`; `radius-md`; at most 320 wide; with keys, its end pads 6 |
| arrow | 10 square, `radius-mini`, half of it past the box's edge |
| keys | 20 tall, at least 20 wide, 4 across; `text.badge`; `radius-sm` |
| trigger | a `spacing-finger` hit area below 768, the trigger's own (parts/button's `phoneHitArea` and `phoneMinHeight`) |

Nothing varies by density.

## States and tokens

| State | Paint |
|---|---|
| rest | not shown |
| open | box: ground `foreground`, ink `background`, `radius-md`, no edge and no shadow. arrow: `foreground`. keys: ground `background/20` (`background/10` in dark), ink `background`, `radius-sm` |

## Keyboard

- Tab onto the trigger shows the box while the focus stays.
- Escape hides it; the focus stays on the trigger.

## Words

None of its own. The app gives the line (what the control does, or why it is off) and the keys. The keys
never give anything that is given nowhere else.

## Renderer-specific

- **sokkel-ui:** This is Base UI's Tooltip, a portal, shown on hover and on `focus-visible`. It moves to
  the other side when there is no room.
  - `TooltipTrigger` adds the finger hit area unless its `render` element places itself or draws its own
    `::after`. `TooltipTrigger` waits `TOOLTIP_DELAY` (500) by default, or its provider's delay.
  - A `Button`'s reason and an `IconButton`'s name show in the tooltip. A `Button`'s reason is also its
    description (`aria-describedby`).
  - `Tooltip` keeps its open state itself, so that a tap can open it. Base UI's root is controlled (or
    is as `open` gives).
  - With `tap`, `TooltipTrigger` tells the tooltip of a press that ends on it. It uses `pointerup`,
    which a disabled Base UI button still gets when it drops its own press and click. A press by touch
    or pen shows the tooltip. A second tap, Base UI's outside press or `TIP_HOLD` (from `tip-hold`)
    closes it. While a tap holds the tooltip open, a hover's close is refused, because a pen that lifts
    reports one.
  - The rail's collapsed entries and `SwitchField`'s help mark show in the tooltip too. No part draws a
    tooltip of its own.
- **sokkel-egui:** `Tooltip::new(text)` has `side`, `align` and `keys`, and shows with `.show(response)`.
  `tooltip(response, text)` and `tooltip_shown(response, text)` are its short forms, and `tooltip_group`
  shares one delay group. It is egui's `Popup` (`PopupKind::Tooltip`), and moves to the other side where
  there is no room. The delay counts from the first frame in which the pointer is over the trigger. The
  tooltip is laid on a `Response` after its trigger was laid out and sensed. Thus it cannot make the
  trigger's hit area larger, and the library's controls take a finger on a phone themselves (proposal f2).

## Where sokkel-egui stands

As of d501ba6, built. It draws the inverted box (12 by 6, radius-md, text.help, at most 320) 6 from its
trigger. Its arrow is a 10 square turned 45 degrees in tooltip.base.rest.arrow's ground, with its center 2
inside the side that faces the trigger. It shows after 500 ms under the pointer, at once on keyboard
focus, and on tap with tip-hold. It has side (top, bottom, left, right, inline-start, inline-end) and
align with fallbacks, top by default, key caps, delay group and Escape.

The finger hit area is the trigger's own. The library's controls take one. A trigger that the app
draws has what the app gives it (proposal f2, accepted in open questions, decision 15).

## Where sokkel-tui differs today

As of 64f4b19: built. The status line shows the tip while its trigger has keyboard focus (principle 23).

## Where sokkel-gpui differs today

As of e224d77: built. Tooltip::tap shows the tip on a tap. Only gpui's iOS and web platforms can tell a finger
from a pointer, so it works only there.
