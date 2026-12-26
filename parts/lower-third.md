# Lower third

A title over a video, as a documentary names who or what is on screen. It is a card at the lower left of
the picture, with a solid bar in the accent down its start edge. It has a small kicker, letter-spaced in
capitals in the accent's ink, and a large bold headline under it. Its ground is dark and translucent, so
that it can be read over any picture. It shows while the app keeps it `open`, or while the player's
playhead is between `from` and `to`, and slides in from its start edge. The structured spec is
[`lower-third.json`](lower-third.json).

Sources: sokkel-ui `packages/presentation/src/LowerThird.tsx`, `LowerThird.shared.ts`, and
`packages/core/src/components/media/VideoPlayer.tsx` for the overlay it stands in.

## Anatomy

| Piece | What it is |
|---|---|
| container | A card in the player's overlay at the lower start corner of the picture, inset 8 (12 from an `lg` player, 24 from `4xl`). It is as wide as its words, and at most three quarters of the player from `lg`. It has `terminal/80`, `radius-surface` and the pop elevation. The video player of a renderer may keep no playhead, or may not publish the held room. The app then gives the renderer the box of the picture, the position and the room held at its foot (sokkel-egui's proposal f31). |
| bar | 4 wide (6 from `4xl`) down the start edge, as tall as the card, in the tone's mark. |
| kicker | The app's small line: letter-spaced as the eyebrow role (0.18em), in capitals, at 500, in the tone's ink. |
| headline | The app's large line: at 600 in `terminal-foreground`, balanced over its lines. |
| held | What the player draws at its bottom. The card stays above it. It is the controls while they show, and two lines of captions at the viewer's caption size while a caption track is on. |

## Captions and the lower third

Captions keep their own line under the card. The player knows where it draws its controls and its
captions. Thus it publishes the height that they use at its bottom (sokkel-ui's `--video-bottom-held`).
This height is the controls' 16 spacing steps while they show. While a caption track is on, it also has
two lines of captions, at the size that the viewer chose, above the place of the captions. The bottom of
the card is that height plus its inset, eased as it changes.

Captions never move for the card. Broadcast captions move to the top. Here, that would put them against
a chapter badge in the upper corner, and would move the reader's eye.

## Options

- `headline`, `kicker`: the app's lines.
- `tone`: `primary` (the theme's accent on the terminal ground, `terminal-accent`), `neutral`,
  `warning`, `critical`. The bar and the kicker use it. Each ink has 4.5:1 on the terminal ground in
  every theme.
- `size`: `sm`, `md` (default), `lg`. Each steps up the type scale as the player becomes larger (see the
  notes of the sizes). Thus it keeps its share of the picture in full screen.
- `open`; `from` and `to` in seconds of the video, read from the player. `onOpenChange` tells the app
  when the span shows and hides the card, if the app does not keep `open`.

## States

- rest (shown), hidden (faded and moved 16 toward its start edge, out of the reading order). The
  change takes `motion-base`, eased out. With reduced motion it is immediate.

## Words

None of its own: the app gives both lines.

## In cells

The card is on the flat ground of `lower-third.<tone>.rest.container`, at the lower start corner of the
picture. It is 8, 12 or 24 px in, by the width of the player. It has a column of `bar-levels`' half block
in the tone's mark, then the kicker, a capital eyebrow row in the tone's ink. The headline is bold and
balanced, and is at most three quarters of the width of the picture from lg. Its lengths are the player's
in columns, or the canvas's share on a slide. The sizes differ only in padding.

The card stays above the rows that the player holds at its foot (a deck's progress line and captions). The
app gives the position, and the span shows the card while the position is in `[from, to)`.
`onOpenChange` is called once each time the card comes and goes. The card does not slide in (sokkel-tui's
proposal c111).

## Where each renderer stands

- sokkel-ui: built. The card blurs what is behind it (`backdrop-blur-sm`). Only the web draws this look,
  and no paint contains it. A renderer without a backdrop filter draws the card on `terminal/80` alone
  (sokkel-egui's proposal f31).
- sokkel-egui, as of 4b5ff68: built. LowerThird::new(headline) has kicker, tone, size, open,
  span(from, to, position) and held. It is drawn over the rect of a picture at a scale (show(ui, picture,
  scale): 1 over a video; show_on over a slide's canvas). The card is at the lower start corner, inset 8,
  12 from lg or 24 from 4xl, and is at most three quarters of the picture from lg. It is on the ground of
  lower-third.<tone>.rest.container with the pop elevation, rounded by radius-surface. The bar is 4 (6
  from 4xl) in the tone's mark. The kicker is in capitals, letter-spaced as the eyebrow role, in the
  tone's ink. The headline is in terminal-foreground, balanced. In sm, md and lg, the type and the padding
  step with the picture's width as the sizes say. If the app gives open, the card shows as open says. If
  not, it shows while the position is at or after from and before to. With no span, it always shows.
  LowerThirdResponse::changed tells the app once each time the span shows or hides it. The card slides 16
  in from its start edge and fades over motion-base, or shows at once with reduced motion (the app's or
  the system's). It stays above held (the deck's captions on a stage). While it shows, its kicker and
  headline name it to a screen reader. The kicker is at 500 and the headline at 600, as sokkel-ui's code
  sets them (proposal f33).
- sokkel-tui, as of 6c966a1: built. It is as its cells note reads it (c111). LowerThird is the card at
  the picture's lower start corner, inset 8, 12 from lg or 24 from 4xl. It is on the flat ground of
  lower-third.<tone>.rest.container, padded by size and the player's width. The bar is a column of
  bar-levels' half block in the tone's mark. The kicker is a row at the eyebrow role, in capitals in the
  tone's ink, cut with an ellipsis. The headline is bold in lower-third.base.rest.headline, balanced,
  and at most three quarters of the player from lg. Its lengths are the player's in columns, or the
  canvas's share on a slide (on_canvas). The card stays above the rows that the player holds at its foot
  (held). If the app gives open, the card shows as open says. If not, it shows while the position that
  the app gives is at or after from and before to. open_change tells the app once each time it comes and
  goes. With no span, it always shows. The sizes sm, md and lg differ only in padding.
- sokkel-gpui, as of e224d77: built. gpui cannot blur a part of a window, so the ground is drawn on its
  paint alone.
