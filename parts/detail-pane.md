# Detail pane

The detail of one thing in a side panel's tab. The thing is, for example, the run, the file or the event
that is selected in the page beside it. It draws titled sections, one under the other. Each section has an
optional sentence, then its facts as terms beside their values. After the facts comes any other content
(a preview, the steps of a run, a change). The thing's verbs follow on a line at the end.

Every section takes the panel's width, with a rule under it. The terms of each section line up in one
column. The structured spec is [`detail-pane.json`](detail-pane.json).

Sources: sokkel-ui `packages/core/src/components/DetailPane.tsx` (`DetailPane`, `DetailPaneProps`,
`DetailPaneSection`), `SidePanel.tsx` (`PanelSection`), `DescriptionList.tsx` and `GroupLabel.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| section | Padded 16 by 12, its pieces 8 apart, a 1px `border` rule under it, none under the last |
| heading | An `h3`: `text.xs` at 450, uppercase, tracked wide, in `muted-foreground`. Every group uses this small heading |
| heading row | With the section's actions: at least 28 tall, the actions at its end, 4 apart |
| summary | A sentence over the facts, `text.sm` |
| facts | Terms (`text.xs`, `muted-foreground`) beside values (`text.sm`), 12 between, the pairs 8 apart. A missing value is a dash in `muted-foreground`: [`description-list`](description-list.md) side by side |
| content | The app's own: a preview, a run's steps, a change |
| actions | The thing's verbs on a line that wraps, padded 16 by 12, 8 apart |

## Options

`sections` (`{ id, title, summary?, facts?, content?, actions? }`), `actions`, `termWidth` (`auto`
by default: the longest term, at most 40 percent of the section, or a CSS length).

## States and tokens

Only rest: the sections, then the verbs. The pane is on the side panel's `sidebar` ground.

## Keyboard

None of its own. The controls in its content and its verbs keep their own keys.

## Words

None: every word is the app's (the titles, the terms and values, the verbs).

## Where sokkel-egui differs today

As of 89cbb0d, built: `DetailPane` and `DetailSection`. The sections are drawn as panel sections with
their actions. The facts are a side-by-side description list, with a term column for each section (its
longest term at most 40 percent, or a set width). Then come the app's content and the verbs. There is no
rule under the last section unless the verbs follow it, as the web's last-child rule draws it.

## Where sokkel-tui differs today

As of f137bfe, built: Section actions, wide facts and termWidth are on the detail-pane paints (c14). The
pane has no ground of its own, so it is on the side panel's or a dialog's (c8). code and numeric change
nothing in a cell.
