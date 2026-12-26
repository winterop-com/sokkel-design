# Notification inbox

The things that the app has told the viewer, behind a bell that counts the unread notices. It is a list of notices, with Mark all as read. Each notice has its tone, its title, a line and the time when it came. The unread notices are marked. The structured spec is [`notification-inbox.json`](notification-inbox.json).

Sources: sokkel-ui `packages/core/src/components/NotificationInbox.tsx`, `packages/core/src/components/Count.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| bell | A ghost icon button with a bell, named by bell. If there are unread notices, parts' Count (small, round, critical) is over its top end. |
| panel | A popover 320 wide, aligned to the end of the bell, with no padding: the head, then the list or the empty state. |
| head | A row padded 12 across and 8 down over a border edge, with the title at text.sm. If there are unread notices and the app gives onMarkAllRead, Mark all as read (ghost, extra small) is at its end. |
| list | It is 384 tall at most, scrolls, and is padded 4. Each notice is a row with a gap of 10, padded 10 across and 8 down, rounded by radius-control. |
| notice | A dot 8 across in its tone (neutral muted-foreground at 50 percent, good, warning, critical), then a column with a gap of 2. The column has the title at text.sm (450 while unread), a line at text.xs in muted-foreground, and the time at text.2xs in muted-foreground. While unread, the notice is on primary at 5 percent, with a dot 8 across in primary at its end. |
| empty | If there are no notices: a bell with a line through it, 20 square, over the empty words, at text.sm in muted-foreground, padded 32 down. |

## Options

- `notices`: The notices. Each one has its id, title, line, time, tone and whether it is unread.
- `onOpen`: Makes each notice a button. The app opens the notice and marks it as read.
- `onMarkAllRead`: Shows Mark all as read while there are unread notices.
- `open`: Whether the inbox is open.

## Sizes

- panel: width `320`. 
- notice: padX `10`, padY `8`, gap `10`, radius `radius-control`. 

## States

- rest: The bell, with its count while there are unread notices.
- open: The panel is open under the bell.
- unread: The notice is not read yet. It is on a wash with a dot, and its title is at 450.
- empty: There is nothing in the inbox. It shows the empty words.
- hover: The pointer is over a notice that is a button. The notice has a wash.
- focus: A notice has keyboard focus. It shows the focus outline in ring, focus-ring-width wide, drawn focus-ring-offset inside it. The outline is inside because the notices stand edge to edge in a scrolling list. (sokkel-ui: `focus-visible:outline-focus outline-offset-focus-inset outline-ring` on a notice, `NotificationInbox.tsx`.)

## Keyboard

- Enter (the bell or a notice has focus): Opens the inbox, or the notice that has the focus.
- Escape (the inbox is open): Closes the inbox.

## Words

- `bell` (`notificationInbox.bell`): "{'one': 'Notifications, {count} unread', 'other': 'Notifications, {count} unread'}"
- `title` (`notificationInbox.title`): "Notifications"
- `markAllRead` (`notificationInbox.markAllRead`): "Mark all as read"
- `empty` (`notificationInbox.empty`): "You are all caught up"
- `unread` (`notificationInbox.unread`): "Unread"

## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-gpui, as of e224d77: built.
