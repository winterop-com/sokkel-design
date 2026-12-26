# Group label

The small heading over a group of entries. It heads a rail's group, a panel's section, a palette's kind, or a table's run of rows. All of them have one look: in capitals, a little tracked, in the muted ink (`muted-foreground`). Thus a theme or a change reaches every group at once. The structured spec is [`group-label.json`](group-label.json).

Sources: sokkel-ui `packages/core/src/components/GroupLabel.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| label | The words of the heading, in capitals, tracked wide, at text.xs and 450, in muted-foreground. |

## Options

- `children`: The words of the heading.

## States and tokens

- rest: The heading is drawn.
- label at rest: ink `muted-foreground`, text `text.xs`, weight `450`.

## Keyboard

It has no keys of its own.

## Words

None. The app gives every word.

## Where each renderer stands

- sokkel-ui only: `as` selects the element that it is drawn as (`p` by default; `h2`, `h3`, `h4`, `span`, `div`). The app selects it by the place of the heading in the outline of the page. A renderer that has no elements of its own marks a heading in its own way, or does not mark it.

- sokkel-egui: As of fc9d27e, drawn from this spec.
- sokkel-tui, as of f137bfe: built. It follows proposal c11: one row in capitals, and the tracking
  is not drawn.
- sokkel-gpui, as of e224d77: built.
