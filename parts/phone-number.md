# Phone number

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A phone number as a value: written as given, in tabular figures and never broken across lines, after a
phone glyph, and a `tel:` link that calls it on a phone, named "Call" and the number for a screen
reader. It is the value of a [description list](description-list.md)'s fact, a table's cell or a card's
line; `plain` draws it without the link. The structured spec is [`phone-number.json`](phone-number.json).

Sources: sokkel-ui `packages/core/src/components/PhoneNumber.tsx`, `PhoneNumber.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| link | The glyph and the number as one link, 6 apart on one line, in `foreground`, underlined dotted in `muted-foreground`; on hover in `primary-ink` with a solid underline. Its hit area is a finger tall on a phone, the line keeping its height. |
| glyph | A phone glyph, 14 square, in `muted-foreground`; hidden from a screen reader. |
| number | The number as the app writes it, in tabular figures. |

## Options

- `value`: the number as written for a reader (`+47 22 33 44 55`).
- `href`: the `tel:` address by default, the plus, digits and `* # , ;` kept (`tel:+4722334455`).
- `plain`: no link.

## Keyboard

- Enter on the link: follows it, calling the number.

## Words

- `call` (`phoneNumber.call`): "Call {phone}", the link's name.

## In cells

One row: the glyph in `muted-foreground`, a column (6 px), the number in `foreground`, never cut.
The dotted rule under the number is the cell's one underline, in the ink's color; under the pointer
the number is in `primary-ink`, still underlined; `plain` draws neither and is no stop. Keyboard
focus is `focus-ring-start` and `focus-ring-end` beside the link's ends (reverse video without
color). Enter hands the app the `tel:` address, which a terminal cannot dial itself, and the status
line says `words.call` with the number while it has focus. glyphs.json has no phone glyph yet: `☎`
is an emoji code point an emoji font may draw two cells wide, as `▶` is, so the glyph is the
renderer's own until one is chosen (sokkel-tui's proposal c69).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of 586f905: partial. PhoneNumber: the number as given in tabular figures, the
  phone glyph 14 in muted-foreground 6 before it; a link named words.call, in foreground underlined
  dotted in muted-foreground 2 under the baseline, in primary-ink with a solid underline under the
  pointer, its focus ring on radius-mini; a finger tall hit area on a phone; a press or Enter opens
  href, its tel: address by default (tel_href); plain draws the line without the link; role sets the
  text of what holds it. Not yet: Enter alone following the link; Space calls the number too, as
  egui presses a focused control with Space, which PhoneNumber does not hold off as Button::href
  does.
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c69): one row, the glyph, a column
  and the number, never cut; the number underlined in its ink, in primary-ink under the pointer;
  plain neither; focus the ring beside its ends, reverse video without color; Enter hands the app
  the tel: address, the status line saying words.call with the number. Its glyph is its own (☎,
  ASCII T) until glyphs.json has one.
