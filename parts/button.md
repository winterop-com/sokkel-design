# Button

A button: words, an icon and words, or an icon alone that its label names. A button that cannot act
now says why. A busy button keeps its place, its look and its focus. The structured spec is
[`button.json`](button.json).

Sources: sokkel-ui `packages/core/src/components/ui/button.tsx` (`Button`, `buttonVariants`) and
`IconButton.tsx`; sokkel-egui `crates/core/src/widgets/button.rs`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The box that is pressed: ground, a 1px edge (transparent unless the variant draws one), corners from `radius-control` |
| label | The words, on one line and never wrapped (`whitespace-nowrap`) |
| icon | A glyph before the label (`iconPlace: start`) or after it (`end`); all of an icon button |
| spinner | While `busy`: in the leading icon's place, or before the label when there is none; the label stays |
| tooltip | An icon button's `label`, a `reason`, and a `shortcut` drawn as a key. A reason also shows on a tap by touch or pen |

## Options

- `variant`: `default` (filled), `outline`, `secondary`, `ghost`, `destructive`, `link`. A group has
  one filled button. It is the main action, and it is last.
- `size`: `xs` `sm` `md` `lg`, the one size scale, with `md` as the default. `square` draws any of
  them square at its height, for an icon alone (`square-xs` to `square-lg` below).
