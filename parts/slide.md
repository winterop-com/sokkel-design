# Slide

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A free slide: an optional kicker and headline at its top and the rest of the stage the app's, for a chart, a table or a picture of its own. A chart from the charts package goes in as children; the stage is dark in its own theme scope, so the chart reads the dark tokens. The structured spec is [`slide.json`](slide.json).

Sources: sokkel-ui `packages/presentation/src/Slide.tsx`, `packages/presentation/src/slide-look.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, filling the stage, padded 48 on every side, on the terminal ground. A column: the header, then the body taking the rest, 32 apart. |
| kicker | The small line over the headline, the app's: a kicker part, in the accent, in capitals. |
| headline | The large line, the app's: text.display (48) at 700 in terminal-foreground, balanced. |
| body | The app's children, filling the rest of the slide (a positioned column, so a chart sized to its box fills it). |

## Options

- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The slide's large line.
- `children`: What fills the slide under the header: a chart, a table, anything.

## States

- rest: The slide on the stage.

## Words

None of its own: its lines are the app's.

## In cells

The stage is the largest 16:9 its room holds (`w` columns by `round(w × 9 / 32)` rows), centered, in
the dark scheme on `deck.base.rest.stage`. A slide's lengths are read on the 1024 by 576 px canvas
laid over the stage's cells, so they scale with it: across, `round(px × columns / 1024)` columns and
at least one; down, `round(px × rows / 576)` rows, none under 12 px and at least one from it (four
columns and two rows of padding on an 80-column stage). A cell has one size, so the headline is the
page title's role (bold), balanced as `text-wrap: balance` balances it; the body under the header is
the app's to draw in the stage's look (sokkel-tui's proposal c109).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of d501ba6: partial. Slide::new() with kicker, headline and body, on the stage's
  canvas (Stage, SlideCanvas and SlideView: 1024 by 576 fitted and centered in the stage, every
  length and type size multiplied by the canvas's scale, proposal f30): padded 48, the kicker and
  the headline (text.display at 700 in slide.base.rest.headline, balanced) 8 apart at the top, and
  the body 32 under them, a Ui the app draws in spanning the rest of the slide with the view's
  scale. The stage is the terminal ground in the dark scheme in either scheme, a theme scope of its
  own, rounded by radius-surface.
  - **Reading:** The slide's words are painted on the stage, not given to AccessKit; a screen reader
    hears the deck's stage, named by the slide's number and title (DeckSlide::title).
- sokkel-tui, as of 6c966a1: built. As its cells note reads it (c109): the stage, the largest 16:9 a
  room holds, centered (stage_rect), wearing the dark scheme in either scheme on
  deck.base.rest.stage; the 1024 by 576 px canvas laid over its cells (Canvas), the padding and the
  gaps keeping their share of it; Slide, the kicker and the headline at the top, the headline bold
  and balanced in slide.base.rest.headline, the body under them and 32 px on the app's to draw in
  the stage's look (Slide::content, Slide::body, Slide::look), told the deck's step; SlideContent,
  what a deck draws on its stage.
