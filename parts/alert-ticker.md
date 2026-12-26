# Alert ticker

The latest alerts in one strip, one row tall, one alert at a time. The strip shows a dot in the alert's tone, the alert's words cut with an ellipsis, and when it happened. At the end it shows the place of the alert among the alerts. The ticker moves to the next alert at every interval, and starts again after the last one.

The new alert slides in; with reduced motion, it replaces the old one in place. The ticker does not move on while it is paused, while the pointer is over it, or while the focus is in it. It also does not move on with one alert or none, or with an interval of 0 or less. The structured spec is [`alert-ticker.json`](alert-ticker.json).

Sources: sokkel-ui `packages/core/src/components/AlertTicker.tsx`, `packages/core/src/components/Dot.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | One row 40 tall on card, with a border-strong edge. It is rounded by radius-surface and padded 12 at its sides, with text.sm in card-foreground. Its pieces are 12 apart and centered, and it clips what leaves it. It is a region named by label. |
| item | The alert shown. It takes the room that is left: its dot, its icon and its words, 8 apart. With onSelect it is a button as tall as the strip. |
| dot | 8 across, in the alert's tone: critical (it breathes with the live pulse), warning, good or info. For quiet, it is a hollow dot with an edge in faint. If the alert names no tone, the tone is info. |
| icon | With icon: after the dot, 16. |
| text | What happened, on one line, cut with an ellipsis. |
| when | With when: after the item, text.xs in muted-foreground, in tabular figures. It is never cut. |
| position | With two alerts or more: the place of the alert shown and the count (2 of 5), at the end of the strip. It is text.xs in faint, in tabular figures, and is never cut. |
| empty | With no alerts: the words No alerts in muted-foreground, in the place of the item. |

## Options

- `items`: The alerts, the latest first. Each has an id and its text. Optionally, it has a tone (critical, warning, good, info, quiet), when it happened and an icon.
- `label`: What the strip shows, for a screen reader.
- `interval`: How long each alert is shown, in milliseconds.
- `paused`: The ticker stays on the alert shown.
- `index`: The alert shown, counted from zero. The app keeps it.
- `defaultIndex`: The alert shown first, counted from zero.
- `onIndexChange`: Called with the index of the next alert each time the ticker moves on.
- `onSelect`: Makes the alert shown a button. It is called with the id of the alert.

## Sizes

- container: height `40`, padX `12`, gap `12`, radius `radius-surface`, text `text.sm`. 
- item: gap `8`, icon `16`. 
- dot: width `8`, height `8`. 

## States

- rest: An alert is shown and does not move. The first frame is always in this state.
- moving: A new alert slides in from below and fades in.
- held: The ticker stays on the alert shown. This occurs while it is paused, while the pointer is over it, or while the focus is in it. It also occurs with fewer than two alerts, or with an interval of 0 or less. Reduced motion does not hold the ticker: it still moves on, and replaces the alert without the slide.
- empty: There are no alerts. The strip keeps its height and shows the empty words.
- hover: The pointer is over an alert that is a button.
- focus: Keyboard focus is on the alert shown. The focus outline is inside the strip.
- critical: The alert shown is critical.
- warning: The alert shown is a warning.
- good: The alert shown is good news.
- quiet: The alert shown is quiet: it has no weight.

## Keyboard

- Tab: Reaches the alert shown when it is a button. This holds the ticker.
- Enter (the alert has focus): Calls onSelect with the id of the alert shown.
- Space (the alert has focus): Calls onSelect with the id of the alert shown.

## Words

- `empty` (`alertTicker.empty`): "No alerts"
- `position` (`alertTicker.position`): "{index, number} of {count, number}"

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built.
  - The slide eases up 8 and fades in over motion-base with motion-ease, and the critical dot pulses as
    animate-live. Neither moves with reduced motion (the app's or the system's). With reduced motion,
    the ticker still moves on at every interval, and the next alert replaces the old one in place.
  - The app keeps the index through .index(&mut usize). The response's moved and selected replace
    onIndexChange and onSelect (.selectable(true)).
  - Built since (to 4b5ff68): Motion::System reads the system's reduced-motion setting where it sets
    egui's animation time. It reads it when it is first installed, and at most every five seconds after
    that. The setting is macOS's accessibilityDisplayShouldReduceMotion, Windows' client area
    animations, GNOME's enable-animations, or the browser's prefers-reduced-motion on wasm.
- sokkel-tui, as of 1ede106: built. As proposal c15 reads it (there is no cells note), it is one row
  on card in its border-strong edge glyphs. The slide steps in one column at a time on the app's
  clock. With reduced motion (reduced_motion), the whole alert is replaced at once. The critical pulse
  is drawn still (principle 21).
- sokkel-gpui, as of e224d77: built.
