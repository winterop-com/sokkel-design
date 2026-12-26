# Page state

The states that a read ends in: loading, failed, empty, and the content (principle 11). They stay
distinct all the way to the screen. The heading of a failure is what the server answered. Its diagnostic
and the problems that it named are under the heading, with Try again. A failed read of secondary data is
a warning about part of the page, not the failure of the page.

A state is drawn in a box of its own, or unframed inside a panel. For example, a table draws its own
failed read under its heads. The structured spec is [`page-state.json`](page-state.json).

Sources: sokkel-ui `packages/core/src/components/PageState.tsx` (`PageState`, `PageStateProps`,
`PageStateWords`/`PAGE_STATE_WORDS`, `pageStateHeading`, `PageStateTone`, `PageStateHeadingLevel`,
`ReadOutcome`, `Frame`), `ProseText.tsx` (a written diagnostic's code) and `ui/button.tsx` (Try
again). sokkel-egui: `crates/core/src/widgets/page.rs` (`PageState`, `PageStateTone`,
`PageStateWords`).

## Anatomy

| Piece | What it is |
|---|---|
| frame | The row that a state is drawn in: a box of its own on the card's ground. Unframed (`frame={false}`), it is the same row with no ground and no edge in any tone, and with a panel's padding |
| spinner, loading word | Loading: a ring that turns and "Loading", announced politely |
| mark | Failed: an alert in a circle at the row's start, level with the heading's first line. In the warning tone, a triangle |
| heading | Failed: by what the server answered (below). It is a plain line, or the page's `h1` or a part's `h2` (`headingLevel`). It is announced as an alert, and politely in the warning tone |
| diagnostic | The server's words, or the app's sentence instead of them |
| code | The backticked part of a written diagnostic or problem, in the code face on a muted chip |
| problems | Each failure that a refusal named, as a bulleted list under the diagnostic |
| retry | With `onRetry`: Try again, an outline `sm` button with an arrow that turns |
| message | Empty: the one line that the app gives |
| empty content | Empty with more than a sentence: the app's own empty state, in the place of the frame |
| content | The read returned something: drawn as given |

**The heading** gives what the server answered:

- "The server is not answering" when no answer came
- "Nothing is there" for a 404 (an absence, not a refusal)
- "Part of this page could not be read" in the warning tone
- "The server refused this read" for all other answers.

## Options

- `loading`. `error` (the server's words) with `status` (an HTTP status or `unreachable`, which picks the
  heading), `problems` and `onRetry`. `empty` with `emptyMessage` or `emptyRender`. `children`, the
  content.
- `tone`: `critical` (default, the page's own read) or `warning` (secondary data that the page can do
  without).
- `headingLevel`: `p` (default), `h2` for a part under the page's heading, or `h1`. It is `h1` where the
  state is in the place of a whole page, so the page still has its heading.
- `frame` (default true). `line`: no box and no padding, only one quiet line in the place of a section's
  rows. It is under a heading that is already there ("No links yet." in a side panel). `words`.

## Sizes

| | Value |
|---|---|
| Frame | pad 16 across and 24 down, 12 between its pieces, `radius-surface`, `text.body`. Its pieces are at the top, but loading centers them |
| Unframed | pad `density.panel-pad` (12 / 8) across and 12 down, 12 between its pieces |
| Line | no pad: the place around it gives the pad |
| Spinner, mark | 16. The mark is 2 down, with its center level with the heading's first line |
| Lines | the heading, the diagnostic and the problems 4 apart, then 12 more to Try again |
| Problems | padded 16 at the start, with the discs in the padding |
| Code | padded 4 across, `radius-sm` |
| Try again | `density.control-sm` tall (parts/button, `sm`, outline) |

## States and tokens

| State | Piece: paint |
|---|---|
| rest | nothing: the content is in its place |
| loading | frame: `card`, edge `border-strong`, `radius-surface`, ink `muted-foreground`. spinner: `muted-foreground` |
| failed | frame: `card`, edge `border-strong`. mark: `destructive`. heading: the ink around it (`foreground` on a page or a card), `text.action`. diagnostic and problems: `muted-foreground`, `text.help`. code: on `muted`, `radius-sm` |
| failed + warning | frame: `warning/8`, edge `warning/35`. mark: `warning-ink`, a triangle |
| empty | frame: `card`, edge `border-strong`, ink `muted-foreground`, `text.body` |
| unframed | no ground and no edge, in every tone. A warning has no wash and no box, and its mark and heading show the warning |

## Keyboard

- Tab reaches Try again. Enter or Space on it reads again.

## Words

`PAGE_STATE_WORDS`: `loading` "Loading", `refused` "The server refused this read", `missing`
"Nothing is there", `unreachable` "The server is not answering", `partRefused` "Part of this page
could not be read", `retry` "Try again". The app gives the diagnostic, the problems and the empty
line or its own empty state.

## Renderer-specific

- **sokkel-ui:** loading is `role=status`, and a failure is `role=alert` (`role=status` in the warning
  tone). `pageStateHeading` picks the heading. `DataTable` uses it for its own failed read, an unframed
  `PageState` under its heads (`parts/table`). `ProseText` draws a string diagnostic or problem. The
  spinner continues to turn with reduced motion (`motion.css` leaves `animate-spin`). `emptyRender` and
  `children` are drawn as given.
- **sokkel-egui:** the app picks the state by its constructor (`loading`, `refused`, `missing`,
  `unreachable`, `empty`), not by an HTTP status. The headings are the same. `show` returns true when Try
  again was pressed (`retry(true)`). A richer empty state, and the content, are the app's own drawing in
  the place of the state (such as `Empty`).

## Where sokkel-ui differs today

As of 1c0e458: built.

## Where sokkel-egui differs today

Partial as of 9bb6d83. It has loading, refused, missing, not answering, a part refused and empty, framed or
not, in both tones. It has the diagnostic with code chips, the problems with a hanging indent, Try again
with its arrow, and words. The mark is at 10. `headingLevel` is an AccessKit heading level
(`heading_level(PageStateHeading::H1)` or `H2`).

Loading is announced politely, and a failure is announced as an alert (a status in the warning tone).
`line` is not built.

## Where sokkel-tui differs today

As of 64f4b19: partial.

## Where sokkel-gpui differs today

As of 2416157: built.
