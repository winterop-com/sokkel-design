# Page header

The head of a page. It has a title (the name, else the code) with a count beside it. Under the title
are the code, a description and a line of facts. A back button and a picture can be before the
title. The page's actions are at the end of the row, with the primary one last.

The actions stay on the title's row while there is room, and wrap under it when there is not.
Actions given as items fold into More instead, so the title keeps its width and the row stays one
line. The header lays out by its own box, never by the width of the window. In the frame, it never
draws a trail of its own (principle 8). The structured spec is
[`page-header.json`](page-header.json).

Sources: sokkel-ui `packages/core/src/components/PageHeader.tsx` (`PageHeader`, `PageHeaderProps`,
`PageHeaderWords`/`PAGE_HEADER_WORDS`), `Toolbar.tsx` (the items, More and the primary),
`IconButton.tsx` (the back button), `ItemHeading.tsx` (`identityOf`: the name, else the code),
`Link.tsx` (the crumbs) and `shell-context.ts` (`useShellTrail`, `ShellTrailAsk`). sokkel-egui:
`crates/core/src/widgets/page.rs` (`PageHeader`).

## Anatomy

| Piece | What it is |
|---|---|
| header | A row that wraps: the title block at its start, and the actions at its end, level with the foot of the block. Its own box decides how it lays out |
| title block | One line under another: the trail, the title with its count, the code, the description, the meta. Beside a back button or an aside, it is a grid, so every line starts where the title starts |
| back | With `onBack`: a ghost icon button with a back chevron, level with the title |
| aside | A picture (an avatar, a project's mark, artwork) before the title block. It is centered on the block, beside all its lines, and is after the back button |
| trail | The places above the page, small, over the title. A chevron is after each crumb (the last too). It is named "Where you are". It is drawn only outside a `Shell`, or inside one with `trailInTop={false}` |
| title | The page's `h1`, in the heading face: its name, else its code. It wraps. With a code as the title, or with `singleLine`, it stays on one line and is cut short, and shows all of it on hover |
| count | A short count on the title's baseline, 8 after it, in the body face with tabular figures. The count of a section looks the same |
| code | The addressable code under the title, in the code face, cut short. It is not drawn when it is the title |
| description | A sentence under the title, at most a reading measure (65ch) wide |
| meta | A line of small facts, which wraps |
| actions | `lead`, then `items`, More and `primary`, then `actions`. They stay beside the title while there is room. Without room, they wrap under it, then onto lines of their own |
| lead | A part that is not a verb, such as a status chip, at the start of the actions. It never folds |
| items | Outline buttons that move into More, from the last, as the header becomes narrower. The room is measured on the header itself |
| primary | The primary action as an item. It is filled and never folds, and its related ways are under a chevron |
| more | The icon button that holds the folded items |

## Options

- `title`, `code`, `count`, `description`, `meta`, `aside`.
- `actions` (the primary last), `lead`, `items` with `primary` and `wordsOnly`, and `actionsFill`
  (set by `items`). With `actionsFill`, the actions take the room that the title leaves, not their
  own width.
- `trail` (`{ label, href?, code? }`) and `trailInTop` (default true). Inside a `Shell`, the header
  gives the trail to the top bar (`useShellTrail`, which ends at the place above) and draws none
  here. Thus a page in the frame never draws a second trail. With `trailInTop={false}`, it draws the
  trail here inside a `Shell` too. Outside a `Shell`, the trail is always drawn here.
- `onBack`, `singleLine`, `words`.
- Context made explicit (rule 2): `inShell`, the `Shell` around the header (`ShellTrailAsk`). It is
  what sends the trail to the top bar.

## Sizes

Only the back button changes with the density. Its square is `density.control-sm`.

| | Value |
|---|---|
| Header | 16 across between the title block and the actions, and 12 down when they wrap under it |
| Title row | the title in `text.page-title`, its count 8 after it on the baseline |
| Back | `density.control-sm` square (28 / 24), icon 16, `radius-control` capped at 12. It is a square touch target below 768. It is 8 before the block's lines |
| Aside | 12 before the block's lines (and after the back button) |
| Trail | `text.help`, crumbs and chevrons 4 apart, each chevron 12 |
| Lines | the code right under the title, the description 4 down, and the meta 6 down. The facts of the meta are 12 apart, and 4 between lines |
| Actions | 8 apart |

How the row shares its width, by the header's own box:
- Actions that fill (`items`, `primary`, `actionsFill`): from 512 of the header's box, the row stays
  one line. The title takes its own width, up to 60 percent of the row. The actions take the rest,
  at least 128 (More and the primary), and fold what does not fit. Below 512, they wrap under the
  title.
- A title with a description or meta asks for 256 before the actions wrap under it.
- A title alone takes its own width below 512, so a short title keeps its actions beside it on a
  phone. From 512, it takes the room that the actions leave, at least 128. It wraps there and does
  not push the actions under it.

## States and tokens

| State | Piece: paint |
|---|---|
| rest | title: `page-title-ink`, else `foreground`, in `text.page-title` and `typeface-heading`. count (body face, tabular figures), code (code face), meta: `muted-foreground`, `text.help`. description: `muted-foreground`, `text.body`. crumb: `muted-foreground`. chevron: `faint`. back: `muted-foreground`, `radius-control` |
| hover | crumb link: `foreground`. back: ground `hover`, ink `foreground` |
| focus (keyboard) | back: a 2px `ring` outline 2 off. A crumb's link: the browser's outline in `ring/50` |
| wrapped | the actions under the title, 12 down |
| folded | the items that the row cannot hold are in More, from the last |
| codeTitle | the title in the code face, on one line, cut short |
| trailInTop | inside a `Shell`, unless `trailInTop` is false: the trail is in the top bar, and none is here |

The actions, More and the primary are buttons (`parts/button`). The items are outline buttons, More
is an outline icon button, and the primary is filled.

## Keyboard

- Tab reaches the back button, each crumb that is a link, then the actions in their order. That
  order is the controls of the lead, the items in the row, More, the primary, the actions.
- Enter or Space on the back button calls `onBack`. The keys of More's menu are the menu's.

## Words

`PAGE_HEADER_WORDS`: `back` "Back", `trail` "Where you are", `more` "More" (the button that holds
the folded items), `moreWays` "More ways" (an item's chevron). The app gives the title, the code,
the count, the description, the meta, every crumb and every action. Actions follow their context: on
Jobs the button is "New", not "New job". The face of an item may be shorter than the label that
names it.

## Renderer-specific

- **sokkel-ui:** the header is a size container (`@container/page-header`, `@lg` = 512). `Toolbar` measures the widths of the items on the header and folds them.
  - More is Base UI's menu. The title is the page's `h1`, so `Shell`'s `routeKey` moves focus to it. Crumbs are `Link`.
  - Inside a `Shell`, unless `trailInTop` is false, the header calls `useShellTrail(trail, { ends: 'ancestor' })`.
  - A title or code that is cut short has all of its text in its `title` attribute.
- **sokkel-egui:** `PageHeader::show(ui, actions)` lays the actions out right to left from the row's
  end, so the app adds the primary first. The header lays out by the available rect. In a `Shell`,
  the top bar is drawn before the page. Thus the trail that the header states (`in_shell`) reaches
  the bar from the frame before. When the trail changes, the frame is drawn again, so no frame shows
  the old trail (proposal f4).

## Where sokkel-egui differs today

As of 8aa9603, built. The title is in text.page-title, with the count on its baseline. The code is
right under it, or is the title when there is no name. The description is 4 down at 65ch. There are
chips and meta, a MetaLine, and back.

The title and the description can be edited in place. The actions wrap 12 under. The aside, the
lead, actions_fill and single_line are drawn. Items fold into More from the last, with primary and
words_only.

The trail is over the title, or stated for the shell's top bar (trail_in_top, in_shell; proposal
f4). The words trail, more and moreWays are there. The chips and the meta are 6 under and wrap 4
apart. The back button is control-sm square, or a square touch target on a phone. Nothing differs.

## Where sokkel-tui differs today

Built as of 64f4b19, with the lead, the aside, `wordsOnly` and `singleLine`.
