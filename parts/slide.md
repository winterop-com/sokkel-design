# Slide

A free slide: an optional kicker and headline at its top, with the rest of the stage for the app. The app puts a chart, a table or a picture of its own there. A chart from the charts package goes in as children. The stage is dark in its own theme scope, so the chart reads the dark tokens. The structured spec is [`slide.json`](slide.json).

Sources: sokkel-ui `packages/presentation/src/Slide.tsx`, `packages/presentation/src/slide-look.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, which fills the stage, padded 48 on every side, on the terminal ground. It is a column: the header, then the body, which takes the rest, 32 apart. |
| kicker | The small line over the headline, which the app gives: a kicker part, in the accent, in capitals. |
| headline | The large line, which the app gives: text.display (48) at 600 in terminal-foreground, balanced. |
| body | The app's children, which fill the rest of the slide. It is a positioned column, so a chart sized to its box fills it. |

## Options

- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The slide's large line.
- `children`: What fills the slide under the header: a chart, a table, anything.

## States

- rest: The slide on the stage.

## Words

It has no words of its own: its lines are the app's.

## In cells

The stage is the largest 16:9 that its room holds (`w` columns by `round(w × 9 / 32)` rows),
centered, in the dark scheme on `deck.base.rest.stage`. A slide's lengths are read on the 1024 by
576 px canvas laid over the stage's cells, so they scale with it. Across, a length is
`round(px × columns / 1024)` columns, and at least one. Down, it is `round(px × rows / 576)` rows:
none under 12 px, and at least one from 12 px. Thus an 80-column stage has four columns and two rows
of padding.

A cell has one size, so the headline is the page title's role (bold), balanced as
`text-wrap: balance` balances it. The body under the header is the app's to draw in the stage's look
(sokkel-tui's proposal c109).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of 62cce70: built. Slide::new() has kicker, headline and body, on the stage's
  canvas (Stage, SlideCanvas and SlideView).
  - The canvas is 1024 by 576, fitted and centered in the stage, and every length and type size is
    multiplied by its scale (proposal f30).
  - The slide is padded 48. The kicker and the headline (text.display at 600 in
    slide.base.rest.headline, balanced) are 8 apart at the top, and the body is 32 under them. The
    body is a Ui that the app draws in, across the rest of the slide, with the view's scale.
  - The stage is the terminal ground in the dark scheme, whatever the scheme of the app. It is a
    theme scope of its own, rounded by radius-surface.
  - A screen reader reads the kicker and the headline, a heading at level 2 as the web's h2. They
    are inside the stage's group, before the body that the app draws there.
- sokkel-tui, as of 6c966a1: built.
  - As its cells note reads it (c109), the stage is centered, the largest 16:9 that a room holds
    (stage_rect). Its ground is deck.base.rest.stage, in the dark scheme, whatever the scheme of the
    app.
  - The 1024 by 576 px canvas is laid over its cells (Canvas), and the padding and the gaps keep
    their share of it.
  - Slide has the kicker and the headline at the top, with the headline bold and balanced in
    slide.base.rest.headline. The body is 32 px under them, for the app to draw in the stage's look
    (Slide::content, Slide::body, Slide::look). It gets the deck's step.
  - SlideContent is what a deck draws on its stage.
- sokkel-gpui, as of e224d77: built. gpui scales no element, so a slide is drawn at its room's size,
  with every length on it through `SlideView::px`. Its lines break as at 1024 by 576.
