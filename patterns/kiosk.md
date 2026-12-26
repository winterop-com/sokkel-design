# Kiosk

The frame of a wall or kiosk view, for a screen on a wall with nobody at a keyboard: no rail and no top bar, only a head (the mark, the title, quiet actions and a large clock), a row of counters, the stage with an aside beside it, and a strip along the bottom. It fills the height it is given on the app's background and the stage takes all the room the rest leaves. In a narrow room everything stacks and the frame scrolls down, never sideways; in a short room the strip stays in sight at the frame's bottom while the rest scrolls behind it. The structured spec is [`kiosk.json`](kiosk.json).

Sources: sokkel-ui `packages/core/src/components/Kiosk.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| frame | The whole height it is given, on background in foreground; inside it, an inner column padded 12 holds the pieces 12 apart, 16 and 16 from a room 768 wide, and grows to the frame's height. What does not fit scrolls down inside it, behind the foot; nothing scrolls sideways. A region named by label. |
| head | One row, centered, 12 apart, wrapping onto more lines 4 apart: the mark, the title taking the room left, then the actions and the clock at its end. |
| mark | With mark: the app's mark before the title, at its own size. |
| title | What the wall shows: the page's heading, text.page-title, cut to one line. |
| actions | With actions: quiet buttons before the clock, 4 apart, in muted-foreground. |
| clock | With clock: the time in tabular figures, never wrapping: text.page at 500 (sokkel-ui's font-semibold) below 768 of the room, text.statistic from it, at its own 500. |
| figures | With figures: a row of counters (parts/stat), 12 apart: as many equal columns as fit with none narrower than 144, each row filled to its ends, one column where the room is narrower. |
| stage | All the room the rest leaves, never under 288 tall; what is put on it, such as a map, fills it edge to edge. |
| aside | With aside: from 768 of the room, a column beside the stage at its end, 256, 320 or 384 wide and as tall as the stage, scrolling by itself; below it, under the stage at its own height. |
| foot | With foot: a strip along the bottom, such as an alert ticker (parts/alert-ticker), never shrinking. It stays in sight: in a room too short for the frame it is held at the frame's bottom, on the frame's ground over the gap before it and the padding under it, while the rest scrolls behind it; where everything fits it stands where it would anyway, so nothing moves. |

## Options

- `mark`: The app's mark, before the title.
- `title`: What the wall shows.
- `clock`: The time, drawn large at the head's end.
- `actions`: Quiet buttons at the head's end, before the clock.
- `figures`: A row of counters under the head, each a stat. A renderer may take the stats themselves rather than a node and lay them out as the anatomy says: the tiles a reader sees are the same, and what is not a stat goes on the stage, the aside or the foot (open questions, decision 15).
- `children`: The stage: what fills the room left, such as a map.
- `aside`: Beside the stage in a wide room, under it in a narrow one.
- `asideWidth` (`sm`, `md`, `lg`): The aside's width beside the stage: 256, 320 or 384.
- `foot`: A strip along the bottom, such as an alert ticker, in sight while the rest of the frame scrolls.
- `scale` (`page`, `room`): room sizes the page's root type, and every size and space in rem with it, to the screen while the kiosk is shown: 20 at 1920 by 1080 and 40 at 3840 by 2160, the smaller of the width's and the height's share, never under the browser's own size; page leaves the type as the page has it. In cells a cell's size is the reader's terminal's font, so room is drawn as page (the cells note; sokkel-tui's proposal c41, open questions, decision 14).
- `label`: Names the region for a screen reader.

## Sizes

- frame: padX `12`, padY `12`, gap `12`. 16, 16 and 16 from a room 768 wide.
- head: gap `12`, text `text.page-title`. 
- actions: gap `4`. 
- clock: text `text.statistic`. text.page at 500 (sokkel-ui's font-semibold) below 768 of the room.
- figures: gap `12`. 

## States

- rest: The frame drawn in a wide room: the aside beside the stage, the frame as tall as its room.
- stacked: Everything in one column, the frame scrolling down.

## Keyboard

- Tab: Moves through the actions, then whatever the stage, the aside and the foot hold, in the order the app names its stops.
- PageUp, PageDown: Where the focused stop does not take the key, scrolls a page up or down: the aside while the focus is in it beside the stage, otherwise the frame, and the aside beside the stage while the frame fits its room. Nobody points at a wall, so the frame scrolls without a wheel.
- Home, End: Where the focused stop does not take the key, scrolls the same to its top or its end.

## In cells

The cells note in `kiosk.json` reads the frame from sokkel-tui's proposal c39 (open questions, C39):

- **The breakpoint:** md, 90 columns of the frame's own width, not the window's. From it the aside
  stands beside the stage and the frame is padded 2 columns across; below it everything stacks and
  the padding is 1 column. Down, the padding and the room between pieces are a blank row at regular
  and none at compact, wide or not.
- **The head:** one row: the mark at the columns the app gives it, a column, the title in the
  page-title role cut with the ellipsis and taking the room left, then the actions (a column apart)
  and the clock, each a column after what stands before it. Where the ends do not fit beside each
  other with the title given no room, the clock and then the actions go onto a second row from its
  start, with no blank row before it.
- **The clock:** one row, as wide as its text, never cut: the statistic role (bold) from md and the
  page role (plain) below it. No block figures over several rows: a cell has one size, and a wall's
  terminal takes a larger font for its distance.
- **The scale:** `scale` is the terminal's font. A cell's size is the reader's terminal's own, so
  `room` is drawn as `page`, every piece in the same cells (proposal c41).
- **The counters:** as many equal columns as fit at 17 columns with a column between, each row
  filled to its ends and its tiles as tall as the row's tallest, rows a blank row apart at regular.
- **The aside:** 30, 38 or 46 columns, 2 columns after the stage and as tall as it, scrolling by
  itself with the scroller in its last column; stacked, under the stage at the rows it asks for.
- **The stage:** all the rows the rest leaves, never under 8; under them the frame scrolls down.
- **Scrolling:** down only, the scroller in the room's last column and the content a column
  narrower; PageUp, PageDown, Home and End as the keyboard has them, besides the wheel.
- **The rest:** the actions are icon buttons as a rule, quiet in `muted-foreground` until hovered,
  their names said in the status line while focused; the foot is the rows the app asks for, never
  shrinking, and where the frame is taller than its room it is held at the room's bottom with the
  blank rows before and under it (at regular) on the frame's ground, a column narrower than the
  room beside the scroller, while the rest scrolls behind it. In the shell's full screen the page
  stands flush, since the frame pads itself.

## Where each renderer stands

- sokkel-egui, as of 8aa9603: built. Kiosk after sokkel-ui's (crates/core/src/widgets/kiosk.rs;
  stories Patterns/Kiosk, Patterns/Kiosk/Wall and Patterns/Kiosk/Narrow in
  examples/storybook/src/stories/wall.rs). Kiosk::new(id, title) with label, clock, mark(|ui|),
  actions(|ui|), figures(Vec<Stat>), aside(|ui|), aside_width(AsideWidth::Sm|Md|Lg: 256, 320, 384,
  Md the default), foot(|ui|) and framed; show(ui, rect, |ui| stage) fills rect, show_window(ui, ..)
  the window. The frame is the rect on background in foreground, measured on its own width: from
  KIOSK_WIDE (768) padded 16 with its pieces 16 apart, below it 12 and 12 (kiosk_gap). Inside one
  vertical ScrollArea that never scrolls sideways, the column grows to the frame's height: the head
  (one row, centered, 12 apart: the mark at its own size, the title in text.page-title cut to one
  line with an ellipsis and said as a heading, the actions left to right 4 apart in
  muted-foreground, the clock in tabular figures, text.statistic from 768 and text.page at 500 below
  it, said as a label; the ends that do not fit beside a title given no room go onto a second line 4
  below, from its start), the counters (each Stat drawn as a tile by StatTiles: as many equal
  columns as fit at KIOSK_FIGURE_MIN 144, 12 apart, each row's tiles as tall as its tallest; the
  pressed one comes back as KioskResponse.figure), the stage taking all the room the rest leaves and
  never under KIOSK_STAGE_MIN (288), its closure given a Ui exactly the stage's rect and clipped to
  it so what it draws fills it edge to edge, the aside from 768 at the stage's end at its width, as
  tall as the stage and in a ScrollArea of its own, below 768 under the stage at its own height, and
  the foot along the bottom at its own height. The mark's, the actions', a stacked aside's and the
  foot's sizes are measured as drawn and the pass is laid out again (request_discard) when they
  change. The frame is a region named by label; without one it is no named region. PageUp, PageDown, Home and
  End scroll it, as the pattern's keyboard says (open questions, C39), since egui's ScrollArea has
  no paging keys: after the pieces are drawn the kiosk takes each key still unconsumed (a widget
  that takes one consumes it; a focused text field keeps Home and End), while nothing is focused or
  the focus is in the frame, and scrolls a page (the scroller's height) up or down or to its top or
  end, never past either and never sideways, at the next pass: the aside while the focus is in it
  beside the stage, otherwise the frame, and the aside beside the stage while the frame fits its
  room; a key nothing can scroll by is left unconsumed. Tab goes through the actions, then whatever
  the stage, the aside and the foot hold; focus rings are the parts' own, under keyboard focus only.
  scale(KioskScale::Room) zooms the whole window by kiosk_room_scale (max(1, min(width/1536,
  height/864)) at the page's own zoom: 1.25 at 1920 by 1080, 2.5 at 3840 by 2160) while the kiosk is
  drawn, egui's counterpart of the root type; the page's zoom returns the first pass it is not
  drawn. Story Patterns/Kiosk/Room. The foot is held in sight (53abe43): where the frame is taller
  than its room it stands at the room's bottom with the gap before it and the padding under it on
  the frame's ground, while the rest scrolls behind it; where everything fits it stands where it
  would anyway.
- sokkel-tui, as of 614ade1: built. Drawn as the pattern's cells note says (Kiosk): the head with
  the app's mark, the title, quiet actions and the clock (one row, the statistic role from md and
  the page role below it; where the ends do not fit, the clock wraps to a second row first, then the
  actions); Stat tiles as counters in equal columns of at least 17, each row filled and even; the
  stage taking the rows left, at least 8; the aside beside it from md's 90 columns of the frame's
  own room at 30, 38 or 46 columns, scrolling by itself, or under it stacked; the foot. Below 90
  columns it stacks and scrolls down, never sideways. The wheel scrolls what is under it; PageUp,
  PageDown, Home and End, where the focused stop does not take them, scroll the aside while the
  focus is in it beside the stage (the app names the piece the focus is in), otherwise the frame,
  and the aside beside the stage while the frame fits. It stands in the shell's full screen with the
  page flush (ShellApp::page_flush). scale is taken and room drawn as page: a cell's size is the
  terminal's font, as the cells note allows (proposal c41, open questions, decision 14). The foot
  is held in sight (e1cad0b): where the frame is taller than its room it stands at the room's bottom
  with the blank row before it and the padding under it on the frame's ground, a column narrower
  than the room, while the rest scrolls behind it; `KioskState::at`, `shown`, `foot` and `reveal`
  account for it.
- sokkel-gpui, as of e224d77: built. Its figures are `Stat`s drawn as tiles, its actions are given
  one at a time, and the room's scale is worked out from the window.

## Keeping the screen awake

A wall nobody touches must keep its screen from sleeping. How far that goes is the system's:

- sokkel-ui: `useWakeLock(active)` keeps the screen awake while the page is in view, and answers
  whether the browser lets it; the app calls it beside the kiosk.
- sokkel-gpui: `awake()` keeps the screen awake while the kiosk is drawn and its window is in view,
  and lets it sleep again once either ends. `keep_awake` does it for any other view, such as a
  status wall alone, and answers how far the system goes: on macOS the screen, elsewhere the
  computer only.
