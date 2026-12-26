# Kiosk

The frame of a wall or kiosk view, for a screen on a wall with nobody at a keyboard. It has no rail and no top bar. It has a head (the mark, the title, quiet actions and a large clock) and a row of counters. Under these are the stage with an aside beside it, and a strip along the bottom.

It fills the height that it is given on the app's background, and the stage takes all the room that the rest leaves. In a narrow room, everything stacks and the frame scrolls down, never sideways. In a short room, the strip stays in sight at the frame's bottom while the rest scrolls behind it. The structured spec is [`kiosk.json`](kiosk.json).

Sources: sokkel-ui `packages/core/src/components/Kiosk.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| frame | The whole height that it is given, on background in foreground. Inside it, an inner column padded 12 has the pieces 12 apart. From a room 768 wide, these are 16 and 16. The column grows to the frame's height. Content that does not fit scrolls down inside the frame, behind the foot. Nothing scrolls sideways. The frame is a region named by label. |
| head | One row, centered, 12 apart, which wraps onto more lines 4 apart. It has the mark, the title, which takes the room left, then the actions and the clock at its end. |
| mark | With mark: the app's mark before the title, at its own size. |
| title | What the wall shows. It is the page's heading, text.page-title, cut to one line. |
| actions | With actions: quiet buttons before the clock, 4 apart, in muted-foreground. |
| clock | With clock: the time in tabular figures, which never wraps. It is text.page at 500 (sokkel-ui's font-semibold) below 768 of the room, and text.statistic from it, at its own 500. |
| figures | With figures: a row of counters (parts/stat), 12 apart. It has as many equal columns as fit with none narrower than 144, and each row is filled to its ends. If the room is narrower, there is one column. |
| stage | All the room that the rest leaves, never under 288 tall. The content that the app puts on it, such as a map, fills it edge to edge. |
| aside | With aside: from 768 of the room, a column beside the stage at its end. It is 256, 320 or 384 wide and as tall as the stage. It scrolls by itself. Below 768, it is under the stage at its own height. |
| foot | With foot: a strip along the bottom, such as an alert ticker (parts/alert-ticker), which never shrinks. It stays in sight. If the room is too short for the frame, the strip stays at the frame's bottom while the rest scrolls behind it. The frame's ground is then over the gap before it and the padding under it. If everything fits, the strip is in its usual place, so nothing moves. |

## Options

- `mark`: The app's mark, before the title.
- `title`: What the wall shows.
- `clock`: The time, drawn large at the head's end.
- `actions`: Quiet buttons at the head's end, before the clock.
- `figures`: A row of counters under the head, each a stat. A renderer can take the stats themselves and not a node, and lay them out as the anatomy says. The reader sees the same tiles. Content that is not a stat goes on the stage, the aside or the foot (open questions, decision 15).
- `children`: The stage: the content that fills the room left, such as a map.
- `aside`: Beside the stage in a wide room, and under it in a narrow one.
- `asideWidth` (`sm`, `md`, `lg`): The aside's width beside the stage: 256, 320 or 384.
- `foot`: A strip along the bottom, such as an alert ticker. It is in sight while the rest of the frame scrolls.
- `scale` (`page`, `room`):
  - room sizes the page's root type to the screen while the kiosk is shown. Every size and space in rem changes with it. It is 20 at 1920 by 1080 and 40 at 3840 by 2160. It takes the smaller of the width's and the height's share, and is never under the browser's own size.
  - page leaves the type as the page has it.
  - In cells, a cell's size is the font of the reader's terminal. Thus room is drawn as page (the cells note; sokkel-tui's proposal c41, open questions, decision 14).
- `label`: Names the region for a screen reader.

## Sizes

- frame: padX `12`, padY `12`, gap `12`. They are 16, 16 and 16 from a room 768 wide.
- head: gap `12`, text `text.page-title`. 
- actions: gap `4`. 
- clock: text `text.statistic`. It is text.page at 500 (sokkel-ui's font-semibold) below 768 of the room.
- figures: gap `12`. 

## States

- rest: The frame drawn in a wide room. The aside is beside the stage, and the frame is as tall as its room.
- stacked: Everything is in one column, and the frame scrolls down.

## Keyboard

- Tab: Moves through the actions, then the stops in the stage, the aside and the foot, in the order in which the app names its stops.
- PageUp, PageDown: If the focused stop does not take the key, scrolls a page up or down. It scrolls the aside while the focus is in it beside the stage, and otherwise the frame. While the frame fits its room, it scrolls the aside beside the stage. Nobody points at a wall, so the frame scrolls without a wheel.
- Home, End: If the focused stop does not take the key, scrolls the same to its top or its end.

## In cells

The cells note in `kiosk.json` reads the frame from sokkel-tui's proposal c39 (open questions, C39):

- **The breakpoint:** md, 90 columns of the frame's own width, not the window's. From md, the aside
  is beside the stage and the frame is padded 2 columns across. Below md, everything stacks and the
  padding is 1 column. Down, the padding and the room between pieces are a blank row at regular and
  none at compact, wide or not.
- **The head:** one row.
  - The mark is first, at the columns that the app gives it. After a column comes the title in the
    page-title role. The title is cut with the ellipsis and takes the room left.
  - Then come the actions (a column apart) and the clock, each a column after the piece before it.
  - Sometimes the ends do not fit beside each other with no room for the title. In that case, the
    clock and then the actions go onto a second row. That row begins at the start, with no blank
    row before it.
- **The clock:** one row, as wide as its text, never cut. It is the statistic role (bold) from md
  and the page role (plain) below it. There are no block figures over several rows. A cell has one
  size, and a wall's terminal takes a larger font for its distance.
- **The scale:** `scale` is the terminal's font. A cell's size is that of the reader's terminal.
  Thus `room` is drawn as `page`, with every piece in the same cells (proposal c41).
- **The counters:** as many equal columns as fit at 17 columns with a column between. Each row is
  filled to its ends, and its tiles are as tall as the row's tallest. Rows are a blank row apart at
  regular.
- **The aside:** 30, 38 or 46 columns, 2 columns after the stage and as tall as it. It scrolls
  by itself, with the scroller in its last column. When stacked, it is under the stage at the
  rows that it asks for.
- **The stage:** all the rows that the rest leaves, never under 8. If there are fewer, the frame scrolls down.
- **Scrolling:** down only, with the scroller in the room's last column and the content a column
  narrower. PageUp, PageDown, Home and End work as the keyboard section says, and the wheel
  works too.
- **The rest:** the actions are usually icon buttons, quiet in `muted-foreground` until the
  pointer is over them. While one has the focus, its name is in the status line.
  - The foot is the rows that the app asks for, and never shrinks. If the frame is taller than its
    room, the foot stays at the room's bottom while the rest scrolls behind it. The blank rows
    before and under it (at regular) are then on the frame's ground. The foot is a column narrower
    than the room, beside the scroller.
  - In the shell's full screen, the page has no padding of its own, because the frame pads itself.

## Where each renderer stands

- sokkel-egui, as of 8aa9603: built. Kiosk follows sokkel-ui's (crates/core/src/widgets/kiosk.rs; stories
  Patterns/Kiosk, Patterns/Kiosk/Wall and Patterns/Kiosk/Narrow in examples/storybook/src/stories/wall.rs).
  - Kiosk::new(id, title) has label, clock, mark(|ui|), actions(|ui|), figures(Vec<Stat>), aside(|ui|),
    aside_width(AsideWidth::Sm|Md|Lg: 256, 320, 384, Md the default), foot(|ui|) and framed.
  - show(ui, rect, |ui| stage) fills rect, and show_window(ui, ..) fills the window.
  - The frame is the rect on background in foreground, measured on its own width. From KIOSK_WIDE (768), it
    is padded 16 with its pieces 16 apart; below it, 12 and 12 (kiosk_gap).
  - Inside one vertical ScrollArea that never scrolls sideways, the column grows to the frame's height.
  - The head is one row, centered, 12 apart. It has the mark at its own size, then the title in
    text.page-title, cut to one line with an ellipsis. A screen reader reads the title as a heading. The
    actions are left to right 4 apart in muted-foreground.
  - The clock is in tabular figures, text.statistic from 768 and text.page at 500 below it. A screen reader
    reads it as a label. If the ends do not fit beside a title given no room, they go onto a second line 4
    below, from its start.
  - StatTiles draws each counter (a Stat) as a tile: as many equal columns as fit at KIOSK_FIGURE_MIN 144, 12
    apart. Each row's tiles are as tall as its tallest. The pressed one comes back as KioskResponse.figure.
  - The stage takes all the room that the rest leaves and is never under KIOSK_STAGE_MIN (288). Its closure
    gets a Ui that is exactly the stage's rect and clipped to it, so its drawing fills the stage edge to
    edge.
  - From 768, the aside is at the stage's end at its width, as tall as the stage and in a ScrollArea of its
    own. Below 768, it is under the stage at its own height.
  - The foot is along the bottom at its own height.
  - The sizes of the mark, the actions, a stacked aside and the foot are measured as drawn. When they change,
    the pass is laid out again (request_discard).
  - The frame is a region named by label; without one it is no named region.
  - PageUp, PageDown, Home and End scroll the frame, as the pattern's keyboard says (open questions, C39).
    The reason is that egui's ScrollArea has no paging keys. After the pieces are drawn, the kiosk takes each
    key that is still unconsumed, while nothing is focused or the focus is in the frame. A widget that takes
    a key consumes it; a focused text field keeps Home and End.
  - At the next pass, the kiosk scrolls a page (the scroller's height) up or down, or to its top or end. It
    never scrolls past either, and never sideways. It scrolls the aside while the focus is in it beside the
    stage, and otherwise the frame. While the frame fits its room, it scrolls the aside beside the stage. If
    nothing can scroll by a key, the key is left unconsumed.
  - Tab goes through the actions, then the stops in the stage, the aside and the foot. Focus rings are the
    parts' own, under keyboard focus only.
  - While the kiosk is drawn, scale(KioskScale::Room) zooms the whole window by kiosk_room_scale. This is
    max(1, min(width/1536, height/864)) at the page's own zoom: 1.25 at 1920 by 1080, 2.5 at 3840 by 2160. It
    is egui's counterpart of the root type. The page's zoom returns on the first pass in which the kiosk is
    not drawn. The story is Patterns/Kiosk/Room.
  - The foot stays in sight (53abe43). If the frame is taller than its room, the foot is at the room's bottom
    while the rest scrolls behind it. The gap before it and the padding under it are on the frame's ground.
    If everything fits, it is in its usual place.
- sokkel-tui, as of 614ade1: built. Kiosk is drawn as the pattern's cells note says.
  - The head has the app's mark, the title, quiet actions and the clock (one row). The clock is in
    the statistic role from md and the page role below it. If the ends do not fit, the clock wraps
    to a second row first, then the actions.
  - Stat tiles are the counters, in equal columns of at least 17, with each row filled and even.
  - The stage takes the rows left, at least 8. From md's 90 columns of the frame's own room, the
    aside is beside the stage at 30, 38 or 46 columns, and scrolls by itself. When stacked, it is
    under the stage. Then comes the foot.
  - Below 90 columns, the frame stacks and scrolls down, never sideways. The wheel scrolls what is
    under it.
  - PageUp, PageDown, Home and End work where the focused stop does not take them. They scroll the
    aside while the focus is in it beside the stage (the app names the piece that has the focus).
    Otherwise they scroll the frame, and the aside beside the stage while the frame fits.
  - It is in the shell's full screen with the page flush (ShellApp::page_flush).
  - It takes scale and draws room as page, because a cell's size is the terminal's font. The cells
    note allows this (proposal c41, open questions, decision 14).
  - The foot stays in sight (e1cad0b). If the frame is taller than its room, the foot is at the
    room's bottom while the rest scrolls behind it. The foot is then a column narrower than the
    room. The blank row before it and the padding under it are on the frame's ground.
    `KioskState::at`, `shown`, `foot` and `reveal` account for it.
- sokkel-gpui, as of e224d77: built. Its figures are `Stat`s drawn as tiles, and the app gives its
  actions one at a time. It computes the room's scale from the window.

## Keeping the screen awake

Nobody touches a wall, so it must keep its screen from sleeping. The system decides how far that goes:

- sokkel-ui: `useWakeLock(active)` keeps the screen awake while the page is in view. It tells
  the app whether the browser permits it. The app calls it beside the kiosk.
- sokkel-gpui: `awake()` keeps the screen awake while the kiosk is drawn and its window is in view.
  When either ends, it lets the screen sleep again. `keep_awake` does the same for any other view,
  such as a status wall alone. It tells the app how far the system goes: the screen on macOS, and
  only the computer elsewhere.
