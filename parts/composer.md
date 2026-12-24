# Composer

Where a message to an assistant is written: a box on the field's ground, rounded by
`radius-composer` (twice the control radius), holding a text that grows with what is typed, the
files waiting to go, chips for what the message is about, and the controls: attach, the app's tools, the microphone and a round Send,
which becomes Stop while an answer streams. Stacked, the text is on top and the controls in a row
under it; inline, it is one line, a pill, until the text needs a line of its own. The structured
spec is [`composer.json`](composer.json).

Sources: sokkel-ui `packages/core/src/components/Composer.tsx` (`Composer`, `ComposerLayout`),
`Mentions.tsx` (`useMentions`, `MentionList`, `MENTION_WORDS`), `composer-core.tsx` (the text,
sending, mentions and files both composers share), `IconButton.tsx`, `ui/textarea.tsx`,
`lib/keys.ts` (`touchTyping`, `composing`), `hooks/use-dictation.ts` and `hooks/use-file-drop.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| box | `field` ground, a 1px `border-strong` edge, `elevation-surface`, `radius-composer`; with focus inside, edge and a 1 wide ring in `ring`; files dragged over it, `primary` and a 2 wide `primary/30` ring |
| text | No frame of its own; grows to 240, then scrolls; the placeholder in `muted-foreground`. Stacked: at least 48 tall, 12 in, 12 over, 4 under. Inline: 6 by 4 on a 24 line |
| row | Stacked: 8 in at the sides and foot, 4 apart: attach, the tools, a gap, the microphone, Send |
| attach | Round: a ghost paper clip square at `sm` stacked, a secondary plus square at `md` inline; a dictation's cancel while it hears |
| tools | The app's controls, their buttons, toggles and selects drawn round |
| dictate | A round microphone before Send; a check while it hears; shut while it transcribes. Where the renderer has no microphone or recognition, the recording is the app's: the composer draws the dictation the app holds and asks it to start, finish and cancel (sokkel-egui's proposal f71, sokkel-tui's C37) |
| send, stop | Round; Send filled (`primary`), shut at `disabled-opacity` while not ready; Stop in its place while busy |
| context | What the message is about, a chip each over the text and the files, 4 apart: `parts/chip` at `sm` in the `info` tone, its icon and label, with a remove button named `Remove` and the label given `onRemoveContext` |
| attachments | Files over the text: file chips (56 tall, at most 224 wide, `card`, `radius-md`), image squares, recordings with a player, videos that play in a dialog; a 20 round remove at each one's corner |
| dropOverlay | `Drop files to attach them` over the box on `background/80` |
| failure | Why a dictation failed, `critical-ink`, `text.help`, on a line of its own over the row |
| dictationStrip | A pulsing `critical` mark, the level or the words heard, and the time, 32 tall |
| mentionList | People suggested at the caret, 256 wide and at most 256 tall, 4 from the line |
| note | A short line under the controls in `text.xs` and `muted-foreground`, such as where the changes apply |

## Inline: the pill and the box

`layout="inline"` draws attach, the text, the tools and Send on one line, a pill whose corners are
half its height plus 12 (half of `density.control`, or of a finger below 768, plus 12). It opens
into the box, the text on a line of its own over the controls and the corners `radius-composer`,
once the text (or the placeholder, while there is none) is wider than the room the controls leave,
breaks a line or wraps past a line and a half, or files, context chips, a note, dictation or a failure show. It closes back
once the text fits with 8 px to spare, so it does not flip at the edge. The corners ease between
the two over `motion-base`.

## Options

`value`, `onValueChange`, `onSend`, `onStop`, `busy`; `attachments` (kind `image`, `file`, `audio`,
`video`), `onAttach`, `onRemove`, `onCancel`, `accept`, `onRefuse`; `context` (`{ id, label, icon? }`)
and `onRemoveContext(id)`; `note`; `tools`; `dictation`;
`mentions`; `layout` (`stacked` by default, or `inline`); `disabled`.

A native renderer takes a drop of files over its window, while the pointer was last within the box,
and a paste of files is the web's where the clipboard holds text alone (sokkel-egui's proposal
f72). A renderer that plays no sound or reads no video's frame draws a recording's player from the
playing and position the app gives, asking it to play and seek, and a video's square from the
poster the app gives (f73).

## Keyboard

- Enter sends when the composer is ready, not while an input method composes; Shift+Enter breaks
  the line. On a touch screen (a coarse pointer and no hover) Enter breaks the line and only Send
  sends. A renderer with no such query learns the touch screen from the first touch and keeps it
  for the app's run (sokkel-egui's proposal f74).
- With the suggestions open: Down and Up move, stopping at the ends; Enter or Tab puts the person in
  as `@handle` (Enter does not send); Home and End reach the first and the last, the caret staying
  where it is; Escape closes them.
- Escape cancels a dictation that hears or transcribes, or clears its failure.

## Words

`placeholder` Ask anything, `send` Send, `stop` Stop, `attach` Attach files, `remove` Remove, `drop`
Drop files to attach them, `cancel` Cancel upload, `uploading` Uploading, `waiting` Waiting for files
to upload, `close` Close; `dictation.*`: Dictate, Finish dictating, Cancel dictation, Listening,
Transcribing, Voice level, and the three failures; `mentions.*`: People to mention, No one by that
name, Searching. The players' words are the media players'; `player.play` Play (the video player's
own message, `videoPlayer.play`) also names a video's chip, with the file's name.

## Cells

The mention list is a popup in the dropdown menu's paints, the chosen row on `accent`, 30 columns
wide (or the composer's width less two) and at most 15 rows with its box, scrolling to keep the
chosen row in view. It stands over the caret's line, or under it where the window has no room
above, its words starting under the `@`. A person is a row: the name, the detail in the quiet ink,
and `@handle` at the row's end in the help role; no avatar. With no one to show, one row of
`mentions.empty`, or the spinner and `mentions.searching`. The status line says the list's label
and the person chosen. From sokkel-tui's proposal, section c16, item 9.

The drop, dictation and the files' chips, from sokkel-tui's proposal c37 (open questions, C37):

- **The drop is a paste of paths.** As message-composer's cells say: with `onAttach`, a paste of
  nothing but paths to files that exist is the drop, wherever focus is in the composer, never
  typed; any other word leaves it text. `accept` is read by the name, an extension by its end and a
  type by the type the end gives. The taken files go to `onAttach`, the rest to `onRefuse`.
- **No drag over, so no over state and no overlay.** `drop` is said in the status line after
  attach's name while attach has focus (Attach files  Drop files to attach them).
- **Dictation is the app's.** The app records, turns speech into text and gives the state; the
  composer draws it, takes its keys and puts the text in at the caret. The microphone a
  three-column button a column before Send (`mic`; `check` while it hears; faded and shut, still a
  Tab stop, while it transcribes); attach gives way to the cancel `x` while it hears. The strip one
  row in the tools' place: `status-dot` in `critical`, not pulsing, then the level in
  `spark-levels` in `primary`, or the words heard cut at their start, or `dictation.recording`,
  and the time in `muted-foreground`; transcribing, the spinner and its word. A failure is rows of
  its own over the controls, `circle-alert` and the words in `critical-ink`. Escape cancels or
  clears after the mention list has had its Escape.
- **`dictation.refused`** names no site: sokkel-ui words it for any renderer (open questions,
  findings), and a renderer adds no phrase of its own.
- **Files.** A file is a row and one Tab stop: Delete and Backspace remove it (or cancel its
  upload). A video's row has `play` before its name; Enter and Space play it in parts/dialog at lg
  (80 columns), titled by the file, its 16:9 body (round(w * 9 / 32) rows) on `terminal` handed to
  the app for the video and its controls. A recording's row is a file's, its duration as its
  detail where it has none: no player and no waveform, its sound being the app's.

The note and the context chips, from sokkel-tui's proposal c63:

- **The note** stands under the controls' row inside the box, a column in as the text is, in the
  help role in `muted-foreground`, wrapping at the box's inner width, the box as many rows taller.
  Inline, it opens the pill into the box.
- **Context chips** are parts/chip's one-row chips in a row over the text and the files, a column
  apart, wrapping. With `onRemoveContext` each ends in `x` and is one Tab stop, as a file's row:
  Delete, Backspace or a press on the `x` removes it; without it they take no focus.

## Where sokkel-egui differs today

As of d501ba6, built. Composer (chat.rs) draws the stacked box and the inline pill that opens into
it, attach, the tools, Send and Stop, the context chips over the text (small, info tone, with their
icon; removable, as onRemoveContext) and the note under the controls, Enter and Shift+Enter, and
disabled. Built since (to d501ba6): mentions (Composer::mentions, mention_search, mention_limit),
people suggested at the caret as an @ is typed in a list 256 wide over the caret's line or under it
where there is no room above, each with initials, name, detail and mono @handle, the chosen on
accent; Down, Up, Home and End choose, Enter and Tab put @handle and a space in without sending,
Escape closes them until the next @, Enter held while the app's search has not answered
(ComposerResponse::mention_query), mentioned told when it changes. Files dragged over the window,
with attach, edge the box in primary with the 2 wide primary/30 ring and words.drop on
background/80, a drop answered in dropped and refused by accept. Attachments by kind
(AttachmentKind): a picture a 56 square of its url, a video a square of its poster with a play mark
opening the app's body in a dialog at lg (Composer::video), a recording its player line (play, the
scrubber over its waveform, the times; play and seek asked back), a file its icon and Uploading with
its share, Cancel upload at an uploading one's corner (cancelled); remove and cancel show near the
pointer, on focus and always on a touch screen. Dictation drawn from the app's Dictation (idle,
recording with the words heard or 32 levels and the time, transcribing, failed with its reason): the
microphone before Send, Cancel dictation in attach's place, the secondary check that finishes,
Start, Finish and Cancel (and Escape) answered in ComposerResponse::dictation, what the app heard
put in at the caret (Composer::heard, insert_transcript) (proposal f71). The ring while the focus is
anywhere within the box, the corners easing between the pill and the box over motion-base, Enter a
new line on a touch screen, finger tall controls below 768; ComposerWords from the catalog with
drop, cancel, close, play, pause, seek, dictation and mentions. A drop is the window's and a paste
brings no files (f72); a recording's sound and a video's frames are the app's (f73); a touch screen
is known from its first touch, and a mention row shows initials, MentionPerson carrying no picture
(f74). Each is one the contract allows a native renderer.

## Where sokkel-tui differs today

- sokkel-tui, as of e4527df: built. As proposal c16 reads it, stacked and inline, files as one-row
  chips; the line feed (Ctrl+J) breaks a line where Shift+Enter is not reported. The mention list
  (c16, 9): the people suggested at the caret from the app's list or its search, a popup over the
  caret's line in the dropdown menu's paints with the chosen row on accent, a row each (name,
  detail, @handle), the empty and searching words, Up and Down stopping at the ends with Home and
  End, Enter or Tab putting @handle and a space in (never sending, waiting while the search
  answers), Escape until the next @, the pointer; no avatar, its picture being the app's, as the
  cells note reads. As its cells note reads the rest (C37): a paste of nothing but paths to files
  that exist is the drop, accept read by the name, taken files to onAttach and the rest to onRefuse;
  no over state or drop overlay, words.drop said in attach's tip; the app's dictation: the mic glyph
  before Send, the secondary check while it hears, the faded stop while it transcribes (still a
  stop), the cancel in attach's place, the strip with the critical mark, the level in spark-levels
  in primary or the words heard in muted-foreground cut at their start, and m:ss; the failure rows
  in critical-ink with the catalog's words (composerDictation.refused, missing, failed) or the
  app's; Escape after the mention list's; a file one Tab stop with Delete and Backspace; a video's
  row with play before its name, named player.play and the file, Enter or Space opening the lg
  dialog titled by the file with its 16:9 body handed to the app; a recording's row a file's with
  its duration as m:ss and no waveform. The note under the controls, opening the inline pill (c63).
  The context (c63): parts/chip's one-row chips at sm in the info tone, the icon before the label,
  cut, a column apart and wrapping, in rows over the files and the text; with onRemoveContext each
  ends in its x and is a Tab stop before the files, Enter, Space, Delete, Backspace or a press on
  its x removing it; inline, any opens the pill.

## Where sokkel-gpui differs today

As of 07075b4: partial.

- The corners eased: the corners change at once.
- The app records and transcribes, and hands in how far it is (Dictation) and the players of what is
  attached.
