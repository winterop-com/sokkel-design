# Deck player

Status: preview. New in its round and specified in full, as it landed; its sizes, paints and layout may still move, and renderers other than sokkel-ui may wait before porting it.

A deck played to a narration: the deck, timed by its cues, with the core's audio player as a card under it. The player's position drives the slide and step, a key or a deck button seeks the narration, and the captions run under the slide. The structured spec is [`deck-player.json`](deck-player.json).

Sources: sokkel-ui `packages/presentation/src/DeckPlayer.tsx`, `packages/presentation/src/DeckPlayer.shared.ts`, `packages/presentation/src/Deck.tsx`, `packages/core/src/components/media/AudioPlayer.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A deck part, timed. |
| player | Under the deck's controls, an audio-player at its card variant, labelled Narration, its waveform and duration the app's. |

## Options

- `src`: The narration's address.
- `cues`: The slide and step at each second of the narration.
- `waveform`: The narration's waveform for the player, when the app has one.
- `duration`: The narration's length in seconds, before it loads.

## States

- rest: The slide on the stage.

## Words

- `deckPlayer.narration`: Narration

## In cells

A terminal plays no sound: the app plays the narration and the part keeps its clock, moved by the
app's frame clock while it plays, a seek moving it too. In place of the audio card, a narration row
under the deck's controls: play or pause, `Narration` muted, the time `0:42 / 3:10` and the app's
waveform in `spark-levels`, in `primary` up to the position. `k` and the play button play and pause,
told to the app (sokkel-tui's proposal c114).

Open: whether the contract says the audio element is the renderer's, so a cell renderer that hands
the sound to its app follows the same cues; and whether `k` is the contract's play key.

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, as of d501ba6: built. DeckPlayer::new(deck, cues, &mut position, &mut playing) with
  duration, waveform and words (deckPlayer.narration): the deck timed at the narration's position
  with its seeks on. egui plays no sound, so the app plays the narration and the part keeps its
  clock, moving the position by the frame's time while it plays and stopping at the duration, and
  answers playing (the play button, K while the deck has the keys, the end) and seek (a deck key or
  button, the scrubber), a play from the end starting over; an app with its sound's own clock sets
  the position each frame instead (proposal f37). The narration is a card under the deck's controls
  on card, edged in border and rounded by radius-surface, named words.narration: the play button and
  the seek slider over the app's waveform between the times.
- sokkel-tui, as of 6c966a1: built. As its cells note reads it (c114): DeckPlayer, a timed deck at
  the narration's position with seeks on; no audio element: the app plays the narration, told by
  DeckEvent::Playing as k or the play button plays and pauses, and the part keeps the narration's
  clock in DeckPlayerState (advance moving it by the frame's milliseconds while it plays, stopping
  at the duration, and returning the deck's follow; a seek moving it); under the controls the
  narration row in the page's look: play or pause as a ghost icon button, words.narration in
  muted-foreground, the time 0:42 / 3:10, and the app's waveform in spark-levels (rule-heavy without
  one) in primary up to the position and border after it; duration and waveform. The pause glyph is
  its own until glyphs.json holds one.
