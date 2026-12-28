# QR code

A text as a QR code, for the camera of a phone: a link to pair a device, or the setup of an
authenticator app. The renderer makes the code on the device and sends the text nowhere, so the text
can be a secret. The code is dark on light in each theme. The structured spec is
[`qr-code.json`](qr-code.json).

Sources: sokkel-ui `packages/core/src/components/QrCode.tsx`, `QrCode.shared.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A column, 8 apart |
| ground | A light square with a side of `size`, `radius-md`. It is never wider than its container |
| code | The dark modules, in the center of the ground |
| tooLong | `words.tooLong` in place of the ground and the code, in a square of the same side |
| note | A line under the code, `text.xs` in `muted-foreground` |

The side of a module is the largest whole number of pixels at which the code and four light modules on
each side fit in the ground. What is left over goes around the code.

## Options

- `value`: the text in the code. It is only in the drawing. It is never in the label, in an attribute,
  in the tree of a screen reader or in a log.
- `label`: what the code is for, for a screen reader. An app always gives it, and does not put `value`
  in it.
- `note`: a line under the code.
- `level` (`L`, `M`, `Q`, `H`): how much of the code can be dirty or covered. `M` is the default. The
  code uses a higher level when that makes it no larger.
- `size` (200): the side of the ground.

## States and tokens

- rest: `shade` modules on `on-shade`, the same in each theme. Many scanners do not read a light code on
  a dark ground.
- tooLong: `muted-foreground` on `muted`, `text.help`. The text is longer than a code can hold, or a
  module is smaller than 2 at this size. The note is not there, because there is nothing to scan.

The part cannot be pressed and never gets the focus.

## A person who cannot scan

Show the same key under the code with [`code-readout`](code-readout.md). It has a copy button, and a
screen reader reads it one character at a time.

## Words

- `tooLong` (`qrCode.tooLong`): "This text is too long for a QR code."

## Where each renderer stands

- sokkel-ui, as of 8f9a5b2: built (preview).
- sokkel-gpui, as of 0ec6749: missing. It is next.
- sokkel-tui and sokkel-egui: missing.
