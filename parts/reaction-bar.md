# Reaction bar

Reactions, in two parts that work together.

- `ReactionBar` is a row of quick reactions as round buttons with a large emoji. A more button
  at its end opens the full emoji picker (parts/emoji-picker) in a popover. In both cases,
  `onReact` gets the emoji and its name. The reactions that the person already gave are drawn
  pressed.
  - Framed, the bar floats over a video or a message with the popup's look. Unframed, it is in a
    toolbar or in `ReactionPopover`.
  - In a narrow room, the reactions scroll sideways and the more button stays at the end.
- `ReactionChips` are the reactions under a message. Each chip has an emoji with its count, and
  yours are marked. A press adds your reaction or takes it back. A button opens the bar.

The structured spec is [`reaction-bar.json`](reaction-bar.json).

Sources: sokkel-ui `packages/core/src/components/ReactionBar.tsx` (`ReactionBar`, `ReactionPopover`,
`ReactionChips`, `REACTION_BAR_WORDS`, `REACTION_CHIPS_WORDS`, `QUICK_REACTIONS`, `toggleReaction`,
`mineOf`), `EmojiPicker.tsx` and `lib/popup.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| bar | A toolbar. Framed, it has the popup's look (`popover`, a 1px `border-strong` edge, `radius-surface`, `elevation-pop`), padded 4 |
| reactions | The quick reactions, 2 apart, which scroll sideways with no bar. Some renderers cannot shape emoji sequences (a skin tone's modifier, a joiner, a flag's two letters). Such a renderer leaves them out of what it offers, and an app gives it emoji of one code point (sokkel-egui's proposal f65) |
| reaction | A circle, 36 with the emoji at `text.emoji` (md), or 28 at `text.base` (sm) |
| more | The more button, outside the scroll, a 20 smile-plus in `muted-foreground` |
| chips | A wrapping row, 4 apart |
| chip | 24 tall, 6 across, 4 between the emoji and the count, `radius-control`, the count in `text.badge` |
| add | A button in the shape of a chip, with a 14 smile-plus and a tooltip |

## Options

`ReactionBar`: `onReact`, `reactions` (`QUICK_REACTIONS` by default), `selected`, `more` (on),
`moreOpen`, `defaultMoreOpen`, `onMoreOpenChange`, `picker`, `size` (`md` or `sm`), `framed` (on).

`ReactionChips`: `reactions` (`{ id, icon, label, count, mine? }`), `onReact`, `onReaction` (opens
the bar) or `onAddReaction` (the app's own), `bar`.

## States and tokens

| State | Paint |
|---|---|
| hover | A reaction or the more button is on `hover`, with the more icon in `foreground`. A chip or the add button has a `border-strong` edge, with the add icon in `foreground` |
| focus (keyboard) | A reaction or the more button: the focus outline in `ring`, `focus-ring-width`, drawn `focus-ring-offset` inside the circle, beside a given reaction's pressed ring. A chip or the add button: the same outline drawn `focus-ring-offset` inside it (`outline-offset-focus-inset`, `ReactionBar.tsx`). The row of quick reactions scrolls sideways and would clip an outline that is drawn outside |
| pressed | a given quick reaction on `primary/12` with a 1 wide `primary/60` ring |
| open | the more button on `hover`, the add button edged `border-strong` |
| chip rest | `muted` ground, no edge, `muted-foreground` ink |
| mine | `primary/12` ground, `primary/60` edge, `primary-ink` |

## Keyboard

- Left and Right move between the bar's buttons, and the more button is one of them. They stop
  at the first and the last.
- Enter or Space gives a reaction, opens the full list, toggles a chip or opens the bar.
- Escape closes an open popover, and its button gets the focus back.

## Words

`label` Reactions, `more` More reactions, `react` Add a reaction, `count` {label}, {count} (the
count grouped: `thumbs up, 1,200`). The words of the full list are parts/emoji-picker's.

## Where sokkel-egui differs today

As of ebf2a56, built. egui does not shape emoji sequences. Thus it does not offer a reaction that
is drawn from a sequence (a skin tone, a flag). The contract allows this for a renderer that
cannot shape them (proposal f65). It leaves them out of what it offers, and an app gives it emoji
of one code point.
