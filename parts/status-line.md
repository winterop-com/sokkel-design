# Status line

The strip across the bottom edge of the window. It has a short note at its start, in its tone, and
short facts at its end. It is one row of fixed height that never grows. It is level with the foot
cell of the rail, so the account and the status look like one bar. The structured spec is
[`status-line.json`](status-line.json).

Sources: sokkel-ui `packages/core/src/components/StatusLine.tsx` (`StatusLine`, `StatusLineProps`,
`StatusTone`, `StatusItem`), which draws the strip. `Shell.tsx` gives it its room (its `footer`), and
`Rail.tsx` the foot cell beside it.
sokkel-egui: `crates/core/src/widgets/frame.rs` (`StatusLine`, `StatusTone`).

## When to use

The status line is for live state that the reader needs and would not see without it. Examples are:

- the saving of an editor
- a stream, a connection or a sync
- a run in progress
- how fresh a wall is
- facts that go with that state.

An app draws a status line only when it has such state. If it does not, the shell gets no foot and
draws no strip in its place. The rail keeps its foot cell at its own foot. The content (or a bottom
strip, such as a player) goes to the bottom edge of the window.

Leave it out when it would show only this:

- "All changes saved" where no editor or draft waits to be saved. An example is an app whose writes
  are single presses (a message sent, a star, a move), and each write shows its own result
- counts that the rail or the page already shows, such as unread messages beside a list that marks
  them
- a note that never changes, or settings that the reader selected and can see in Settings.

Some parts show their own state (the saved draft of a composer, the length of a call on the call).
Such a part continues to show it there, not in the foot.

## Anatomy

| Piece | What it is |
|---|---|
| strip | The status line itself draws it: `spacing-shell-foot` tall, `page-foot-ground` under a `page-foot-line` rule, 12 across. It is under the content and the panel, beside the foot cell of the rail. The shell gives it the room and draws no strip of its own |
| note | The short note at the start, in the ink of its tone, on one line. It is the first to be cut with an ellipsis |
| live dot | With `live`: an 8 dot before the note in its ink, and a second dot that pulses out from it |
| facts | `StatusItem`s at the end, 12 apart, kept to at most 70 percent of the row. Each fact keeps its whole width. If there is no room for a fact, the whole fact is not shown. Facts drop from the end, so only whole facts show. If a fact is alone and the strip is too narrow for it, its value is cut with an ellipsis inside its own box |
| item | An optional `label` in `muted-foreground`, then the value; with `code`, an identifier in the code face |

## Options

- `note`; `tone`: `quiet` (default), `live` (something in progress now, shown as information, not as
  a warning), `warn`, `error`; `live` for the pulsing dot.
- The facts (`facts`): `StatusItem` with `label`, the value, and `code`.
- A server among the facts (`server`): `StatusServer` with `name`, `state`, `states` and `code`.

## Sizes

| | Value |
|---|---|
| Strip | `spacing-shell-foot` (46) at both densities; pad 12 at each end; `text.help`. One row: the note, the room between and the facts, 12 apart |
| Note | the dot 8 before the words |
| Live dot | 8 round |
| Facts | 12 apart; label to value 6 |

Nothing wraps. A long note is cut with an ellipsis first, then the last fact.

## States and tokens

| State | Paint |
|---|---|
| rest | strip: `page-foot-ground`, rule `page-foot-line`, ink `page-foot-ink`. note: `page-foot-ink` |
| toneLive / toneWarn / toneError | note: `info-ink` / `warning-ink` / `critical-ink` |
| live | the dot in the ink of the note, its pulse at half opacity. The dot does not move with reduced motion |
| code | the value of a fact in `foreground`, in the code face. A plain value stays in `page-foot-ink`; a label is `muted-foreground` |

## Keyboard and words

It has no keys, no words and no controls of its own. The app gives the note and every fact. A
control that the app puts there is a button, which shows the one focus look of the frame
(`patterns/shell`).

## Renderer-specific

- **sokkel-ui:** `StatusLine` draws the strip (ground, rule, height, pad, ink) and the note and the
  facts in it. Thus a story or an app draws one part, and the shell's `footer` only gives it its
  room. A shell with no foot draws no strip, not even an empty one. The
  pulse is `animate-ping`, which `motion.css` stops with reduced motion.
- **sokkel-egui:** `StatusLine` draws the strip and its contents in the rect that the `Shell` gives
  its foot. It lays out galleys that are cut with an ellipsis.

## In cells

The server is a fact that starts with `status-dot` in the color of its state. After one column comes
its name, in the ink of the code item. If the server is not well and is not being asked, the words
of the state follow. They are one column after the name, in the ink of the state. These are the
words and colors of the server menu. The pulse is not drawn.

The fact keeps its whole width or drops from the end. If it is alone and too wide, its name is cut,
and the dot and the words stay. The words are in the help role, not bold (sokkel-tui's proposal
c58).

## Where sokkel-egui differs today

As of d501ba6, built. These are drawn:

- the note in its tone (info-ink, warning-ink and critical-ink, quiet in the ink of the foot)
- the live dot, pulsing, 8 before the note
- facts and labelled items 12 apart at the end, in the order that they were given, in at most 70
  percent of the row. They drop whole from the end, and a fact that is alone is cut with an ellipsis
- the label of an item in muted-foreground, and a code value in foreground in the code face.

The server is among the facts (StatusLine::server with StatusServer). It has an 8 dot in the color
of its state, which pulses while the app asks. The dot does not move when motion is off. Its name
follows (in the foreground's code face with code).

While the server is not well and is not being asked, the words of its state show. They are 6 after
the name, at 500, in the ink of the state. The states and their words are those of the server menu
(ServerOwnState, ServerMenuWords). If the fact is alone and too wide, its name is cut with an
ellipsis, and the dot and the words stay.

## Where sokkel-tui stands

- sokkel-tui, as of c350c86: built. Drawn from the spec in cells. The server is among the facts
  (c58): a dot in the color of its state and the name. The words of the state come after the name
  only while something is wrong with the server.
