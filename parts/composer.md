# Composer

The place to write a message to an assistant: a box on the field's ground, rounded by `radius-composer`
(twice the control radius). It holds a text that grows with what is typed, the files that wait to be sent,
and chips for what the message is about. It also holds the controls: attach, the app's tools, the
microphone and a round Send, which becomes Stop while an answer streams.

Stacked, the text is on top and the controls are in a row under it. Inline, the composer is one line, a
pill, until the text needs a line of its own. The structured spec is [`composer.json`](composer.json).

Sources: sokkel-ui `packages/core/src/components/Composer.tsx` (`Composer`, `ComposerLayout`),
`Mentions.tsx` (`useMentions`, `MentionList`, `MENTION_WORDS`), `composer-core.tsx` (the text,
sending, mentions and files both composers share), `IconButton.tsx`, `ui/textarea.tsx`,
`lib/keys.ts` (`touchTyping`, `composing`), `hooks/use-dictation.ts` and `hooks/use-file-drop.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| box | `field` ground, a 1px `border-strong` edge, `elevation-surface`, `radius-composer`. With focus inside, the edge and a 1 wide ring are in `ring`. With files dragged over it, the edge is `primary` with a 2 wide `primary/30` ring |
| text | Has no frame of its own. It grows to 240, then scrolls. The placeholder is in `muted-foreground`. Stacked: at least 48 tall, 12 in, 12 over, 4 under. Inline: 6 by 4 on a 24 line |
| row | Stacked: 8 in at the sides and foot, 4 apart: attach, the tools, a gap, the microphone, Send |
| attach | Round: a ghost paper clip square at `sm` stacked, a secondary plus square at `md` inline. While a dictation listens, this is its cancel |
| tools | The app's controls; their buttons, toggles and selects are drawn round |
| dictate | A round microphone before Send. It is a check while it listens, and disabled while it transcribes. Where the renderer has no microphone or recognition, the recording is the app's. The composer then draws the dictation that the app keeps, and asks the app to start, finish and cancel it (sokkel-egui's proposal f71, sokkel-tui's C37) |
| send, stop | Round. Send is filled (`primary`), and disabled at `disabled-opacity` while the composer is not ready. Stop is in its place while the composer is busy |
| context | What the message is about, a chip for each thing, over the text and the files, 4 apart. Each is `parts/chip` at `sm` in the `info` tone, with its icon and label. With `onRemoveContext`, it has a remove button named `Remove` and the label |
| attachments | Files over the text: file chips, image squares, recordings with a player, and videos that play in a dialog. A file chip is 56 tall, at most 224 wide, `card`, `radius-md`. Each attachment has a 20 round remove button at its corner |
| dropOverlay | `Drop files to attach them` over the box on `background/80` |
| failure | The reason that a dictation failed, `critical-ink`, `text.help`, on a line of its own over the row |
| dictationStrip | A pulsing `critical` mark, the level or the words so far, and the time, 32 tall |
| mentionList | The people suggested at the caret, 256 wide and at most 256 tall, 4 from the line |
| note | A short line under the controls in `text.xs` and `muted-foreground`, such as where the changes apply |

## Inline: the pill and the box

`layout="inline"` draws attach, the text, the tools and Send on one line. This is a pill whose corners are
half its height plus 12 (half of `density.control`, or of a finger below 768, plus 12).

The pill opens into the box, with the text on a line of its own over the controls and the corners
`radius-composer`. It opens when one of these is true:

- The text (or the placeholder, while there is no text) is wider than the room that the controls leave.
- The text breaks a line or wraps past a line and a half.
- Files, context chips, a note, dictation or a failure show.

The box closes back into the pill when the text fits with 8 px to spare, so it does not flip at the edge.
The corners ease between the two over `motion-base`.

## Options

`value`, `onValueChange`, `onSend`, `onStop`, `busy`; `attachments` (each with a `kind`: `image`, `file`, `audio`
or `video`), `onAttach`, `onRemove`, `onCancel`, `accept`, `onRefuse`; `context` (`{ id, label, icon? }`) and
`onRemoveContext(id)`; `note`; `tools`; `dictation`; `mentions`; `layout` (`stacked` by default, or
`inline`); `disabled`.

A native renderer takes a drop of files over its window, if the pointer was last within the box. A paste
of files is the web's only, where the clipboard holds text alone (sokkel-egui's proposal f72).

Some renderers play no sound or read no video's frame. Such a renderer draws a recording's player from the
playing state and the position that the app gives. It asks the app to play and seek. It draws a video's
square from the poster that the app gives (f73).

## Keyboard

- Enter sends when the composer is ready, but not while an input method composes. Shift+Enter breaks the
  line. On a touch screen (a coarse pointer and no hover), Enter breaks the line and only Send sends. A
  renderer with no such query learns of the touch screen from the first touch, and keeps this for the
  app's run (sokkel-egui's proposal f74).
- With the suggestions open: Down and Up move, and stop at the ends. Enter or Tab puts the person in as
  `@handle` (Enter does not send). Home and End go to the first and the last, and the caret does not move.
  Escape closes the suggestions.
- Escape cancels a dictation that listens or transcribes, or clears its failure. If the transcriber or the
  microphone fails at once, the dictation shows its failure, and the microphone goes off.

## Words

`placeholder` Ask anything, `send` Send, `stop` Stop, `attach` Attach files, `remove` Remove, `drop`
Drop files to attach them, `cancel` Cancel upload, `uploading` Uploading, `waiting` Waiting for files
to upload, `close` Close; `dictation.*`: Dictate, Finish dictating, Cancel dictation, Listening,
Transcribing, Voice level, and the three failures; `mentions.*`: People to mention, No one by that
name, Searching. The players' words are the media players'; `player.play` Play (the video player's
own message, `videoPlayer.play`) also names a video's chip, with the file's name.

## Cells

The mention list is a popup in the dropdown menu's paints, with the chosen row on `accent`. It is 30
columns wide (or the composer's width less two) and at most 15 rows with its box. It scrolls to keep the
chosen row in view. It is over the caret's line, or under it where the window has no room above. Its words
start under the `@`.

A person is a row: the name, the detail in the quiet ink, and `@handle` at the row's end in the help role.
There is no avatar. With no one to show, there is one row of `mentions.empty`, or the spinner and
`mentions.searching`. The status line shows the list's label and the chosen person. This comes from
sokkel-tui's proposal, section c16, item 9.

The drop, dictation and the files' chips, from sokkel-tui's proposal c37 (open questions, C37):

- **The drop is a paste of paths.** This is as message-composer's cells give it. With `onAttach`, a paste
  of nothing but paths to files that exist is the drop, wherever the focus is in the composer. The
  composer never types these paths. If the paste has any other word, it stays text. `accept` is read by
  the name: an extension by its end, and a type by the type that the end gives. The taken files go to
  `onAttach`, the rest to `onRefuse`.
- **No drag over, so no over state and no overlay.** The status line shows `drop` after attach's name
  while attach has the focus (Attach files  Drop files to attach them).
- **Dictation is the app's.** The app records, turns speech into text and gives the state.
  - The composer draws the state, takes its keys and puts the text in at the caret.
  - The microphone is a three-column button a column before Send (`mic`; `check` while it listens). While
    it transcribes, the button is faded and disabled, but is still a Tab stop. The cancel `x` is in
    attach's place while it listens.
  - The strip is one row in the tools' place. It has `status-dot` in `critical`, not pulsing, then the
    level in `spark-levels` in `primary`, or the words so far, cut at their start, or
    `dictation.recording`. The time is after it in `muted-foreground`. While it transcribes, the strip has
    the spinner and its word.
  - A failure is on rows of its own over the controls, with `circle-alert` and the words in
    `critical-ink`.
  - Escape cancels or clears, after the mention list has had its Escape.
- **`dictation.refused`** names no site: sokkel-ui words it for any renderer (open questions, findings),
  and a renderer adds no phrase of its own.
- **Files.** A file is a row and one Tab stop: Delete and Backspace remove it (or cancel its upload). A
  video's row has `play` before its name. Enter and Space play the video in parts/dialog at lg (80
  columns), with the file as its title. The dialog's 16:9 body (round(w * 9 / 32) rows) on `terminal` is
  given to the app for the video and its controls. A recording's row is a file's row, with its duration as
  its detail where it has none. It has no player and no waveform, because its sound is the app's.

The note and the context chips, from sokkel-tui's proposal c63:

- **The note** is under the controls' row inside the box, a column in as the text is, in the help role in
  `muted-foreground`. It wraps at the box's inner width, and the box is as many rows taller. Inline, the
  note opens the pill into the box.
- **Context chips** are parts/chip's one-row chips in a row over the text and the files, a column apart,
  and they wrap. With `onRemoveContext`, each ends in `x` and is one Tab stop, as a file's row is. Delete,
  Backspace or a press on the `x` removes it. Without `onRemoveContext`, the chips do not get the focus.

## Where sokkel-egui differs today

As of d501ba6, built. Composer (chat.rs) draws the stacked box, and the inline pill that opens into it. It
draws attach, the tools, Send and Stop, and it has Enter and Shift+Enter, and disabled. The context chips
are over the text (small, info tone, with their icon). The user can remove them, as onRemoveContext gives.
The note is under the controls.

Built since (to d501ba6): mentions (Composer::mentions, mention_search, mention_limit). People are
suggested at the caret when the user types an @. The list is 256 wide, over the caret's line, or under it
where there is no room above. Each person has initials, name, detail and mono @handle, and the chosen one
is on accent.

Down, Up, Home and End choose. Enter and Tab put @handle and a space in and do not send. Escape closes the
list until the next @. Enter does nothing while the app's search has not answered
(ComposerResponse::mention_query). The composer tells the app when mentioned changes.

When files are dragged over the window, with attach, the box has an edge in primary with the 2 wide
primary/30 ring. It shows words.drop on background/80. A drop is answered in dropped, and accept can
refuse it.

Attachments are drawn by kind (AttachmentKind). A picture is a 56 square of its url. A video is a square
of its poster with a play mark, which opens the app's body in a dialog at lg (Composer::video). A
recording is its player line (play, the scrubber over its waveform, the times), which asks the app to play
and seek. A file has its icon, and Uploading with its share.

An uploading file has Cancel upload at its corner (cancelled). Remove and cancel show near the pointer, on
focus, and always on a touch screen.

Dictation is drawn from the app's Dictation, which is idle, recording, transcribing, or failed with its
reason. While it records, it shows the words so far or 32 levels, and the time. The microphone is before
Send, Cancel dictation is in attach's place, and the secondary check finishes. ComposerResponse::dictation
gives Start, Finish and Cancel (and Escape). The words from the app go in at the caret (Composer::heard,
insert_transcript) (proposal f71).

The box has the ring while the focus is anywhere within it. The corners ease between the pill and the box
over motion-base. Enter is a new line on a touch screen, and the controls are finger tall below 768.
ComposerWords comes from the catalog with drop, cancel, close, play, pause, seek, dictation and mentions.

A drop is the window's, and a paste brings no files (f72). A recording's sound and a video's frames are
the app's (f73). A touch screen is known from its first touch, and a mention row shows initials, because
MentionPerson has no picture (f74). The contract allows each of these to a native renderer.

## Where sokkel-tui differs today

- sokkel-tui, as of e4527df: built. It follows proposal c16, stacked and inline, with files as one-row
  chips.
  - The line feed (Ctrl+J) breaks a line where Shift+Enter is not reported.
  - The mention list (c16, 9) shows the people suggested at the caret, from the app's list or its search.
    It is a popup over the caret's line in the dropdown menu's paints, with the chosen row on accent. Each
    person is a row (name, detail, @handle), and there are the empty and searching words.
  - In the list, Up and Down stop at the ends, and Home and End work. Enter or Tab puts @handle and a
    space in, never sends, and waits while the search answers. Escape closes the list until the next @.
    The pointer works too. There is no avatar, because its picture is the app's, as the cells note gives
    it.
  - The rest follows its cells note (C37).
  - A paste of nothing but paths to files that exist is the drop. accept is read by the name. Taken files
    go to onAttach and the rest to onRefuse. There is no over state or drop overlay, and attach's tip
    shows words.drop.
  - The dictation is the app's. The mic glyph is before Send. It is the secondary check while it listens,
    and the faded stop while it transcribes (still a stop). The cancel is in attach's place.
  - The strip has the critical mark and the time as m:ss. Between them is the level in spark-levels in
    primary, or the words so far in muted-foreground, cut at their start.
  - The failure rows are in critical-ink with the catalog's words (composerDictation.refused, missing,
    failed) or the app's. The composer's Escape comes after the mention list's.
  - A file is one Tab stop with Delete and Backspace. A video's row has play before its name, and is named
    player.play and the file. Enter or Space opens the lg dialog, with the file as its title and its 16:9
    body given to the app. A recording's row is a file's row with its duration as m:ss and no waveform.
  - The note is under the controls and opens the inline pill (c63).
  - The context (c63) is parts/chip's one-row chips at sm in the info tone, with the icon before the
    label. They are cut, a column apart, and wrap, in rows over the files and the text. With
    onRemoveContext, each ends in its x and is a Tab stop before the files. Enter, Space, Delete,
    Backspace or a press on its x removes it. Inline, any chip opens the pill.

## Where sokkel-gpui differs today

As of e224d77: built.

- The app records and transcribes. It gives the state of this work (`Dictation`) and the players of what
  is attached.
