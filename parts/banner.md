# Banner

A strip across the top of a screen or the app, for a state that holds until it changes. Examples are
a server that does not answer, a read-only instance and a pending upgrade. The strip shows the mark
of the tone, the words, the app's actions at the end and a dismiss. It sits on the wash of the tone,
with a rule in the tone under it.

The banner is one line where it fits. Where the strip is narrow, the words wrap, so that nothing
that a reader needs to act is lost. The actions move under the words. In the shell, the banner is in
the `banner` slot between the top bar and the content. It does not scroll with the content
(`patterns/shell`). The structured spec is [`banner.json`](banner.json).

Sources: sokkel-ui `packages/core/src/components/Banner.tsx` (`Banner`, `BannerProps`, `BannerTone`,
`BANNER_WORDS`), `IconButton.tsx` (the dismiss), and `Shell.tsx` (`banner`, drawn in a `shrink-0`
box between the top bar and the page column, outside the scroller).

## Anatomy

| Piece | What it is |
|---|---|
| container | The strip: a row that wraps, padded 12 across and 6 down. The room between pieces is 8 across, and 4 between wrapped lines. A 1px rule is under it. It has `role=alert` in the critical tone, and `role=status` in the others |
| mark | 16 square in the strip's ink: `CircleAlert` (critical), `TriangleAlert` (warning), `Info` (info), `CircleCheck` (good), or the app's `icon` |
| message | `children` in `text.body`, `flex-1 basis-3xs`. The message is at least 256 wide on a shared line. If there is less room, the actions wrap under it |
| actions | `actions`, at the end (`ms-auto`), 8 apart |
| dismiss | With `onOpenChange`: `IconButton` (ghost, square at `sm`, an `X`), named `words.dismiss`. Its ink is the ink of the strip (`text-current`). It is at the end with the actions. With no actions, it is also at the end of a wrapped line |

## Options

`tone` (`critical`, `warning`, `info` (default), `good`), `icon`, `actions`, `open`, `onOpenChange`,
`children`, `words`.

## Tones

| Tone | Ground | Rule under it | Ink |
|---|---|---|---|
| critical | `critical/12` | `critical/35` | `critical-ink` |
| warning | `warning/12` | `warning/35` | `warning-ink` |
| info | `info/12` | `info/35` | `info-ink` |
| good | `good/12` | `good/35` | `good-ink` |

The banner stands on `background` (the ground of the shell). It also stands on `card`: the kitchen
sink and forms put a banner inside the body of a section. Thus the resolver writes the opaque forms
of the tones over both: `flat` and `flatOn.card`. A terminal draws those forms, never the 12 percent
wash.

## Keyboard

- Tab reaches each action, then the dismiss.
- Enter or Space on the dismiss calls `onOpenChange(false)`.

## In cells

The banner is one row. It has the icon of the tone, a gap of 1, the words, and the actions as
one-row buttons at the end. The `x` dismiss is last, 3 columns wide. The words never wrap. Words
that do not fit are cut with an ellipsis, and the note of the status line shows the full text
(principle 23).

The rule under the banner is not drawn, because the flat ground marks the strip. In cells, as on the
web, a banner has its actions and its dismiss, because they are options of the part. In the banner
slot of the shell, it takes one row under the top bar while it shows. It takes no row while there is
no banner.

## Words

`dismiss` Dismiss (`banner.dismiss`).

## Where the other renderers differ today

- sokkel-egui, as of 9bb6d83: built. It draws the four tones on their wash with the rule under, and
  the mark or the `icon` option. The words wrap, the actions are at the end, and the shell has its
  banner slot. The dismiss (`Banner::open(&mut bool)`) is named `words.dismiss`. The actions and the
  dismiss wrap under the words, at the end of the row. A screen reader gets the critical tone as an
  alert and the others as a status.
- sokkel-tui, as of f137bfe: built. It is one row, as its cells note says: the mark of the tone or
  the app's icon, then the words. The app's actions, as sm outline buttons, and the dismiss are at
  the end of the row. They are stops after the stops of the top bar. Its words are by message id.
  Below 256 px the words are cut, not wrapped.

## Where sokkel-gpui differs today

As of e224d77: built.
