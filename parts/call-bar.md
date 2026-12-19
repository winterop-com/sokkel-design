# Call bar

The controls of a video or audio call, as a round bar floating over the call's picture or a strip
docked across its foot: the microphone and the camera, each with a chevron opening the app's lists
of devices; sharing the screen; reactions, a toggle that opens the reaction bar
(parts/reaction-bar) in the bar's own surface, above its controls; raising a hand; more, the app's own rows; and Leave. A muted
microphone and a camera off are drawn in the critical tone; sharing, a raised hand and open
reactions are drawn pressed. Each control is offered only when its handler is given, and one menu is
open at a time. The bar measures its own room and moves its less needed controls into more as it
narrows, so it never widens the page. The structured spec is [`call-bar.json`](call-bar.json).

Sources: sokkel-ui `packages/core/src/components/CallBar.tsx` (`CallBar`, `CALL_BAR_WORDS`,
`CALL_BAR_SHORTCUTS`, `CallDeviceList`, `CallBarItem`, `CallBarMenu`), with `ui/button.tsx`,
`ui/dropdown-menu.tsx`, `ui/tooltip.tsx` and `ReactionBar.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| frame | As wide as its container, centering the bar; docked, a strip on `background` with a 1px `border` rule on top, 12 across and 8 down |
| bar | Its tray over a toolbar, 6 apart, controls 8 apart; floating, the popup's look (`popover`, a 1px `border-strong` edge, `elevation-pop`), padded 6, fully round, or cornered half a control and its pad while the tray is open |
| tray | While the reactions are open, the reaction bar in the bar's own surface over its controls; focus to its first reaction, Escape or a press outside closes it |
| control | A circle `density.control-lg` square, a ghost button on `muted`, icon 16, a finger square below 768 |
| microphone, camera | Toggles; with device lists, joined to their chevron as one round control |
| devices | The chevron, 24 wide (at least 32 below 768), an up chevron 14, opening a menu of radio groups under headings |
| share, hand | Pressed toggles, in a wide room only |
| reactions | A pressed, expanded toggle while the tray is open |
| more | An ellipsis opening the moved controls and the app's rows |
| leave | On `critical`; a pill with its icon and Leave, 16 in, in a wide room; round otherwise |
| tooltip | Each control's name above it, with its keys for the microphone and the camera |

## Room

Measured on the frame's own box, never the window: from 576 (36rem) everything is in the bar;
below it share and raise hand move into more as check items and Leave is round; below 416 (26rem)
the device lists follow as submenus of more.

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
| off | the toggle and its chevron on `critical/15` in `critical-ink`; under the pointer `critical/25`, still in `critical-ink` |

The docked strip's controls stand on `background`, the floating bar's on `popover`; the spec's
`standsOn` names the floating one.

## Keyboard

- Left and Right move between the bar's controls, the chevrons included, stopping at the first and
  the last.
- Enter or Space presses a control.
- With `shortcuts`: Mod+D mutes or unmutes, Mod+E turns the camera off or on, in a text input too.
- Escape closes an open menu or the tray, focus back on its control.

The devices and more menus and the reactions' full list stand 12 above the bar (`menuOffset`), cornered as the open bar is; the menus are padded 8.

## Words

`label` Call controls, `mute` Mute, `unmute` Unmute, `microphoneDevices` Microphone settings,
`cameraOff` Turn off camera, `cameraOn` Turn on camera, `cameraDevices` Camera settings,
`microphone` Microphone, `camera` Camera, `share` Share screen, `reactions` Reactions, `raiseHand`
Raise hand, `more` More options, `leave` Leave, `shortcutGroup` Call, `shortcutMicrophone` Mute or
unmute, `shortcutCamera` Turn the camera on or off. The reaction bar's words are
parts/reaction-bar's, passed through `words.reactionBar`.

## Where sokkel-egui differs today

As of e97984e, built. CallBar after sokkel-ui's, the controls offered by builder (microphone(muted)
with microphones(lists), camera(off) with cameras(lists), share(sharing), react(true) with reactions
and recent, hand(raised), more(items), leave(true)); what a press or a key asks for comes back in
CallBarResponse (muted, camera_off, sharing, hand_raised, reaction, device as (list id, device id),
more as the row's id, leave, open_menu), as the web's callbacks hear it. Each control is a circle
density.control-lg square (spacing-finger on a phone), 8 apart, centered, painted from the call-bar
paints (rest muted ground in foreground, hover, open, pressed primary/12 in primary-ink with a 1
ring in primary/60, off critical/15 in critical-ink, off+hover critical/25), icons 16: Mic or MicOff
and Video or VideoOff joined to a 24 wide chevron (32 on a phone, ChevronUp 14) as one round shape
flat where they meet, the toggle's icon nudged as its 4 and 2 pads place it; ScreenShare, SmilePlus,
Hand, Ellipsis; Leave on critical (critical-hover under the pointer) in critical-foreground, in a wide
room a pill padded 16 with PhoneOff and words.leave in text.action 6 apart, else round. Each named
by its word (aria-pressed as the toggles' selected state) and said in the library's tooltip above
it, the microphone's and the camera's with their keys in a key cap (background/20, background/10 in
the dark) while shortcuts are bound. Floating (the default) the bar is on call-bar.base.rest.bar
(popover, a 1 border-strong edge, elevation-pop), padded 6, fully round, or with the tray open
cornered density.control-lg / 2 + 6; docked (CallBarPlacement::Docked) a strip on
call-bar.base.rest.frame with its border rule along the top, padded 12 across and 8 down. The room
is the bar's own width: under CALL_BAR_MID_ROOM (576) share and raise hand move into more as check
rows, under CALL_BAR_NARROW_ROOM (416) the device lists follow as submenus (egui's SubMenu) and
Leave is round. The devices and more menus open 12 above their trigger (start-aligned and centered),
on the popup's look padded 8 and cornered as the open bar is: each list under its heading in the
badge role, its devices as rows with the chosen one checked, lists set apart by separators; more
holds the moved controls, a separator, then the app's rows (CallBarItem, check rows while they
toggle, with their icons). One menu is open at a time, held by the bar (default_open_menu) or the
app (open_menu, as openMenu with onOpenMenuChange). The reactions toggle opens the ReactionBar
unframed in the bar's own surface 6 above the controls, its full list 12 above (ReactionBar gains
picker_offset, picker_corners and focus_first), the focus on its first reaction as it opens, however
it was opened; a press outside the bar closes it. Left and Right move between the
controls, chevrons included, stopping at the ends; Enter and Space press; Escape closes the open
menu or the tray with the focus back on its trigger. shortcuts(CallBarShortcuts::default()) binds
Mod+D and Mod+E (CALL_BAR_SHORTCUTS; Cmd on a Mac, Ctrl elsewhere, heard in a text field too),
written by call_bar_keys as the device writes keys, lists them in the ShortcutsDialog
(offer_bindings) under words.shortcut_group and says them as aria-keyshortcuts (Meta+D, Control+D).
The controls wrap into centered rows 8 apart only where even the narrow room cannot hold them in
one; the moved device lists' submenus and the reactions' full list are cornered as the open bar is.
Focus rings under keyboard focus only. Every word is a field of CallBarWords.
