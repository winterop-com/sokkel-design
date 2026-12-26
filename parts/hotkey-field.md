# Hotkey field

The keys that do something, shown as [key caps](key-caps.md) in a field and recorded by pressing
them. **The field hears and shows; the app decides** whether the keys may be had, and says why when
they may not: that a letter alone would be taken from every other program, that another thing has the
keys, that the system refused them. No rule about which keys are allowed is the field's. The
structured spec is [`hotkey-field.json`](hotkey-field.json).

It is for keys heard in every program, which only a program on the desktop has, so it starts in
sokkel-gpui and sokkel-ui does not draw it.

## Anatomy

| Piece | What it is |
|---|---|
| field | A box as tall as a control, at least 160 wide: the caps at its start, the clear button at its end. Pressed, it records |
| keys | The keys it holds; while recording, the modifiers held down so far |
| prompt | The app's words ("Press the keys") where it holds none, and while it records with no modifier held |
| clear | A small ghost button at the field's end, while it holds keys and the app hears `onClear` |
| default | A ghost button beside the field, "Default (⌥ Space)", while the default is not what it holds |
| error | Why the keys cannot be had, 4 under them, announced as it appears |

## Recording

A press on the field, or Enter or Space on it, starts recording. With `recordAtStart` the field takes
the focus and records as it is first drawn, once: where the reader has just added the hotkey, its keys
are what comes next. From then on every key goes to the field and to nothing else in the window. Each press is given to the app as the modifiers held, the
key's name on the keyboard's layout, and its place on the keyboard where the platform tells it. The
two differ: Ø on a Norwegian keyboard stands where a US one has the semicolon, and a system registers
keys by place. The app answers in one of two ways:

- **It has them.** Recording ends, and the app shows the new keys in `value`.
- **Why it cannot.** The field shows the answer until the recording ends, and goes on recording.

Recording ends and leaves the keys as they were on a plain Escape, on another press on the field, and
when the field or its window loses the focus. The app is told when recording starts and when it ends,
whatever ends it: keys it holds in every program do not reach the field, so it lets go of them
meanwhile.

## States and tokens

| State | Paint |
|---|---|
| rest | `field` ground, `input` edge, `radius-control`; the prompt `muted-foreground` |
| hover | `hover` ground |
| focus (keyboard) | a 2px `ring` outline, 2 outside |
| recording | `ring` edge |
| invalid | `critical/80` edge; the error in `critical-ink` at `text.help` |
| disabled | `disabled-opacity`, and why in the tooltip |

## Words

`clear` "Clear", `useDefault` "Default ({value})". The app gives the field's name, the prompt, the
keys' names and every error.

## Renderer-specific

- **sokkel-gpui:** gpui (0.3) tells a key by its name and the modifiers, not by its place, so
  `KeyPress` has no place. An app that registers keys by place asks the platform inside `on_record`,
  which runs while the system's own event is being handled.

## Where sokkel-gpui differs today

As of 13fa40b: missing. Built in the same round, and recorded once it has landed.
