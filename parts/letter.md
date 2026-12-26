# Letter

One letter in a thread of mail. Its head has the sender's picture and name, their address while
open, and the time at the end. A paperclip is before the time when the letter has files. Under the
name, it shows the recipients while open, or the letter's first words while folded. The body is
under the head, in line with the name from 640 up.

The head is a button that folds and unfolds the letter, as a thread folds the letters that are
already read. `foldable={false}` keeps a letter open (the thread's latest), and its head is then not
a button. A rule under each letter keeps a thread's letters apart. The structured spec is
[`letter.json`](letter.json).

Sources: sokkel-ui `packages/core/src/components/Letter.tsx` (`Letter`, `LetterProps`,
`LetterSender`, `LetterWords`) and `PersonAvatar.tsx` (the picture at `md`).

## Anatomy

| Piece | What it is |
|---|---|
| letter | An article padded 16 across (24 from md) and 12 down and up, with 20 under an open letter. It has a 1px `border` rule under it |
| head | The picture, then the name's column, 12 apart. It is a button with `aria-expanded` while foldable |
| avatar | 32 round, with the initials where no picture is given |
| name | `text.sm` at 450, cut at the end |
| address | Open only: `text.xs` in `muted-foreground`, 8 after the name. It is not drawn below 640 |
| time | At the end: `text.xs` in `muted-foreground`, tabular figures. A 14 paperclip is 4 before it, named `words.attached` |
| line | `text.sm` in `muted-foreground`: the recipients while open (`words.to`), the snippet while folded |
| body | Open only: 12 under the head, its pieces 16 apart, indented 44 from 640 up |

## Options

`from` (`{ name, address?, image? }`), `to`, `time`, `attached` (off), `snippet`, `open` with
`onOpenChange` or `defaultOpen` (off), `foldable` (on), `children`, `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | Folded: picture, name, time and snippet, with no body |
| open | The address, the recipients and the body, with 20 under the letter |
| focus (keyboard) | A foldable head: a `focus-ring-width` ring in `ring`, no offset, rounded `radius-control` |
| fixed | `foldable={false}`: open, and the head is not a button |

## Keyboard

- Enter or Space on a foldable head folds or unfolds the letter.

## Words

`attached` Has attachments, `to` to {names}: the names joined by a comma and a space (`to me, linus,
margaret`).

## Where sokkel-egui differs today

As of 8cfcd03, built. Letter is laid out as sokkel-ui's, as wide as its container. It is padded 16
across (24 from md, 768) and 12 over, with 12 under a folded letter and 20 under an open one. Then a
1 rule in border goes across its whole width.

The head has the sender's picture, then, 12 on, a column of the name line over the line under it.
The picture is PersonAvatar at md: 32 round, the initials on the name's kind wash. The picture from
from.image is drawn over them, cut round, when it has loaded. PersonAvatar gets image for it.

The name line is set on one baseline. The name is in the action role (text.sm at 450) in foreground.
While open, the address is 8 after it in the help role (text.xs) in muted-foreground, left out below
640 of the window. The two are cut with an ellipsis, and shrink by the same share as flex items do.
At the end is the time in the help role in muted-foreground, in tabular figures. When attached, a 14
Lucide paperclip is 4 before it in the same ink.

Under the name line is a line in the body role (text.sm) in muted-foreground, cut at the end. While
open, it is words.to of the recipients, joined by a comma and a space. While folded, it is the
snippet. While open, the app's body (a closure) is 12 under the head, its pieces 16 apart, indented
44 from 640 up.

While foldable, the whole head is a button, and a screen reader reads whether it is expanded. Its
name is what it has: the name, the address when drawn, words.attached, the time and the line. Tab
reaches it, and Enter, Space or a press folds or unfolds the letter (LetterResponse::toggled, open).
Its focus ring (focus-ring-width in ring, radius-control, no offset) shows from the keyboard only,
because a press gives no focus.

By default, the letter keeps whether it is open, from default_open. With open(&mut bool), the app
keeps it, as open with onOpenChange. foldable(false) keeps it open, and its head is a label that no
key reaches. Words are fields of LetterWords (attached, to a closure of the listed names).
