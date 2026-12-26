# Select

One value chosen from a list. The trigger shows the chosen option, or the placeholder, with a
chevron at its end. The list that it opens holds rows padded 4 in from its edge, each as tall as a
control. A row has:

- an optional lead (an icon, or a theme's swatch) 8 before the label
- the label
- a quiet detail at the row's end or under the label
- a check on the chosen row.

The list also has groups under labels, separators between them, and arrows that scroll a long list.
As a field, the select has the frame of the text field (`parts/text-field`): the label, the help and
the issue mark. The structured spec is [`select.json`](select.json).

Sources: sokkel-ui `packages/core/src/components/ui/select.tsx` (`Select`, `SelectTrigger` with
`variant`, `size` and `widest`, `SelectValue`, `SelectContent`, `SelectItem` with `detail` and
`detailPlacement`, `SelectGroup`, `SelectLabel`, `SelectSeparator`, the scroll arrows),
`SelectField.tsx` (`SelectField`, `SelectFieldOption`, `OptionRow`, `chosenDetail`, `mono`),
`ThemePicker.tsx` (the theme select: `Choice`, `OptionLabel`), `theme-swatch.tsx` (`ThemeSwatch`,
the swatch both draw), `lib/appearance.ts` (`ThemeOption.swatch`), `lib/popup.ts` (`POPUP`, the look
every popup has), `lib/issue-edge.ts` (`INVALID_EDGE`) and `lib/focus.ts`
(`returnFocusOnKeyboard`). sokkel-egui: `crates/core/src/widgets/overlay.rs` (`Select`,
`paint_swatch`) and `crates/core/src/tokens.rs` (`Swatch`, `swatch`).

## Anatomy

| Piece | What it is |
|---|---|
| trigger | The control. It shows the chosen option's lead and label (and its detail with `chosenDetail`), else the placeholder, and the chevron. It is as wide as what it shows, as the widest label with `widest`, or as the room that it is given. A field's select fills its row |
| value | What the trigger shows, on one line, cut short |
| chevron | A down chevron at the trigger's end, muted |
| list | The popup, with the look of every popup (`popover`, `radius-surface`, a 1px `border-strong` edge, `elevation-pop`), padded 4. It scrolls when it is taller than the room. It is laid over the trigger, with the chosen row level with the value (`alignItemWithTrigger`), or is under it, 4 away. It is as wide as the trigger and at least 144 |
| row | One option, as tall as a control: lead, label, detail, and the check at its end on the chosen one. It is washed while it is highlighted. Some toolkits move no focus into the list. There, the trigger may keep the focus while the select holds the highlight. The highlighted row is then named to assistive technology where the toolkit can (sokkel-egui's proposal f17) |
| lead | An option's icon, muted, or a theme's swatch, 8 before the label in the row and in the trigger |
| swatch | A theme's sample: 28 by 16 on that theme's background with its edge. Its foreground, primary and third chart color are three 6 dots, 2 apart. Among options with themes, an option without a theme draws an empty dashed box |
| detail | A quiet fact, at the row's end or under the label (`detailPlacement="below"`). With `chosenDetail`, the trigger shows it too |
| check | The chosen row's check, 16, 8 from the row's end |
| group, group label | Rows under one label. The group has no pad of its own (the list pads every row 4). The label is small and muted |
| separator | A rule between groups, as wide as the full list |
| scroll arrow | At the top or the foot of the list while it can scroll that way |

## Options

- `variant`: `field` (the control of a form field) or `quiet`. `quiet` is a ghost button that shows
  the chosen value, for a value that is picked in a bar or beside a heading. `size`: `md` or `sm`.
- `options` (`{ value, label, icon?, detail?, disabled? }`), `value`, `placeholder`, `widest`,
  `detailPlacement` (`end` or `below`), `chosenDetail`, `mono`, `readOnly`, `disabled`.
- `swatch`: the theme whose swatch leads the option, drawn in that theme. Among options with
  swatches, an option with none leads with an empty dashed box. It is a general option lead of
  `SelectField` (`SelectFieldOption.swatch`). The same part draws it as in the theme select
  (`ThemeSwatch`).
- `alignItemWithTrigger` (default true): the list is laid over the trigger when a pointer opened it
  and there is room. The theme select sets it to false.

- `reason`: Why it cannot be used now, in the app's words. The field is shut as when it is disabled, but it stays in the tab order as one group, named by its label. A tooltip shows the reason on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as the reason of parts/button does.

## Sizes

The trigger and the list's rows follow the density.

| | Value |
|---|---|
| md | `density.control` (32 / 28), padded 10 at its start and 8 at its end, with 6 between the value and the chevron. Icons 16, `text.body`, `radius-control`. As tall as a touch target below 768 |
| list | padded 4 all round, so every row is 4 in from its edge, in a group or not |
| sm | `density.control-sm` (28 / 24), with corners at most 10. The rest is as md |
| quiet | padded 8 at its start and 6 at its end, in `text.action` |
| row | `density.control` tall on one line (32 / 28; 2 over and under a 22 line), and taller with a detail under the label. As tall as a touch target below 768. It is padded 6 at its start and 32 at its end, where the check is. `radius-md`; `text.body` |
| lead | an icon 16 or a swatch, 8 before the label in the row and in the trigger |
| detail | `text.help`; 8 after the label at the row's end |
| group | no pad of its own |
| group label | 6 across, 4 down; `text.help` |
| separator | 1, 4 above and below, across the list's pad |

## States and tokens

| State | Paint |
|---|---|
| rest | field trigger: ground `field`, edge `input`, the ink around it. quiet: no ground or edge, `text.action`. chevron: `muted-foreground`. list: the look of every popup, `popover`, `popover-foreground`, `radius-surface`, a 1px `border-strong` edge, `elevation-pop` under it |
| placeholder | the value in `muted-foreground` |
| hover | field: nothing in light, `input/50` in dark. quiet: `hover` |
| focus (keyboard) | field: edge `ring` and a 1px `ring`. quiet: no edge, the 1px ring |
| open | field: no look of its own. quiet: `hover` |
| highlighted | row: `accent` ground, and `accent-foreground` ink, which its lead, detail and check also take |
| chosen | the check shows |
| disabled | trigger at 0.5, cannot get the focus, `not-allowed`. A disabled row is at 0.5 |
| readOnly | no look of its own. The list opens, so that a reader can look through it |
| invalid | edge `critical/80`. With keyboard focus, `critical` and the invalid ring (`invalid-ring`, `invalid-ring-width`) |
| noTheme | the swatch's edge dashed in `border-strong`, no ground |

The swatch draws its own theme (`data-theme-scope`): `background` ground, `border` edge, and dots in
`foreground`, `primary` and `chart-3`, whatever the theme of the page.

## Keyboard

- Tab reaches the trigger, but passes over a disabled select.
- On the trigger: Enter, Space, ArrowDown or ArrowUp open the list with the chosen row highlighted.
  A character chooses the next option whose label starts with it, and the list stays closed. While
  `readOnly`, a character does nothing.
- In the list: ArrowDown and ArrowUp move the highlight and stop at the ends.
  - Home and End go to the first and the last.
  - A character moves to the next matching row, past disabled ones.
  - Enter or Space chooses and closes. Escape closes and does not choose. After both, the trigger
    gets the focus again.

## Words

None of its own. The app gives the select's name: its field's label, or an `aria-label`. It also
gives the label and the detail of every option, the groups' labels and the placeholder.

## Renderer-specific

- **sokkel-ui:** it uses Base UI's Select.
  - The list is a portal and opens on a mouse down. It is laid over the trigger only for a pointer
    and where there is room. The trigger gets the focus again only after the keyboard closes the
    list (`returnFocusOnKeyboard`).
  - `widest` lays every label, not visible, in one grid cell.
  - A hidden input holds the value.
  - The list has the look that every popup shares (`lib/popup`).
  - The theme select draws each swatch in its theme and opens under the trigger. It is at most 320
    tall, and as wide as its widest row up to 384. A `SelectField` whose options name a swatch draws
    the same `ThemeSwatch`.
- **sokkel-egui:** `Select::new(&mut chosen, options, label)` takes the chosen option as an index.
  - The list is egui's `Popup`, and swatches come from `tokens::swatch(theme, dark)`. The popup of
    egui takes no keyboard focus. Thus the trigger keeps the focus while the list is open, and the
    select holds the highlighted row.
  - AccessKit has an active descendant, but egui gives a widget no way to name one. Thus a screen
    reader reads a row only when the pointer or a press reaches it.
  - The list opens on a press's release and shows a frame after it. The reason is that it is laid
    out unseen in the frame in which it opens (proposal f17).

## Where sokkel-egui differs today

As of ff63c38, built. Select draws the field trigger at density.control (control-sm with small, as
tall as a touch target on a phone). The trigger is as wide as what it shows, as the widest option
with widest, or as a given width. Where the row justifies, it is as wide as the row. It has quiet
and bare. It shows the value or the placeholder with its lead (icons, swatches, dots, rows of
dots), codes and chosen_detail, and the chevron.

The trigger has the input edge. Under keyboard focus it has the ring edge with a 1px ring, and while
open it has nothing of its own. While the pointer is over it, it has no look in light and input/50
in dark. When it is invalid (or by the field's worst tone), it has that edge, and the 3 ring on
focus. When it is disabled, it is faded and out of the tab order. It also takes read_only and
reason.

The list has the look of the popup, padded 4, at least 144 wide. When a pointer opened it and it has
room, it is laid over the trigger with the chosen row level with the value. If not, it is under the
trigger, 4 away (align_item_with_trigger, end). Rows are as tall as a control, with the label 6 in
and the check 8 from the end, lit in the accent.

The list draws icons, details at the end or below, and disabled options. Groups are named over their
rows with a rule between them. It also has scroll arrows and mono.

Enter, Space and the arrows open the list with the chosen row highlighted. The arrows, Home, End and
typing move the highlight. Enter and Space choose, and Escape closes. Typing on the closed trigger
chooses. The trigger keeps the focus while the select holds the highlight (proposal f17).

## Where sokkel-tui differs today

Built as of 64f4b19, with swatches, details and `alignItemWithTrigger`.

## Where sokkel-gpui differs today

As of e224d77: built.

- If a list has more than 200 rows, it opens under its trigger. A list that the keyboard or the app
  opens does this too.
