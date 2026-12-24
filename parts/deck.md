# Deck

A slide deck for a talk someone gives and an explainer that plays to a narration, from one set of slides. Each slide is laid out on a 16:9 stage at one size and scaled to the room the deck has, so its type keeps its share from a phone to a wall; the stage is dark in either scheme. Driven live, it goes on a step or a slide at a key, goes full screen, and shows a presenter view with the next slide, the speaker notes and the time; played timed, a cue at each second sets the slide and step, and captions run under the slide in the viewer's caption settings. A progress line runs along the stage's foot. The structured spec is [`deck.json`](deck.json).

Sources: sokkel-ui `packages/presentation/src/Deck.tsx`, `packages/presentation/src/Deck.shared.ts`, `packages/presentation/src/slide-step.tsx`, `packages/presentation/src/slide-look.ts`, `packages/core/src/components/media/captions.ts`, `packages/core/src/lib/fullscreen.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A focusable region named Slides: the stage, then the controls under it, 8 apart. A screen reader hears where the deck stands (Slide 3 of 8: its title. Step 2 of 4) as it moves, whatever moved it (a live region on the web). In full screen it fills the screen, the stage alone for the audience on the terminal ground. |
| stage | A 16:9 box, rounded by radius-surface outside full screen, on the terminal ground in the dark scheme, a theme scope of its own; the slide is laid out on a canvas of 64 by 36 rem and scaled, centered, to fit it (a renderer that cannot scale what it has drawn and keep its text sharp scales the slide's lengths, type and corners by the canvas's scale instead, laying the text out at the size it is drawn: sokkel-egui's proposals f30 and f33), with the slide's overlay, the deck's overlay, the caption and the progress line on the canvas. |
| caption | The caption at the position, while captions are on: centered, at most 85% wide, inset from the stage's foot by max(16, 2.5% of the stage), in the viewer's caption settings (size, ink, ground, edge) as the video player draws them. The smallest caption size is the reader's, kept whatever the stage's scale. |
| held | While captions are on, the stage publishes the height two caption lines hold at its foot (sokkel-ui's --video-bottom-held), which a lower-third on a slide or in the overlay keeps above, as on a video. |
| progress | A line 4 tall along the stage's foot, terminal-foreground/15, filled in terminal-accent as far through the deck's steps as it stands. |
| controls | Under the stage: previous and next, the counter (3 / 8, the number in terminal-foreground), and at the end the captions toggle (when the deck has captions), the presenter view toggle and full screen; ghost icon buttons at sm. Where the window's full screen and the viewer's caption settings are the app's (a native window, a terminal), F, C and their buttons ask the app, and the deck draws as the app says (sokkel-egui's proposal f36, sokkel-tui's c113). Hidden in the audience's full screen, where a press on the stage goes on and a press in its start third goes back. |
| presenter | The presenter view: the stage at two thirds and an aside at one third from a deck as wide as 3xl (stacked under it narrower): the next stop as a small stage (or a dashed box saying End of the deck), the notes in a scrolling column at text.base, the reading size: the aside is a third of the deck, where page-sized type would hold a few words a line, and the presenter reads the notes close up on their own screen, and a facts line (Slide 3 of 8, Step 1 of 2, Elapsed 12:34 from the app's clock). |
| presenterWindow | The presenter's own window, with presenterWindow: the presenter view filling a window of its own, the stage at two thirds and the aside as in the deck (stacked under it in a narrow window), the controls under them, on the page's ground in the page's theme and scheme, titled Presenter view (words.presenter). It is the same deck, not a copy, so the slide, the step, the captions, the notes and the time are the same in both windows at once. The deck's keys work in either window. In it, F puts that window in full screen, and the presenter view's button, P, or closing the window by its own means go back to the audience view; the deck going away closes it. A screen reader hears where the deck stands in it as in the deck. |

## Options

- `slides`: The slides: each its content, its number of steps, its notes, its title for a screen reader and an overlay of its own. A renderer that draws as it goes may take what the deck must know of each slide (its steps, notes and title) and have the app draw the slide and its overlay at the view it is given (sokkel-egui's proposal f35).
- `slide`: The slide shown, from 0, held by the app.
- `defaultSlide`: The slide shown first when the deck holds it.
- `onSlideChange`: Heard with the slide as it changes, by a key, a button or a cue.
- `step`: The slide's step, from 0, held by the app.
- `defaultStep`: The step shown first when the deck holds it.
- `onStepChange`: Heard with the step as it changes.
- `view` (`audience`, `presenter`): The audience's view, the slide alone, or the presenter's, with the next slide, the notes and the time; with defaultView and onViewChange.
- `presenterWindow`: Whether the presenter view opens in a window of its own, beside the audience's: the presenter view (P, the button, or view presenter) opens it, and the deck in the page shows the slide alone for the audience; closing the window goes back to the audience view. Where no window opens (a browser blocking it), the presenter view shows in the deck, as it does without this option. A renderer with no second window (a terminal) draws the presenter view in the deck. Default false.
- `cues`: For timed playback: a slide and step at each second, in order.
- `position`: The seconds into the narration, from the app's clock or a media element; with cues, the cue in force sets the slide and step.
- `onSeek`: Asked for a second when a key or a button moves a timed deck: the next or the previous cue's start, the first or the last.
- `captions`: Captions for timed playback: words from a second up to, not into, another.
- `overlay`: Drawn over every slide on the stage, such as a chapter-badge.
- `elapsed`: The seconds since the talk began, from the app's clock, shown in the presenter view.
- `progress`: Whether the progress line shows.
- `controls`: Whether the controls show under the stage.
- `fill`: Whether the stage fills the deck's height rather than keeping 16:9 at its width, the slide letterboxed in it.
- `foot`: Drawn under the controls, such as a narration's player.

## States

- rest: The audience view: the stage and the controls.
- presenter: The presenter view: in the deck, or with presenterWindow in a window of its own beside the audience's, the deck then showing the slide alone.
- fullscreen: The deck fills the screen; for the audience, the stage alone.
- timed: The cue in force sets the slide and step; the keys and buttons ask for a seek, and are off with no onSeek.

## Keys

- ArrowRight, ArrowDown, PageDown, Space: Goes on a step, or to the next slide after its last step; timed, seeks to the next cue.
- ArrowLeft, ArrowUp, PageUp, Shift+Space: Goes back a step, or to the previous slide's last step; timed, seeks to the previous cue.
- Home: Goes to the first slide.
- End: Goes to the last slide's last step.
- F: Goes in and out of full screen: in the presenter's window, that window's.
- P: Switches between the audience's and the presenter's view; with presenterWindow, opens and closes the presenter's window. From either window.
- C: Turns the captions on and off, kept in the viewer's caption settings.

## Words

- `deck.deck`: Slides
- `deck.slide`: Slide
- `deck.previous`: Previous
- `deck.next`: Next
- `deck.fullscreen`: Fullscreen
- `deck.exitFullscreen`: Exit fullscreen
- `deck.presenter`: Presenter view
- `deck.audience`: Audience view
- `deck.captions`: Captions
- `deck.notes`: Notes
- `deck.noNotes`: No notes
- `deck.nextSlide`: Next slide
- `deck.end`: End of the deck
- `deck.elapsed`: Elapsed
- `deck.slideOf`: Slide {number} of {count}
- `deck.stepOf`: Step {number} of {count}

## In cells

The stage is the largest 16:9 the room holds, at its top (letterboxed in the middle with `fill` and
in full screen), its corners square. The progress line is the stage's last row in `rule-heavy`, the
mark up to the stop. The controls are a row under it in the page's look, ghost icon buttons a column
apart; the captions' and the presenter's glyphs are glyphs.json's `captions` and `presenter`. Keys
go by the typed character; Shift+Space goes back only where the terminal reports the Shift. The deck
draws no ring round the stage and says where it stands in the status line. The caption in force is
in `caption-white`, at most 85 percent of the stage and two rows, a row above the progress line.
From 91 columns the presenter view sets the aside beside a stage at two thirds; narrower, under it.
presenterWindow does not apply: a terminal has one screen, so the presenter view stays in the deck's room.
A terminal app owns its screen, so `f` asks the app to give the deck its whole room (sokkel-tui's
proposal c113).

Full screen is a request to the app wherever the window is the app's, as anatomy.controls says.

## Where each renderer stands

- sokkel-ui, as of 3c8e2c0: built. presenterWindow as of 3c8e2c0 (sokkel-ui PR 1151): the
  presenter's view in a window of its own, opened with window.open and drawn from the one deck
  through a portal.
- sokkel-egui, as of 9f7f80e: built. Deck::new(id, slides) with stop or default_stop, view or
  default_view, timed(cues, position), seekable, captions(captions, style), captions_on, elapsed,
  progress, controls, fill, fullscreen, foot and words (DeckWords, deck.* from the catalog), the app
  drawing each slide and its overlay on the stage through a closure given the SlideView (proposal
  f35): the stage 16:9 at the deck's width, or filling its height with fill and in full screen, the
  slide letterboxed; the progress line 4 along the stage's foot in deck.base.rest.progress, filled
  in its mark as far through the steps as it stands, eased; the controls 8 under it, ghost icon
  buttons at control-sm (previous, next, the counter 3 / 8 with the number at 500 in foreground, and
  at the end captions when it has captions, the presenter view and full screen). The keys
  (deck_key_action: the arrows, PageUp, PageDown, Space, Shift+Space, Home, End, F, P and C, none
  with Ctrl, Alt or the command key) work while the stage or one of its buttons has the focus; the
  stage is one stop, ringed, named Slide 3 of 8: its title. Step 2 of 4. Live, the stop moves and
  DeckResponse answers slide_changed, step_changed and view_changed; timed, the cue in force sets
  the stop, the keys and buttons answer seek (off with seekable false), and the caption at the
  position is drawn by the video player's painter (captions::paint_cue) 2.5% of the canvas from the
  stage's foot (16 at the least), at most 85% wide, its two lines held for a lower third. Full
  screen and the captions' on and off are asked of the app (DeckResponse::fullscreen and captions,
  proposal f36); in the audience's full screen the stage stands alone on the terminal ground and a
  press on its start third goes back, elsewhere on. The presenter view: the stage at two thirds and
  the aside beside it from 768, under it narrower, with the next stop as a small stage or a dashed
  box saying words.end, the notes (words.noNotes without), scrolling where the deck fills its room,
  and the facts (slideOf, stepOf, elapsed from the app's clock). A polite live region says where the
  deck stands (Slide 3 of 8: its title. Step 2 of 4) as it moves, whatever moved it: a key, a button
  or a cue. The slide's words are read inside the stage's group; a preview stage (the presenter's
  next stop) is hidden from a screen reader. The presenter's own window (to 9f7f80e, its PR 131):
  `Deck::presenter_window(true)`, the web's presenterWindow, opens the presenter view in a native
  window of its own beside the app's (an egui viewport drawn with the deck,
  `Context::show_viewport_immediate`, 1120 by 720 at first, titled words.presenter), the deck in the
  app then showing the slide alone; the window draws the same deck in the same pass (the stage at
  two thirds, the aside and the controls, on the page's ground, 16 in), so the slide, the step, the
  captions, the notes and the time are the same in both; the deck's keys work in either window, in
  the window wherever its focus is, F and the full screen button there asking that window for full
  screen (`ViewportCommand::Fullscreen`), and P, the button or closing the window go back to the
  audience view; the deck not drawn closes it. Where egui opens no second window
  (`Context::embed_viewports`, as on the web), the presenter view shows in the deck. Story
  Presentation/Deck/Presenter window.
- sokkel-tui, as of 6c966a1: built. As its cells note reads it (c113): Deck, the stage (the largest
  16:9 its room holds) at the top of its room on deck.base.rest.stage in the dark scheme, its
  corners square, letterboxed in the middle with fill and in full screen; the progress line on the
  stage's last row in rule-heavy, the progress paint's mark up to the stop's share and its ground
  after (the way to go a light rule without color); the controls a row under the stage in the page's
  look, ghost icon buttons a column apart (previous, next, the count 3 / 8, captions with captions,
  presenter, fullscreen as maximize-2 or minimize-2), pressed by the pointer; the arrows, PageUp,
  PageDown, Space, Shift+Space where the terminal reports the Shift, Home, End, f, p and c, nothing
  with Ctrl or Alt; one stop with no ring round the stage, the status line saying where it stands
  (Deck::tip); full screen asked of the app (DeckEvent::Fullscreen), the controls then dropped and a
  press on the stage going on, in its start third back; timed from the app's position with cues,
  follow telling the app once as a cue moves the deck and the keys and buttons asking a seek
  (DeckEvent::Seek, off without seeks); the caption in force in caption-white over at most 85
  percent of the stage, two rows, a row above the progress line, c turning captions off; the rows
  held at the stage's foot handed to slides and overlays; the presenter view, from 91 columns the
  stage at two thirds with the aside beside it and under it narrower: the next stop as a small stage
  or a dashed box saying words.end, the notes or words.noNotes, and the facts (slideOf, stepOf,
  elapsed from the app's clock); the slide's and the deck's overlays; foot rows for the app; slide,
  step and view held in DeckState, onViewChange as DeckEvent::View. The captions' and the
  presenter's glyphs are glyphs.json's captions and presenter as of this round.
- sokkel-gpui, as of 07075b4: partial. Where the deck stands, said as it moves: gpui has no live
  region: the words stand on an element of the status role, which a screen reader does not say by
  itself. gpui scales no element, so a slide is drawn at its room's size, every length on it through
  SlideView::px, and its lines break as at 1024 by 576. Full screen is the app's to give: F and its
  button ask through on_fullscreen_change.

## Renderer-specific

- **sokkel-ui:** the canvas is `w-256 h-144`, scaled with a transform by a ResizeObserver, and a
  container, so a lower third's and a chapter badge's container queries read the canvas. The
  captions' settings are the ones `VideoPlayer`'s captions menu keeps; C turns them off with track
  null, as the menu does. A key with a modifier, a key in a field or slider, and Space on a button
  or link are left alone. The deck owns no media element: `DeckPlayer` composes it with
  `AudioPlayer`.
- **sokkel-ui:** `presenterWindow` opens the presenter's window with `window.open` in the press that
  asks (a browser opens a window only from a press), and draws the presenter view into it through a
  React portal from the one deck: the page's stylesheets and its root's attributes (theme, scheme,
  language, direction) are carried into the window and followed as they change, and the deck's keys
  are heard on its document. `window.open` answering null (a blocked popup) leaves the presenter
  view in the deck. The window's `pagehide`, by its close button or its own reload, goes back to the
  audience view, and the deck leaving the presenter view or unmounting closes it.
- **sokkel-egui:** `Deck::show` takes what the deck must know of each slide and a closure that draws
  slide `index` on the stage at the `SlideView` it is given (proposal f35). A native window's full
  screen and the viewer's caption settings are the app's, answered in `DeckResponse` (proposal f36).
  presenterWindow is `Deck::presenter_window`: the presenter's window is an immediate egui viewport
  (eframe's second native window) drawn in the deck's own pass, so it needs no copy of the deck; its
  full screen is that window's own (`ViewportCommand::Fullscreen`), not the app's. Where viewports
  are embedded (`Context::embed_viewports`, as on the web), the presenter view stays in the deck.
- **sokkel-tui:** a terminal has one screen and no second window: `presenterWindow` does not apply,
  and the presenter view is drawn in the deck's room (principle 25).
