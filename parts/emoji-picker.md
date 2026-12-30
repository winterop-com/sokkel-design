# Emoji picker

The full list of emoji to pick one from, 320 wide and 384 tall on the popover's ground. At its top
is a search over the emoji's English names and keywords, with a skin tone button beside it. The grid
has 8 emoji to a row. They are in groups by kind, under headings that stay at the top as the grid
scrolls. Recent is first when there are recent emoji. Along the foot is a tab for each group, which
scrolls to its group and marks the one in view.

A picked emoji goes to `onSelect` in the chosen tone with its English name, and joins the recent
ones. `EmojiPickerPopover` has the picker in a popover that a trigger opens. The structured spec is
[`emoji-picker.json`](emoji-picker.json).

Sources: sokkel-ui `packages/core/src/components/EmojiPicker.tsx` (`EmojiPicker`,
`EmojiPickerPopover`, `EMOJI_PICKER_WORDS`), `emoji-data.ts` (`loadEmojiData`, `searchEmoji`,
`inTone`), `src/data/emoji-en.json` (the data set), `SearchField.tsx`, `Loading.tsx` (`Pending`)
and `hooks/use-stored.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| box | `popover` ground and `popover-foreground` ink, `text.body`. It has its container's corners |
| head | 8 in at the top and sides, 6 over the grid: the search field (parts/text-field's search) and the tone button, 6 apart |
| toneButton | A `density.control` square (a finger below 768), `radius-md`, with the raised hand in the chosen tone at `text.emoji`. Some renderers cannot shape emoji sequences (a skin tone's modifier, a joiner, a flag's two letters). Such a renderer leaves the sequences out of what it offers and has no tone button. An app gives it emoji of one code point (sokkel-egui's proposal f65). |
| toneChoice | In the place of the head while open: six hands spread across, with the chosen one on `muted` |
| grid | 8 in at its sides and foot, and it scrolls. It has a section for each group, 8 cells to a row |
| heading | Sticky, on `popover`, `muted-foreground`, `text.badge`, 4 across, 6 over and 4 under |
| cell | A square (38 in the 320 box), `radius-md`, with the emoji at `text.emoji`. Only the last cell reached is a tab stop |
| tabs | A toolbar along the foot, with a rule over it in `border`, 6 by 4, 2 between tabs |
| tab | 28 square, `radius-md`, with a 16 icon in `muted-foreground`. The current one is in `primary-ink` over a 2 tall `primary` bar 4 under its foot |
| loading, failed, empty | A 24 spinner, shown after 250 ms; the failure with an outline Try again; No emoji found. All are `muted-foreground` |

## Options

`onSelect`; `recent`, `onRecentChange` and `recentLimit` (24); `skinTone` (0 to 5),
`onSkinToneChange` and `skinTones` (on); `storeKey` (`emoji`: `emoji.recent`, `emoji.tone`);
`autoFocus` (on); `onOpenChange`; `defaultQuery`. `EmojiPickerPopover` adds `trigger` or `anchor`,
`open`, `defaultOpen`, `onOpenChange`, `side` (`top`), `align` (`start`) and `closeOnPick` (on).

**Where recent emoji are kept.** Without `recent`, the picker keeps the recent emoji and the tone
under `storeKey`, where its platform keeps an app's state between runs. On the web, this is the
browser's storage. In a native renderer, it is the toolkit's own store that is saved between runs,
and never a temporary one that the next run loses. In egui, this is the persisted memory, saved
where the app turns on eframe's persistence. Some platforms keep no state for a renderer (a
terminal). Such a renderer leaves the recent emoji to the app, which keeps `recent` and the tone and
gets each change (sokkel-egui's proposal f28).

**Lazy.** The data set loads the first time that a picker is drawn. A popover's trigger starts the
load when the pointer reaches it or it gets the focus. The picker keeps only the emoji that the
fonts draw as one colored glyph. The first drawing has 400 emoji. The rest follow a frame later, or
at once when a key or a tab asks for them.

**Search.** Every word of the query must be in the name or a keyword. The emoji are in this
order:

1. The query is the name.
2. The first word of the query is a whole word of the name.
3. The first word starts the name.
4. The first word starts another word of the name.
5. The first word starts a keyword.
6. The rest.

Among equals, shorter names are first.

## States and tokens

| State | Paint |
|---|---|
| hover | a cell, tab or hand is on `hover`; a tab's icon is `foreground` |
| focus (keyboard) | the focus outline in `ring`, `focus-ring-width` wide, drawn `focus-ring-offset` inside it (`outline-offset-focus-inset`, `EmojiPicker.tsx`). The picker's edge and its scrolling grid would clip an outline drawn outside. A cell is on `hover` too |
| current | the tab's icon `primary-ink`, its bar `primary` |
| chosen | the chosen hand is on `muted` |
| disabled | the tabs at `disabled-opacity` while loading |
| phone | below 768 the tone button is a finger square |

## Keyboard

- Down from the search enters the grid. Enter in the search picks the first emoji found.
  The Enter that ends a word that an input method composes picks nothing.
- In the grid, Left and Right move across cells and sections, and Up and Down move by rows in the
  same column. Up from the first row goes back to the search. Home and End go to the ends, and the
  moves stop at the ends. Enter or Space picks.
- Along the tabs, Left and Right move between them, and stop at the first and the last. Enter or
  Space shows the group.
- Escape clears a query first (a popover stays open). Then it calls `onOpenChange(false)` or closes
  the popover, and its trigger gets the focus again. In the tone choice, Escape closes the choice,
  and the tone button gets the focus again.

## Words

`search` Search, `searchLabel` Search emoji, `groups.recent` Recent, `groups.smileys` Smileys and
emotion, `groups.people` People and body, `groups.animals` Animals and nature, `groups.food` Food and
drink, `groups.activities` Activities, `groups.travel` Travel and places, `groups.objects` Objects,
`groups.symbols` Symbols, `groups.flags` Flags, `results` Search results, `empty` No emoji found,
`loading` Loading emoji, `failed` The emoji could not be loaded, `retry` Try again, `skinTone` Skin
tone, `tones.default` to `tones.dark` Default, Light, Medium-light, Medium, Medium-dark, Dark, `tabs`
Emoji groups, `label` Emoji. The emoji's names come from the data set.

## Where sokkel-egui differs today

As of af13ff0, built. egui lays text out a character at a time and shapes no sequences. Thus the
picker offers no skin tones or country flags (no tone button, skinTone or skinTones), as
anatomy.toneButton allows (proposal f65). The box is 384 tall, and the grid takes the room that the
head and the tabs leave. The group heads stay at the grid's top as it scrolls, and the next one
pushes the last one up.

The app gives recent. If it is not given, the picker keeps it in egui's persisted memory under
<store_key>.recent (emoji_recent_storage_id). eframe saves this memory between runs in the app's
storage (proposal f28). Each pick answers the new list, cut to recent_limit (24), in
EmojiPickerResponse::recent, as onRecentChange. Its words come from the catalog under emojiPicker.*.

EmojiPickerPopover has the picker in a popover from a trigger, with side, align, side offset and
closeOnPick. The popover turns over where there is no room, and stays 8 from the window's edges.
Escape closes it, and the trigger gets the focus again. The message composer's emoji button and the
reaction bar's more button open it.

The grid is one Tab stop, the cell last reached, and the tabs are one, the current tab. The arrows
move along the tabs and stop at the first and the last. The focus outline of a cell or a tab is
drawn inside it in ring at focus-ring-offset. The data set is in the crate, so no loading or failed
state is drawn.

## Where sokkel-gpui differs today

As of e224d77: built.

- The emoji are in the crate, so nothing loads and nothing fails.
- The app keeps the recent emoji and the skin tone between runs (`EmojiMemory`), because gpui has no
  store.
