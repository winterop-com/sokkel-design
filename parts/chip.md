# Chip

A short value as a chip: a tag on a job, a state that has no run color, a value that is absent. Its tone says how it reads: neutral, a semantic color's wash with its own ink, outline (a hairline edge) or absent (dashed, muted). hue gives it a category's color instead, from the chart palette or a kind color. It may be a button (onSelect, a toggle with selected), a link (href), a menu's trigger (menu), and may end in a remove button (onRemove). No press on it reaches a row or a card around it. A badge says how loud a value is; a chip is a value that can be pressed, chosen, removed or opened. A status chip (sokkel-ui's StatusChip) is a chip that says a state: its status's paint is the chip variant index.json's `statuses` name for its color (`chip`), a tone for good, critical, warning, info and neutral, else the run color's own `status-*` variant, its wash at 15 percent behind its ink (skipped a dashed edge at 50). The structured spec is [`chip.json`](chip.json).

Sources: sokkel-ui `packages/core/src/components/Chip.tsx`, `packages/core/src/lib/kind.ts (KIND_CHIP)`, `packages/core/src/components/StatusChip.tsx (CHIP)`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The chip: rounded by radius-chip with a 1px edge (transparent but where a tone, hue or selection draws it), on one line, as wide as its words and never wider than its room, the words ending in an ellipsis. |
| face | What the chip says: its icon, then its words, 4 apart, padded across; the press when the chip is a button, a link or a menu's trigger, reaching over the chip's edge so it is as tall as the chip. |
| icon | Before the words, at the chip's icon size; an icon given its own size keeps it. |
| chevron | After the words of a menu's trigger, at 70 percent. |
| externalMark | After the words of an external link, an arrow up and right at 70 percent, with words for a screen reader saying it opens in a new tab. |
| remove | A button at the chip's end, its own stop in the tab order: an X, padded 2 and 2 in from the chip's end, rounded by radius-mini, in the chip's ink at 70 percent until hovered. Its paints are resolved for each variant, over that variant at rest and selected (`chip.good.rest.remove`, `chip.good.selected+hover.remove`), with `solid` for its 70 percent. |

## Options

- `tone` (`neutral`, `good`, `critical`, `warning`, `info`, `outline`, `absent`; `neutral` by default): How it reads: neutral on a faint wash; good, critical, warning and info on their color's wash at 15 percent with its ink; outline only edged; absent, dashed in border-strong around muted words, for a value that is not there.
- `hue` (`1`, `2`, `3`, `4`, `5`, `blue`, `green`, `jade`, `pink`, `teal`, `violet`): A category's color, worn in place of the tone, for chips that tell kinds apart: one of the chart palette's five, set by a theme with the charts', or a kind color, the same paints as a badge's kind. Its wash at 12 percent, its edge at 30, its ink.
- `size` (`sm`, `md`; `sm` by default): sm sits in a line of text or a table cell; md stands alone as a control does, as tall as a field or a button, and a finger tall below md.
- `mono` (`false` by default): The words in the code face, for an id, a tag or a key.
- `icon`: Drawn before the words.
- `title`: Said on hover: the whole value when the chip cuts it short, or what it means.
- `onSelect`: Makes the face a button. Its press stops at the chip.
- `selectLabel`: The button's or the link's name and tooltip, when a press does more than the words say ("Filter by harbor"); the words by default.
- `selected`: With onSelect, a toggle: the button says it is pressed, and the chip wears an edge in its own ink over a stronger wash.
- `menu`: Makes the face a menu's trigger, with a chevron after the words; a press opens the items (label, icon, onSelect, disabled, destructive) in parts/dropdown-menu's menu under the chip; an item with href is a link instead of onSelect, so a modified or middle click opens it in a new tab. It takes the place of onSelect and href.
- `menuAlign` (`start`, `center`, `end`; `start` by default): Where the menu lines up under the chip.
- `href`: Makes the face a link to what the chip names, through the app's link provider. It takes the place of onSelect.
- `external` (`false` by default): Opens href in a new tab, safely, with the external mark after the words.
- `open`: The menu open, held by the app; left out, the chip holds it (defaultOpen, onOpenChange).
- `onRemove`: Ends the chip in a remove button, named by words.remove. Its press stops at the chip.
- `children`: The words.

