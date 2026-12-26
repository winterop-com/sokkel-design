# Unfoldable

A heading that opens what is under it. The whole heading row is the control: the chevron turns, and a screen reader reads from the row whether it is open. Under the pointer, the row has a wash as a menu row does.

While it is shut, a line under the heading can tell in short what is folded away. Facts can be at the row's end. A row with nothing to unfold is static, and is aligned with the rest. While it is forced, it stays open, as a filter needs while the user types in it. The structured spec is [`unfoldable.json`](unfoldable.json).

Sources: sokkel-ui `packages/core/src/components/Unfoldable.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| unfoldable | The column: the row, then the summary while shut or the content while open, 8 apart. |
| row | The heading row. While it unfolds, all of it is the control (a button): the chevron, then the heading. It is padded 4 all round and reaches 4 past the column on each side, so its words are aligned with the text around it. |
| chevron | A chevron that points at the heading, and turns down while open; 14 square, in muted-foreground. While forced, it is turned down in faint. A static row keeps its room empty. |
| heading | The heading, text.sm at 450, cut to one line. |
| aside | Facts at the row's end, outside the button's name, such as a count: text.xs in muted-foreground, 8 apart. |
| summary | While shut, a line under the heading that tells in short what the folded part has. It is text.xs in muted-foreground, under the heading's start (layout.indent), 6 up into the column's gap. It is one line unless wrapSummary. |
| content | While open, what the part has, under the heading's start (layout.indent). |

## Options

- `heading`: What the row shows.
- `aside`: Facts at the row's end, outside the button's name, such as a count.
- `summary`: A line under the heading while it is shut, such as what the folded part has in short.
- `open`: Whether it is open, when the app keeps this state with onOpenChange. When open is not given, the part keeps the state.
- `defaultOpen` (`false` by default): Whether it is open at the start.
- `onOpenChange`: Called with the open state that the reader asked for.
- `forced` (`false` by default): Keeps it open whatever the reader chose, as a filter does while the user types in it. During this, the row is static, with its chevron turned down in faint. When forced ends, the reader's own choice returns.
- `wrapSummary` (`false` by default): Lets a long summary wrap onto more lines. Without it, the summary is cut to one line.
- `children`: What opens under the heading. Without it, the row is static, with no chevron and no button. Its heading is where an unfoldable row's heading is, so a list of mixed rows is aligned.

## Sizes

- unfoldable: gap `8`
- row: padX `4`, padY `4`, gap `8`, radius `radius-md`, phoneMinHeight `spacing-finger`. A finger tall below md while it unfolds.
- chevron: height `14`, width `14`
- aside: gap `8`
- layout.indent: `22`. The summary's and the content's start: the chevron's 14 and the row's 8, so they are aligned with the heading.

## States and tokens

- rest: Shut: the chevron points at the heading, and the summary is under it.
- hover: The pointer is over a row that unfolds.
- focus: Keyboard focus on the row: the focus ring inside its edge.
- open: Open: the chevron is turned down, the content is under the heading, and there is no summary.
- forced: Held open: the row is static, with its chevron turned down in faint.
- row at rest: radius `radius-md`, text `text.sm`, weight `450`.
- row at hover: ground `hover`.
- row at focus: ring `{"color": "ring", "width": "focus-ring-width", "inset": "all"}`: drawn inside the row's edge, flush with it (`ring-focus ring-inset`, a box-shadow); `focus-ring-offset` is not used.
- chevron at rest: ink `muted-foreground`.
- chevron at forced: ink `faint`.
- aside at rest: ink `muted-foreground`, text `text.xs`.
- summary at rest: ink `muted-foreground`, text `text.xs`.

## Keyboard

- Tab (it unfolds and is not forced): Reaches the row.
- Enter, Space (the row has focus): Opens or shuts what is under the heading.

## Words

None: every word is the app's.

## Where each renderer stands

- sokkel-egui: As of fc9d27e: Its heading starts at 26 and its content at 22 (the row does not reach 4 past the column). It has no summary or wrapSummary, controlled open, static row or phoneMinHeight. The ink is foreground, not the ink of what it is on. The forced state, the chevron, hover and the 30 height match.
- sokkel-tui, as of f137bfe: built. It follows proposal c11: the row's pad columns hold the focus ring,
  and the content is the app's.
- sokkel-gpui, as of e224d77: built.
