# Select

One value chosen from a list. The trigger shows the chosen option, or the placeholder, with a
chevron at its end. The list it opens holds rows padded 4 in from its edge, each a control tall
with an optional lead (an icon, or a theme's swatch) 8 before the label, a quiet detail at the
row's end or under the label, and a check on the chosen one; groups under labels, separators
between them, and arrows that scroll a long list. As a field
it wears the text field's frame (`parts/text-field`): the label, the help and the issue mark. The
structured spec is [`select.json`](select.json).

Sources: sokkel-ui `packages/core/src/components/ui/select.tsx` (`Select`, `SelectTrigger` with
`variant`, `size` and `widest`, `SelectValue`, `SelectContent`, `SelectItem` with `detail` and
`detailPlacement`, `SelectGroup`, `SelectLabel`, `SelectSeparator`, the scroll arrows),
`SelectField.tsx` (`SelectField`, `SelectFieldOption`, `OptionRow`, `chosenDetail`, `mono`),
`ThemePicker.tsx` (the theme select: `Choice`, `OptionLabel`), `theme-swatch.tsx` (`ThemeSwatch`,
the swatch both draw), `lib/appearance.ts` (`ThemeOption.swatch`), `lib/popup.ts` (`POPUP`, the look
every popup wears), `lib/issue-edge.ts` (`INVALID_EDGE`) and `lib/focus.ts`
(`returnFocusOnKeyboard`). sokkel-egui: `crates/core/src/widgets/overlay.rs` (`Select`,
`paint_swatch`) and `crates/core/src/tokens.rs` (`Swatch`, `swatch`).

## Anatomy

| Piece | What it is |
|---|---|
| trigger | The control: the chosen option's lead and label (and its detail with `chosenDetail`), else the placeholder, and the chevron. As wide as what it shows, as the widest label with `widest`, or the room it is given (a field's select fills its row) |
| value | What the trigger shows, one line, cut short |
| chevron | A down chevron at the trigger's end, muted |
| list | The popup in every popup's look (`popover`, `radius-surface`, a 1px `border-strong` edge, `elevation-pop`), padded 4, scrolling when taller than the room. Laid over the trigger with the chosen row level with the value (`alignItemWithTrigger`), or under it, 4 away. As wide as the trigger and at least 144 |
| row | One option, a control tall: lead, label, detail, and the check at its end on the chosen one. Washed while highlighted. Where the toolkit moves no focus into the list, the trigger may keep the focus while the select holds the highlight, the highlighted row named to assistive technology where the toolkit can (sokkel-egui's proposal f17) |
| lead | An option's icon, muted, or a theme's swatch, 8 before the label in the row and in the trigger |
| swatch | A theme's sample: 28 by 16 on that theme's background with its edge, its foreground, primary and third chart color as three 6 dots, 2 apart. An option without a theme, among options with themes, draws an empty dashed box |
| detail | A quiet fact: at the row's end, or under the label (`detailPlacement="below"`); in the trigger with `chosenDetail` |
| check | The chosen row's check, 16, 8 from the row's end |
| group, group label | Rows under one label, with no pad of their own (the list pads every row 4); the label small and muted |
| separator | A rule between groups, the list's full width |
| scroll arrow | At the list's top or foot while it can scroll that way |

## Options

- `variant`: `field` (a form field's control) or `quiet` (a ghost button that shows the chosen
  value, for a value picked in a bar or beside a heading). `size`: `md` or `sm`.
- `options` (`{ value, label, icon?, detail?, disabled? }`), `value`, `placeholder`, `widest`,
  `detailPlacement` (`end` or `below`), `chosenDetail`, `mono`, `readOnly`, `disabled`.
- `swatch`: the theme whose swatch leads the option, drawn in that theme; among options with
  swatches, one with none leads with an empty dashed box. A general option lead of `SelectField`
  (`SelectFieldOption.swatch`), drawn by the same part as the theme select's (`ThemeSwatch`).
- `alignItemWithTrigger` (default true): the list laid over the trigger when a pointer opened it and
  there is room. The theme select sets false.

- `reason`: Why it cannot be used now, in the app's words: the field is shut as disabled, yet stays in the tab order as one group named by its label, and says the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.

## Sizes

The trigger and the list's rows follow the density.

| | Value |
|---|---|
| md | `density.control` (32 / 28); pads 10 at its start and 8 at its end; 6 between the value and the chevron; icons 16; `text.body`; `radius-control`; a finger tall below 768 |
| list | padded 4 all round, so every row stands 4 in from its edge, in a group or not |
| sm | `density.control-sm` (28 / 24); corners at most 10; otherwise as md |
| quiet | pads 8 at its start and 6 at its end; `text.action` |
| row | `density.control` tall on one line (32 / 28; 2 over and under a 22 line), taller with a detail under the label, a finger tall below 768; pads 6 at its start and 32 at its end, where the check stands; `radius-md`; `text.body` |
| lead | an icon 16 or a swatch, 8 before the label in the row and in the trigger |
| detail | `text.help`; 8 after the label at the row's end |
| group | no pad of its own |
| group label | 6 across, 4 down; `text.help` |
| separator | 1, 4 above and below, across the list's pad |

## States and tokens

| State | Paint |
|---|---|
| rest | field trigger: ground `field`, edge `input`, the ink around it. quiet: no ground or edge, `text.action`. chevron: `muted-foreground`. list: every popup's look, `popover`, `popover-foreground`, `radius-surface`, a 1px `border-strong` edge, `elevation-pop` under it |
| placeholder | the value in `muted-foreground` |
| hover | field: nothing in light, `input/50` in dark. quiet: `hover` |
| focus (keyboard) | field: edge `ring` and a 1px `ring`. quiet: no edge, the 1px ring |
| open | field: no look of its own. quiet: `hover` |
| highlighted | row: `accent` ground, `accent-foreground` ink, and its lead, detail and check too |
| chosen | the check shows |
| disabled | trigger at 0.5, not focusable, `not-allowed`; a disabled row at 0.5 |
| readOnly | no look of its own; the list opens to look through |
| invalid | edge `critical/80`; with keyboard focus `critical` and the invalid ring (`invalid-ring`, `invalid-ring-width`) |
| noTheme | the swatch's edge dashed in `border-strong`, no ground |

The swatch wears its own theme (`data-theme-scope`): `background` ground, `border` edge, dots in
`foreground`, `primary` and `chart-3`, whatever the page wears.

## Keyboard

- Tab reaches the trigger; a disabled select is passed over.
- On the trigger: Enter, Space, ArrowDown or ArrowUp open the list with the chosen row highlighted.
  A character chooses the next option whose label starts with it, the list staying closed
  (nothing while `readOnly`).
- In the list: ArrowDown and ArrowUp move the highlight and stop at the ends; Home and End go to
  the first and the last; a character moves to the next matching row, past disabled ones; Enter or
  Space chooses and closes; Escape closes without choosing. Both put the focus back on the trigger.

## Words

None of its own. The app gives the select's name (its field's label, or an `aria-label`), every
option's label and detail, the groups' labels and the placeholder.

