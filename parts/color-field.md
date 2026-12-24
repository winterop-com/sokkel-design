# Color field

A color typed (six or three hex digits after #, or rgb(r, g, b)) or picked, kept as #rrggbb, or as #rrggbbaa with alpha: a field with a swatch of the color at its end that opens a picker of saturation and brightness, hue, alpha with alpha, and swatches. The structured spec is [`color-field.json`](color-field.json).

Sources: sokkel-ui `packages/core/src/components/ColorField.tsx`, `packages/core/src/lib/color-value.ts`, `packages/core/src/components/entry.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A field as the other typed fields draw it (parts/text-field's frame, label, help and issues), its placeholder #rrggbb. |
| swatch | At the frame's end, the picker's button: a square 16 across in the color, rounded by radius-mini, ringed 1 inside in foreground at 20 percent; empty, the ring alone. With alpha, the color is laid over a checkerboard of border-strong and background squares 4 across, so a clear color shows as clear. |
| picker | Under the frame in a popover padded 12: a column 224 wide, 12 apart, of the area, the hue strip, the alpha strip with alpha, and the swatches. |
| area | 144 tall, rounded by radius-control: the hue at full saturation under a fade to black upward from the foot and a fade from white at the start, so across is saturation and up is brightness; its mark a dot 14 across in the color, edged 2 in background, ringed 1 in foreground at 40 percent. |
| hue | A strip 12 tall, rounded full, through the hues around the circle; its thumb a dot 16 across in the hue at full saturation, edged as the area's mark. |
| alpha | With alpha, between the text and the swatch: a rule 1 in input at its start, 6 before the percent typed in tabular figures, three characters wide and aligned to the end, in foreground, with a % after it in muted-foreground. Arrow keys step it by one, ten with Shift; what is not a whole percent from 0 to 100 is written back as it was once left. Disabled while the field is empty. |
| alphaStrip | With alpha, under the hue strip: a strip 12 tall, rounded full, from clear to the color made opaque over the checkerboard; its thumb a dot 16 across in the color over the checkerboard, edged as the area's mark, said as the alpha in percent. |
| swatches | With swatches: a grid of eight columns 6 apart of squares in each swatch's color, rounded by radius-control, ringed 1 inside in foreground at 15 percent; the one that is the value ringed 2 in foreground, offset 2 in popover. |

## Options

- `value`: The color as #rrggbb, or as #rrggbbaa with alpha, or none.
- `onValueChange`: Called with each color typed that reads or picked, and none when emptied or when the text no longer reads.
- `swatches`: Colors to pick with one press, each with its name.
- `required`: A required field has no clear button.
- `open`: Whether the picker is open.
- `alpha`, `false` by default: The color carries its alpha as #rrggbbaa: the input writes the hex alone with the alpha percent beside it, a color typed with an alpha (#rgba, #rrggbbaa, rgba(), rgb(r g b / a)) sets both and one typed without keeps the alpha it had, the swatch shows the color over a checkerboard, and the picker gains the alpha strip. Without it every color is #rrggbb as before.
- `size` (`xs`, `sm`, `md`), `md` by default: The frame's height and text, as parts/vector-field's: md in a form, sm and xs in a dense row such as a property row's.

- `reason`: Why it cannot be used now, in the app's words: the field is shut as disabled, yet stays in the tab order as one group named by its label, and says the reason in a tooltip on hover and focus, and on a tap by touch or pen (parts/tooltip tap), as parts/button's reason does.

## Sizes

- swatch: width `16`, height `16`, radius `radius-mini`. 
- area: height `144`, radius `radius-control`. 
- hue: height `12`. 
- alphaStrip: height `12`. 

## States

- rest: The color written and shown in its swatch.
- open: The picker open under the frame.
- unreadable: Text that is not a color: the value none, the issue said once the field is left.
- focus: Keyboard focus on the area, the hue thumb or a swatch: the focus outline in ring, focus-ring-width wide, focus-ring-offset outside it. (sokkel-ui: `focus-visible:outline-focus outline-offset-focus outline-ring` on the area, the thumbs and the swatches, `ColorField.tsx`.)

## Keyboard

- Alt, ArrowDown (the input has focus): Opens the picker.
- ArrowLeft, ArrowRight (the area has focus): Less or more saturation, a hundredth; with Shift, a tenth.
- ArrowUp, ArrowDown (the area has focus): More or less brightness, a hundredth; with Shift, a tenth.
- ArrowUp, ArrowDown (the alpha percent has focus): More or less alpha, one percent; with Shift, ten.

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

parts/text-field's frame and one-row control. Drawn bare, as a schema form's inline row draws it:
the control's one row alone, its issue mark at its end, its label naming it in the status line
(proposal c46).

With `alpha` the input writes the hex alone and the alpha's percent (`50%`) stands after it in
`muted-foreground`, a column before Clear or the swatch. The swatch is the color whole, since a
checkerboard under a color that lets it through is a mix a cell cannot draw; the percent says what
it shows. The picker gains the alpha's row after the hue's: a swatch of the color, words.alpha and
the percent, Left and Down a percent less, Right and Up more, PageUp and PageDown ten. A swatch
picked keeps the alpha the value had. One row at `xs`, `sm` and `md` (proposal c62).

## Where each renderer stands

- sokkel-egui, as of 7532ea1: built. ColorField draws the hex input, the swatch and the picker with its swatches, alpha (eight-digit hex, the percent box, the checkerboard under the swatch, the alpha strip in the picker) and the sizes.
- sokkel-tui, as of c350c86: built. As proposal c12 reads it: the area and the hue as rows of words
  the arrows change (a gradient is a mix), the swatches eight to a row; Down opens the picker,
  PageUp and PageDown step a tenth. Alpha as #rrggbbaa (c62): the percent after the hex, an alpha
  row in the picker, the swatch drawn whole, as a checkerboard would mix colors; the sizes xs, sm
  and md, one row each.
- sokkel-gpui, as of 07075b4: partial. A shut field's name and reason: the tooltip shows the reason,
  but the keyboard stop around the field has neither a role nor a name, so a screen reader that
  lands on it hears neither the label nor the reason.
