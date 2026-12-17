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
| container | In the player's overlay at the picture's lower start corner, inset 8 (12 from an `lg` player, 24 from `4xl`); its width the words', at most three quarters of the player from `lg`; `terminal/80`, `radius-surface`, the pop elevation. A renderer whose video player keeps no playhead or publishes no held room is handed the picture's box, the position and the room held at its foot by the app (sokkel-egui's proposal f31). |
| bar | 4 wide (6 from `4xl`) down the start edge, the card's full height, in the tone's mark. |
| kicker | The app's small line: letter-spaced as the eyebrow role (0.18em), in capitals, at 600, in the tone's ink. |
| headline | The app's large line: at 700 in `terminal-foreground`, balanced over its lines. |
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

## In cells

On `lower-third.<tone>.rest.container`'s flat ground at the picture's lower start corner, 8, 12 or
24 px in by the player's width: a column of `bar-levels`' half block in the tone's mark, the kicker
a capital eyebrow row in the tone's ink, the headline bold and balanced, at most three quarters of
the picture wide from lg. Its lengths are the player's in columns, or the canvas's share on a slide;
the sizes differ in padding alone. It keeps above the rows the player holds at its foot (a deck's
progress line and captions). The app gives the position, and the span shows it while the position is
in `[from, to)`, `onOpenChange` told once as it comes and goes; there is no slide in (sokkel-tui's
proposal c111).

## Where each renderer stands

- sokkel-ui: built (preview). The card blurs what is behind it (`backdrop-blur-sm`), a look the web
  draws alone and kept out of every paint: a renderer without a backdrop filter draws the card on
  `terminal/80` alone (sokkel-egui's proposal f31).
- sokkel-egui, as of d501ba6: built. LowerThird::new(headline) with kicker, tone, size, open,
  span(from, to, position) and held, drawn over a picture's rect at a scale (show(ui, picture,
  scale): 1 over a video; show_on over a slide's canvas): the card at the lower start corner, inset
  8, 12 from lg or 24 from 4xl, at most three quarters of the picture from lg, on
  lower-third.<tone>.rest.container's ground with the pop elevation, rounded by radius-surface; the
  bar 4 (6 from 4xl) in the tone's mark; the kicker in capitals, letter-spaced as the eyebrow role,
  in the tone's ink; the headline in terminal-foreground, balanced; sm, md and lg stepping the type
  and the padding with the picture's width as the sizes say. It shows as open says, else while the
  position is from from up to, not into, to, else always, LowerThirdResponse::changed telling the
  app once as the span shows and hides it; it slides 16 in from its start edge and fades over
  motion-base, at once with motion off, kept above held (the deck's captions on a stage), and is
  named to a screen reader by its kicker and headline while shown. The kicker is at 600 and the
  headline at 700, as sokkel-ui's code sets them (proposal f33).
- sokkel-tui, as of 6c966a1: built. As its cells note reads it (c111): LowerThird, the card at the
  picture's lower start corner, inset 8, 12 from lg or 24 from 4xl, on
  lower-third.<tone>.rest.container's flat ground, padded by size and the player's width; the bar a
  column of bar-levels' half block in the tone's mark; the kicker a row at the eyebrow role in
  capitals in the tone's ink, cut with the ellipsis; the headline bold in
  lower-third.base.rest.headline, balanced, at most three quarters of the player from lg; its
  lengths the player's in columns, or the canvas's share on a slide (on_canvas); kept above the rows
  the player holds at its foot (held); shown as open says, else while the position the app gives is
  in from up to to (open_change telling the app once as it comes and goes), else always. sm, md and
  lg differ in padding alone.
