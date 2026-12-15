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

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
