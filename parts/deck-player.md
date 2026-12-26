# Deck player

A deck that plays to a narration: the deck, timed by its cues, with the core's audio player as a card under it. The position of the player sets the slide and the step. A key or a deck button seeks the narration, and the captions are under the slide. The structured spec is [`deck-player.json`](deck-player.json).

Sources: sokkel-ui `packages/presentation/src/DeckPlayer.tsx`, `packages/presentation/src/DeckPlayer.shared.ts`, `packages/presentation/src/Deck.tsx`, `packages/core/src/components/media/AudioPlayer.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A deck part, timed. |
| player | Under the deck's controls, an audio-player at its card variant, labelled Narration. The app gives its waveform and duration. The audio element is the renderer's. Where there is none, the part keeps the narration's position, moves it on while it plays and stops at its end. The app then plays the sound (sokkel-egui's proposal f37, sokkel-tui's c114). |

## Options

- `src`: The narration's address, for a renderer that plays it. A renderer that plays no sound (a native window without an audio player, a terminal) takes no address. There, the app plays the narration, and the part keeps its clock. The part tells the app to play, pause and seek (sokkel-egui's proposal f37, sokkel-tui's c114).
- `cues`: The slide and step at each second of the narration.
- `waveform`: The narration's waveform for the player, when the app has one.
- `duration`: The narration's length in seconds, before it loads.

## States

- rest: The slide on the stage.

## Keys

- K: Plays and pauses the narration, as video players do. The deck does not use this key, and a field keeps it (while the deck has the keys).

## Words

- `deckPlayer.narration`: Narration

## In cells

A terminal plays no sound: the app plays the narration and the part keeps its clock. The app's frame
clock moves that clock while it plays, and a seek moves it too. In place of the audio card, a
narration row is under the deck's controls. The row has play or pause, `Narration` muted, the time
`0:42 / 3:10` and the app's waveform in `spark-levels`, in `primary` up to the position. `k` and the
play button play and pause, and the part tells the app (sokkel-tui's proposal c114).

The audio element is the renderer's. Thus a cell renderer gives the sound to its app and follows the
same cues. `k` is the contract's play key (Keys).

## Where each renderer stands

- sokkel-ui: built. A wrapper round the deck gets K (`deckPlayerPlays` names the key). Thus K plays
  while the deck has the keys, and a field inside keeps it.
- sokkel-egui, as of d501ba6: built. DeckPlayer::new(deck, cues, &mut position, &mut playing) has
  duration, waveform and words (deckPlayer.narration).
  - The deck is timed at the narration's position, with its seeks on.
  - egui plays no sound, so the app plays the narration and the part keeps its clock. The part moves
    the position by the frame's time while it plays, and stops at the duration. It answers playing
    (the play button, K while the deck has the keys, the end) and seek (a deck key or button, the
    scrubber). A play from the end starts over. If the app's sound has a clock of its own, the app
    sets the position each frame instead (proposal f37).
  - The narration is a card under the deck's controls, on card, edged in border and rounded by
    radius-surface, named words.narration. It has the play button, and the seek slider over the
    app's waveform between the times.
- sokkel-tui, as of 6c966a1: built. It is as its cells note reads it (c114): DeckPlayer, a timed
  deck at the narration's position with seeks on.
  - There is no audio element, so the app plays the narration. DeckEvent::Playing tells the app when
    k or the play button plays and pauses.
  - The part keeps the narration's clock in DeckPlayerState. advance moves the clock by the frame's
    milliseconds while it plays, stops at the duration, and returns the deck's follow. A seek moves
    the clock too.
  - Under the controls, the narration row has the page's look. It has play or pause as a ghost icon
    button, words.narration in muted-foreground, and the time 0:42 / 3:10. The app's waveform is in
    spark-levels (rule-heavy without one), in primary up to the position and in border after it. It
    takes duration and waveform.
  - The pause glyph is its own until glyphs.json holds one.
- sokkel-gpui, as of e224d77: built. The app plays the sound, and the part keeps the clock.
