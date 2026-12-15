# Chapter badge

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

Where a long video stands among its chapters, at the picture's upper right: the chapter's number over
how many there are (3 / 10, the number strong and the count muted), its title letter-spaced in
capitals in the accent's ink, and under them a bar of one short segment per chapter, those played
light, the one playing in the accent and those to come dim, on a dark translucent ground. The
structured spec is [`chapter-badge.json`](chapter-badge.json).

Sources: sokkel-ui `packages/presentation/src/ChapterBadge.tsx`, `ChapterBadge.shared.ts` and
`LowerThird.shared.ts` (the tones), and `packages/core/src/lib/chapters.ts` (`chapterIndex`).

## Anatomy

| Piece | What it is |
|---|---|
| container | In the player's overlay at the picture's upper end corner, inset 8 (12 from an `lg` player, 24 from `4xl`), at most half the player from `lg`; `terminal/80` with a blur behind, `radius-surface`, the pop elevation. |
| count | The number at 600 in `terminal-foreground`, then the slash and the count in `terminal-muted`, tabular, on one line. |
| title | After the count on its baseline: letter-spaced as the eyebrow role (0.18em), in capitals, at 500, in the tone's ink, cut with an ellipsis. Left out of the drawing on a player narrower than `lg`, so the badge keeps to its corner beside a lower third; a screen reader still hears it. |
| segments | One per chapter, 4 tall, `radius-mini`, the same short width each (by size), narrowing together, never below 2: played `terminal-foreground`, playing the tone's mark, to come `terminal-foreground` at 25%. |

## Options

- `chapters` (title and start, as chapter-list takes them): the chapter playing is the last started
  by the player's playhead, or by `position`.
- `index` (from 0), `count` and `title`: the chapter given by the app, with no player.
- `tone` as lower-third's (`primary`, `neutral`, `warning`, `critical`); `size` `sm`, `md`
  (default), `lg`, each stepping up the type scale as the player grows.

## States

- rest; none: nothing drawn before the first chapter starts or with no chapter at the index.

## Words

- `chapterOf` (`chapterBadge.chapterOf`): what a screen reader hears for the badge, "Chapter
  {number} of {count}", and with a title "Chapter {number} of {count}: {title}" (`chapterOfTitled`,
  the same message). The drawn count and title are hidden from it.

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
