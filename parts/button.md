# Button

A button: words, an icon and words, or an icon alone named by its label. A button that cannot act
now says why. A busy button keeps its place, its look and its focus. The structured spec is
[`button.json`](button.json).

Sources: sokkel-ui `packages/core/src/components/ui/button.tsx` (`Button`, `buttonVariants`) and
`IconButton.tsx`; sokkel-egui `crates/core/src/widgets/button.rs`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The pressable box: ground, a 1px edge (transparent unless the variant draws one), corners from `radius-control` |
| label | The words, on one line and never wrapped (`whitespace-nowrap`) |
| icon | A glyph before the label (`iconPlace: start`) or after it (`end`); all of an icon button |
| spinner | While `busy`: in the leading icon's place, or before the label when there is none; the label stays |
| tooltip | An icon button's `label`, a `reason`, and a `shortcut` drawn as a key; a reason shows on a tap by touch or pen too |

## Options

- `variant`: `default` (filled), `outline`, `secondary`, `ghost`, `destructive`, `link`. One filled
  button per group, the main action, last.
- `size`: `xs` `sm` `md` `lg`, the one size scale, `md` the default; `square` draws any of them
  square at its height, for an icon alone (`square-xs` to `square-lg` below).
- `busy`, `reason`, `disabled`, `destructiveHover` (the `Button` prop; `IconButton`'s `destructive`).
- `href`: the button is a link drawn as a button, a real anchor a middle click opens in a new tab
  and a screen reader names a link. With `reason` or `busy` it is drawn as the shut button, since a
  link cannot be shut.
- Icon button (`IconButton`): `label` (required: the accessible name and the tooltip, one string so
  they never drift), `tooltip`, `shortcut`, `pressed` for a toggle. It defaults to `ghost` and
  `sm`, always square, with its icon in `muted-foreground` until hovered.
- Context made explicit (rule 2): `iconPlace` stands for `has-data-[icon=inline-start|end]`,
  `opensMenu` for `aria-haspopup` and `aria-expanded`, and `inGroup` for
  `in-data-[slot=button-group]`.

## Sizes

Heights come from the control-height density tokens: `density.control-xs`, `-sm`,
`density.control`, `-lg`, 24/28/32/36 at regular and one step smaller at compact (`button.tsx`
reads them as `h-(--density-control-*)`, and the square ones as squares). Input, the select
triggers, the input group and the other controls read the same tokens, so a button beside a field
beside a select stands level at either density.

| Size | Height (regular / compact) | Pad x (with icon) | Gap | Icon | Text | Corners | Below 768 |
|---|---|---|---|---|---|---|---|
| xs | `density.control-xs` 24 / 20 | 8 (6) | 4 | 12 | `text.badge` 13/20/500 | `radius-control`, at most 10 | drawn size kept; a 44 hit area |
| sm | `density.control-sm` 28 / 24 | 10 (6) | 4 | 14 | `text.badge` | `radius-control`, at most 12 | min height `spacing-finger` (44) |
| md | `density.control` 32 / 28 | 10 (8) | 6 | 16 | `text.action` 15/22/500 | `radius-control` | min height 44 |
| lg | `density.control-lg` 36 / 32 | 10 (8) | 6 | 16 | `text.action` | `radius-control` | min height 44 |
| square-xs | square at `control-xs` | | | 12 | | at most 10 | drawn size kept; a 44 hit area |
| square-sm | square at `control-sm` | | | 16 | | at most 12 | 44 x 44 |
| square-md | square at `control` | | | 16 | | `radius-control` | 44 x 44 |
| square-lg | square at `control-lg` | | | 16 | | `radius-control` | 44 x 44 |

Below 768, xs, square or not, keeps its drawn size and takes a hit area a finger square
(`phoneHitArea: spacing-finger`), centered on them, so a row around them keeps its height. sokkel-ui
draws it as an invisible `::after` (`FINGER_HIT` in `lib/finger.ts`), and leaves it off a button
placed by its own position (`takesFinger`). Inside a group (`inGroup`), xs and sm take the full
`radius-control`. The spinner has the icon's size.

## States

| State | Reached by | Effect |
|---|---|---|
| rest | | The variant's paint |
| hover | Pointer over an enabled, idle button | The variant's hover paint |
| focus | Keyboard (`on: keyboard`, `:focus-visible`) | A `ring` outline `focus-ring-width` (2) wide, `focus-ring-offset` (2) off the box |
| pressed | Pointer down | Sinks 1px (`translate-y-px`); not when it opens a menu |
| open | Its menu is open (`aria-expanded`) | outline and ghost: `hover` ground; secondary keeps its rest |
| disabled | `reason` or `disabled` | Opacity `disabled-opacity` (0.5), no presses. With `reason` it stays in the tab order and the reason shows on hover, on focus and on a tap by touch or pen, held `tip-hold` (4000 ms) or until the next press (parts/tooltip `tap`); `disabled` alone takes it out |
| invalid | `aria-invalid` (no prop sets it) | Edge `critical/80` in both schemes, the edge alone at rest: the same issue edge every control wears |
| invalid+focus | Keyboard focus on an invalid button | The focus outline, and the invalid ring (`invalid-ring`, `critical` at 20 percent and 40 in dark, `invalid-ring-width` 3 wide), only while it has focus |
| busy | `busy` | The spinner shows. Presses are ignored. It keeps focus and its rest look at full opacity, with no hover (`aria-busy`, `aria-disabled`) |

## Tokens per variant

| Variant | Rest: ground / edge / ink | Hover |
|---|---|---|
| default | `primary` / none / `primary-foreground` | ground `primary-hover`, the paired fill that keeps `primary-foreground` at 4.5:1, which **replaces** the ground |
| outline | `background` / `border` / inherit; dark: `input/30` / `input` | ground `hover`, ink `foreground` |
| secondary | `secondary` / none / `secondary-foreground` | ground `mix(secondary, foreground 5%)` in oklch |
| ghost | none / none / inherit | ground `hover`, ink `foreground` |
| destructive | `destructive/10` (dark `/20`) / none / `destructive` | ground `destructive/20` (dark `/30`); focus edge `destructive/40` |
| link | none / none / `primary` | underlined, 4px offset |
| icon button | none / none / `muted-foreground` | ground `hover`, ink `foreground`; `pressed: true` gives ground `muted`, ink `foreground` |
| + destructiveHover | the variant's | ground `critical/10`, ink `critical-ink` |

`hover` is `foreground` at 8 percent (12 in dark) over transparent, so a hover wash shows the ground
beneath it.

## Keyboard

- Tab reaches the button. It also reaches a busy button and one with a `reason`, but not one
  `disabled` without a reason.
- Enter and Space press it, when it is enabled and not busy.
- With `href`, Enter follows the link and Space does not, as on any link.
- Focus shows the tooltip: an icon button's label, a reason, a shortcut.

## Words

A button has no words of its own. The app gives every one: the content, an icon button's `label`,
the `reason`, the `tooltip` and the `shortcut` (as `shortcutLabel` writes it).

## Renderer-specific

- **sokkel-ui:** Base UI's `Button` with `focusableWhenDisabled`. The tooltip is the library's
  (`parts/tooltip`), wrapped around the button; with a `reason` it takes a tap (`tap`), so a touch
  screen, which has no hover, shows the reason too, an `IconButton`'s as well. A `reason` is also
  the button's description: `aria-describedby` names a visually hidden copy of it, always in the
  page beside the button, so a screen reader says it whether or not the tooltip is open
  (`IconButton`'s too). The spinner is
  hidden from a screen reader, and the button says `aria-busy`. The hover expressions stay in its
  classes (`hover:bg-primary-hover`); its parts test maps each paint expression to the class it
  expects.
- **sokkel-egui:** it reads `paints` (`button.<variant>.<state>.container`) and never mixes. The
  spinner is painted, with a repaint each frame (it should stand still when motion is reduced). A busy or reasoned button keeps its focus with
  `Sense::focusable_noninteractive`. A disabled tooltip is `on_disabled_hover_text`.

## Where sokkel-egui differs today

As of d501ba6, built. The six variants at xs, sm, md and lg (ButtonSize::Md the default), icon and
trailing icon, busy, reason (hover, focus, tap), pressed, phone heights, square at every size
(Button::square: the icon alone, its label its name and tooltip), and IconButton (xs, sm, md; label
as name and tooltip, its shortcut in a key cap after the name, its reason shutting it with the
reason as its tooltip, the tooltip's side, and a longer sentence for its tooltip with
IconButton::tooltip), and inGroup (Button::grouped: the control's full corner at every size, the
group's outer corners only, one shared edge between neighbours), and href (Button::href: Role::Link;
a press or Enter opens it here, a middle click or the command key in a new tab, Space does not; shut
with reason or busy). Built since (to d501ba6): destructive_hover; opens_menu (no sink, the open
state, has-popup and expanded said); invalid (the issue edge, critical/80, and the 3 wide ring with
keyboard focus); min_width; sm's trailing pad 6 with an icon; xs's finger-square hit area on a
phone, the drawn size kept; the link's primary-ink; and the ring on keyboard focus only, on Button
and IconButton (proposal f47).

## Where sokkel-tui differs today

Built as of 1e1f151: every variant and state, icon buttons, and `inGroup`; one row at every size
(`xs`, `sm`, `md`, `lg`) with the edge glyphs and the focus ring beside its ends; `square`
(`Button::square`) for an icon alone, as an icon button always is; `href` (`Button::href`) drawn as
the button, Enter alone following it (`Button::follows` hands the address to the app) with the
address in the status line, and the shut button with `reason` or `busy`. A terminal has no new tab
or screen reader to name a link, so a link reads the main button alone, a middle click opening
nothing (proposal c79); the cells note on `href` says what stands in.

## Where sokkel-gpui differs today

As of 07075b4: partial.

- `href`: no href: a button takes a press alone, and the app opens the address.
