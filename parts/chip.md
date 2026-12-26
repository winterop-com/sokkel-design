# Chip

A short value as a chip: a tag on a job, a state that has no run color, a value that is absent. Its tone gives its meaning: neutral, a semantic color's wash with its own ink, outline (a hairline edge) or absent (dashed, muted). hue gives it a category's color instead, from the chart palette or a kind color. It can be a button (onSelect, a toggle with selected), a link (href) or a menu's trigger (menu). It can end in a remove button (onRemove). No press on it reaches a row or a card around it.

A badge shows how loud a value is; a chip is a value that the reader can press, choose, remove or open. A status chip (sokkel-ui's StatusChip) is a chip that shows a state. Its status's paint is the chip variant that index.json's `statuses` name for its color (`chip`). This is a tone for good, critical, warning, info and neutral. Else it is the run color's own `status-*` variant: its wash at 15 percent behind its ink (skipped has a dashed edge at 50). The structured spec is [`chip.json`](chip.json).

Sources: sokkel-ui `packages/core/src/components/Chip.tsx`, `packages/core/src/lib/kind.ts (KIND_CHIP)`, `packages/core/src/components/StatusChip.tsx (CHIP)`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The chip: rounded by radius-chip with a 1px edge, which is transparent except where a tone, hue or selection draws it. It is on one line, as wide as its words and never wider than its room. If there is no room, the words end in an ellipsis. |
| face | What the chip shows: its icon, then its words, 4 apart, padded across. The face takes the press when the chip is a button, a link or a menu's trigger. It reaches over the chip's edge, so it is as tall as the chip. |
| icon | Before the words, at the chip's icon size. An icon that is given its own size keeps it. |
| chevron | After the words of a menu's trigger, at 70 percent. |
| externalMark | After the words of an external link: an arrow up and right at 70 percent. It has words for a screen reader, which tell that the link opens in a new tab. |
| remove | A button at the chip's end, with its own stop in the tab order. It is an X, padded 2 and 2 in from the chip's end, rounded by radius-mini. It is in the chip's ink at 70 percent until the pointer is over it. Its paints are resolved for each variant, over that variant at rest and selected (`chip.good.rest.remove`, `chip.good.selected+hover.remove`), with `solid` for its 70 percent. |

## Options

- `tone` (`neutral`, `good`, `critical`, `warning`, `info`, `outline`, `absent`; `neutral` by default): The meaning of the chip. neutral is on a faint wash. good, critical, warning and info are on their color's wash at 15 percent with its ink. outline has only an edge. absent is dashed in border-strong around muted words, for a value that is not there.
- `hue` (`1`, `2`, `3`, `4`, `5`, `blue`, `green`, `jade`, `pink`, `teal`, `violet`): A category's color, in place of the tone, for chips that tell kinds apart. It is one of the chart palette's five or a kind color. A theme sets the five with the charts', and a kind color has the same paints as a badge's kind. The wash of the hue is at 12 percent, its edge at 30, and it has its ink.
- `size` (`sm`, `md`; `sm` by default): sm is in a line of text or a table cell. md is on its own as a control is: as tall as a field or a button, and spacing-finger tall below md.
- `mono` (`false` by default): The words in the code face, for an id, a tag or a key.
- `icon`: Drawn before the words.
- `title`: Shown on hover: the whole value when the chip cuts it short, or what it means.
- `onSelect`: Makes the face a button. Its press stops at the chip.
- `selectLabel`: The name and tooltip of the button or the link, when a press does more than the words tell ("Filter by harbor"). It is the words by default.
- `selected`: With onSelect, a toggle. A screen reader reads the button as pressed, and the chip shows an edge in its own ink over a stronger wash.
- `menu`: Makes the face a menu's trigger, with a chevron after the words. A press opens the items (label, icon, onSelect, disabled, destructive) in parts/dropdown-menu's menu under the chip. An item with href is a link instead of onSelect, so a modified or middle click opens it in a new tab. menu takes the place of onSelect and href.
- `menuAlign` (`start`, `center`, `end`; `start` by default): The menu's alignment under the chip.
- `href`: Makes the face a link to what the chip names, through the app's link provider. It takes the place of onSelect.
- `external` (`false` by default): Opens href in a new tab, safely, with the external mark after the words.
- `open`: Whether the menu is open, when the app keeps this state. Without it, the chip keeps the state (defaultOpen, onOpenChange).
- `onRemove`: Adds a remove button at the chip's end, named by words.remove. Its press stops at the chip.
- `children`: The words.

## Sizes

- sm: height `20`, padX `6`, gap `4`, icon `12`, text `text.badge`, radius `radius-chip`, phoneHitHeight `spacing-finger`. padX is the face's; with a remove button, the face keeps only its start pad. Below md, a face that takes a press (onSelect, href or menu) has a hit area spacing-finger tall across its own width (FINGER_TALL in lib/finger). The face is not drawn larger. The remove button has a hit area across its width and its 2 on each side. Thus the two areas meet at their edge and do not overlap, and a chip's area never reaches its neighbor's beside it.
- md: height `density.control`, padX `10`, gap `4`, icon `14`, text `text.xs`, radius `radius-chip`, phoneMinHeight `spacing-finger`.
- remove: padX `2`, padY `2`, radius `radius-mini`, phoneHitHeight `spacing-finger`. 2 in from the chip's end on each side (mx 2). Below md, on a sm chip, its hit area is spacing-finger tall across the button and its 2 on each side, and meets the face's.

## States and tokens

- rest: The chip drawn.
- hover: The pointer is over a face that takes a press (its words underlined) or the remove button (with a wash, at full strength).
- focus: Keyboard focus on the face or the remove button: the focus outline, 1 out.
- selected: A toggle chip that is on: pressed, with an edge in its own ink over a stronger wash.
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

- Tab: Reaches the face when it is a button, a link or a menu's trigger, then the remove button. A plain chip does not get the focus.
- Enter, Space (the face has focus): Presses the face (selects, toggles, follows the link or opens the menu). It does not press a row or a card around the chip.
- Enter, Space (the remove button has focus): Removes the chip. It does not press a row or a card around it.
- ArrowDown (the face is a menu's trigger): Opens the menu, as parts/dropdown-menu's trigger does.

## Words

- `remove` (`chip.remove`): "Remove"
- `newTab` (`chip.newTab`): "opens in a new tab"

## In cells

As a menu's trigger, the chip ends in a column and `chevron-down`. A press, Enter, Space or Down opens its
items as parts/dropdown-menu's popup under the chip. The popup is aligned as `menuAlign` gives (with the
chip's start by default). It is at least the chip's width and 16 columns (128 px). Only the menu has its
cells written yet (sokkel-tui's proposal c61).

## sokkel-ui only

- words.remove can be a function of the chip's words ("Remove harbor").
- ref and any other attribute of a span go to the root, so a chip can be a tooltip or popover trigger's render target.
- The menu is parts/dropdown-menu (Base UI's), loaded when it opens for the first time.

## Where each renderer stands

- sokkel-tui, as of ebfa6e0: built. It follows proposal c11, with the remove button and the selected chip,
  at sm and md. absent's dashed edge is drawn whole in border-strong. Its own dropdown menu is under the
  chip (c61). A status chip (`Chip::status`) has the variant that index.json's statuses name, with no
  selected paint and no remove button.
- sokkel-egui, as of 43beebd: built. It is drawn from the resolved chip paints: tones, hues and the status
  variants (`ChipTone::Status`; a state that no map knows is in neutral's). It has both sizes
  (`ChipSize::Sm`, the default, and `Md`), the faces, the remove button and the keys. Its dash is 3 on 3.
  words.remove is a string (a function of the words is sokkel-ui's).
- sokkel-gpui, as of e224d77: built.