- `busy`, `reason`, `disabled`, `destructiveHover` (the `Button` prop; `IconButton`'s `destructive`).
- `href`: the button is a link drawn as a button. It is a real anchor: a middle click opens it in a new
  tab, and a screen reader names it a link. With `reason` or `busy` it is drawn as the button that
  does not act, because a link cannot be disabled.
- Icon button (`IconButton`): `label` (required), `tooltip`, `shortcut`, and `pressed` for a toggle.
  The `label` is the accessible name and the tooltip, one string, so that the two are always the same.
  An icon button defaults to `ghost` and `sm`, and is always square. Its icon is in `muted-foreground`
  until the pointer is over it.
- Context made explicit (rule 2): `iconPlace` replaces `has-data-[icon=inline-start|end]`.
  `opensMenu` replaces `aria-haspopup` and `aria-expanded`. `inGroup` replaces
  `in-data-[slot=button-group]`.

## Sizes

Heights come from the control-height density tokens: `density.control-xs`, `-sm`,
`density.control`, `-lg`. They are 24/28/32/36 at regular and one step smaller at compact.
`button.tsx` reads them as `h-(--density-control-*)`, and the square ones as squares. Input, the select
triggers, the input group and the other controls read the same tokens. Thus a button, a field and a
select side by side are level at either density.

| Size | Height (regular / compact) | Pad x (with icon) | Gap | Icon | Text | Corners | Below 768 |
|---|---|---|---|---|---|---|---|
| xs | `density.control-xs` 24 / 20 | 8 (6) | 4 | 12 | `text.badge` 13/20/500 | `radius-control`, at most 10 | drawn size kept, with a 44 touch target |
| sm | `density.control-sm` 28 / 24 | 10 (6) | 4 | 14 | `text.badge` | `radius-control`, at most 12 | min height `spacing-finger` (44) |
| md | `density.control` 32 / 28 | 10 (8) | 6 | 16 | `text.action` 15/22/500 | `radius-control` | min height 44 |
| lg | `density.control-lg` 36 / 32 | 10 (8) | 6 | 16 | `text.action` | `radius-control` | min height 44 |
| square-xs | square at `control-xs` | | | 12 | | at most 10 | drawn size kept, with a 44 touch target |
| square-sm | square at `control-sm` | | | 16 | | at most 12 | 44 x 44 |
| square-md | square at `control` | | | 16 | | `radius-control` | 44 x 44 |
| square-lg | square at `control-lg` | | | 16 | | `radius-control` | 44 x 44 |

Below 768, xs, square or not, keeps its drawn size. It takes a touch target that is a finger square
(`phoneHitArea: spacing-finger`), centered on it, so a row around it keeps its height. In sokkel-ui, the
target is an invisible `::after` (`FINGER_HIT` in `lib/finger.ts`). A button that is placed by its own
position does not get one (`takesFinger`). Inside a group (`inGroup`), xs and sm take the
full `radius-control`. The spinner has the size of the icon.

## States

| State | Reached by | Effect |
|---|---|---|
| rest | | The variant's paint |
| hover | The pointer is over an enabled, idle button | The variant's hover paint |
| focus | Keyboard (`on: keyboard`, `:focus-visible`) | A `ring` outline `focus-ring-width` (2) wide, `focus-ring-offset` (2) off the box |
| pressed | Pointer down | Sinks 1px (`translate-y-px`), but not when it opens a menu |
| open | Its menu is open (`aria-expanded`) | outline and ghost: `hover` ground. secondary keeps its rest look |
| disabled | `reason` or `disabled` | Opacity `disabled-opacity` (0.5), no presses. With `reason` it stays in the tab order, and the reason shows on hover, on focus and on a tap by touch or pen. After a tap it stays for `tip-hold` (4000 ms) or until the next press (parts/tooltip `tap`). `disabled` alone takes the button out of the tab order |
| invalid | `aria-invalid` (no prop sets it) | Edge `critical/80` in both schemes. At rest, only the edge shows. It is the same issue edge that every control has |
| invalid+focus | Keyboard focus on an invalid button | The focus outline and the invalid ring, only while the button has the focus. The ring is `invalid-ring` (`critical` at 20 percent, and 40 in dark), `invalid-ring-width` 3 wide |
| busy | `busy` | The spinner shows. Presses are ignored. The button keeps the focus and its rest look at full opacity, with no hover (`aria-busy`, `aria-disabled`) |

## Tokens per variant

| Variant | Rest: ground / edge / ink | Hover |
|---|---|---|
| default | `primary` / none / `primary-foreground` | ground `primary-hover`, which **replaces** the ground. It is the paired fill that keeps `primary-foreground` at 4.5:1 |
| outline | `background` / `border` / inherit; dark: `input/30` / `input` | ground `hover`, ink `foreground` |
| secondary | `secondary` / none / `secondary-foreground` | ground `mix(secondary, foreground 5%)` in oklch |
| ghost | none / none / inherit | ground `hover`, ink `foreground` |
| destructive | `destructive/10` (dark `/20`) / none / `destructive` | ground `destructive/20` (dark `/30`); focus edge `destructive/40` |
| link | none / none / `primary-ink` | underlined, 4px offset |
| icon button | none / none / `muted-foreground` | ground `hover`, ink `foreground`; `pressed: true` gives ground `muted`, ink `foreground` |
| + destructiveHover | the variant's | ground `critical/10`, ink `critical-ink` |

`hover` is `foreground` at 8 percent (12 in dark) over transparent. Thus the ground below shows through
a hover wash.

## Keyboard

- Tab reaches the button. It also reaches a busy button and one with a `reason`. It does not reach a
  button that is `disabled` without a reason.
- Enter and Space press the button when it is enabled and not busy.
- With `href`, Enter follows the link and Space does not, as on any link.
- Focus shows the tooltip: an icon button's label, a reason, a shortcut.

## Words

A button has no words of its own. The app gives them all: the content, an icon button's `label`,
the `reason`, the `tooltip` and the `shortcut` (as `shortcutLabel` writes it).

## Renderer-specific

- **sokkel-ui:** Base UI's `Button` with `focusableWhenDisabled`.
  - The tooltip is the library's (`parts/tooltip`), wrapped around the button. With a `reason` it opens
    on a tap (`tap`), so a touch screen, which has no hover, shows the reason too. This is also true of
    `IconButton`.
  - A `reason` is also the description of the button: `aria-describedby` names a visually hidden copy of
    it. The copy is always in the page beside the button (for `IconButton` too). Thus a screen reader
    reads it, whether the tooltip is open or not.
  - The spinner is hidden from a screen reader, and the button has `aria-busy`. The hover expressions
    stay in its classes (`hover:bg-primary-hover`). Its parts test maps each paint expression to the
    class that it expects.
- **sokkel-egui:** it reads `paints` (`button.<variant>.<state>.container`) and never mixes. The
  spinner is painted, with a repaint in each frame (it should not move with reduced motion). A busy
  button, or one with a reason, keeps its focus with `Sense::focusable_noninteractive`. The tooltip of a
  disabled button is `on_disabled_hover_text`.

## Where sokkel-egui differs today

As of d501ba6, built. These are drawn:

- The six variants at xs, sm, md and lg (ButtonSize::Md is the default).
- Icon and trailing icon, busy, reason (hover, focus, tap), pressed and phone heights.
- Square at every size (Button::square): the icon alone, with its label as its name and tooltip.
- IconButton (xs, sm, md), with its label as name and tooltip, and its shortcut in a key cap after the
  name. Its reason disables it and is then its tooltip. The app sets the side of the tooltip, and a
  longer sentence for it with IconButton::tooltip.
- inGroup (Button::grouped): the control's full corner at every size, only on the outer corners of the
  group. Neighbors share one edge.
- href (Button::href), with Role::Link. A press or Enter opens it here. A middle click, or a press with
  the command key, opens it in a new tab. Space does not open it. With reason or busy it does not act.

These are built since (to d501ba6):

- destructive_hover
- opens_menu: no sink, the open state, and has-popup and expanded for a screen reader
- invalid: the issue edge, critical/80, and the 3 wide ring with keyboard focus
- min_width
- the trailing pad of sm, 6 with an icon
- the finger-square touch target of xs on a phone, with the drawn size kept
- the link's primary-ink
- the ring on keyboard focus only, on Button and IconButton (proposal f47).

## Where sokkel-tui differs today

Built as of 1e1f151: every variant and state, icon buttons, and `inGroup`. It is one row at every size
(`xs`, `sm`, `md`, `lg`), with the edge glyphs and the focus ring beside its ends. `square`
(`Button::square`) is for an icon alone, and an icon button is always square.

`href` (`Button::href`) is drawn as the button, with the address in the status line. Only Enter follows
it (`Button::follows` gives the address to the app). With `reason` or `busy` it is the button that does
not act. A terminal has no new tab, and no screen reader to name a link. Thus a link reads the main
button alone, and a middle click opens nothing (proposal c79). The cells note on `href` tells what
replaces these.

## Where sokkel-gpui differs today

As of e224d77: built.
