# Picture slide

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A picture filling the slide with a lower third on it, as a documentary names the place on screen: the picture covers the stage (or fits inside it), and a lower-third with the app's kicker and headline slides in over its lower start corner, from the slide's second step when it has two. The structured spec is [`picture-slide.json`](picture-slide.json).

Sources: sokkel-ui `packages/presentation/src/PictureSlide.tsx`, `packages/presentation/src/PictureSlide.shared.ts`, `packages/presentation/src/LowerThird.tsx`, `packages/presentation/src/slide-step.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, filling the stage on the terminal ground, clipping the picture. |
| picture | The app's picture, filling the slide: covering it, cropped, or fitting inside it on the terminal ground; or the app's own drawing in its place. |
| lower-third | A lower-third part over the picture, its kicker and headline the app's, kept above the captions the deck holds at its bottom. |

## Options

- `src`: The picture's address. A renderer that loads no pictures by address may take the picture itself, as a texture the app loaded or the app's own drawing (sokkel-egui's proposal f34).
- `alt`: What the picture shows, for a screen reader; empty when the headline says it.
- `picture`: The app's own drawing in the picture's place.
- `fit` (`cover`, `contain`): Whether the picture covers the slide, cropped, or fits inside it.
- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The slide's large line.
- `tone` (`primary`, `neutral`, `warning`, `critical`): The lower third's tone.
- `size` (`sm`, `md`, `lg`): The lower third's size.
- `open`: Whether the lower third shows; left out, from the deck slide's second step when it has two, else always.

## States

- rest: The picture with its lower third.
- bare: The picture alone, the lower third hidden as lower-third hides.

## Words

None of its own: its lines are the app's.

## In cells

On parts/slide's stage and canvas. A terminal draws no picture: the app draws it in the slide's
cells and the slide draws over them; where it draws none, the alt text stands centered in
`terminal-muted` in a rounded box of `terminal-faint` round the padded frame, so the slide still
says what it shows. The lower third is parts/lower-third's, kept above the rows the deck holds at
its foot (sokkel-tui's proposal c111).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of d501ba6: built. PictureSlide::new() with texture (a texture the app loaded and
  its size), picture (the app's own drawing in the picture's place), alt, fit, kicker, headline,
  tone, size and open: the picture fills the stage's canvas, covering it cut to its middle
  (PictureFit::Cover) or whole inside it on the terminal ground (Contain, fit_picture); alt is said
  as an image to a screen reader; a LowerThird with the kicker and headline over its lower start
  corner, kept above what the stage holds at its foot, from a two-step slide's second step or as
  open says, and none without a headline. In src's place the app hands a texture it loaded, as
  egui's core loads no pictures by address (proposal f34).
- sokkel-tui, as of 6c966a1: built. As its cells note reads it (c111): PictureSlide, the app's
  picture drawn by the app in the stage's cells (drawn), fit handed to it (fitting); without one,
  the alt text centered in terminal-muted, wrapped to three quarters, in a rounded frame of
  terminal-faint round the slide's padded frame; the lower third over it on the canvas (tone, size,
  kicker, headline) from the deck slide's second step, or as open says, above the rows the deck
  holds at the stage's foot.
