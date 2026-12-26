# Deck

A slide deck for a talk that someone gives and an explainer that plays to a narration, from one set of slides. Each slide is laid out on a 16:9 stage at one size and scaled to the room that the deck has. Thus its type keeps its share from a phone to a wall. The stage is dark in either scheme.

When a presenter drives it live, a key moves it forward a step or a slide. It can go full screen, and it can show a presenter view with the next slide, the speaker notes and the time. When it plays timed, a cue at each second sets the slide and step, and captions run under the slide in the viewer's caption settings. A progress line runs along the stage's foot. The structured spec is [`deck.json`](deck.json).

Sources: sokkel-ui `packages/presentation/src/Deck.tsx`, `packages/presentation/src/Deck.shared.ts`, `packages/presentation/src/slide-step.tsx`, `packages/presentation/src/slide-look.ts`, `packages/core/src/components/media/captions.ts`, `packages/core/src/lib/fullscreen.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A focusable region named Slides: the stage, then the controls under it, 8 apart. A screen reader reads the deck's position (Slide 3 of 8: its title. Step 2 of 4) as it moves, whatever moved it (a live region on the web). In full screen it fills the screen, and the audience sees the stage alone on the terminal ground. |
| stage | A 16:9 box, rounded by radius-surface outside full screen, on the terminal ground in the dark scheme, and a theme scope of its own. The slide is laid out on a canvas of 64 by 36 rem and scaled, centered, to fit the stage. Some renderers cannot scale what they have drawn and keep its text sharp. Such a renderer scales the slide's lengths, type and corners by the canvas's scale instead. It lays the text out at the size it is drawn (sokkel-egui's proposals f30 and f33). The slide's overlay, the deck's overlay, the caption and the progress line are on the canvas. |
| caption | The caption at the position, while captions are on. It is centered, at most 85% wide, and inset from the stage's foot by max(16, 2.5% of the stage). It is in the viewer's caption settings (size, ink, ground, edge) as the video player draws them. The smallest caption size is the reader's, and does not change with the stage's scale. |
| held | While captions are on, the stage publishes the height that two caption lines reserve at its foot (sokkel-ui's --video-bottom-held). A lower-third on a slide or in the overlay stays above this height, as on a video. |
| progress | A line 4 tall along the stage's foot, terminal-foreground/15. It is filled in terminal-accent as far as the deck is through its steps. |
| controls | Under the stage: previous and next, and the counter (3 / 8, the number in terminal-foreground). At the end are the captions toggle (when the deck has captions), the presenter view toggle and full screen. They are ghost icon buttons at sm. The window's full screen and the viewer's caption settings can be the app's (a native window, a terminal). There, F, C and their buttons ask the app, and the deck draws the state that the app gives (sokkel-egui's proposal f36, sokkel-tui's c113). The controls are hidden in the audience's full screen, where a press on the stage goes forward, or back in its start third. |
| presenter | The presenter view: the stage at two thirds and an aside at one third, from a deck as wide as 3xl. In a narrower deck, the aside is stacked under the stage. The aside has the next stop as a small stage (or a dashed box with the words End of the deck). It has the notes in a scrolling column at text.base, the reading size, because the presenter reads them close up on their own screen. Also, the aside is a third of the deck, where page-sized type would leave only a few words on a line. It also has a facts line (Slide 3 of 8, Step 1 of 2, Elapsed 12:34 from the app's clock). |
| presenterWindow | The presenter's own window, with presenterWindow: the presenter view fills a window of its own. The stage is at two thirds and the aside is as in the deck (stacked under it in a narrow window). The controls are under them. The window is on the page's ground in the page's theme and scheme, titled Presenter view (words.presenter). The list below the table gives the rest. |

The presenter's own window (`presenterWindow`) is the same deck, not a copy:

- Thus the slide, the step, the captions, the notes and the time are the same in both windows at once.
- The deck's keys work in either window. In the presenter's window, F puts that window in full screen.
- The presenter view's button, P, or closing the window by its own means goes back to the audience view. If the deck goes away, the window closes.
- A screen reader reads the deck's position in the window as in the deck.

## Options

- `slides`: The slides: each has its content, its number of steps, its notes, its title for a screen reader and an overlay of its own. A renderer that draws as it goes can take only what the deck must know of each slide (its steps, notes and title). The app then draws the slide and its overlay at the view that it is given (sokkel-egui's proposal f35).
- `slide`: The slide shown, from 0, when the app keeps it.
- `defaultSlide`: The slide shown first when the deck keeps it.
- `onSlideChange`: Tells the app the slide when it changes, by a key, a button or a cue.
- `step`: The slide's step, from 0, when the app keeps it.
- `defaultStep`: The step shown first when the deck keeps it.
- `onStepChange`: Tells the app the step when it changes.
- `view` (`audience`, `presenter`): The audience's view, the slide alone, or the presenter's, with the next slide, the notes and the time; with defaultView and onViewChange.
- `presenterWindow`: Whether the presenter view opens in a window of its own, beside the audience's. The presenter view (P, the button, or view presenter) opens the window, and the deck in the page shows the slide alone for the audience. When the window closes, the deck goes back to the audience view. Where no window opens (a browser blocks it), the presenter view shows in the deck, as it does without this option. A renderer with no second window (a terminal) draws the presenter view in the deck. Default false.
- `cues`: For timed playback: a slide and step at each second, in order.
- `position`: The seconds into the narration, from the app's clock or a media element. With cues, the cue in force sets the slide and step.
- `onSeek`: Asks the app for a second when a key or a button moves a timed deck. This is the start of the next or the previous cue, or of the first or the last.
- `captions`: Captions for timed playback: words from one second up to another, but not into it.
- `overlay`: Drawn over every slide on the stage, such as a chapter-badge.
- `elapsed`: The seconds since the talk began, from the app's clock, shown in the presenter view.
- `progress`: Whether the progress line shows.
- `controls`: Whether the controls show under the stage.
- `fill`: Whether the stage fills the deck's height, with the slide letterboxed in it, and does not keep 16:9 at its width.
- `foot`: Drawn under the controls, such as a narration's player.

## States

- rest: The audience view: the stage and the controls.
- presenter: The presenter view: in the deck, or with presenterWindow in a window of its own beside the audience's. The deck then shows the slide alone.
- fullscreen: The deck fills the screen; the audience sees the stage alone.
- timed: The cue in force sets the slide and step. The keys and buttons ask for a seek, and are off with no onSeek.

## Keys

- ArrowRight, ArrowDown, PageDown, Space: Goes forward a step, or to the next slide after its last step. Timed, seeks to the next cue.
- ArrowLeft, ArrowUp, PageUp, Shift+Space: Goes back a step, or to the previous slide's last step. Timed, seeks to the previous cue.
- Home: Goes to the first slide.
- End: Goes to the last slide's last step.
- F: Goes in and out of full screen. In the presenter's window, it does this for that window.
- P: Switches between the audience's and the presenter's view. With presenterWindow, it opens and closes the presenter's window. It works from either window.
- C: Turns the captions on and off, and keeps this in the viewer's caption settings.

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

The stage is the largest 16:9 that the room holds, at the top of the room, with square corners. With
`fill` and in full screen, it is letterboxed in the middle. The progress line is the stage's last row in
`rule-heavy`, with the mark up to the stop. The controls are a row under it in the page's look, ghost icon
buttons a column apart. The captions' and the presenter's glyphs are glyphs.json's `captions` and
`presenter`.

Keys go by the typed character. Shift+Space goes back only where the terminal reports the Shift. The deck
draws no ring round the stage and shows its position in the status line. The caption in force is in
`caption-white`, at most 85 percent of the stage and two rows, a row above the progress line.

From 91 columns, the presenter view sets the aside beside a stage at two thirds. In a narrower room, the
aside is under the stage. presenterWindow does not apply: a terminal has one screen, so the presenter view
stays in the deck's room. A terminal app owns its screen, so `f` asks the app to give the deck its whole
room (sokkel-tui's proposal c113).

Full screen is a request to the app wherever the window is the app's, as anatomy.controls gives.

## Where each renderer stands

- sokkel-ui, as of 3c8e2c0: built. presenterWindow as of 3c8e2c0 (sokkel-ui PR 1151): the presenter's view
  is in a window of its own. The window is opened with window.open and drawn from the one deck through a
  portal.
- sokkel-egui, as of 9f7f80e: built. Deck::new(id, slides) has stop or default_stop, view or default_view,
  timed(cues, position), seekable, captions(captions, style), captions_on and elapsed. It also has
  progress, controls, fill, fullscreen, foot and words (DeckWords, deck.* from the catalog). The app draws
  each slide and its overlay on the stage through a closure that gets the SlideView (proposal f35).
  - The stage is 16:9 at the deck's width. With fill and in full screen, it fills the deck's height, with
    the slide letterboxed. The progress line is 4 along the stage's foot in deck.base.rest.progress. It is
    filled in its mark as far as the deck is through the steps, and it eases.
  - The controls are 8 under the stage, ghost icon buttons at control-sm. They are previous, next and the
    counter 3 / 8 with the number at 500 in foreground. At the end are captions (when it has captions),
    the presenter view and full screen.
  - The keys (deck_key_action) are the arrows, PageUp, PageDown, Space, Shift+Space, Home, End, F, P and
    C. None works with Ctrl, Alt or the command key. They work while the stage or one of its buttons has
    the focus. The stage is one stop, with a ring, named Slide 3 of 8: its title. Step 2 of 4.
  - Live, the stop moves, and DeckResponse answers slide_changed, step_changed and view_changed. Timed,
    the cue in force sets the stop, and the keys and buttons answer seek (off with seekable false).
  - The video player's painter (captions::paint_cue) draws the caption at the position. It is 2.5% of the
    canvas from the stage's foot (16 at the least) and at most 85% wide. Its two lines are reserved for a
    lower third.
  - The deck asks the app for full screen and for the captions' on and off (DeckResponse::fullscreen and
    captions, proposal f36). In the audience's full screen, the stage is alone on the terminal ground. A
    press on its start third goes back, and a press elsewhere goes forward.
  - In the presenter view, the stage is at two thirds with the aside beside it from 768, and under it when
    narrower. The aside has the next stop as a small stage or a dashed box with words.end. It has the
    notes (words.noNotes without them), which scroll where the deck fills its room. It has the facts
    (slideOf, stepOf, elapsed from the app's clock).
  - A polite live region gives the deck's position (Slide 3 of 8: its title. Step 2 of 4) as it moves,
    whatever moved it: a key, a button or a cue. The slide's words are read inside the stage's group. A
    preview stage (the presenter's next stop) is hidden from a screen reader.
  - The presenter's own window (to 9f7f80e, its PR 131) is `Deck::presenter_window(true)`, the web's
    presenterWindow. It opens the presenter view in a native window of its own beside the app's. This is
    an egui viewport drawn with the deck (`Context::show_viewport_immediate`), 1120 by 720 at first,
    titled words.presenter. The deck in the app then shows the slide alone.
  - The window draws the same deck in the same pass. It has the stage at two thirds, the aside and the
    controls, on the page's ground, 16 in. Thus the slide, the step, the captions, the notes and the time
    are the same in both.
  - The deck's keys work in either window, and in the presenter's window they work wherever its focus is.
    There, F and the full screen button ask that window for full screen (`ViewportCommand::Fullscreen`).
    P, the button or closing the window goes back to the audience view. If the deck is not drawn, the
    window closes.
  - Where egui opens no second window (`Context::embed_viewports`, as on the web), the presenter view
    shows in the deck. Story Presentation/Deck/Presenter window.
- sokkel-tui, as of 6c966a1: built. It follows its cells note (c113).
  - Deck draws the stage (the largest 16:9 that its room holds) at the top of its room. The stage is on
    deck.base.rest.stage in the dark scheme, with square corners. With fill and in full screen, the stage
    is letterboxed in the middle.
  - The progress line is on the stage's last row in rule-heavy, with the progress paint's mark up to the
    stop's share and its ground after. Without color, the rest of the way is a light rule.
  - The controls are a row under the stage in the page's look, ghost icon buttons a column apart, and the
    pointer can press them. They are previous, next, the count 3 / 8, captions (with captions), presenter,
    and fullscreen as maximize-2 or minimize-2.
  - The keys are the arrows, PageUp, PageDown, Space, Shift+Space where the terminal reports the Shift,
    Home, End, f, p and c. They do nothing with Ctrl or Alt. The deck is one stop with no ring round the
    stage, and the status line shows its position (Deck::tip).
  - The deck asks the app for full screen (DeckEvent::Fullscreen). The controls are then not drawn. A
    press on the stage goes forward, and a press in its start third goes back.
  - Timed, it runs from the app's position with cues, and follow tells the app once when a cue moves the
    deck. The keys and buttons ask for a seek (DeckEvent::Seek, off without seeks).
  - The caption in force is in caption-white over at most 85 percent of the stage, two rows, a row above
    the progress line. c turns captions off. The deck gives slides and overlays the rows reserved at the
    stage's foot.
  - In the presenter view, from 91 columns, the stage is at two thirds with the aside beside it. When
    narrower, the aside is under it. The aside has the next stop as a small stage or a dashed box with
    words.end, and the notes or words.noNotes. It also has the facts (slideOf, stepOf, elapsed from the
    app's clock).
  - Deck has the slide's and the deck's overlays, and foot rows for the app. DeckState keeps slide, step
    and view, and onViewChange is DeckEvent::View. The captions' and the presenter's glyphs are
    glyphs.json's captions and presenter as of this round.
- sokkel-gpui, as of e224d77: built. gpui scales no element, so a slide is drawn at its room's size. Every
  length on it goes through `SlideView::px`, and its lines break as at 1024 by 576. The app gives full
  screen: F and its button ask for it through `on_fullscreen_change`.

## Renderer-specific

- **sokkel-ui:** The canvas is `w-256 h-144`, and a ResizeObserver scales it with a transform. It is a
  container, so a lower third's and a chapter badge's container queries read the canvas. The captions'
  settings are the ones that `VideoPlayer`'s captions menu keeps. C turns the captions off with track
  null, as the menu does. The deck does not act on a key with a modifier, a key in a field or slider, or
  Space on a button or link. The deck owns no media element: `DeckPlayer` composes it with `AudioPlayer`.
- **sokkel-ui:** `presenterWindow` opens the presenter's window with `window.open` in the press that asks
  for it, because a browser opens a window only from a press.
  - It draws the presenter view into the window through a React portal from the one deck. It copies the
    page's stylesheets and its root's attributes (theme, scheme, language, direction) into the window,
    and follows their changes.
  - The deck listens for its keys on the window's document. If `window.open` answers null (a blocked
    popup), the presenter view stays in the deck.
  - The window's `pagehide`, by its close button or its own reload, goes back to the audience view. The
    window closes when the deck leaves the presenter view or unmounts.
- **sokkel-egui:** `Deck::show` takes what the deck must know of each slide. It also takes a closure that
  draws slide `index` on the stage at the `SlideView` that it is given (proposal f35).
  - A native window's full screen and the viewer's caption settings are the app's, answered in
    `DeckResponse` (proposal f36).
  - presenterWindow is `Deck::presenter_window`. The presenter's window is an immediate egui viewport
    (eframe's second native window). It is drawn in the deck's own pass, so it needs no copy of the deck.
    Its full screen is that window's own (`ViewportCommand::Fullscreen`), not the app's. Where viewports
    are embedded (`Context::embed_viewports`, as on the web), the presenter view stays in the deck.
- **sokkel-tui:** A terminal has one screen and no second window. `presenterWindow` does not apply, and
  the presenter view is drawn in the deck's room (principle 25).
