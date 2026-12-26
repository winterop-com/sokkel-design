# Message composer

Where a person writes a message to people, as at the foot of a team chat's channel. The formatting
toolbar is on top, then the text. The last row has add, the text style toggle, emoji, mention, the app's
actions and a round Send. All of it is in a box on the field's ground, rounded by `radius-composer`. The
structured spec is [`message-composer.json`](message-composer.json).

Sources: sokkel-ui `packages/core/src/components/MessageComposer.tsx` (`MessageComposer`,
`MessageComposerAction`, `CODE_LANGUAGES`), `composer-core.tsx` (shared with parts/composer),
`Mentions.tsx`, `EmojiPicker.tsx`, `Segmented.tsx`, `Markdown.tsx`, `TagChips.tsx` (`fitCount`) and
`ui/dropdown-menu.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| box | `field` ground, a 1px `border-strong` edge, `radius-composer`, `text.body`; its edge is `ring` with focus inside |
| toolbar | Bold, italic, underline, strikethrough; link, numbered and bulleted lists; code and code block. They are 2 apart, with a 16 `border` rule between groups. Those that do not fit are behind More formatting |
| action | A 28 round button, a 16 icon in `muted-foreground`; on hover and with an open menu, on `hover` in `foreground`; pressed, in `foreground` |
| mode | Write and Preview as a segmented choice from 448 wide (the composer's own width); narrower, one Preview action |
| text | At least 40 tall, 12 by 8 on a 24 line. It grows to 240 and is hidden during a preview |
| preview | The message as a sent one draws it. It scrolls past 384 |
| alsoSend | A checkbox, Also send to and the channel, `text.help` in `muted-foreground` |
| row | 8 in and 6 under, 2 apart |
| add | A 28 round button on `secondary`, a plus in `muted-foreground`; with `attach` it opens the file picker |
| attachments | With `attach`, the files that wait to be sent, between the text and the row. The attachment list draws them at `xs`: a thumbnail or a file's mark, the name, the type and size, and a remove button. Files that are picked, pasted or dropped on the composer join them. When files are dragged over the composer, its edge has a ring, on `primary/5` |
| send | 28 round. It is `primary` when there is text or a waiting file, and `muted-foreground` and disabled when empty. With a schedule, it is the left of a pair with the chevron, with a rule between them in `primary-foreground/25` |

## Options

`value`, `onValueChange`, `onSend` (gets the waiting files); `onAttach`, or `attach` with `files` and
`onFilesChange`; `emojiPicker` or `onEmoji`; `mentions` or `onMention`;
`actions`, `onMore`; `schedule`, `onSchedule`, `onSendLater`; `alsoSendTo`, `alsoSend`,
`onAlsoSendChange`; `defaultFormatting` (on), `preview` (on), `math` (on); `mode` (`write` or
`preview`); `codeLanguages`; `disabled`.

## Keyboard

- Enter sends when the text is not empty, but not while an input method composes. Shift+Enter
  breaks the line. On a touch screen, Enter breaks the line and only Send sends.
- The suggestions' keys are parts/composer's.
- Each action is a button: Tab reaches it, Enter or Space presses it. Keyboard focus on an action, add, Send or the chevron draws the focus outline in `ring`, `focus-ring-width` wide, `focus-ring-offset` inside the button (`outline-offset-focus-inset`, `MessageComposer.tsx`). The outline is inside because the toolbar clips what overflows it, and Send and its chevron are edge to edge. The menus are
  parts/dropdown-menu's; the emoji picker is parts/emoji-picker's.

## Words

`placeholder` Message, `send` Send, `sendLater` Schedule for later, `customTime` Custom time,
`alsoSend` Also send to, `attach` Attach, `formatting` Show or hide formatting, `emoji` Emoji,
`mention` Mention someone, `more` More, `moreFormatting` More formatting, `mode` Write or preview,
`write` Write, `preview` Preview, `nothingToPreview` Nothing to preview, `codeLanguage` Language,
`plainText` Plain text, `format.*` the formats' names, `mentions.*` the suggestions' words.

## Cells

The mention list is as parts/composer's cells draw it.

A terminal has no file picker. Thus add asks the app for files, and the app may offer a path prompt or a file tree. Files that are dragged onto a terminal arrive as a paste of their paths (escaped, quoted, or file://). If a paste is only paths to files that exist, it is the drop, and the files wait to be sent. A terminal does not report a drag over it, so over is not drawn. A waiting file is a row: its name, its type and size in muted-foreground at text.help, and its remove, without a mark or picture.

## Where sokkel-egui differs today

As of 8aa9603, built (since 52bb81b), with the empty Send and its chevron in muted-foreground. Nothing
differs.

## Where sokkel-gpui differs today

As of e224d77: built.

- The preview is a markdown-view, so a diagram in it shows as its source.
