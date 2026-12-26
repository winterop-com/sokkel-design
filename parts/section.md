# Section

A titled part of a page, in one of two variants:

- **Boxed**, the default, is a bordered surface with a head that is a bar of its own. Its title
  is set like a table's column heads in the text color. Its line and ground are the same as
  those of a framed table and a card. Its head is as tall as a listing's head row. Thus they fit
  together in every theme.
- **Flat** is a heading over a rule with the content on the page's own ground, for the rare page
  that wants it.

Each variant can have a count or fact beside the title, a description under it, and actions at the
head's end. A tone draws the body as a graph's dot grid or marks the section critical. The
structured spec is [`section.json`](section.json).

Sources: sokkel-ui `packages/core/src/components/Section.tsx` (`Section`, `SectionProps`,
`SectionTone`, `GRAPH`) and `PaneHeader.tsx`, which draws the head (`variant="panel"` in the box,
`plain` with `inset={false}` over a flat section). sokkel-egui:
`crates/core/src/widgets/section.rs` (`Section`).

## Anatomy

| Piece | What it is |
|---|---|
| box | Boxed: the card's ground in a 1px edge, rounded `radius-surface`. It clips its content to its corners |
| head | Boxed: the bar across the box's top, on the section heads' ground over their rule. It is at least `density.panel-head` tall, and is taller if it has a description |
| flat head | Flat: the heading line over a rule on the page's ground, with no inset of its own |
| mark | Tone critical: a warning mark before the title |
| title | An `h2`, cut short on one line. It is `text.head` in the box, in its own case, and `text.section-title` in the flat head. It is the label of the section |
| meta | A count or short fact beside the title, drawn as a page header's count: the body face with tabular figures. If both do not fit, it goes under the title |
| description | A sentence under the title, in the head |
| actions | Controls at the head's end. If they would make the title too narrow, they go under it. If they are wider than the head, they wrap from the end |
| body | Padded `density.panel-pad` in the box unless `flush`. Under a flat head, it is on the page's ground after a section gap. With `fill`, it scrolls inside a box of the height given |

## Options

- `title`, `meta`, `description`, `actions`.
- `variant`: `boxed` (default) or `flat`.
- `tone`: `plain` (default), `graph` or `critical`.
- `headingId`, `flush`, `fill`.

## Sizes

| | Regular | Compact | |
|---|---|---|---|
| Head | at least 36 | at least 32 | `density.panel-head`. Pad `density.panel-pad` (12 / 8) across, with its pieces 8 apart. The title's column has 4 down and up |
| Described head | grows | grows | padded 8 down and up, its pieces set at the top |
| Flat head | at least 36 | at least 32 | `density.panel-head`, no inset, 8 apart |
| Body | pad 12 | pad 8 | `density.panel-pad` all round, in the box unless `flush` |
| Flat gap | 16 | 12 | `density.section-gap`, between the flat head and its content |

These are fixed at both densities: the mark 16, the meta 8 after the title, actions 4 apart, the
critical rule 2. The title keeps 160 (or its own width) before the actions go under it. It keeps 96
before the meta goes under it. The graph's dots are 1 in radius, one every 18 both ways, centered.

## States and tokens

| State | Piece: paint |
|---|---|
| rest | Box: `card`, edge `border-strong`, `radius-surface`. Head: `section-head-ground`, rule `section-head-line`. Flat head: no ground, rule `border`. Title: `section-head-ink`, else `foreground`, in `typeface-heading`, `text.head` in the box and `text.section-title` in the flat head. Meta (body face, tabular figures) and description: `muted-foreground`, `text.help` |
| described | The head is taller, so that it has room for the description |
| toneCritical | Box: a 2 wide `critical` rule across its top, and the rest of its edge does not change. Flat head: its rule `critical`. Mark: `critical` |
| toneGraph | Body: `canvas` with a dot of `panel-dot` every 18. It is rounded `radius-surface` under a flat head |
| fill | The box takes the height given, and its body scrolls |

`text.head` is the compact head, 13 / 20 at 500. It has the table head's tracking and never its case (a table's column heads are `text.column-head`, a step larger). The title keeps
its own case, so a boxed head can have a name such as a job's.

A count beside the title looks the same as a page header's (`parts/page-header`): `text.help` in the body face, tabular figures, `muted-foreground`, 8 after the title. The code face
is for codes.

## Keyboard and words

The part has no keys and no words of its own. The app gives the title, the meta, the description
and the actions, which follow their context.

## Renderer-specific

- **sokkel-ui:** a `section` labelled by its heading (`aria-labelledby`, `headingId`). The box clips
  its content (`overflow-hidden`). The head's pieces wrap by flex basis. `className` and
  `bodyClassName` lay it out in its container. `Surface` is in the same module. It is the bordered
  surface with no heading, for content that is a surface under a flat heading.
- **sokkel-egui:** `Section::new(title)` in `crates/core/src/widgets/section.rs`, with `flat`,
  `meta`, `description`, `actions`, `flush`, `fill` and `tone` (`SectionTone::Graph` or
  `Critical`), padded `density.panel-pad`. The head's actions are measured on the frame before.
  If their size changes, the frame is drawn again.

## Where sokkel-egui differs today

As of e1a3559, built. It has boxed and flat. The head is at panel-head on its ground with its rule,
with the title and the meta 8 after it. The head is taller if it has a description. The actions are
at the end, 4 apart, and the body is padded panel-pad or flush. The tones are critical (its mark and
the 2 critical rule) and graph (the dot grid on canvas).

It has fill. The head's actions go under the title if the title would keep less than 160, and its
meta goes under the title below 96.

The section is an AccessKit region, boxed and flat. It is labelled by its heading: labelled_by the
title, a heading at level 2, with the section's controls inside the region. Section::heading_id
names the heading's id, as headingId does. Without it, the heading has an id of its own.

It was compared side by side with sokkel-ui's specimens (to e1a3559, its PR 133). Storybook's
Patterns/Sections/Critical is the web's story of that path at 912 wide, in light and dark. It is
beside the published story at 960 by 640 in each scheme. These match, and nothing in the section
moved:

- the head (36, the mark 13 in, the title 37, the meta 8 after it, Retry 28 tall 13 from the
  end)
- the critical rule
- the body's padding of 12
- the dot grid
- the 16 between boxes.

A description-list row with a code value is 21 tall on the web and 20 in egui. That difference is
the description list's, not the section's.

## Where sokkel-tui differs today

Built as of 64f4b19, with `fill`. A critical section's top line is the heavy rule
(`rule-heavy`), and the graph tone's dot grid is `grid-dot` (`glyphs.json`).
