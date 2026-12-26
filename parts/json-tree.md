# JSON tree

A JSON value as a tree that folds, in the code face. Each list or object is a line with a
disclosure, its key and its opening bracket. The tree is open to a depth and folded below it. A
folded list or object shows how many entries it has. Its entries are one under the other behind a
guide line.

Strings, numbers, booleans and null each have the ink of their type. An open list or object draws
its first entries up to a limit. A step under them draws as many more, so a long response opens at
once. The structured spec is [`json-tree.json`](json-tree.json).

Sources: sokkel-ui `packages/core/src/components/JsonTree.tsx` (`JsonTree`, `JsonTreeProps`,
`JSON_TREE_WORDS`, `JSON_TREE_MESSAGES`). Stories: Patterns/Data (JSON tree, Long JSON), and a run's
Outputs in a side panel (`src/stories/fixtures/runPanel.tsx`).

## Anatomy

| Piece | What it is |
|---|---|
| tree | `font-mono text-xs leading-5`: `text.xs` in the code face, lines 20 tall |
| node | A native button with `aria-expanded`: the disclosure, the key and the opening bracket. When folded, it also has the count and the closing bracket. `radius-sm` |
| disclosure | A 14 chevron in `muted-foreground`, turned 90 degrees while open |
| key | The entry's name and `: ` in `foreground`. List entries have none |
| bracket | `{ }` or `[ ]` in `muted-foreground` |
| count | Folded only, in `muted-foreground`, 4 in from each bracket: `words.keys` for an object, `words.items` for a list (`[ 3 items ]`). The number is grouped as the locale groups it (`1,200 items`), as sokkel-ui's `JsonTree` writes it (sokkel-egui's proposal f60) |
| entries | 7 in to a 1px `border` guide line, then 4 more |
| leaf | 16 in: its key, then the value |
| string, number, boolean, null | `kind-green-ink` in quotes (it can break at any character), `kind-blue-ink` in tabular figures, `kind-violet-ink`, `muted-foreground` |
| close | The closing bracket on its own line, 16 in from the node's start |
| step | `words.more`, 16 in from the entries' start, in `primary-ink`, underlined on hover |

## Options

`value`, `open` (2: the levels that are open at the start), `limit` (100: the entries drawn before
the step, at least 1), `words`.

## States and tokens

| State | Paint |
|---|---|
| rest | A folded node, a leaf |
| open | The disclosure is turned down and the entries are behind the guide. The step shows while more entries remain, and the closing bracket is on its own line |
| hover | A node: `hover` ground. The step: underlined |
| focus (keyboard) | A node or the step: a `focus-ring-width` ring in `ring` on its own edge, no offset |

## Keyboard

- Tab reaches each node and each step.
- Enter or Space on a node folds or unfolds it. On a step, it draws the next entries, up to the limit.

## Words

`keys` {count} key / {count} keys (`jsonTree.keys`), the folded object's count. `more` Show {count}
more (`jsonTree.more`), where `count` is the number that a press adds. That is the limit, or the rest
if fewer remain.

## In cells

Each node or leaf is one row, and a long string wraps at any character. The tree keeps a column at
its start for a top node's focus bar. A node is the disclosure (`chevron-right` folded,
`chevron-down` open, in `muted-foreground`), a blank column, the key, then the bracket. When folded,
the count is 1 column in from each bracket.

An open node's entries are 2 columns in. The guide (the box glyphs' `down` in `border`) is under the
disclosure, then there is a blank column, then the entries. A leaf, the closing bracket and the step
are 2 columns further in, where a node's key starts.

Keyboard focus is `focus-ring-start` and `focus-ring-end` in `ring` beside a node or the step.
Density changes nothing.

## Where the other renderers differ today

- sokkel-egui, as of d501ba6: built. The tree is in the code face on 20 tall lines and folds under a
  14 chevron.
  - The key is 16 in, level with a leaf's. The counts when folded are 4 in from each bracket and
    grouped (1,200).
  - It has the guide line, and scalars have the ink of their type (strings break at any character).
    It has open, and limit with the step.
  - Each node and the step is a Tab stop that Enter or Space presses. While it has the keyboard's
    focus, it has a ring on its own edge. A node has a `hover` wash under the pointer, and the step
    is underlined in `primary-ink`. The step's name says that it is a button.
  - Words come from the catalog (`jsonTree.*`) unless given (`JsonTreeWords`).
- sokkel-tui, as of f137bfe: built. It follows its cells note.

## Where sokkel-gpui differs today

As of e224d77: built.

- A long string wraps at its words, not at any character.
