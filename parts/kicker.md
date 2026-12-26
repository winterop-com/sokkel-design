# Kicker

The small line over the headline of a slide, as a broadcast title has one. It is letter-spaced as the eyebrow role is, in capitals, at 500. Its ink is the accent's on the terminal ground, or a tone's. Every slide layout draws its kicker with it, and the kicker of a lower third looks the same. The structured spec is [`kicker.json`](kicker.json).

Sources: sokkel-ui `packages/presentation/src/Kicker.tsx`, `packages/presentation/src/slide-look.ts`, `packages/presentation/src/LowerThird.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | One line of the app's words at text.base (16 on the stage), at 500, in capitals. It is letter-spaced 0.18em, in the ink of the tone. |

## Options

- `children`: The words, such as Harbor · 2026, drawn in capitals.
- `tone` (`primary`, `neutral`, `warning`, `critical`): The ink: the theme's accent on the terminal ground, or the ink of plain, worrying or bad news, as the tones of lower-third. Each has 4.5:1 on the terminal ground.

## States

- rest: The line is drawn.

## Words

None of its own: the app gives its lines.

## In cells

One row: the words in capitals at the eyebrow role (bold), in the ink of
`kicker.<tone>.rest.container`. They are cut with an ellipsis if there is no room. The 0.18em letter
spacing is not drawn (sokkel-tui's proposal c109).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of d501ba6: built. Kicker::new(words).tone(VideoOverlayTone) has the four tones, with
  its ink from kicker.<tone>.rest.container. It is text.base at 500, in capitals, letter-spaced as the
  eyebrow role, at the stage's scale (Kicker::show(ui, view)). To a screen reader it is a label. Every
  slide layout draws its kicker with it.
- sokkel-tui, as of 6c966a1: built. Kicker is one row of the words in capitals at the eyebrow role (500
  is bold in a cell). It has the four tones, in the ink of kicker.<tone>.rest.container, and is cut with
  an ellipsis if there is no room. The 0.18em letter spacing is not drawn. Every slide layout draws its
  kicker with it. The titles of the lower third and the chapter badge look the same.
- sokkel-gpui, as of e224d77: built.