## Sizes

- sm: height `20`, padX `6`, gap `4`, icon `12`, text `text.badge`, radius `radius-chip`, phoneHitHeight `spacing-finger`. padX is the face's; with a remove button the face keeps only its start pad. Below md a pressable face (onSelect, href or menu) takes a hit area a finger tall across its own width (FINGER_TALL in lib/finger), drawn no larger, and the remove one across its width and its 2 on each side, so the two meet at their edge rather than overlap and a chip's area never reaches its neighbour's beside it.
- md: height `density.control`, padX `10`, gap `4`, icon `14`, text `text.xs`, radius `radius-chip`, phoneMinHeight `spacing-finger`.
- remove: padX `2`, padY `2`, radius `radius-mini`, phoneHitHeight `spacing-finger`. 2 in from the chip's end on each side (mx 2). Below md on a sm chip, a hit area a finger tall across the button and its 2 on each side, meeting the face's.

## States and tokens

- rest: The chip drawn.
- hover: The pointer is over a pressable face (its words underlined) or the remove button (washed, at full strength).
- focus: Keyboard focus on the face or the remove button: the focus outline, 1 out.
- selected: A toggle chip turned on: pressed, edged in its own ink over a stronger wash.
- neutral at rest: ground `faint/15`, ink `muted-foreground`.
- neutral at selected: ground `faint/35`, ink `foreground`, edge `foreground`.
- good at rest: ground `good/15`, ink `good-ink`.
- good at selected: ground `good/30`, ink `good-ink`, edge `good-ink`.
- critical at rest: ground `critical/15`, ink `critical-ink`.
- critical at selected: ground `critical/30`, ink `critical-ink`, edge `critical-ink`.
- warning at rest: ground `warning/15`, ink `warning-ink`.
- warning at selected: ground `warning/30`, ink `warning-ink`, edge `warning-ink`.
- info at rest: ground `info/15`, ink `info-ink`.
- info at selected: ground `info/30`, ink `info-ink`, edge `info-ink`.
- outline at rest: edge `border`, ink `foreground`.
- outline at selected: ground `faint/25`, ink `foreground`, edge `foreground`.
- absent at rest: edge `border-strong`, ink `muted-foreground`. The edge is dashed.
- hue-1 at rest: ground `chart-1/12`, edge `chart-1/30`, ink `chart-1-ink`.
- hue-2 at rest: ground `chart-2/12`, edge `chart-2/30`, ink `chart-2-ink`.
- hue-3 at rest: ground `chart-3/12`, edge `chart-3/30`, ink `chart-3-ink`.
- hue-4 at rest: ground `chart-4/12`, edge `chart-4/30`, ink `chart-4-ink`.
- hue-5 at rest: ground `chart-5/12`, edge `chart-5/30`, ink `chart-5-ink`.
- hue-blue at rest: ground `kind-blue/12`, edge `kind-blue/30`, ink `kind-blue-ink`.
- hue-green at rest: ground `kind-green/12`, edge `kind-green/30`, ink `kind-green-ink`.
- hue-jade at rest: ground `kind-jade/12`, edge `kind-jade/30`, ink `kind-jade-ink`.
- hue-pink at rest: ground `kind-pink/12`, edge `kind-pink/30`, ink `kind-pink-ink`.
- hue-teal at rest: ground `kind-teal/12`, edge `kind-teal/30`, ink `kind-teal-ink`.
- hue-violet at rest: ground `kind-violet/12`, edge `kind-violet/30`, ink `kind-violet-ink`.
- hue-1 at selected: ground `chart-1-ink/20`, edge `chart-1-ink`, ink `chart-1-ink`.
- hue-2 at selected: ground `chart-2-ink/20`, edge `chart-2-ink`, ink `chart-2-ink`.
- hue-3 at selected: ground `chart-3-ink/20`, edge `chart-3-ink`, ink `chart-3-ink`.
- hue-4 at selected: ground `chart-4-ink/20`, edge `chart-4-ink`, ink `chart-4-ink`.
- hue-5 at selected: ground `chart-5-ink/20`, edge `chart-5-ink`, ink `chart-5-ink`.
- hue-blue at selected: ground `kind-blue-ink/20`, edge `kind-blue-ink`, ink `kind-blue-ink`.
- hue-green at selected: ground `kind-green-ink/20`, edge `kind-green-ink`, ink `kind-green-ink`.
- hue-jade at selected: ground `kind-jade-ink/20`, edge `kind-jade-ink`, ink `kind-jade-ink`.
- hue-pink at selected: ground `kind-pink-ink/20`, edge `kind-pink-ink`, ink `kind-pink-ink`.
- hue-teal at selected: ground `kind-teal-ink/20`, edge `kind-teal-ink`, ink `kind-teal-ink`.
- hue-violet at selected: ground `kind-violet-ink/20`, edge `kind-violet-ink`, ink `kind-violet-ink`.
- status-succeeded at rest: ground `status-succeeded/15`, ink `status-succeeded-ink`.
- status-failed at rest: ground `status-failed/15`, ink `status-failed-ink`.
- status-running at rest: ground `status-running/15`, ink `status-running-ink`.
- status-queued at rest: ground `status-queued/15`, ink `status-queued-ink`.
- status-pending at rest: ground `status-pending/15`, ink `status-pending-ink`.
- status-waiting at rest: ground `status-waiting/15`, ink `status-waiting-ink`.
- status-cancelled at rest: ground `status-cancelled/15`, ink `status-cancelled-ink`.
- status-skipped at rest: edge `status-skipped/50`, ink `status-skipped-ink`. The edge is dashed.
- status-completed-with-errors at rest: ground `status-completed-with-errors/15`, ink `status-completed-with-errors-ink`.
- face at rest: underline `False`.
- face at hover: underline `True`.
- remove at rest: ink `inherit`, opacity `0.7`.
- remove at hover: ground `hover`, opacity `1`.

