# Color field

A field for a color that is typed (six or three hex digits after #, or rgb(r, g, b)) or picked. The color is kept as #rrggbb, or as #rrggbbaa with alpha. A swatch of the color is at the end of the field. It opens a picker of saturation and brightness, hue, alpha (with alpha), and swatches. The structured spec is [`color-field.json`](color-field.json).

Sources: sokkel-ui `packages/core/src/components/ColorField.tsx`, `packages/core/src/lib/color-value.ts`, `packages/core/src/components/entry.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A field as the other typed fields draw it (the frame, label, help and issues of parts/text-field). Its placeholder is #rrggbb. |
| swatch | The picker's button, at the end of the frame: a square 16 across in the color, rounded by radius-mini. A ring 1 wide is inside it, in foreground at 20 percent. When the field is empty, only the ring shows. With alpha, the color is laid over a checkerboard of border-strong and background squares 4 across, so a clear color shows as clear. |
| picker | Under the frame, in a popover padded 12. It is a column 224 wide, with 12 between its pieces: the area, the hue strip, the alpha strip with alpha, and the swatches. |
| area | 144 tall, rounded by radius-control. It shows the hue at full saturation, under a fade to black upward from the foot and a fade from white at the start. Thus across is saturation and up is brightness. Its mark is a dot 14 across in the color, edged 2 in background and ringed 1 in foreground at 40 percent. |
| hue | A strip 12 tall, rounded full, through the hues around the circle. Its thumb is a dot 16 across in the hue at full saturation, with the same edge as the area's mark. |
| alpha | With alpha, between the text and the swatch. A rule 1 in input is at its start, 6 before the percent. The percent is typed in tabular figures, three characters wide and aligned to the end, in foreground, with a % after it in muted-foreground. Arrow keys step it by one, or by ten with Shift. Text that is not a whole percent from 0 to 100 is written back as it was, after the percent loses the focus. It is disabled while the field is empty. |
| alphaStrip | With alpha, under the hue strip: a strip 12 tall, rounded full. It goes from clear to the color made opaque, over the checkerboard. Its thumb is a dot 16 across in the color over the checkerboard, with the same edge as the area's mark. A screen reader reads it as the alpha in percent. |
| swatches | With swatches: a grid of eight columns, 6 apart. Each square is in its swatch's color, rounded by radius-control, and ringed 1 inside in foreground at 15 percent. The swatch that is the value is ringed 2 in foreground, offset 2 in popover. |

## Options

- `value`: The color as #rrggbb, or as #rrggbbaa with alpha, or none.
- `onValueChange`: Called with each color that is picked, or typed as text that reads as a color.
  Called with none when the field is emptied, or when the text no longer reads.
- `swatches`: Colors that one press picks, each with its name.
- `required`: A required field has no clear button.
- `open`: Whether the picker is open.
- `alpha`, `false` by default: The color has its alpha, as #rrggbbaa. The input writes only the hex, with the alpha percent beside it. A color typed with an alpha (#rgba, #rrggbbaa, rgba(), rgb(r g b / a)) sets both. A color typed without an alpha keeps the alpha that it had. The swatch shows the color over a checkerboard, and the picker also has the alpha strip. Without `alpha`, every color is #rrggbb, as before.
- `size` (`xs`, `sm`, `md`), `md` by default: The height and the text of the frame, as in parts/vector-field. Use md in a form, and sm and xs in a dense row such as a property row.

- `reason`: Why it cannot be used now, in the app's words. The field is shut as when it is disabled, but it stays in the tab order as one group, named by its label. A tooltip shows the reason on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as the reason of parts/button does.

## Sizes

- swatch: width `16`, height `16`, radius `radius-mini`. 
- area: height `144`, radius `radius-control`. 
- hue: height `12`. 
- alphaStrip: height `12`. 

## States

- rest: The color is written, and its swatch shows it.
- open: The picker is open under the frame.
- unreadable: The text is not a color. The value is none, and the issue shows after the field loses
  the focus.
- focus: Keyboard focus is on the area, the hue thumb or a swatch. The focus outline is in ring, focus-ring-width wide, focus-ring-offset outside it. (sokkel-ui: `focus-visible:outline-focus outline-offset-focus outline-ring` on the area, the thumbs and the swatches, `ColorField.tsx`.)

## Keyboard

- Alt, ArrowDown (the input has focus): Opens the picker.
- ArrowLeft, ArrowRight (the area has focus): Less or more saturation, by a hundredth. With Shift,
  by a tenth.
- ArrowUp, ArrowDown (the area has focus): More or less brightness, by a hundredth. With Shift, by a
  tenth.
- ArrowUp, ArrowDown (the alpha percent has focus): More or less alpha, by one percent. With Shift,
  by ten.

## Words

- `unreadable` (`colorField.unreadable`): "Enter a color"
- `example` (`colorField.example`): "Write six hex digits after #, or rgb(r, g, b)."
- `pick` (`colorField.pick`): "Choose a color"
- `clear` (`colorField.clear`): "Clear"
- `area` (`colorPicker.area`): "Saturation and brightness"
- `areaValue` (`colorPicker.areaValue`): "Saturation {saturation}%, brightness {brightness}%"
- `hue` (`colorPicker.hue`): "Hue"
- `alpha` (`colorPicker.alpha`): "Alpha"
- `swatches` (`colorPicker.swatches`): "Swatches"

## In cells

The frame and the one-row control of parts/text-field. The field can be drawn bare, as the inline
row of a schema form draws it. Then it is only the one row of the control, with its issue mark at
its end. Its label names it in the status line (proposal c46).

With `alpha`, the input writes only the hex. The percent of the alpha (`50%`) is after it in
`muted-foreground`, a column before Clear or the swatch. The swatch is the whole color: a
checkerboard under a color that lets it through is a mix, and a cell cannot draw a mix. The percent
says what the checkerboard shows.

The picker also has a row for the alpha, after the row of the hue: a swatch of the color,
words.alpha and the percent. Left and Down step a percent less, Right and Up a percent more, and
PageUp and PageDown ten. When a swatch is picked, the value keeps the alpha that it had. The field
is one row at `xs`, `sm` and `md` (proposal c62).

## Where each renderer stands

- sokkel-egui, as of 7532ea1: built. ColorField draws the hex input, the swatch, the picker with its swatches, and the sizes. It draws alpha: eight-digit hex, the percent box, the checkerboard under the swatch, and the alpha strip in the picker.
- sokkel-tui, as of c350c86: built.
  - As proposal c12 reads it, the area and the hue are rows of words that the arrows change (a
    gradient is a mix). The swatches are eight to a row. Down opens the picker, and PageUp and
    PageDown step a tenth.
  - Alpha is #rrggbbaa (c62): the percent is after the hex, and the picker has an alpha row. The
    swatch is drawn whole, because a checkerboard would mix colors.
  - The sizes are xs, sm and md, one row each.
- sokkel-gpui, as of e224d77: built.
