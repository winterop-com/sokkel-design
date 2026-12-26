# Phone number

A phone number as a value: written as it is given, in tabular figures, never broken across lines, after a
phone glyph. It is a `tel:` link that calls the number on a phone. For a screen reader, the link's name is
"Call" and the number. It is the value of a [description list](description-list.md)'s fact, a table's cell
or a card's line. `plain` draws it without the link. The structured spec is
[`phone-number.json`](phone-number.json).

Sources: sokkel-ui `packages/core/src/components/PhoneNumber.tsx`, `PhoneNumber.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| link | The glyph and the number as one link, 6 apart on one line, in `foreground`, with a dotted underline in `muted-foreground`. On hover, it is in `primary-ink` with a solid underline. On a phone, its hit area is a finger tall, and the line keeps its height. |
| glyph | A phone glyph, 14 square, in `muted-foreground`; hidden from a screen reader. |
| number | The number as the app writes it, in tabular figures. |

## Options

- `value`: the number as it is written for a reader (`+47 22 33 44 55`).
- `href`: the `tel:` address by default, with the plus, digits and `* # , ;` kept (`tel:+4722334455`).
- `plain`: no link.

## Keyboard

- Enter on the link: follows it and calls the number.

## Words

- `call` (`phoneNumber.call`): "Call {phone}", the link's name.

## In cells

One row: the glyph in `muted-foreground`, a column (6 px), and the number in `foreground`, never cut. The
dotted rule under the number is the cell's one underline, in the ink's color. Under the pointer, the
number is in `primary-ink`, still underlined. `plain` draws neither and is no stop. Keyboard focus is
`focus-ring-start` and `focus-ring-end` beside the link's ends (reverse video without color).

Enter gives the app the `tel:` address, because a terminal cannot dial it itself. While the link has
focus, the status line shows `words.call` with the number. glyphs.json has no phone glyph yet: `☎` is an
emoji code point that an emoji font can draw two cells wide, as `▶` is. Thus the glyph is the renderer's
own until one is chosen (sokkel-tui's proposal c69).

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of ff63c38: built.
  - PhoneNumber draws the number as given in tabular figures, with the phone glyph 14 in muted-foreground
    6 before it.
  - It is a link named words.call, in foreground with a dotted underline in muted-foreground 2 under the
    baseline. Under the pointer, it is in primary-ink with a solid underline. Its focus ring is on
    radius-mini, and its hit area is a finger tall on a phone. A press or Enter opens href, its tel:
    address by default (tel_href).
  - plain draws the line without the link. role sets the text of what holds it.
  - As of ff63c38, Enter alone follows the link. While Space is pressed on the focused number, the link
    senses no press, as with Button::href.
- sokkel-tui, as of d7c4a6c: built. It follows its cells note (c69): one row with the glyph, a column and
  the number, never cut. The number is underlined in its ink, and is in primary-ink under the pointer;
  plain has neither. Focus is the ring beside its ends, or reverse video without color. Enter gives the
  app the tel: address, and the status line shows words.call with the number. Its glyph is its own (☎,
  ASCII T) until glyphs.json has one.
- sokkel-gpui, as of e224d77: built.
