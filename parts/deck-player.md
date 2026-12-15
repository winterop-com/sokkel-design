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

## Where each renderer stands

- sokkel-ui: built (preview).
- sokkel-egui, sokkel-tui: not built yet.
