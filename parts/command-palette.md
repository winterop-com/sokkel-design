# Command palette

One search over everything that an app can do, over the page on Mod+K, which also closes it. It is a
dialog box a third of the way down the window. The search is at its top, with the commands under it
in groups, under their titles. The app's own search results are under the commands, and an optional
strip is at the foot.

Each row has its icon, its label, and a quiet hint or code after it. At its end, a row has a
summary, its kind or the keys that run it. The active row has the same highlight as every list of
choices. When a row is chosen, it runs and the palette closes.

**If the `onSelect` of a command answers a promise, the palette stays open and its row stays busy
until the promise settles.** If the promise is fulfilled, the palette closes. If it is rejected, the
palette stays open and shows the reason under the rows. Thus the reader sees a refusal where the
choice was made. When the command has run for `busy-release` (5 seconds), a Stop waiting row
appears. This row or Escape releases the palette.

The box is [`parts/dialog`](dialog.md)'s. The structured spec is
[`command-palette.json`](command-palette.json).

Sources: sokkel-ui `packages/core/src/components/CommandPalette.tsx` (`CommandPalette`,
`PaletteCommand` with `meta`, `metaTone`, `tone`, `disabled`, `onSelect`, `PaletteGroup`,
`PaletteSearch`, `PaletteFoot`, `PaletteWidth`, `PaletteFilter`, `COMMAND_PALETTE_WORDS`,
`PALETTE_SEARCH_WORDS`), `ui/command.tsx` (the list's `Command`, `CommandDialog`, `CommandInput`,
`CommandList`, `CommandGroup`, `CommandItem`, `CommandShortcut`, `CommandSeparator`), `ui/dialog.tsx`,
`ui/cmdk.tsx` (the library's own list, taken from cmdk 1.1.1),
`ui/input-group.tsx`, `Search.tsx` (`SearchResultBody`, a two-line row), `ProseText.tsx`
(`ProblemLine`, the refusal), `KeyCaps.tsx`, `ui/kbd.tsx`, `ui/spinner.tsx`, `lib/commands.ts` (`runCommand`,
`filterCommands`, `termScore`) and `hooks/use-palette-shortcut.ts`. sokkel-egui:
`crates/core/src/widgets/menu.rs` (`CommandPalette`, `CommandGroup`, `PaletteOutcome`,
`PaletteWords`, `palette_shortcut`) and `commands.rs` (`place_commands`, `appearance_commands`).

## Anatomy

| Piece | What it is |
|---|---|
| box | parts/dialog's box, a third of the way down and centered across, with a `border-strong` edge on `elevation-dialog`. It is 384 wide from 768 and padded by `palette-inset`, with no close of its own |
| description | For a chooser: a line over the search that says what is chosen |
| search | The query on the input's tint, with a search icon at half strength at its start. Focus starts here |
| list | The groups and the search's results. It scrolls past 384 or 60 percent of the window, and fades at its foot |
| group title | Small and muted, with its start level with the rows' icons |
| separator | A rule between groups, across the whole box |
| row | Icon, label (in the code face with `mono`), and the hint or code after it. At its end is a summary, its kind and keys, or a spinner while it runs. The active row is on the `accent`, with its icon, label and quiet words in `accent-foreground` |
| hint, code | A quiet fact in words, or an addressable code in the code face. A disabled command's reason is in the place of the hint |
| meta | A quiet summary at the row's end, in the code face with tabular figures. It is in `muted-foreground` on a one-line row and on a two-line row, and in `accent-foreground` on the active row. With `metaTone` it is in a status ink, which stays. It is under the label below 640 |
| kind, keys | What the row is, in faint. Then the keys that run it, as key caps, with "then" between the two presses of a sequence |
| two-line row | With a `detail` or `artwork`: drawn as a search result, with a picture or a tile at its start |
| spinner | While a command's promise is pending: at the end of its row, in the place of the keys, named "Running" |
| stop waiting | When a running command has run for `busy-release`: "Stop waiting", a row at the top of the list. It closes the palette and releases the command |
| refusal | Under the list, across the box: why the last command was refused. It shows the rejection's words or "The command did not run." |
| empty | "No command matches.", centered, unless the app's search has failed or shows its wait |
| results | The app's search results under the commands, by kind. It shows Searching when a wait has run for `wait-shown`, a failure with Retry, and a row to see all |
| foot | Optional: the app's mark and name, the active row's verb beside Enter, "Command palette" beside the keys that open it |
| close | On a touch screen: Close at the foot, because there is no Escape |

## A command that answers later

`onSelect` may run at once or answer a promise. If it answers nothing (or a value), the palette
closes. If it answers a promise, the palette stays open and the chosen row is busy. A spinner named
"Running" is in the place of its keys. At first nothing closes the palette: not Escape, a press
outside, its Close or Mod+K. Another choice is ignored.

**After a wait** of `busy-release` (5000 ms; `busyRelease` sets the palette's own), a way out
appears. It is a "Stop waiting" row at the top of the list, and Escape and the Close close the
palette again. A press outside and Mod+K still do nothing. When the palette closes, it releases the
command. The palette stops nothing itself, and ignores a later fulfilment or refusal. Thus no
refusal shows after the palette has closed.

The command gets a signal (`PaletteRun.signal` in sokkel-ui). The palette aborts the signal when it
releases the command before the command settles. This occurs by Stop waiting, by a released Escape
or Close, or when the palette closes or goes away. It never aborts the signal after the command has
settled. A command that can stop its work listens to the signal. The app then shows elsewhere (in a
toast) how the work ended, because the palette has closed.

If the promise is fulfilled, the palette closes. If it is rejected, or if `onSelect` throws, the
palette stays open. It shows the reason under the rows in the critical ink: the rejection's own
words, else "The command did not run.". Typing, or another choice, clears the reason. If a command
settles after the palette closed or opened again, the palette ignores it.

## The app's search while it waits

Results belong to the query that they answer. While the next query waits for its answer, the results
of an earlier query stay in place but out of reach. If the reader chooses one, nothing happens.

The wait shows only when it has run for `wait-shown` (300 ms). Then the earlier results dim, and the
arrows pass over them. If no results are listed, "Searching" is under the commands in the place of
the empty line. An answer that comes sooner draws neither. Thus a search that answers at once never
flickers between keys (`debounce: 0`, which asks at each change without a pause). A failed search
shows its failure over a Retry row instead.

## Options

- `groups` (`{ title, commands, rank?, verb?, kind? }`, listed by `rank`, one group to a title) and
  each command (`{ id, label, icon?, hint?, code?, meta?, metaTone?, mono?, keys?, next?, keywords?,
  detail?, tone?, artwork?, round?, disabled?, verb?, kind?, onSelect }`).
- `metaTone` and `tone`: `critical`, `warning`, `good` or `info`. This is a status ink for the meta,
  and for the hint or the second line of a two-line row.
- `disabled`: `true`, or the reason. The row is at half opacity, the arrows pass over it, and it
  never runs.
- `search` (the app's own: `{ search, onOpen, onSeeAll?, minQuery?, debounce?, words? }`).
  `debounce` is the pause in typing before a changed query is asked, with no pause at 0. The other
  options are `defaultQuery`, `filter`, `foot`, `width`, `description`, `wrap` and `busyRelease`.
  `filter` is `fuzzy` by default, `terms`, the app's score, or `given`: the app has matched and
  sorted. `width` applies from 768 (`sm` 384 by default, `md` 512, `lg` 672). `busyRelease` is how
  many ms a running command keeps the palette open (`busy-release`, 5000, by default).

## In the page, as a launcher

With `inPage` the palette is the page: the window of a launcher. The palette fills it, with no box,
shade or edge of its own. The search is its head, 60 tall in `text.title` on the palette's own
ground (`popover`), with a rule under it. The search, the trail, the rows and the foot start on one
line. Everything else is as over the page: rows, groups (one with an empty title has none), the
app's search, and a command that answers later.

- **Choosing closes nothing.** The command itself sets what happens to the window.
- **Escape** goes one step a press: it empties the search, then removes a step from the trail
  (`onBack`), then asks to close. Backspace in an empty search goes back one step too.
- **Tab** runs the active row's second action (`tab`), such as to continue with what was found,
  where Enter ends there. The foot shows both.
- **The trail** (`trail`) is what was chosen before, as one chip for each step over the list. Under
  the chips is the result so far (`trailDetail`).
- **The order is the app's** with `filter` `given`: a launcher sorts by habit, which no spelling can
  give.
- **The app hears** the words (`onQuery`), and the active row or search result (`onActive`). It also
  gets how tall the palette would be with every row in sight (`onHeight`), so its window can grow
  and shrink. `folded` draws the search alone.
- **The app's mark** (`mark`) is in the place of the search icon, at full strength. While the app is
  at work (`working`), a spinner is there.
- If the palette has no use for a key, the key goes to the app, and so does Mod+K.

`tab`, `onActive`, `startAt`, `trail`, `onBack` and `given` apply over the page as well.

## Sizes

| | Value |
|---|---|
| box | 384 (`md` 512, `lg` 672) from 768, padded `palette-inset` (4; 8 in indigo), `radius-surface` |
| search | `density.control` tall, a finger tall below 768, 4 in from the box's pad at its top and sides; icon 16; `radius-control`; `text.body` |
| group | 4 on every side; its title padded `palette-row-inset-x` across and 6 down: 32 tall, `text.badge` |
| row | `palette-row-inset-x` across and `palette-row-inset-y` down: 34 tall (38 in indigo), a finger tall below 768; 8 between its pieces; icon 16; `radius-lg`; `text.body` |
| hint, code, meta | `text.help`; the label, hint and code 8 apart; the meta 12 after the label |
| keys | 6 between key caps (20 tall); the kind 8 before them |
| refusal | 8 down, 6 between its mark (16) and its words, `text.body`; its words have the same inset as the rows' |
| empty | 24 over and under, `text.body` |
| foot | 12 across, 6 down, 12 between its pieces, `text.help` |
| list | at most 384 or 60 percent of the window; 6 under the last group |

## States and tokens

| State | Paint |
|---|---|
| rest | box: parts/dialog's (`popover`, a 1px `border-strong` edge, `elevation-dialog` under it). search: `input/30` ground and edge, `radius-control`; its icon `muted-foreground` at 0.5. group title: `muted-foreground`. separator: `border`. row: `foreground` (the group's ink), `radius-lg`. icon, hint, code, meta: `muted-foreground`. kind: `faint`. keys: on `muted`, `muted-foreground`, `radius-sm`, `text.badge`. empty: the box's ink, `popover-foreground`. foot: `muted-foreground` under a `border` rule |
| active | row: `accent` ground, `accent-foreground` ink, as in every list of choices; its icon, hint, code, meta and kind are `accent-foreground` too, unless a tone sets them |
| twoLine | the meta, hint or code at the row's end `muted-foreground`, as on one line |
| disabled | row at 0.5 |
| busy | the spinner is in `muted-foreground` (`accent-foreground` on the active row); nothing closes the palette |
| released | after `busy-release`: the Stop waiting row is at the top of the list; it, Escape and the Close release the palette |
| searching | after `wait-shown` without the search's answer: "Searching" with a spinner in `faint` where nothing is listed, or the earlier results at 0.5 and passed over; if the answer comes sooner, neither |
| refused | the refusal in `critical-ink` with a circled alert, under a `border` rule |
| critical, warning, good, info | the meta (`metaTone`) or the hint (`tone`) in `critical-ink`, `warning-ink`, `good-ink` or `info-ink` |
| phone | the search and rows a finger tall below 768; a meta under its label below 640 |
| touch | Close at the foot |

## Keyboard

- Mod+K opens the palette, from a field too (Ctrl+K as well on a Mac), and a second press closes it.
  This applies in a `Shell` or not, `usePaletteShortcut` included, but not while a command runs.
- Typing filters the commands. ArrowDown and ArrowUp move the active row past disabled rows, and
  stop at the first and the last, as every list of choices does. Home and End go to them. The list's
  own Ctrl+N, Ctrl+J, Ctrl+P and Ctrl+K are off, so Ctrl+K has one meaning.
- Enter runs the active command. On Stop waiting, it closes the palette and releases the command.
  Escape closes the palette, and the focus goes back where it was. Escape does not do this while a
  command runs and has not yet run for `busy-release`.

- In the page: Tab, Ctrl+N and Ctrl+P (down and up), Backspace and Escape work as described above.

## Words

`COMMAND_PALETTE_WORDS`: `placeholder` "Search or run a command", `empty` "No command matches.",
`title` "Command palette" (the dialog's name to a screen reader), `close` "Close", `open` "Open"
(the foot's verb when neither the row nor its group names one), `palette` "Command palette",
`sequence` "then", `running` "Running", `refused` "The command did not run.", `stopWaiting` "Stop
waiting". `PALETTE_SEARCH_WORDS` (the app's search): `searching` "Searching", `failed` "The search
did not answer." (`searchFailed` in the spec), `retry` "Retry", `seeAll` "See all results for
“{query}”". The app gives the words of every group and command, and a rejection's own words.

## Renderer-specific

- **sokkel-ui:** It uses the library's own list inside the library's dialog. The list is `ui/cmdk`,
  taken from cmdk 1.1.1 without its dialog and Radix helpers. It has the same keys, filtering,
  `cmdk-*` attributes and props. The palette no longer depends on cmdk, and what this spec says of
  it still applies.

  Only a screen reader reads the dialog's title and description. `fuzzy` scores with the list's own
  `commandScore` (cmdk's). Every way of matching goes through `filterCommands`, which sorts the rows
  of each group, and the groups by their best row. In a `Shell` the palette takes the app's groups
  and each screen's (`useCommands`), ranked.

  The active row is the list's value, so the foot can show its verb. The list's own vim keys are off
  (`vimBindings`). The open palette binds Mod+K itself, before the shell's own. It closes through
  the hold that a running command keeps.

  `pointer-coarse` decides the touch screen's Close, `max-md` the finger heights and the width, and
  `max-sm` the fold of the meta. The list fades at its foot. `useSearch` gives `slow` when a query
  has waited `WAIT_SHOWN` (from `wait-shown`), timed as `useBusyRelease` times its wait.
  `searchWait` changes it into the Searching line and the dimmed results.
- **sokkel-egui:** `CommandPalette::new(id, groups, &mut query, &mut highlight).show(ctx)` returns
  `PaletteOutcome { run, close }`, and the app runs the command that it names. `palette_shortcut` is
  Mod+K. Rows are the dropdown menu's `MenuItem::Action` in the palette's look. `place_commands` and
  `appearance_commands` build groups from the rail and the look.

## Where the launcher is

sokkel-gpui draws it (`CommandPalette::in_page`), and so does sokkel-ui as of 1c0e458 (`inPage`). In
sokkel-ui, `onQuery` is `query` and `onQueryChange`, `onActive` is `onActiveChange`, and `startAt`
is `defaultActive`. sokkel-egui (deprecated) and sokkel-tui do not draw it: they are partial for it
alone.

## Where sokkel-egui differs today

As of ef28444, partial: it does not draw the launcher (`inPage`). `CommandPalette` matches the spec's ends (Home and End too), rows, search
icon, empty, edge and shadow, list, and matching. Fuzzy is cmdk 1.1.1's `commandScore`, ported and
checked against sokkel-ui's to 1e-9. Terms and the app's own score are there too.

These are also built:

- a command's promise (busy and held open, the Running row, Stop waiting after busy-release)
- `width`, and Mod+K, which closes the open palette
- `meta` and `metaTone`, hint tones, `code`, `mono`, sequences, `kind`, verbs and the foot
- two-line rows, disabled commands, `description`, `wrap` and ranks
- the touch screen's Close, and finger rows below 768
- the words and the refused line
- the app's search with its debounce, its wait, its failure with Retry, See all and the query's
  marked words.

Nothing else differs.

## Where sokkel-tui differs today

As of f137bfe, partial: it does not draw the launcher (`inPage`). Groups go by their best command under fuzzy and terms, ties go by rank, and
the app's results are last. It has a chooser's description, tones, ranks, kinds and verbs, See all,
minQuery and debounce (c14). Every row is one row, as its cells note gives, so wrap is not drawn. A
two-line row's artwork is its icon.