The status variants have no remove button (`variantsWithout`): a status chip is never removed, so its remove paints are not resolved.

## Keyboard

- Tab: Reaches the face when it is a button, a link or a menu's trigger, then the remove button; a plain chip takes no focus.
- Enter, Space (the face has focus): Presses the face (selects, toggles, follows the link or opens the menu) without pressing a row or a card around the chip.
- Enter, Space (the remove button has focus): Removes the chip, without pressing a row or a card around it.
- ArrowDown (the face is a menu's trigger): Opens the menu, as parts/dropdown-menu's trigger does.

## Words

- `remove` (`chip.remove`): "Remove"
- `newTab` (`chip.newTab`): "opens in a new tab"

## In cells

As a menu's trigger the chip ends in a column and `chevron-down`; a press, Enter, Space or Down
opens its items as parts/dropdown-menu's popup under the chip, lined up as `menuAlign` says (its
start by default), at least the chip's width and 16 columns (128 px). Only the menu is written in
its cells yet (sokkel-tui's proposal c61).

## sokkel-ui only

- words.remove may be a function of the chip's words ("Remove harbor").
- Any other attribute of a span and ref go to the root, so a chip can be a tooltip or popover trigger's render target.
- The menu is parts/dropdown-menu (Base UI's), loaded when first opened.

## Where each renderer stands

- sokkel-tui, as of ebfa6e0: built. As proposal c11 reads it, with the remove and the selected chip,
  at sm and md; absent's dashed edge drawn whole in border-strong. Its own dropdown menu under the
  chip (c61). A status chip (`Chip::status`) wears the variant index.json's statuses name, with no
  selected paint and no remove button.
- sokkel-egui, as of 43beebd: built. Drawn from the resolved chip paints: tones, hues, the status
  variants (`ChipTone::Status`, a state no map knows in neutral's), both sizes (`ChipSize::Sm`, the
  default, and `Md`), the faces, the remove button and the keys. Its dash is 3 on 3, and
  words.remove a string (a function of the words is sokkel-ui's).
- sokkel-gpui, as of e224d77: built.
