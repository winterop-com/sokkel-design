# Sub nav

The second column beside the rail: what the app's section holds, such as a tree of folders, a
section's pages or a month to pick a day from. It stands on the rail's ground with a strong rule at
its end, holds a title (a group label) or a search at its top with actions beside them, and scrolls
its content under them. Its end edge resizes it. Where the app holds whether it is open, a drag well
past its narrowest, or a further step from the keyboard, folds it away, as an editor folds its
sidebar, and the app's toggle brings it back at its last width. The structured spec is
[`sub-nav.json`](sub-nav.json).

Sources: sokkel-ui `packages/core/src/components/SubNav.tsx` (`SubNav`, `SubNavProps`,
`SubNavWords`/`SUB_NAV_WORDS`), `ResizeHandle.tsx` (the edge, its fold and its closed form),
`hooks/use-drag-size.ts` (the drag and its fold), `hooks/use-panel-size.ts` (the held width),
`GroupLabel.tsx` (the title). sokkel-egui: `crates/core/src/widgets/panes.rs` (`SubNav`).

## Anatomy

| Piece | What it is |
|---|---|
| column | The column down its container's height: `sidebar` ground, a 1px `border-strong` rule at its end, 8 in across and 12 down, its top row and content 12 apart, the content scrolling under the top row. Named by its `title`, or `label` where it has none. Below its `from` breakpoint it is not drawn |
| top | Drawn with a `title`, a `search` or `actions`: the title or the search taking the room, the actions at its end; 4 in across, 4 apart |
| title | A `parts/group-label` (an `h2`), 4 in inside the top row |
| actions | Controls at the top row's end, such as a button that adds a page, 2 apart |
| content | What the section holds, scrolled under the top row |
| edge | `ResizeHandle` along the end: an 8 wide hit area straddling the rule, a 2 wide `primary` line while hovered, focused or dragged. With `onOpenChange`, a drag well past the narrowest previews the fold and a release folds the column |
| closed edge | While folded, the edge stays a keyboard stop at the column's place, named `words.show`; Enter, Space or ArrowRight open the column. The pointer passes through it, so a rail's edge beside it still drags, and the app's toggle is the pointer's way back |
| announcement | A polite live region, unseen: `words.folded` when the edge folds the column, `words.unfolded` when the closed edge opens it. A change the app makes, as from its toggle, is said by the toggle |

## Options

- `title`, `search`, `actions`, `children`, and `label` (its name where it has no title).
- `from`: the breakpoint it is drawn from, `always`, `md`, `lg` (the default) or `xl`.
- `size` with `onSizeChange`, else the column holds its own from `defaultSize` (240), between
  `minSize` 192 and `maxSize` 400. `resizable={false}` keeps it fixed, and takes its fold away.
