# Chapter badge

The place of a long video among its chapters, at the picture's upper right. It shows the chapter's
number over how many there are (3 / 10, the number strong and the count muted). Its title is in
letter-spaced capitals in the accent's ink.

Under them is a bar of one short segment for each chapter.
The played segments are light, the segment that plays is in the accent, and those to come are dim. The
badge is on a dark translucent ground. The structured spec is [`chapter-badge.json`](chapter-badge.json).

Sources: sokkel-ui `packages/presentation/src/ChapterBadge.tsx`, `ChapterBadge.shared.ts` and
`LowerThird.shared.ts` (the tones), and `packages/core/src/lib/chapters.ts` (`chapterIndex`).

## Anatomy

| Piece | What it is |
|---|---|
| container | In the player's overlay at the picture's upper end corner, inset 8 (12 from an `lg` player, 24 from `4xl`). It is at most half the player from `lg`. It has `terminal/80`, `radius-surface` and the pop elevation. In some renderers, the video player keeps no playhead or does not publish the held room. There, the app gives the picture's box, the position and the room held at the picture's foot (sokkel-egui's proposal f31). |
| count | The number at 600 in `terminal-foreground`, then the slash and the count in `terminal-muted`, tabular, on one line. |
| title | After the count on its baseline: letter-spaced as the eyebrow role (0.18em), in capitals, at 500, in the tone's ink, cut with an ellipsis. It is not drawn on a player narrower than `lg`, so the badge stays in its corner beside a lower third. A screen reader still reads it. |
| segments | One for each chapter, 4 tall, `radius-mini`, each with the same short width (by size). They become narrower together, never below 2. Played `terminal-foreground`, playing the tone's mark, to come `terminal-foreground` at 25%. |

## Options

- `chapters` (title and start, as chapter-list takes them): the chapter that plays is the last one that
  started, by the player's playhead or by `position`.
- `index` (from 0), `count` and `title`: the chapter that the app gives, without a player.
- `tone` as lower-third's (`primary`, `neutral`, `warning`, `critical`); `size` `sm`, `md`
  (default), `lg`. Each size moves up the type scale as the player becomes larger.

## States

- rest; none: nothing is drawn before the first chapter starts, or if there is no chapter at the index.

## Words

- `chapterOf` (`chapterBadge.chapterOf`): what a screen reader reads for the badge, "Chapter
  {number} of {count}". With a title, it is "Chapter {number} of {count}: {title}" (`chapterOfTitled`,
  the same message). The drawn count and title are hidden from the screen reader.

## In cells

The badge is on its container's flat ground at the picture's upper end corner. The first row is the count
line: the number bold, `/ n` muted, and the title as a capital eyebrow from lg. Under it is a row of
segments.

Each chapter takes whole cells for its segment and gap. The segment's share of them is drawn in
`bar-levels`' left eighth blocks, so a gap narrower than a cell still shows. A played segment is in
`terminal-foreground`, the segment that plays is in the tone's mark, and those to come are on the
segments' flat ground. Without color, the segment that plays is a whole cell and those to come are the
light shade.

Nothing is drawn before the first chapter. The status line shows `chapterOf` (sokkel-tui's proposal c112).

## Where each renderer stands

- sokkel-ui: built. The card blurs what is behind it (`backdrop-blur-sm`). Only the web draws this look,
  and no paint includes it. A renderer without a backdrop filter draws the card on `terminal/80` alone
  (sokkel-egui's proposal f31).
- sokkel-egui, as of d501ba6: built. ChapterBadge::new() takes chapters (each its title and start),
  position, index, count, title, tone, size and words. The words are ChapterBadgeWords, with
  chapterBadge.chapterOf's select read as its two forms.
  - It is drawn over a picture's rect at a scale (show; show_on over a slide's canvas). The card is at
    the upper end corner, inset 8, 12 from lg or 24 from 4xl, at most half the picture from lg. It is on
    chapter-badge.<tone>.rest.container's ground with the pop elevation, rounded by radius-surface.
  - The number is in tabular figures in terminal-foreground, then a slash and the count in terminal-muted
    at 400. The title is on the count's baseline, 8 after it (12 from 4xl), and is cut with an ellipsis.
    It is in capitals, letter-spaced as the eyebrow role, in the tone's ink. Under lg, the title is not
    drawn.
  - There is one segment for each chapter, rounded by radius-mini, 2 apart (4 from lg). The segments
    become narrower together and are never under 2. They are played in terminal-foreground, playing in
    the tone's mark, to come in chapter-badge.base.rest.segments.
  - The sizes sm, md and lg are as the spec gives them.
  - The part finds the chapter that plays with its own chapter_at (the last started). It draws nothing
    before the first chapter, or if there is no chapter at the index.
  - A screen reader reads words.chapterOf with the number, the count and the title.
  - The number is at 600 and the title at 500, as sokkel-ui's code sets them (proposal f33).
- sokkel-tui, as of 6c966a1: built. ChapterBadge follows its cells note (c112).
  - The card is at the picture's upper end corner, inset 8, 12 from lg or 24 from 4xl. It is on
    chapter-badge.<tone>.rest.container's flat ground, with a column of padding at each side.
  - The count is bold in chapter-badge.base.rest.count, then / and the count in terminal-muted. From lg,
    the title is one column after it, at the eyebrow role in capitals in the tone's ink, cut with the
    ellipsis.
  - The segments are on the next row. Each chapter takes whole cells for its segment and gap, by size and
    the player's width. The segment's share is drawn in left eighth blocks (bar-levels). Played is
    terminal-foreground, playing is the tone's mark, to come is chapter-badge.base.rest.segments' flat
    ground. Without color, the segment that plays is a whole cell and those to come are the light shade.
    If there are too many chapters for the room, each takes one cell and the rest are not drawn.
  - Nothing is drawn before the first chapter starts. The chapter comes from position, or from index,
    count and title. The words chapterOf and chapterOfTitled are for the status line
    (ChapterBadge::reading).
- sokkel-gpui, as of e224d77: built. gpui cannot blur a part of a window, so the ground is drawn on its
  paint alone.
