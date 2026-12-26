# Call stage

The picture of a call. The call tiles (parts/call-tile) are in two columns for up to four people, three for up to nine and four for more people. There are fewer columns as the room becomes narrower. The tiles are on the call's dark ground, which has the dark scheme in either scheme (scheme dark). The call bar (parts/call-bar) floats over the foot, and its height is kept under the last row, so it never covers a name. The structured spec is [`call-stage.json`](call-stage.json).

Sources: sokkel-ui `packages/core/src/components/CallStage.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | The stage: on terminal, its ink terminal-foreground, its content clipped to it. It has the dark scheme in either scheme (scheme dark), and its own paints are those of the dark scheme. So are those of every part in it (the call tiles, the call bar), which draw on a light page as on a dark page. The stage is as tall as its tiles and the bar, rounded by radius-surface, with no edge. With fill, it is as tall as its container and square, and its tiles scroll under the bar. The filled stage can get the focus, so that the keys scroll it (words.label), with the focus ring inside its edge. |
| tiles | The call tiles, in the order given, in equal columns 8 apart with 12 around them. There are two columns for up to four people, three for up to nine and four for more people. There are fewer while a column would be narrower than the column's least width (sizes.column.width, 160), down to one. |
| overlay | What the app draws over the tiles and under the bar, such as captions or a reaction just given. It takes no presses. Some toolkits cannot let presses through what they draw over the tiles. There, the overlay holds only what senses no press, pictures and words, so a press still reaches the tile under it (open questions, decision 14). |
| bar | The call bar, 12 in from the stage's sides and foot. It comes after the tiles. Under their last row, the tiles keep the bar's own height and 12 more (the stage's 12 at its foot is below that). While a filled stage scrolls, the bar stays 12 above the foot, over the tiles. |

## Options

- `children`: The people on the call, one call tile for each.
- `bar`: The call bar, which floats over the stage's foot.
- `overlay`: Drawn over the tiles and under the bar.
- `fill` (`false` by default): The stage fills the height of its container and is square, and the tiles scroll under the bar. The stage can then get the focus, and the keys scroll it.
- `words`: The stage's words.

## Sizes and layout

- stage: padX `12`, padY `12`, gap `8`, radius `radius-surface`. No radius with fill. With a bar, the bar's own height and 12 under the last row.
- column: width `160`. The least width of a column. If a column would be narrower, the stage takes a
  column away, down to one.
- bar: padX `12`, padY `12`. The bar's distance from the stage's sides and foot, and its distance from the last row.

## Scheme

The stage is dark in either scheme. Its paints resolve in the dark scheme under both. A renderer draws the parts inside it (the call tiles, the call bar) with the paints of the dark scheme.

## Paints

- container at rest: ground `terminal`, ink `terminal-foreground`.
- container at focus: an inset ring in `ring/50`, `focus-ring-width` wide.

## Cells

Side padding 1 column, tiles 1 column apart. The corners are square: a cell grid rounds only an edge, and the stage draws none. The bar keeps one blank row under the last row of tiles. It stays on the stage's last row while the tiles scroll.

## Keyboard

- Tab (fill): Reaches the stage, before the controls of its tiles and of the bar.
- ArrowUp, ArrowDown (the filled stage has focus): Scrolls the tiles a line.
- PageUp, PageDown, Space (the filled stage has focus): Scrolls the tiles by the height of the view.
- Home, End (the filled stage has focus): Scrolls to the first or the last row.

## Words

- `label`: "People on the call" (`callStage.label`). The name of the filled stage. A screen reader
  reads it when the stage gets the focus to scroll its tiles.

## Where each renderer stands

- sokkel-egui, as of e7c2d1e: built. CallStage follows sokkel-ui's. CallStage::new(id, tiles) takes
  the call tiles (CallTile each, in the order given).
  - It lays them with Columns in equal columns 8 apart with 12 around them.
    call_stage_columns(people) asks for two columns for up to four people, three for up to nine and
    four for more. Columns takes a column away while one would be narrower than CALL_STAGE_COLUMN
    (160), down to one.
  - The whole stage is drawn in scope(ui, theme, Some(true), ..). Thus its own paints are the dark
    scheme's in either scheme (call-stage.base.rest.container: terminal ground, terminal-foreground
    ink). So are those of the tiles and the bar in it. Each tile gets .ground(terminal) for the
    corners of its video.
  - show(ui) draws the stage without a bar. show_with_bar(ui, |ui| ..) draws the bar (a CallBar) in
    a room 12 in from the stage's sides and foot. It keeps the bar's height (as drawn the frame
    before) and 12 more under the last row, so the bar never covers a name. overlay(|ui| ..) draws
    over the tiles and under the bar, in a ui over the whole stage.
  - The stage is as tall as its tiles and the bar and rounded by radius-surface, and its content is
    clipped to it. With fill(true) it is as tall as its room and square. Its tiles are in a vertical
    ScrollArea under the bar, which stays 12 above the foot.
  - The filled stage gets the focus before the controls of its tiles and of the bar (Tab). A screen
    reader reads words.label (People on the call). The stage draws the
    call-stage.base.focus.container ring (ring/50, focus-ring-width, inside its edge) under keyboard
    focus only. ArrowUp and ArrowDown scroll 40. PageUp, PageDown and Space scroll a view. Home and
    End scroll to the first or the last row.
  - Every word is a field of CallStageWords.
- sokkel-tui, as of 7a57efe: built. In sixteen colors the stage and the call bar draw the dark
  scheme (colorDepth.ansi16.darkScheme), so the bar stays dark in a light terminal.
- sokkel-gpui, as of e224d77: built.
