# Lower third

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A title over a video, as a documentary names who or what is on screen: a card at the picture's lower
left, a solid bar in the accent down its start edge, a small kicker letter-spaced in capitals in the
accent's ink, and a large bold headline under it, on a dark translucent ground so it reads over any
picture. It shows while the app holds it `open`, or while the player's playhead is between `from`
and `to`, sliding in from its start edge. The structured spec is [`lower-third.json`](lower-third.json).

Sources: sokkel-ui `packages/presentation/src/LowerThird.tsx`, `LowerThird.shared.ts`, and
`packages/core/src/components/media/VideoPlayer.tsx` for the overlay it stands in.

## Anatomy

| Piece | What it is |
|---|---|
| container | In the player's overlay at the picture's lower start corner, inset 8 (12 from an `lg` player, 24 from `4xl`); its width the words', at most three quarters of the player from `lg`; `terminal/80` with a blur behind, `radius-surface`, the pop elevation. |
| bar | 4 wide (6 from `4xl`) down the start edge, the card's full height, in the tone's mark. |
| kicker | The app's small line: letter-spaced as the eyebrow role (0.18em), in capitals, at 500, in the tone's ink. |
| headline | The app's large line: at 600 in `terminal-foreground`, balanced over its lines. |
| held | What the player draws at its bottom, which the card keeps above: the controls while they show, and two lines of captions at the viewer's caption size while a caption track is on. |

## Captions and the lower third

Captions keep their own line under the card. The player knows where it draws its controls and its
captions, so it publishes the height they hold at its bottom (sokkel-ui's `--video-bottom-held`): the
controls' 16 spacing steps while they show, and while a caption track is on, two lines of captions
at the size the viewer chose over where the captions sit. The card's bottom is that height plus its
inset, eased as it changes. Captions never move for it: moving them to the top, as broadcast
captions do, would put them against a chapter badge in the upper corner and move the reader's eye.

## Options

- `headline`, `kicker`: the app's lines.
- `tone`: `primary` (the theme's accent on the terminal ground, `terminal-accent`), `neutral`,
  `warning`, `critical`; the bar and the kicker take it, each ink at 4.5:1 on the terminal ground in
  every theme.
- `size`: `sm`, `md` (default), `lg`, each stepping up the type scale as the player grows (see the
  sizes' notes), so it keeps its share of the picture in full screen.
- `open`; `from` and `to` in seconds of the video, read off the player; `onOpenChange` hears the span
  show and hide it when the app does not hold `open`.

## States

- rest (shown), hidden (faded and slid 16 toward its start edge, out of the reading order). The
  change takes `motion-base`, eased out; at once under reduced motion.

## Words

None of its own: both lines are the app's.

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
