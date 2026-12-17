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
| container | In the player's overlay at the picture's upper end corner, inset 8 (12 from an `lg` player, 24 from `4xl`), at most half the player from `lg`; `terminal/80`, `radius-surface`, the pop elevation. A renderer whose video player keeps no playhead or publishes no held room is handed the picture's box, the position and the room held at its foot by the app (sokkel-egui's proposal f31). |
| count | The number at 700 in `terminal-foreground`, then the slash and the count in `terminal-muted`, tabular, on one line. |
| title | After the count on its baseline: letter-spaced as the eyebrow role (0.18em), in capitals, at 600, in the tone's ink, cut with an ellipsis. Left out of the drawing on a player narrower than `lg`, so the badge keeps to its corner beside a lower third; a screen reader still hears it. |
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

## In cells

On its container's flat ground at the picture's upper end corner: the count line (the number bold, `
/ n` muted, the title as a capital eyebrow from lg) and under it a row of segments. Each chapter
takes whole cells for its segment and gap, drawn in `bar-levels`' left eighth blocks for the
segment's share so a gap narrower than a cell still shows: played in `terminal-foreground`, playing
in the tone's mark, to come on the segments' flat ground. Without color the playing one is a whole
cell and those to come the light shade. Nothing is drawn before the first chapter; the status line
says `chapterOf` (sokkel-tui's proposal c112).

## Where each renderer stands

- sokkel-ui: built (preview). The card blurs what is behind it (`backdrop-blur-sm`), a look the web
  draws alone and kept out of every paint: a renderer without a backdrop filter draws the card on
  `terminal/80` alone (sokkel-egui's proposal f31).
- sokkel-egui, as of d501ba6: built. ChapterBadge::new() with chapters (each its title and start),
  position, index, count, title, tone, size and words (ChapterBadgeWords, chapterBadge.chapterOf's
  select read as its two forms), drawn over a picture's rect at a scale (show; show_on over a
  slide's canvas): the card at the upper end corner, inset 8, 12 from lg or 24 from 4xl, at most
  half the picture from lg, on chapter-badge.<tone>.rest.container's ground with the pop elevation,
  rounded by radius-surface; the number in tabular figures in terminal-foreground, then a slash and
  the count in terminal-muted at 400; the title on the count's baseline 8 after it (12 from 4xl), in
  capitals, letter-spaced as the eyebrow role, in the tone's ink, cut with an ellipsis, left out of
  the drawing under lg; one segment per chapter rounded by radius-mini, 2 apart (4 from lg),
  narrowing together and never under 2, played in terminal-foreground, playing in the tone's mark,
  to come in chapter-badge.base.rest.segments; sm, md and lg as the sizes say. It finds the chapter
  playing with its own chapter_at (the last started) and draws nothing before the first or with no
  chapter at the index; a screen reader hears words.chapterOf with the number, the count and the
  title. The number is at 700 and the title at 600, as sokkel-ui's code sets them (proposal f33).
- sokkel-tui, as of 6c966a1: built. As its cells note reads it (c112): ChapterBadge, the card at the
  picture's upper end corner, inset 8, 12 from lg or 24 from 4xl, on
  chapter-badge.<tone>.rest.container's flat ground, a column of padding each side; the count bold
  in chapter-badge.base.rest.count, then / and the count in terminal-muted, the title a column on at
  the eyebrow role in capitals in the tone's ink, cut with the ellipsis, from lg; the segments on
  the next row, each chapter whole cells for its segment and gap by size and the player's width,
  drawn in left eighth blocks (bar-levels) for the segment's share: played terminal-foreground,
  playing the tone's mark, to come chapter-badge.base.rest.segments' flat ground; without color the
  playing one a whole cell and those to come the light shade; too many for the room, a cell each and
  the rest left out; nothing before the first chapter starts; the chapter from position, or index,
  count and title; words chapterOf and chapterOfTitled for the status line (ChapterBadge::reading).
