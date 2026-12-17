# Kicker

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

The small line over a slide's headline, as a broadcast title has one: letter-spaced as the eyebrow role is, in capitals, at 600, in the accent's ink on the terminal ground or a tone's. Every slide layout draws its kicker with it, and a lower third's kicker reads the same. The structured spec is [`kicker.json`](kicker.json).

Sources: sokkel-ui `packages/presentation/src/Kicker.tsx`, `packages/presentation/src/slide-look.ts`, `packages/presentation/src/LowerThird.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | One line of the app's words at text.base (16 on the stage), at 600, in capitals, letter-spaced 0.18em, in the tone's ink. |

## Options

- `children`: The words, such as Harbor · 2026, drawn in capitals.
- `tone` (`primary`, `neutral`, `warning`, `critical`): The ink: the theme's accent on the terminal ground, or plain, worrying or bad news, as lower-third's tones; each reads at 4.5:1 on the terminal ground.

## States

- rest: The line drawn.

## Words

None of its own: its lines are the app's.

## In cells

One row: the words in capitals at the eyebrow role (bold) in `kicker.<tone>.rest.container`'s ink,
cut with the ellipsis where the room is narrower. The 0.18em letter spacing is not drawn
(sokkel-tui's proposal c109).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of d501ba6: built. Kicker::new(words).tone(VideoOverlayTone) in the four tones,
  its ink from kicker.<tone>.rest.container: text.base at 600, in capitals, letter-spaced as the
  eyebrow role, at the stage's scale (Kicker::show(ui, view)), named as a label to a screen reader.
  Every slide layout draws its kicker with it.
- sokkel-tui, as of 6c966a1: built. Kicker: one row of the words in capitals at the eyebrow role
  (600 bold in a cell) in kicker.<tone>.rest.container's ink, the four tones, cut with the ellipsis
  where the room is narrower; the 0.18em letter spacing is not drawn. Every slide layout's kicker is
  it, and the lower third's and the chapter badge's titles read the same.
