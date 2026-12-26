# Call bar

The controls of a video or audio call. They are in a round bar that floats over the picture of the call, or in a strip docked across its foot. The controls are:

- the microphone and the camera, each with a chevron that opens the app's lists of devices
- the control that shares the screen
- reactions, a toggle that opens the reaction bar (parts/reaction-bar) in the bar's own surface, above its controls
- the control that raises a hand
- more, which holds the app's own rows
- Leave.

A muted microphone and a camera that is off are drawn in the critical tone. Sharing, a raised hand and open reactions are drawn pressed. The bar shows each control only when the app gives its handler. Only one menu is open at a time. The bar measures its own room. As it becomes narrower, it moves its less needed controls into more, so it never makes the page wider.

The structured spec is [`call-bar.json`](call-bar.json).

Sources: sokkel-ui `packages/core/src/components/CallBar.tsx` (`CallBar`, `CALL_BAR_WORDS`,
`CALL_BAR_SHORTCUTS`, `CallDeviceList`, `CallBarItem`, `CallBarMenu`), with `ui/button.tsx`,
`ui/dropdown-menu.tsx`, `ui/tooltip.tsx` and `ReactionBar.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| frame | As wide as its container, with the bar in the center. Docked, it is a strip on `background` with a 1px `border` rule on top, padded 12 across and 8 down |
| bar | Its tray over a toolbar, 6 apart, with the controls 8 apart. Floating, it has the look of the popup (`popover`, a 1px `border-strong` edge, `elevation-pop`), is padded 6 and is fully round. While the tray is open, its corner is half a control plus its pad |
| tray | While the reactions are open, the reaction bar is in the bar's own surface, over its controls. Its first reaction gets the focus. Escape or a press outside closes it |
| control | A circle, `density.control-lg` square: a ghost button on `muted` with an icon of 16. Below 768 it is a square touch target |
| microphone, camera | Toggles. With device lists, each is joined to its chevron as one round control |
| devices | The chevron, 24 wide (at least 32 below 768), with an up chevron of 14. It opens a menu of radio groups under headings |
| share, hand | Pressed toggles, in a wide room only |
| reactions | A pressed, expanded toggle while the tray is open |
| more | An ellipsis that opens the moved controls and the app's rows |
| leave | On `critical`. In a wide room it is a pill with its icon and Leave, padded 16. In other rooms it is round |
| tooltip | The name of each control, above it. For the microphone and the camera, it also shows their keys |

## Room

The room is measured on the frame's own box, never on the window:

- From 576 (36rem), everything is in the bar.
- Below 576, share and raise hand move into more as check items, and Leave is round.
- Below 416 (26rem), the device lists also move into more, as submenus.

## Options

`muted`/`onMutedChange`, `microphones`, `cameraOff`/`onCameraOffChange`, `cameras`,
`sharing`/`onSharingChange`, `onReact`, `reactions`, `reactionPicker`,
`handRaised`/`onHandRaisedChange`, `more` (`CallBarItem`s), `onLeave`, `openMenu`
(`microphone`, `camera`, `reactions`, `more`; with `defaultOpenMenu` and `onOpenMenuChange`),
`placement` (`floating` or `docked`), `shortcuts` (off; `true` for Mod+D and Mod+E, or the app's own
chords).

## States and tokens

| State | Paint |
|---|---|
| rest | a control on `muted` in `foreground`; Leave on `critical` in `critical-foreground` |
| hover | a control on `hover` in `foreground`; Leave on `critical-hover` |
| focus (keyboard) | the button's focus outline: `ring`, `focus-ring-width`, `focus-ring-offset` outside |
| pressed | `primary/12` ground, `primary-ink`, a 1 wide `primary/60` ring |
| open | a chevron or more on `hover` in `foreground` |
| off | the toggle and its chevron on `critical/15` in `critical-ink`; while the pointer is over them `critical/25`, still in `critical-ink` |

The controls of the docked strip stand on `background`, and those of the floating bar on `popover`.
The `standsOn` of the spec names the surface of the floating bar.

## Keyboard

- Left and Right move between the bar's controls, and the chevrons are included. They stop at the
  first and the last.
- Enter or Space presses a control.
- With `shortcuts`: Mod+D mutes or unmutes, and Mod+E turns the camera off or on. They also work in
  a text input.
- Escape closes an open menu or the tray, and its control gets the focus again.

The devices and more menus and the full list of the reactions are 12 above the bar (`menuOffset`). Their corners are those of the open bar. The menus are padded 8.

## Words

`label` Call controls, `mute` Mute, `unmute` Unmute, `microphoneDevices` Microphone settings,
`cameraOff` Turn off camera, `cameraOn` Turn on camera, `cameraDevices` Camera settings,
`microphone` Microphone, `camera` Camera, `share` Share screen, `reactions` Reactions, `raiseHand`
Raise hand, `more` More options, `leave` Leave, `shortcutGroup` Call, `shortcutMicrophone` Mute or
unmute, `shortcutCamera` Turn the camera on or off. The words of the reaction bar are those of
parts/reaction-bar, passed through `words.reactionBar`.

## Where sokkel-egui differs today

As of e97984e, built. CallBar follows sokkel-ui's. The app offers each control through the builder:

- microphone(muted) with microphones(lists)
- camera(off) with cameras(lists)
- share(sharing)
- react(true) with reactions and recent
- hand(raised)
- more(items)
- leave(true).

What a press or a key asks for comes back in CallBarResponse, as the web's callbacks get it. It
holds muted, camera_off, sharing, hand_raised, reaction, device as (list id, device id), more as the
row's id, leave and open_menu.

Each control is a circle density.control-lg square (spacing-finger on a phone). The controls are 8
apart and centered. They are painted from the call-bar paints:

- rest: a muted ground, in foreground
- hover
- open
- pressed: primary/12 in primary-ink, with a 1 ring in primary/60
- off: critical/15 in critical-ink
- off+hover: critical/25.

The icons are 16. Mic or MicOff and Video or VideoOff are each joined to a chevron 24 wide (32 on a
phone, ChevronUp 14). The two make one round shape, flat where they meet. The toggle's icon is moved
a little, as its pads of 4 and 2 place it. The other icons are ScreenShare, SmilePlus, Hand and
Ellipsis.

Leave is on critical (critical-hover while the pointer is over it) in critical-foreground. In a wide
room it is a pill padded 16, with PhoneOff and words.leave in text.action 6 apart. In other rooms it
is round.

Each control is named by its word (aria-pressed as the toggles' selected state). The library's
tooltip shows that word above the control. While shortcuts are bound, the tooltips of the microphone
and the camera also show their keys in a key cap (background/20, background/10 in the dark).

Floating (the default), the bar is on call-bar.base.rest.bar (popover, a 1 border-strong edge,
elevation-pop), padded 6 and fully round. With the tray open, its corner is density.control-lg / 2 + 6.
Docked (CallBarPlacement::Docked), it is a strip on call-bar.base.rest.frame with its border rule
along the top, padded 12 across and 8 down.

The room is the bar's own width. Under CALL_BAR_MID_ROOM (576), share and raise hand move into more
as check rows, and Leave is round. Under CALL_BAR_NARROW_ROOM (416), the device lists also move there as
submenus (egui's SubMenu).

The devices and more menus open 12 above their trigger (start-aligned and centered). They have the
popup's look, padded 8, with the corners of the open bar. In a devices menu, each list is under its
heading in the badge role. Its devices are rows, and the chosen one is checked. Separators divide
the lists. More holds the moved controls, a separator, then the app's rows (CallBarItem, check rows
while they toggle, with their icons).

One menu is open at a time. The bar keeps which one (default_open_menu), or the app does (open_menu,
as openMenu with onOpenMenuChange).

The reactions toggle opens the ReactionBar without a frame in the bar's own surface, 6 above the
controls. Its full list is 12 above (ReactionBar gains picker_offset, picker_corners and
focus_first). When it opens, in any way, its first reaction gets the focus. A press outside the bar
closes it.

Left and Right move between the controls, with the chevrons included, and stop at the ends. Enter
and Space press. Escape closes the open menu or the tray, and its trigger gets the focus again.

shortcuts(CallBarShortcuts::default()) binds Mod+D and Mod+E (CALL_BAR_SHORTCUTS; Cmd on a Mac, Ctrl
elsewhere). They also work in a text field. call_bar_keys writes them as the device writes keys. The
ShortcutsDialog lists them (offer_bindings) under words.shortcut_group. Assistive technology gets
them as aria-keyshortcuts (Meta+D, Control+D).

The controls wrap into centered rows 8 apart only where even the narrow room cannot hold them in one
row. The submenus of the moved device lists and the full list of the reactions have the corners of
the open bar. Focus rings show under keyboard focus only. Every word is a field of CallBarWords.
