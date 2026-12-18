# Status line

The foot strip across the window's bottom edge. A short note at its start, in its tone, and short
facts at its end, on one row of fixed height that never grows. It stands level with the rail's foot
cell, so the account and the status read as one bar. The structured spec is
[`status-line.json`](status-line.json).

Sources: sokkel-ui `packages/core/src/components/StatusLine.tsx` (`StatusLine`, `StatusLineProps`,
`StatusTone`, `StatusItem`), which draws the strip. `Shell.tsx` gives it its room (its `footer`), and
`Rail.tsx` the foot cell beside it.
sokkel-egui: `crates/core/src/widgets/frame.rs` (`StatusLine`, `StatusTone`).

## When to use

The status line is for live state the reader needs and would otherwise miss: an editor's saving,
a stream, a connection or a sync, a run in progress, a wall's freshness, and facts that go with
that state. An app draws one only when it has such state; otherwise the shell gets no foot, and
draws no strip in its place: the rail keeps its foot cell at its own foot, and the content (or a
bottom strip, such as a player) reaches the window's bottom edge.

Leave it out when all it would say is:

- "All changes saved" where no editor or draft waits to be saved, as in an app whose writes are
  single presses (a message sent, a star, a move), each of which shows its own outcome;
- counts the rail or the page already shows, such as unread messages beside a list that marks
  them;
- a note that never changes, or settings the reader chose and can see in Settings.

A part that shows its own state (a composer's draft saved, a call's length on the call) keeps
saying it there, not in the foot.

## Anatomy

| Piece | What it is |
|---|---|
| strip | Drawn by the status line itself: `spacing-shell-foot` tall, `page-foot-ground` under a `page-foot-line` rule, 12 across, under the content and the panel, beside the rail's foot cell. The shell gives it the room and draws no strip of its own |
| note | The short note at the start, in its tone's ink, on one line; cut short first |
| live dot | With `live`: an 8 dot before the note in its ink, a second one pulsing out from it |
| facts | `StatusItem`s at the end, 12 apart, kept to at most 70 percent of the row. Each keeps its whole width; one with no room left drops out of sight whole, from the end, so only whole facts show, and a fact alone in a strip too narrow for it has its value cut short inside its own box |
| item | An optional `label` in `muted-foreground`, then the value; with `code`, an identifier in the code face |

## Options

- `note`; `tone`: `quiet` (default), `live` (something going now, said as information, not a
  warning), `warn`, `error`; `live` for the pulsing dot.
- The facts: `StatusItem` with `label`, the value, and `code`.

## Sizes

| | Value |
|---|---|
| Strip | `spacing-shell-foot` (46) at both densities; pad 12 at each end; `text.help`. One row: the note, the room between and the facts, 12 apart |
| Note | the dot 8 before the words |
| Live dot | 8 round |
| Facts | 12 apart; label to value 6 |

Nothing wraps. A long note is cut short with an ellipsis, then the last fact.

## States and tokens

| State | Paint |
|---|---|
| rest | strip: `page-foot-ground`, rule `page-foot-line`, ink `page-foot-ink`. note: `page-foot-ink` |
| toneLive / toneWarn / toneError | note: `info-ink` / `warning-ink` / `critical-ink` |
| live | the dot in the note's ink, its pulse at half opacity, still when motion is reduced |
| code | a fact's value in `foreground`, in the code face. A plain value stays in `page-foot-ink`; a label is `muted-foreground` |

## Keyboard and words

No keys, no words and no controls of its own. The app gives the note and every fact; a control it
puts there is a button, which wears the frame's one focus look (`patterns/shell`).

## Renderer-specific

- **sokkel-ui:** `StatusLine` draws the strip (ground, rule, height, pad, ink) and the note and the
  facts in it, so a story or an app draws one part; the shell's `footer` only gives it its room. A
  shell with a bottom strip and a rail foot but no `foot` draws an empty `StatusLine`. The pulse is `animate-ping`, which `motion.css` stills when motion
  is reduced.
- **sokkel-egui:** `StatusLine` draws the strip and its contents in the rect the `Shell` gives
  its foot, laying out galleys cut short with an ellipsis.

## In cells

The server is a fact led by `status-dot` in its state's color and a column, then its name in the
code item's ink; while the server is neither well nor being asked, the state's words follow a column
after the name in the state's ink, the server menu's words and colors. The pulse is not drawn. It
keeps its whole width or drops from the end; alone and too wide, its name is cut while the dot and
the words stay. The words are in the help role, not bold (sokkel-tui's proposal c58).

## Where sokkel-egui differs today

As of d501ba6, built. Drawn: the note in its tone (info-ink, warning-ink and critical-ink, quiet in
the foot's ink), the live dot pulsing 8 before it, facts and labelled items 12 apart at the end in
the order they were given, in at most 70 percent of the row, dropping whole from the end, a lone
fact cut short, an item's label in muted-foreground and a code value in foreground's code face. The
server among the facts (StatusLine::server with StatusServer): an 8 dot in its state's color,
pulsing while the app asks (still when motion is off), its name (in the foreground's code face with
code), and while it is neither well nor being asked its state's words at 500 in the state's ink, 6
after the name; the states and their words are the server menu's (ServerOwnState, ServerMenuWords).
Alone and too wide, its name is cut short while the dot and the words stay.

## Where sokkel-tui stands

- sokkel-tui, as of c350c86: built. Drawn from the spec in cells. The server among the facts (c58):
  a dot in its state's color and the name, the state's words after it only while it is wrong.
