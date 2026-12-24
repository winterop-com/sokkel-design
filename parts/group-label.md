# Group label

The small heading over a group of entries: a rail's group, a panel's section, a palette's kind, a table's run of rows. One look for all of them, in capitals, a little tracked, in the faint ink, so a theme or a change reaches every group at once. The structured spec is [`group-label.json`](group-label.json).

Sources: sokkel-ui `packages/core/src/components/GroupLabel.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| label | The heading's words, in capitals, tracked wide, at text.xs and 450, in faint. |

## Options

- `children`: The heading's words.

## States and tokens

- rest: The heading drawn.
- label at rest: ink `muted-foreground`, text `text.xs`, weight `450`.

## Keyboard

None of its own.

## Words

None: every word is the app's.

## Where each renderer stands

- sokkel-ui only: `as` picks the element it is drawn as (`p` by default; `h2`, `h3`, `h4`, `span`, `div`) by where it sits in the page's outline. A renderer with no elements of its own marks a heading its own way, if at all.

- sokkel-egui: As of fc9d27e, drawn from this spec.
- sokkel-tui, as of f137bfe: built. As proposal c11 reads it: one row in capitals, the tracking not
  drawn.
- sokkel-gpui, as of 07075b4: built.
