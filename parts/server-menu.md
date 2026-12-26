# Server menu

The server that an app talks to, for the top bar's actions. Its face has a dot in the state's color, which pulses while the app asks. The face also has the server's name, and its version in the code face. It opens a menu that gives the state in words, with the server's facts under it. The menu also has Check again and the app's own items.

The app can add states of its own (degraded). It can draw a quiet face, which is only a dot until something is wrong. It can list every check behind the state in a tooltip on the face and in the menu. The structured spec is [`server-menu.json`](server-menu.json).

Sources: sokkel-ui `packages/core/src/components/ServerMenu.tsx`, `packages/core/src/components/Dot.tsx`, `packages/core/src/components/ui/badge.tsx`, `packages/core/src/components/ui/dropdown-menu.tsx`, `packages/core/src/components/ui/tooltip.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| face | parts/button's ghost at sm, 8 across and 8 between its pieces: the dot, the name, the version and a chevron. Its accessible name is words.label, the name, the version and the state. On a phone the name is not drawn; the dot and the version stay. |
| dot | The state's dot (index.json statuses): up in succeeded, down in failed, checking in skipped and pulsing, an app's own state in its color. When the face is quiet and something is wrong, the state is also in words beside the dot. |
| name | The server's name, cut to its room. It is hidden below md. |
| version | The version in the code face on parts/badge's secondary chip. |
| chevron | A chevron down, 16, in muted-foreground. It is not drawn with onPress or quiet. |
| menu | parts/dropdown-menu's popup at the face's end, 288 wide. It has the state's label with its icon, the info, the checks behind a separator, then Check again and the app's items behind a separator. |
| stateLabel | The menu's label: the state's icon, then the state in words. The icon is a plug while well, a crashed server while down, turning arrows while checking, and an alert otherwise. |
| info | Under the label, padded 8 across and 6 under, 4 apart, text.help in muted-foreground. First is the name at 450 in foreground, with the environment after it. Then come the version in the code face while quiet, and each fact on its own line. |
| checks | Every check behind the state, one on each line, 4 apart. Each has its dot, its name at 450, its state's words and its detail, quieter. In the menu they are padded 8 across and 6 down. In the tooltip they are under its head. |
| tooltip | With checks or checkedAt: parts/tooltip at the face's end, under it. It has the name at 450, the environment and the version, then words.checkedAt, then the checks. |

## Options

- `name`: The name of the server, such as the deployment's name.
- `version`: The version that the server answers with, drawn in the code face beside the name.
- `environment`: Which deployment it is, such as production. It is beside the name in the tooltip and the menu.
- `state` (`up`, `down`, `checking`): Whether the server answers, does not answer, or the app asks it now; or a state that the app names in states.
- `states`: The app's own states with their words and colors, such as degraded in warning. A state named up, down or checking changes that state's words or color.
- `quiet` (`false` by default): A quieter face. It is the dot alone while the server is well (its state drawn good or succeeded) or while the app asks it. Otherwise it is the dot with the state in words. The name and the version stay in the menu and in the face's accessible name.
- `checks`: Every check behind the state, each { name, state, detail? }, listed in a tooltip on the face and in the menu.
- `checkedAt`: When the server was last asked. The tooltip shows it relative to now: words.checkedAt.
- `recheck`: Called when the tooltip opens while the app does not ask the server, so the app can ask again.
- `onPress`: A press on the face calls this instead of opening the menu, for an app with its own pane about the server. There is then no menu and no chevron.
- `facts`: Lines under the name in the menu: its address, what it serves, how it stores.
- `onCheck`: Asks the server again. It adds Check again to the menu. While checking, its icon turns, its words are words.checking, and it is disabled.
- `children`: The app's own items after Check again, such as a link to a page about the server.
- `defaultOpen` (`false` by default): Starts with the menu open.

## Sizes

- face: padX `8`, gap `8`. parts/button's sm, with its padding and gap set to 8.
- chevron: height `16`, width `16`
- menu: width `288`
- info: padX `8`, gap `4`. 6 under it.

## States and tokens

- rest: Up: the dot is in succeeded.
- down: Not answering: the dot is in failed. When quiet, the state is in words beside it.
- checking: The app asks the server: the dot is in skipped, pulsing. Check again turns its icon and shows words.checking.
- hover: The pointer is over the face.
- focus: Keyboard focus on the face: parts/button's focus outline.
- open: The menu is open.
- chevron at rest: ink `muted-foreground`.
- version at rest: ground `secondary`, ink `secondary-foreground`, radius `radius-chip`, text `text.badge`.
- info at rest: ink `muted-foreground`, text `text.help`.

## Keyboard

- Tab: Reaches the face. Its tooltip shows on focus.
- Enter, Space, ArrowDown (the face has focus): Opens the menu (parts/dropdown-menu's keys), or calls onPress.
- Escape (the menu is open): Closes the menu, and the face gets the focus again.

## Words

- `up` Connected (`serverMenu.up`)
- `down` Not answering (`serverMenu.down`)
- `checking` Checking (`serverMenu.checking`)
- `check` Check again (`serverMenu.check`)
- `label` Server (`serverMenu.label`)
- `checkedAt` Checked {ago} (`serverMenu.checkedAt`)

## Where each renderer stands

- sokkel-egui: As of fc9d27e: No environment, states, quiet, checks or checkedAt, recheck, onPress, defaultOpen or tooltip. The name is not cut, and is not hidden below md. The version chip is not text.badge at 500 in the code face. The check icon does not turn while checking. ArrowDown does not open the menu. The face, the dot, the menu and the facts match.
- sokkel-tui, as of f137bfe: built. As proposal c15 reads it, the face is a ghost button at sm and
  the menu is the dropdown's popup. The tooltip shows in the status line. Well, down and checking
  are circle-check, circle-alert and rotate-cw (no plug glyph). The checking pulse is drawn still
  (principle 21).
- sokkel-gpui, as of e224d77: built.
