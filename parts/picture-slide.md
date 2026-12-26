# Picture slide

A picture fills the slide with a lower third on it, as a documentary names the place on screen. The picture covers the stage (or fits inside it). A lower-third with the app's kicker and headline slides in over its lower start corner. When the slide has two steps, the lower third comes in at the second step. The structured spec is [`picture-slide.json`](picture-slide.json).

Sources: sokkel-ui `packages/presentation/src/PictureSlide.tsx`, `packages/presentation/src/PictureSlide.shared.ts`, `packages/presentation/src/LowerThird.tsx`, `packages/presentation/src/slide-step.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide. It fills the stage on the terminal ground and clips the picture. |
| picture | The app's picture, which fills the slide. It covers the slide, cropped, or fits inside it on the terminal ground. The app's own drawing can be in its place. |
| lower-third | A lower-third part over the picture, with the app's kicker and headline. It stays above the captions that the deck holds at its bottom. |

## Options

- `src`: The picture's address. A renderer that loads no pictures by address may take the picture itself. That is a texture that the app loaded or the app's own drawing (sokkel-egui's proposal f34).
- `alt`: What the picture shows, for a screen reader. It is empty when the headline says it.
- `picture`: The app's own drawing in the picture's place.
- `fit` (`cover`, `contain`): Whether the picture covers the slide, cropped, or fits inside it.
- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The slide's large line.
- `tone` (`primary`, `neutral`, `warning`, `critical`): The lower third's tone.
- `size` (`sm`, `md`, `lg`): The lower third's size.
- `open`: Whether the lower third shows. If it is not given, the lower third shows from the deck slide's second step when the slide has two steps, else always.

## States

- rest: The picture with its lower third.
- bare: The picture alone. The lower third is hidden in the way that lower-third hides.

## Words

None of its own: its lines are the app's.

## In cells

The slide is on parts/slide's stage and canvas. A terminal draws no picture. The app draws it in the
slide's cells, and the slide draws over them. If the app draws none, the alt text is centered in
`terminal-muted`, in a rounded box of `terminal-faint` round the padded frame. Thus the slide still
says what it shows. The lower third is parts/lower-third's, and stays above the rows that the deck holds
at its foot (sokkel-tui's proposal c111).

## Where each renderer stands

- sokkel-ui: built.
- sokkel-egui, as of d501ba6: built.
  - PictureSlide::new() has texture (a texture that the app loaded, and its size) and picture (the app's
    own drawing in the picture's place). It also has alt, fit, kicker, headline, tone, size and open.
  - The picture fills the stage's canvas. It covers the canvas, cut to its middle (PictureFit::Cover),
    or is whole inside it on the terminal ground (Contain, fit_picture).
  - A screen reader reads alt as an image.
  - A LowerThird with the kicker and headline is over the lower start corner, above what the stage holds
    at its foot. It shows from a two-step slide's second step, or as open sets it. Without a headline,
    there is no LowerThird.
  - In src's place, the app gives a texture that it loaded, because egui's core loads no pictures by
    address (proposal f34).
- sokkel-tui, as of 6c966a1: built. PictureSlide follows its cells note (c111). The app draws its
  picture in the stage's cells (drawn), and gets fit from the part (fitting). Without a picture, the alt
  text is centered in terminal-muted, wrapped to three quarters, in a rounded frame of terminal-faint
  round the slide's padded frame. The lower third is over it on the canvas (tone, size, kicker,
  headline). It shows from the deck slide's second step, or as open sets it, above the rows that the deck
  holds at the stage's foot.
- sokkel-gpui, as of e224d77: built.