- `open` with `onOpenChange`, or `defaultOpen` (`true`). Folded, the column eases to no width, its
  content kept as it was (a tree's open levels, its scroll) but taking no focus, and it opens at its
  last width.

## Drag to close

The fold is opt-in: the edge folds the column only where the app hears `onOpenChange`. The column
has no toggle of its own, so a column folded by an app that does not hear it would have no way back
for a pointer; this is the rail's rule, whose collapse control is drawn only with
`onCollapsedChange`, and the library's naming for a part a person can close (`open`, `defaultOpen`,
`onOpenChange`), as `Dock` and `ShellPanel` take it. The app's toggle is usually a press in a ribbon
([rail](rail.md)'s `ribbon`) or a button in the top bar, and it opens the column at its last width.

- **Threshold.** Dragged narrower, the column stops at `minSize` as before. Once the width under the
  pointer falls below `foldBelow`, half of `minSize` (96 at the default 192), the drag previews the
  fold; back above it, the preview ends. Half the narrowest is VS Code's rule for snapping a view
  closed in its split views, the distance an editor's reader already has in hand: 96 past the
  narrowest stop is far beyond a slip at the minimum and reached in one stroke, and at that point
  more than half the narrowest column would be gone.
- **Preview.** While folding, the column stays at `minSize` and fades to 0.4 (the library's fade for
  a thing on its way out, as a dragged tile's), the edge's line still drawn under the pointer.
- **Release.** Released while folding, the column folds: `onOpenChange(false)`, the width put back
  to where the drag started, so the toggle opens it as it was before the drag, and `words.folded`
  said.
- **Keyboard.** On the edge, the arrows step 16, Home and End go to the narrowest and the widest, and
  Enter puts back `defaultSize`. At the narrowest, ArrowLeft folds the column, one step past it: focus
  stays on the edge, now the closed edge, and `words.folded` is said. A held key's repeats stop at
  the narrowest, so holding ArrowLeft to reach it never folds; a new press does. On the closed edge,
  Enter, Space or ArrowRight open the column again and `words.unfolded` is said.
- **Motion.** The width eases over `motion-base` as the column folds and opens, and the fade eases
  the same; with reduced motion both happen at once.

## Sizes

| | Value | |
|---|---|---|
| Column | 240 (192 to 400) | `defaultSize`, `minSize`, `maxSize`; pad 8 across and 12 down, gap 12 |
| Top row | | pad 4 across, gap 4 |
| Title | | 4 in inside the top row; `parts/group-label`'s text |
| Actions | | 2 apart |
| Edge | 8 | the hit area, the line in it 2 wide; it moves 16 a press |
| Fold | 96 | `foldBelow`, half of `minSize` |

## States and tokens

| State | Piece: paint |
|---|---|
| rest | column: ground `sidebar`, ink `sidebar-foreground`, its end rule `border-strong`. edge: line `primary` at 0 |
| hover | edge: line at 1 |
| focus (keyboard) | edge or closed edge: line at 1 |
| dragging | edge: line at 1; the width follows the pointer |
| folding | column: at 0.4, at `minSize`; a release folds it |
| closed | column: no width, inert; the closed edge a keyboard stop |

## Keyboard

- Tab reaches the column's own controls, then the edge; while folded, the closed edge alone.
- On the edge, ArrowLeft and ArrowRight move it 16 a press, Home and End go to the narrowest and the
  widest, and Enter, or a double click, puts back `defaultSize`.
- At the narrowest, with `onOpenChange`, ArrowLeft folds the column (a new press, not a held key's
  repeat).
- On the closed edge, Enter, Space or ArrowRight open the column at its last width.

## Words

`SUB_NAV_WORDS`: `resize` "Resize the column" (the edge), `show` "Show the column" (the closed
edge), `folded` "Column hidden" and `unfolded` "Column shown" (said as the edge folds and opens the
column). The app gives the title, the label and the content.

## Renderer-specific

- **sokkel-ui:** the column is an `aside` in a box whose width eases; the aside keeps its width
  inside it, so the content does not reflow as it folds, and folded the box is inert. The drag
  follows the pointer on the document; while folding it sets `data-folding` on the box, which fades
  the aside. The edge is a separator with its value while the column is open; folded it has no
  value and takes no pointer. Below `from` the column and its edge are not drawn.
- **sokkel-egui:** `SubNav::new(id, &mut width).show(ui, top, body)`; the app holds the width, and
  the top row is a closure in place of `title`, `search` and `actions`.

## Where sokkel-ui differs today

- **Open and its fold:** as of ff3cd6f, `SubNav` has no `open`; a drag past `minSize` stops there,
  and ArrowLeft at the narrowest does nothing.

## Where sokkel-egui differs today

As of ec8e76b, partial. `SubNav` draws the column on `sidebar` with its `border-strong` rule at the
end, 8 across and 12 down, a top row and the content 12 apart, the content scrolling; the edge is an
8 wide hit area whose drag sets the width between 192 and 400, said as a slider named Resize the
column.

- **Open and its fold:** not built; `SubNav` has no `open`, and a drag past 192 stops there.
- **The edge:** it draws no line (the cursor alone changes), takes no keyboard focus, and has no
  reset.
- **Title, actions and from:** the top row is the app's closure, with no title or actions of the
  column's own and no name for a screen reader; the column is drawn at every width.

## Where sokkel-tui differs today

As of f668d06, missing: there is no sub navigation column, and a screen draws its own list beside
the rail.
