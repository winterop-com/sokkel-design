# Title slide

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A deck's opening slide: a kicker, a headline half again as large as the display size, and a muted subtitle under it, stacked at the stage's start and centered from top to bottom. The structured spec is [`title-slide.json`](title-slide.json).

Sources: sokkel-ui `packages/presentation/src/TitleSlide.tsx`, `packages/presentation/src/slide-look.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The slide, filling the stage, padded 48 on every side, on the terminal ground. Its lines stacked 16 apart and centered from top to bottom. |
| kicker | The small line over the headline, the app's: a kicker part, in the accent, in capitals. |
| headline | The title, the app's: 1.5 × text.display (72) at 700, leading tight, balanced, in terminal-foreground. |
| subtitle | Under it, the app's: text.page (24) in terminal-muted, at most four fifths of the slide wide. |

## Options

- `kicker`: The small line over the headline, in capitals in the accent.
- `headline`: The title.
- `subtitle`: The line under the title.

## States

- rest: The slide on the stage.

## Words

None of its own: its lines are the app's.

## In cells

On parts/slide's stage and canvas: the kicker, the title in the page title's role (bold) balanced
over the frame, the subtitle plain wrapped to four fifths of it, 16 px apart and centered from top
to bottom (sokkel-tui's proposal c109).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of d501ba6: partial. TitleSlide::new(headline) with kicker and subtitle: the kicker,
  the headline at 1.5 × text.display (72) at 700 with leading 1.25, balanced, and the subtitle at
  text.page in terminal-muted at most four fifths wide, 16 apart, set from the start edge and
  centered down the slide, at the canvas's scale.
  - **Reading:** The slide's words are painted on the stage, not given to AccessKit; a screen reader
    hears the deck's stage, named by the slide's number and title (DeckSlide::title).
- sokkel-tui, as of 6c966a1: built. As its cells note reads it (c109): TitleSlide, the kicker, the
  title bold in title-slide.base.rest.headline balanced over the frame, the subtitle plain in
  title-slide.base.rest.subtitle wrapped to four fifths of it, from the frame's start, 16 px apart
  and centered from top to bottom, on the stage's canvas.
