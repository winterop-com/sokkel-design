# Sub nav

The second column beside the rail. It shows what the app's section has, such as a tree of folders, a
section's pages or a month to pick a day from. It is on the rail's ground, with a strong rule at its
end. At its top is a title (a group label) or a search, with actions beside them. Its content
scrolls under them.

Its end edge resizes it. The edge can also fold it away, as an editor folds its sidebar, where the
app keeps whether the column is open. A drag well past its narrowest folds it, and so does one more
step from the keyboard. The app's toggle brings it back at its last width. The structured spec is
[`sub-nav.json`](sub-nav.json).

Sources: sokkel-ui `packages/core/src/components/SubNav.tsx` (`SubNav`, `SubNavProps`,
`SubNavWords`/`SUB_NAV_WORDS`), `ResizeHandle.tsx` (the edge, its fold and its closed form),
`hooks/use-drag-size.ts` (the drag and its fold), `hooks/use-panel-size.ts` (the held width),
`GroupLabel.tsx` (the title). sokkel-egui: `crates/core/src/widgets/panes.rs` (`SubNav`).

## Anatomy

| Piece | What it is |
|---|---|
| column | The column down its container's height, on `sidebar` ground with a 1px `border-strong` rule at its end. It is 8 in across and 12 down. Its top row and content are 12 apart, and the content scrolls under the top row. It is named by its `title`, or by `label` where it has none. Below its `from` breakpoint it is not drawn |
| top | Drawn with a `title`, a `search` or `actions`. The title or the search takes the room, and the actions are at its end; 4 in across, 4 apart |
| title | A `parts/group-label` (an `h2`), 4 in inside the top row |
| actions | Controls at the top row's end, such as a button that adds a page, 2 apart |
| content | What the section has, scrolled under the top row |
| edge | `ResizeHandle` along the end: an 8 wide hit area across the rule. It has a 2 wide `primary` line while the pointer is over it, or while it is focused or dragged. With `onOpenChange`, a drag well past the narrowest previews the fold, and a release folds the column |
| closed edge | While the column is folded, the edge is still a keyboard stop at the column's place, named `words.show`. Enter, Space or ArrowRight opens the column. The pointer passes through it, so a rail's edge beside it can still be dragged. The pointer's way back is the app's toggle |
| announcement | A polite live region that is not seen. It gives `words.folded` when the edge folds the column, and `words.unfolded` when the closed edge opens it. When the app makes the change, as from its toggle, the toggle announces it |

## Options

- `title`, `search`, `actions`, `children`, and `label` (its name where it has no title).
- `from`: the breakpoint from which it is drawn: `always`, `md`, `lg` (the default) or `xl`.
- `size` with `onSizeChange`, else the column keeps its own size from `defaultSize` (240). The size
  is between `minSize` 192 and `maxSize` 400. `resizable={false}` keeps it fixed, and removes its
  fold.
- `open` with `onOpenChange`, or `defaultOpen` (`true`). When folded, the column eases to no width.
  Its content stays as it was (a tree's open levels, its scroll) but takes no focus. The column
  opens at its last width.

## Drag to close

The fold is optional: the edge folds the column only where the app gives `onOpenChange`. The column
has no toggle of its own. If an app did not give `onOpenChange`, a folded column would have no way
back for a pointer. This is also the rail's rule, whose collapse control is drawn only with
`onCollapsedChange`.

The names are the library's for a part that a person can close (`open`, `defaultOpen`,
`onOpenChange`), as `Dock` and `ShellPanel` take them. The app's toggle is usually a press in a
ribbon ([rail](rail.md)'s `ribbon`) or a button in the top bar. It opens the column at its last
width.

- **Threshold.** When dragged narrower, the column stops at `minSize` as before.
  - When the width under the pointer falls below `foldBelow`, half of `minSize` (96 at the default
    192), the drag previews the fold. When it is above `foldBelow` again, the preview ends.
  - Half the narrowest is VS Code's rule for snapping a view closed in its split views. Thus a
    reader who uses an editor already knows this distance.
  - The 96 past the narrowest stop is far more than a slip at the minimum, but one stroke reaches
    it. At that point, more than half the narrowest column would be gone.
- **Preview.** While it folds, the column stays at `minSize` and fades to 0.4. This is the library's
  fade for a thing on its way out, such as a dragged tile. The edge's line is still drawn under the
  pointer.
- **Release.** If the drag is released while it folds, the column folds: `onOpenChange(false)`. The
  width goes back to where the drag started, so the toggle opens the column as it was before the
  drag. A screen reader reads `words.folded`.
- **Keyboard.** On the edge, the arrows step 16, Home and End go to the narrowest and the widest,
  and Enter puts back `defaultSize`. At the narrowest, ArrowLeft folds the column, one step past it.
  The focus stays on the edge, which is now the closed edge, and a screen reader reads
  `words.folded`. The repeats of a held key stop at the narrowest. Thus ArrowLeft held to reach it
  never folds the column, but a new press does. On the closed edge, Enter, Space or ArrowRight opens
  the column again, and a screen reader reads `words.unfolded`.
- **Motion.** The width eases over `motion-base` when the column folds and opens, and the fade eases
  in the same way. With reduced motion, both occur at once.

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
| closed | column: no width, inert; the closed edge is a keyboard stop |

## Keyboard

- Tab reaches the column's own controls, then the edge; while folded, only the closed edge.
- On the edge, ArrowLeft and ArrowRight move it 16 a press, and Home and End go to the narrowest and
  the widest. Enter, or a double click, puts back `defaultSize`.
- At the narrowest, with `onOpenChange`, ArrowLeft folds the column (a new press, not a held key's
  repeat).
- On the closed edge, Enter, Space or ArrowRight opens the column at its last width.

## Words

`SUB_NAV_WORDS`: `resize` "Resize the column" (the edge), `show` "Show the column" (the closed
edge), `folded` "Column hidden" and `unfolded` "Column shown" (a screen reader reads these when the
edge folds and opens the column). The app gives the title, the label and the content.

## Renderer-specific

- **sokkel-ui:** The column is an `aside` in a box whose width eases. The aside keeps its width
  inside the box, so the content does not reflow while it folds. When folded, the box is inert. The
  drag follows the pointer on the document. While folding, the drag sets `data-folding` on the box,
  which fades the aside.

  The edge is a separator with its value while the column is open. When folded, it is a button without a
  value, and it takes no pointer. Below `from`, the column and its edge are not drawn.
- **sokkel-egui:** `SubNav::new(id, &mut width).show(ui, top, body)`. The app keeps the width, and
  the top row is a closure in place of `title`, `search` and `actions`.

## Where sokkel-egui differs today

Built as of ed5558c: the title, actions and `from`, the edge with its line, keys and reset, and
`open` with its fold. See `renderers` in [`sub-nav.json`](sub-nav.json).

## Where sokkel-tui differs today

Built as of ce4d82d: read in cells as its proposal c126 gives. See `renderers` in
[`sub-nav.json`](sub-nav.json).

## Where sokkel-gpui differs today

As of e224d77: built.