## Renderer-specific

- **sokkel-ui:** Base UI's Select; the list is a portal and opens on a mouse down, laid over the
  trigger only for a pointer and where there is room. Focus goes back to the trigger after a
  keyboard close only (`returnFocusOnKeyboard`). `widest` lays every label unseen in one grid cell.
  A hidden input carries the value. The list wears the look every popup shares (`lib/popup`). The
  theme select draws each swatch in its theme, opens under the trigger at most 320 tall, and is as
  wide as its widest row up to 384; a `SelectField` whose options name a swatch draws the same
  `ThemeSwatch`.
- **sokkel-egui:** `Select::new(&mut chosen, options, label)` with the chosen option as an index;
  the list is egui's `Popup`; swatches come from `tokens::swatch(theme, dark)`. egui's popup takes no
  keyboard focus: the trigger keeps it while the list is open and the select holds the highlighted
  row. AccessKit has an active descendant, but egui gives a widget no way to name one, so a screen
  reader hears a row only as the pointer or a press reaches it. The list opens on a press's release
  and shows a frame after it, laid out unseen in the frame it opens (proposal f17).

## Where sokkel-egui differs today

As of ff63c38, built. Select: the field trigger at density.control (control-sm with small, a
finger tall on a phone), as wide as what it shows, the widest of widest, a width given, or the row
where the row justifies; quiet and bare; the value or the placeholder with its lead (icons,
swatches, dots, rows of dots), codes and chosen_detail, and the chevron; the input edge, and the
ring edge with a 1px ring under keyboard focus, nothing of its own while open; no look under the
pointer in light and input/50 in dark; invalid (or the field's worst tone) with its edge and the 3
ring on focus; disabled, faded and out of the tab order; read_only; reason. The list on the popup
look, padded 4, at least 144 wide, laid over the trigger with the chosen row level with the value
when a pointer opened it and the list has room, else under it 4 away (align_item_with_trigger, end);
rows a control tall, the label 6 in and the check 8 from the end, lit in the accent; icons, details
at the end or below, disabled options; groups named over their rows with a rule between; scroll
arrows; mono. The keys: Enter, Space and the arrows open it with the chosen row highlighted; the
arrows, Home, End and typing move the highlight; Enter and Space choose; Escape closes; typing on
the closed trigger chooses. The trigger keeps the focus while the select holds the highlight
(proposal f17).

## Where sokkel-tui differs today

Built as of 64f4b19, with swatches, details and `alignItemWithTrigger`.

## Where sokkel-gpui differs today

As of e224d77: built.

- A list of more than 200 rows opens under its trigger, as does one opened by the keyboard or by the
  app.
