# Money

A sum of money given in whole minor units of its currency, written in the locale with the currency's
decimals and its symbol or code, a negative sum with the minus sign (U+2212), in tabular figures on
one line, so a column of sums lines up: a stat's value, a table's cell, a row's aside. With `was`,
the sum it replaces stands before it struck through, as a price lowered from 90 to 72. The structured
spec is [`money.json`](money.json).

Sources: sokkel-ui `packages/core/src/components/Money.tsx`, `packages/core/src/lib/money.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| sum | The sum as the locale writes it with the currency: `$72.50` and `−$15.00` in en-US, `72,50 kr` in nb-NO, `¥1,250`; tabular figures, never broken across lines, in the ink and text of what holds it (Where a sum stands). |
| former | With `was`: the sum it replaces, before the sum and 6 apart, struck through in muted-foreground; the sum after it is then in foreground, even in a muted aside. A screen reader hears `words.was` instead of the two figures. |

## Where a sum stands

As sokkel-ui draws it: in running text and a table's cell the sum inherits the ink and text; a
choice-list row's aside writes it in `muted-foreground` at the row's `text.sm`; line items at
`text.sm`, a credit (below zero) in `good-ink` and the total at 600; a money-choice-field's choices
as trimmed labels; a money-field in the field's own text. A renderer that hands a widget no ink or
text from what holds it takes them as options, and each of these holders gives the sum its own
(sokkel-egui's proposal f8).

## Locale data

The contract carries no locale data: it names a currency by its ISO 4217 code and its minor units
by ISO 4217's exponent, and each renderer writes the sum with its own locale library
(`Intl.NumberFormat` on the web, CLDR data a native renderer carries), so marks, spacing and symbols
are each locale library's. A locale a renderer does not hold is written as en-US, a currency it does
not know as its code with two decimals unless `exponent` says, and a currency's name it does not
hold in the locale as its code (sokkel-egui's proposal f7, sokkel-tui's c64).

## Options

- `value`: The sum in whole minor units (7250 is 72.50 NOK).
- `currency`: An ISO 4217 code.
- `was`: The sum this one replaces, in the same minor units.
- `exponent`: The digits after the decimal mark; the currency's own from ISO 4217 when left out (2 for NOK, 0 for JPY, 3 for KWD).
- `display` (`symbol`, `narrowSymbol`, `code`, `name`, `none`; `symbol` by default): How the currency is named.
- `sign` (`auto`, `always`, `exceptZero`; `auto` by default): When the sum carries a sign; `always` writes a change, `+$4.00`.
- `trim`: A whole sum without its decimals, `50 kr` rather than `50,00 kr`.
- `locale`: The locale; the app's when left out.

## Words

- `was` (`money.was`): "Was {was}, now {now}": "Was $90.00, now $72.00".

## In cells

One row, never wrapped: the former, a column (6 px), then the sum. The former is struck through (the
terminal's crossed-out attribute, which the ASCII set and no color keep) in `muted-foreground`, the
sum after it in `foreground`; at rest the sum takes the ink of what holds it. Where the room is
narrower than both the former is left out, and narrower than the sum the sum is cut at its end with
the ellipsis. In the ASCII set the minus sign is a hyphen, a no-break space a space, and a mark that
is not ASCII (`€`, `£`, `¥`) is written as the currency's code (`EUR 72.50`). A terminal has no
`Intl` and writes sums from locale data of its own, as Locale data leaves to each renderer
(sokkel-tui's proposal c64).

## Where each renderer stands

- sokkel-ui: built. The sums are written by `formatMoney` in `lib/money` on `Intl.NumberFormat`.
- sokkel-egui, as of 586f905: built. Money: value, was (the former struck through in
  muted-foreground 6 before the sum, the sum then in foreground, words.was to a screen reader),
  exponent, display, sign, trim and locale, in tabular figures on one line. Sums are written by
  MoneyFormat from CLDR data egui carries, having no Intl (proposal f7, the question sokkel-tui's
  c64 raised too): en-US (the default), en-GB, nb-NO (nb, no and nn too), sv-SE, da-DK, de-DE, fr-FR
  and ja-JP, another tag written as en-US; sixteen currencies' exponents, symbols and English names,
  another code written as its code with two decimals unless exponent says, a name in a locale other
  than English as the code. The ink and text of what holds it are options (role, weight, ink: the
  Ui's text color and text.sm unless given), and the parts that hold a sum give theirs, a list row's
  aside (RowAside::Money) the help text in muted-foreground (proposal f8).
- sokkel-tui, as of d7c4a6c: built. As its cells note reads it (c64): one row, the former struck
  through before the sum and left out first where the room is short, the sum cut at its end; the
  ASCII forms. A terminal has no Intl: its locale data is its own, en-US (the default), en-GB,
  nb-NO, sv-SE, da-DK, de-DE and fr-FR, another tag read as en-US; only English writes the
  currencies' names, another locale naming a currency by its code.
- sokkel-gpui, as of 07075b4: built.
