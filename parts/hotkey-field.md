# Hotkey field

The keys that do something, shown as [key caps](key-caps.md) in a field. The reader records them by
pressing them. **The field records and shows; the app decides** if the keys are allowed. If they are
not, the app says why. For example, a letter alone would be taken from every other program, another
thing has the keys, or the system refused them.

The field has no rule of its own about which keys are allowed. The structured spec is
[`hotkey-field.json`](hotkey-field.json).

It is for keys that work in every program. A browser cannot get such keys, so the part is native only:
sokkel-gpui draws it and sokkel-ui does not.

## Anatomy

| Piece | What it is |
|---|---|
| field | A box as tall as a control, at least 160 wide, with the caps at its start and the clear button at its end. A press on it starts recording |
| keys | The keys that it has. While it records, the modifiers held down so far |
| prompt | The app's words ("Press the keys"), shown when it has no keys, and while it records with no modifier held |
| clear | A small ghost button at the end of the field, shown while it has keys and the app gives `onClear` |
| default | A ghost button beside the field, "Default (⌥ Space)", shown while the field does not have the default |
| error | Why the keys are not allowed, 4 under them. A screen reader announces it when it appears |

## Options

- `label`: what the keys do. A screen reader reads it as the name of the field.
- `prompt`: the words in the place of the keys.
- `value`: the names of the keys that the field has, one for each cap. An empty list is no keys. The app
  keeps it.
- `onRecord`: gets each press while the field records (see "Recording"). It gets every press except a plain
  Escape. A letter alone and Tab are included, because only the app knows which keys it can use.
- `onRecording`: called with true when a recording starts, and with false when it ends.
- `recordAtStart` (off by default): the field gets the focus and records when it is first drawn, once. It
  does not do this while it is disabled, or in a window that is behind another program.
- `onClear`: adds the clear button. A press on the button removes the keys.
- `default`: the names of the keys of the default, and the function that goes back to them.
- `error`: why the keys that the field has are not allowed now. The answer to a press is in its place until
  the recording ends.
- `reason`: why the keys cannot be changed. It disables the field, and the tooltip shows the reason.

## Recording

A press on the field, or Enter or Space on it, starts recording. With `recordAtStart` the field gets
the focus and records when it is first drawn, once. This is for a hotkey that the reader has just
added, because its keys are the next thing to give. From then on, every key goes to the field and to
nothing else in the window.

The field gives each press to the app as the modifiers held, the key's name on the keyboard's layout,
and its place. It gives the place on the keyboard only where the platform tells it. The name and the
place differ: Ø on a Norwegian keyboard is where a US one has the semicolon. A system registers keys by
place. The app answers in one of two ways:

- **It has them.** The recording ends, and the app shows the new keys in `value`.
- **Why it cannot.** The field shows the answer until the recording ends, and continues to record.

A plain Escape, another press on the field, or the loss of the focus by the field or its window ends
the recording. The keys then stay as they were. The field tells the app when a recording starts and
when it ends, whatever ends it. Keys that the app has registered in every program do not reach the
field, so the app releases them during the recording.

## States and tokens

| State | Paint |
|---|---|
| rest | `field` ground, `input` edge, `radius-control`. The prompt is in `muted-foreground` |
| hover | `hover` ground |
| focus (keyboard) | a 2px `ring` outline, 2 outside |
| recording | `ring` edge |
| invalid | `critical/80` edge. The error is in `critical-ink` at `text.help` |
| disabled | `disabled-opacity`, and why in the tooltip |

## Words

`clear` "Clear", `useDefault` "Default ({value})". The app gives the name of the field, the prompt, the
names of the keys and every error.

## Renderer-specific

- **sokkel-gpui:** gpui (0.3) identifies a key by its name and the modifiers, not by its place. Thus
  `KeyPress` has no place. An app that registers keys by place asks the platform inside `on_record`,
  which runs while the system's own event is being handled.

## Where sokkel-gpui differs today

As of 4adaab0: built.
