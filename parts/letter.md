# Letter

One letter in a thread of mail. Its head holds the sender's picture and name, their address while
open, and the time at the end, with a paperclip before it when files came along. Under the name it
shows the recipients while open, or the letter's first words while folded. The body follows under
the head, lined up with the name from 640 up. The head is a button that folds and unfolds the
letter, as a thread folds the letters already read; `foldable={false}` keeps a letter open (the
thread's latest), its head no button. A rule under each letter sets a thread's letters apart. The
structured spec is [`letter.json`](letter.json).

Sources: sokkel-ui `packages/core/src/components/Letter.tsx` (`Letter`, `LetterProps`,
`LetterSender`, `LetterWords`) and `PersonAvatar.tsx` (the picture at `md`).

## Anatomy

| Piece | What it is |
|---|---|
| letter | An article padded 16 across (24 from md) and 12 down and up, 20 under an open letter, a 1px `border` rule under it |
| head | The picture, then the name's column, 12 apart; a button with `aria-expanded` while foldable |
| avatar | 32 round, the initials where no picture is given |
| name | `text.sm` at 450, cut short |
| address | Open only: `text.xs` in `muted-foreground`, 8 after the name, not drawn below 640 |
| time | At the end: `text.xs` in `muted-foreground`, tabular figures, a 14 paperclip 4 before it named `words.attached` |
| line | `text.sm` in `muted-foreground`: the recipients while open (`words.to`), the snippet while folded |
| body | Open only: 12 under the head, its pieces 16 apart, indented 44 from 640 up |

## Options

`from` (`{ name, address?, image? }`), `to`, `time`, `attached` (off), `snippet`, `open` with
`onOpenChange` or `defaultOpen` (off), `foldable` (on), `children`, `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | Folded: picture, name, time and snippet, no body |
| open | The address, the recipients, the body; 20 under the letter |
| focus (keyboard) | A foldable head: a `focus-ring-width` ring in `ring`, no offset, rounded `radius-control` |
| fixed | `foldable={false}`: open, the head no button |

## Keyboard

- Enter or Space on a foldable head folds or unfolds the letter.

## Words

`attached` Has attachments, `to` to {names}: the names joined by a comma and a space (`to me, linus,
margaret`).

## Where sokkel-egui differs today

As of 8cfcd03, built. Letter after sokkel-ui's, as wide as its container: padded 16 across (24 from
md, 768), 12 over, 12 under a folded letter and 20 under an open one, then a 1 rule in border across
its whole width. The head: the sender's picture (PersonAvatar at md: 32 round, the initials on the
name's kind wash, the picture from from.image drawn over them cut round once it has loaded;
PersonAvatar gains image for it), then 12 on a column of the name line over the line under it. The
name line set on one baseline: the name in the action role (text.sm at 450) in foreground, while
open the address 8 after it in the help role (text.xs) in muted-foreground, left out below 640 of
the window; the two cut short with an ellipsis, shrinking by the same share as flex items do; at the
end the time in the help role in muted-foreground in tabular figures, with a 14 Lucide paperclip 4
before it in the same ink when attached. Under it in the body role (text.sm) in muted-foreground,
cut short: while open words.to of the recipients joined by a comma and a space, while folded the
snippet. While open the app's body (a closure) 12 under the head, its pieces 16 apart, indented 44
from 640 up. While foldable the head is a button over the whole head, named by what it holds (the
name, the address when drawn, words.attached, the time, the line) and saying whether it is expanded;
Tab reaches it, Enter, Space or a press folds or unfolds the letter (LetterResponse::toggled, open),
and its focus ring (focus-ring-width in ring, radius-control, no offset) shows from the keyboard
only, as a press gives no focus. Left to itself the letter holds whether it is open from
default_open; open(&mut bool) holds it from outside as open with onOpenChange; foldable(false) keeps
it open, its head a label no key reaches. Words are fields of LetterWords (attached, to a closure of
the listed names).
