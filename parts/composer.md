# Composer

Where a message to an assistant is written: a box on the field's ground, rounded by
`radius-composer` (twice the control radius), holding a text that grows with what is typed, the
files waiting to go, and the controls: attach, the app's tools, the microphone and a round Send,
which becomes Stop while an answer streams. Stacked, the text is on top and the controls in a row
under it; inline, it is one line, a pill, until the text needs a line of its own. The structured
spec is [`composer.json`](composer.json).

Sources: sokkel-ui `packages/core/src/components/Composer.tsx` (`Composer`, `ComposerLayout`),
`Mentions.tsx` (`useMentions`, `MentionList`, `MENTION_WORDS`), `IconButton.tsx`, `ui/textarea.tsx`,
`lib/keys.ts` (`touchTyping`, `composing`), `hooks/use-dictation.ts` and `hooks/use-file-drop.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| box | `field` ground, a 1px `border-strong` edge, `elevation-surface`, `radius-composer`; with focus inside, edge and a 1 wide ring in `ring`; files dragged over it, `primary` and a 2 wide `primary/30` ring |
| text | No frame of its own; grows to 240, then scrolls; the placeholder in `muted-foreground`. Stacked: at least 48 tall, 12 in, 12 over, 4 under. Inline: 6 by 4 on a 24 line |
| row | Stacked: 8 in at the sides and foot, 4 apart: attach, the tools, a gap, the microphone, Send |
| attach | Round: a ghost paper clip at `icon-sm` stacked, a secondary plus at `icon` inline; a dictation's cancel while it hears |
| tools | The app's controls, their buttons, toggles and selects drawn round |
| dictate | A round microphone before Send; a check while it hears; shut while it transcribes |
| send, stop | Round; Send filled (`primary`), shut at `disabled-opacity` while not ready; Stop in its place while busy |
| attachments | Files over the text: file chips (56 tall, at most 224 wide, `card`, `radius-md`), image squares, recordings with a player, videos that play in a dialog; a 20 round remove at each one's corner |
| dropOverlay | `Drop files to attach them` over the box on `background/80` |
| failure | Why a dictation failed, `critical-ink`, `text.help`, on a line of its own over the row |
| dictationStrip | A pulsing `critical` mark, the level or the words heard, and the time, 32 tall |
| mentionList | People suggested at the caret, 256 wide and at most 256 tall, 4 from the line |

## Inline: the pill and the box

`layout="inline"` draws attach, the text, the tools and Send on one line, a pill whose corners are
half its height plus 12 (half of `density.control`, or of a finger below 768, plus 12). It opens
into the box, the text on a line of its own over the controls and the corners `radius-composer`,
once the text (or the placeholder, while there is none) is wider than the room the controls leave,
breaks a line or wraps past a line and a half, or files, dictation or a failure show. It closes back
once the text fits with 8 px to spare, so it does not flip at the edge. The corners ease between
the two over `motion-base`.

## Options

`value`, `onChange`, `onSend`, `onStop`, `busy`; `attachments` (kind `image`, `file`, `audio`,
`video`), `onAttach`, `onRemove`, `onCancel`, `accept`, `onRefuse`; `tools`; `dictation`;
`mentions`; `layout` (`stacked` by default, or `inline`); `disabled`.

## Keyboard

- Enter sends when the composer is ready, not while an input method composes; Shift+Enter breaks
  the line. On a touch screen (a coarse pointer and no hover) Enter breaks the line and only Send
  sends.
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

## Where sokkel-egui differs today

As of ebf2a56, partial. Composer (chat.rs) draws the stacked box and the inline pill that opens into
it, attach, the tools, Send and Stop, file and image chips, Enter and Shift+Enter, and disabled.
Dictation, mentions, dropped files, and audio and video attachments are not drawn yet.

- **Gaps:** There is no dictation (no microphone, strip, failure line or Escape to cancel), no
  mentions list, and no files dragged over (no over state, primary ring or drop words). Attachments
  are image or file only, drawn as chips: no image squares, recordings or videos, no accept, onRefuse
  or onCancel. The within ring shows only while the text has focus, not a control. The corners do not
  ease between pill and box. On a touch screen Enter still sends. Below 768 the buttons are not finger
  squares. ComposerWords lacks drop, cancel, close and the dictation and mention words.

## Where sokkel-tui differs today

As of a8f6518, built. As proposal c16 reads it, stacked and inline, files as one-row chips; the line
feed (Ctrl+J) breaks a line where Shift+Enter is not reported. The mention list (c16, 9), as the
cells note says. As proposal c37 reads the rest: with attach, a paste of nothing but paths to files
that exist is the drop (accept read by the file's name, the taken files to onAttach and the rest to
onRefuse), never typed; no over state or drop overlay, since a terminal reports no drag over, and
words.drop said in the status line after attach's name. Dictation is the app's (the renderer has no
microphone): the microphone a three-column ghost before Send, a secondary check while it hears, shut
while it transcribes; attach its cancel; the strip in the tools' place (status-dot in critical, the
level in spark-levels or the words heard pinned to the end, the time in muted-foreground;
transcribing, the spinner); a failure's rows over the controls in critical-ink at the help role;
Escape cancels; Send waits. A video's chip carries the play mark and opens an lg dialog titled by
the file, its 16:9 body handed back for the app's video.
