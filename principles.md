# Principles

Every renderer keeps these rules, whatever its toolkit: sokkel-ui (React), sokkel-egui (egui),
sokkel-tui (ratatui, in a terminal) and sokkel-gpui (gpui). The rules come from sokkel-ui's
`AGENTS.md` and `docs/plan.md`, rewritten for any renderer. Each principle gives the rule, the reason
for it, and how a renderer obeys it.

### 1. Every value comes from a token

**Rule.** Every color, typeface, text size, length and corner that a part draws comes from a token,
never from a literal.

**Why.** A theme can then change anything. Two renderers that read the same tokens draw the same
thing.

**Renderer.** sokkel-ui uses token classes and `var()`, and `src/rules.test.ts` fails a size or a color
that is set by hand. sokkel-egui uses `tokens(ctx)`: `color`, `color_at`, `length`, `density`,
`radius`, `text`. These are tokens too: the focus ring, the invalid ring, the disabled opacity, the
motion, the layers, the elevations, the breakpoints and the scroll bar. Some lengths are still
literals in both renderers (paddings, gaps, a table's select column). They wait for the named spacing
scale (open questions, "Later").

### 2. Every corner from the radius ladder

**Rule.** A corner takes its radius from its role. A control uses `radius-control`, a surface uses
`radius-surface`, a chip uses `radius-chip`, and so on. Each of these is derived from the one `radius`
that a theme sets.

**Why.** One theme can have sharp surfaces and round controls, and another theme the opposite. No part
has to know this.

**Renderer.** Read the token of the role (`radius-control`). A small size may put a cap on the radius
(a 24 button caps at 10), but it never invents a radius. A native renderer that keeps a corner in
whole points rounds a half-point radius down (4.5 draws as 4). The reason is that egui feathers its
edges. At 2x, a radius of 5 looked about 40 percent rounder than in Chromium (10 px against 7,
measured). A radius of 4 gives 8 against 7.

### 3. Text by role

**Rule.** Text is set by role (page title, section title, head, body, action, label, help, badge,
...). Each role is a size, a line height, a weight and a tracking. A part never sets a size and a
weight of its own.

- **Column heads.** A column head stands one text step above the cell text below it, at medium weight.
  Its ink is the foreground, or the head ink that a theme names. It is never weaker than its rows. The
  head over body cells takes `text.column-head`, which is one step up. The group heads of a table take
  the same step.
- **Labels.** A label over a single value (in a stacked card) is a label for that value, not the head
  of a column. It may stay small and quiet.
- **Contrast.** Text keeps 4.5:1 against what it stands on, in every theme, scheme and state except
  disabled. The check applies this to the resolved paints (`scripts/contrast.py`, and its baseline can
  only become smaller).
- **Quiet text.** Quiet text that a reader needs (a heading, a hint, a count, the dash for a missing
  value) takes `muted-foreground`. `faint` is for what is not read: decoration, edges, chevrons and
  inactive pieces.
- **Tones.** A word or a figure in a tone takes the ink of the tone (`good-ink`, `warning-ink`,
  `critical-ink`, `info-ink`, `chart-<n>-ink`). The fill of the tone stays for dots, bars and washes.
- **Hover.** A fill that text stands on changes, under the pointer, to a paired fill that keeps the
  contrast of its ink (`primary-hover`, `critical-hover`). It never changes to a fade of itself.

**Why.** Type stays one system across parts and themes, and a reader sees that a heading is the head of
what is below it.

**Renderer.** sokkel-ui uses the `text-<role>` classes. sokkel-egui uses `TextRole::rich`, with the
weight on the `wght` axis of the variable face. Both set the size of mono by x-height
(`mono-x-height`). Where a spec gives tabular figures, sokkel-ui sets `tabular-nums`. A renderer that
cannot select the OpenType features of a face (egui) draws the figures that the face has. Such a
renderer does not have to draw tabular figures. In a terminal, the cells align the figures anyway.

### 4. Density is a setting, two levels

**Rule.** `regular` and `compact` change spacing and the heights of rows, controls, panel heads and
page insets, through `density.*`. A part that sits in rows or bars reads them.

**Why.** One app serves readers who want room and readers who want rows.

**Renderer.** Resolve the lengths of the level once per frame. Never scale a whole part.

### 5. Finger-sized targets below the phone breakpoint

**Rule.** Below 768, every press target is at least `spacing-finger` (44) tall, and a square target is
also 44 wide. Some targets are drawn smaller (a bare trigger, a star, a small chip, the handle of a
zone, the lane of a timeline). Such a target takes a finger-sized hit area and does not become larger:

- where no neighbor stands beside the target closer than a finger, the area is a finger square, centered
  on the target (`phoneHitArea`)
- where neighbors stand closer than that, the area is a finger tall across the target's own width
  (`phoneHitHeight`).

The areas of neighbors meet and do not overlap. Below 768, targets in a row or a stack stand a finger
apart (the stars of a rating, the lanes of a timeline). Thus each area ends where the next area begins.
Only targets that the part does not place may come closer (the corners of a zone, which are where the
zone puts them). There, the target that is drawn later takes the press.

**Why.** A finger is not a pointer. If two areas overlap, the wrong target can get the press.

**Renderer.** Read the width of the window in each frame, and apply the part's `phoneMinHeight`,
`phoneHitArea` and `phoneHitHeight`. sokkel-ui draws the area as an invisible `::after` (`FINGER_HIT`,
`FINGER_AREA` and `FINGER_TALL` in `lib/finger`). egui knows the width from the available rect. It
makes the response rect of a widget larger, but does not draw the widget larger.

### 6. Desktop first, every form factor working

**Rule.** Desktop is the main target. Phones, foldables and tablets must still work at 344, 360, 390,
430, 690, 768 and 1024, and no screen scrolls sideways at those widths. Name the form factor (phone at
390, foldable folded, tablet), never a vague class of device.

**Why.** The same apps run in a browser window, a desktop shell and a phone.

**Renderer.** The frame decides by the width of the window (`md` 768, `lg` 1024). A part that fills its
container decides by its own box, never by the window. Thus it works in any container.

### 7. One frame for every app

**Rule.** Every app sits in the same frame (`patterns/shell`, with `parts/rail`, `parts/top-bar` and
`parts/status-line`). The frame has:

- the rail of places
- the top bar, with the trail, search and palette
- the page
- the status foot.

**Why.** Apps on any target look like one family. A reader who knows one app knows them all.

**Renderer.** Build the frame once in the renderer. The app gives its places, settings and pages as
data and parts.

### 8. The trail lives in the top bar only

**Rule.** Every page shows where it is in the trail of the top bar. The page header shows the title and
its actions, never a second trail.

**Why.** There is one place to look, and the header keeps its width for the title.

**Renderer.** A page gives its trail to the frame (`useShellTrail` in sokkel-ui). It never draws a trail
itself.

### 9. Settings are a dialog over the page, on its own route

**Rule.** The preferences of an app open only as the settings dialog, over the page that the reader is
on, on `#/settings`. The settings are never a page and are never set into the layout. Back returns to
that page. Reset to defaults resets the section that is shown.

Light and dark are one of the settings. The reader selects the scheme in Settings › Appearance and in
the command palette only. The Appearance entry of the account menu opens Settings there. No top bar and
no account menu holds a scheme toggle.

**Why.** Settings are a short interruption, not a place. When the reader closes them, the reader is
back at the same page. The look is set in one place, so no two toggles disagree.

**Renderer.** On the web, use a hash route drawn as an overlay (`useOverlayRoute` in sokkel-ui). In a
native app, use an app state with a back stack.

### 10. A missing value is a quiet dash

**Rule.** A value that is not there is drawn as a dash in a quiet ink. It is never drawn as a blank,
and never as "null" or "undefined".

**Why.** A blank looks like a layout bug or a value that still loads.

**Renderer.** Cells, description lists and facts draw the dash themselves when they get no value.

### 11. States are distinct, all the way to the screen

**Rule.** A read ends in one of four states: loading, failed, empty, or the content. Each state looks
different. The heading of a failure is what the server answered (refused, nothing there, not
answering). The diagnostic is below the heading, with a way to try again. A failed read of secondary
data is a warning about part of the page, not the failure of the page.

**Why.** "Nothing here" must never be shown for a read that failed or that has not come back.

**Renderer.** Model the read as those four states (`PageState`; a table draws them itself, under its
heads). Never draw empty during a load.

### 12. A form never changes height

**Rule.** A mark at the end of a field's control shows that the field has a problem. The message opens
from the mark. A form shows the count of its issues beside its verb. Nothing is inserted under a field.
Issues have a tone: critical stops the submit, warning does not.

**Why.** Text that appears under fields moves the form while the reader uses it.

**Renderer.** Reserve the room for the mark inside the control. The issue shape is the same one that
sokkel-api sends.

### 13. A blocked action says why, a busy one keeps its place

**Rule.** A control that cannot act now is disabled with a reason. The reason is shown on hover and on
keyboard focus, and the keyboard can still reach the control. A control whose work is in progress shows
a spinner in the place of its icon. It keeps its label, look and focus, and ignores presses.

**Why.** If a disabled button gives no reason, the reader does not know what to do. If a button moves or
loses focus while it is busy, the reader loses their place.

**Renderer.** Keep the widget focusable while it ignores presses.

### 14. One table for every listing

**Rule.** Every listing and table, short or long, flat or a tree, is the one table part. Its columns
resize by default. When its own box is narrower than its stack width, its rows become cards.

**Why.** One fix reaches every listing. Every listing sorts, selects and moves by the keyboard in the
same way.

**Renderer.** Build one table widget with a `list` variant. Never draw a listing by hand.

### 15. One engine per job

**Rule.** Each kind of drawing has exactly one engine in a renderer. There is one engine for each of
these jobs:

- charts
- maps
- interactive graphs
- terminals
- live video
- diagrams written as text
- formulas
- dragging.

Sparklines are plain drawing.

**Why.** Two engines for one job give two looks, two sets of bugs and twice the size.

**Renderer.** sokkel-ui names its engines in its plan. sokkel-egui selects its own engine for each job
(the painter for charts, one map crate) and does not change it.

### 16. Words are the app's to translate, and follow their context

**Rule.** Every word that a part says is an option with an English default, in American English. Words
follow their context. An action in a page does not repeat the noun that the page already names (on Runs,
"New" and "Search", not "New run"). The noun stays where nothing around it names the thing:

- the title of a dialog
- global navigation
- the command palette
- the name of an icon-only button
- an action among siblings that make different things ("New folder" beside "Upload files").

**Why.** Apps ship in other languages, and repeated nouns are noise.

**Renderer.** Every part takes a `words` set with the keys and defaults of the spec, and the check
compares them.

### 17. Keys are named by what they type

**Rule.** A shortcut names its key by the character that the key types (`?`, `/`, `*`). Thus it works on
a Norwegian keyboard and on an American one. `Mod` is Cmd on a Mac and Ctrl elsewhere. A shortcut does
nothing while the reader types in a field, or while it is under an overlay, unless its binding asks for
this.

**Why.** A layout that needs Alt for `[` or `/` must not lose the keys of the app.

**Renderer.** Match the typed character, not the physical key code. In a terminal (sokkel-tui), these
rules also apply:

- `Mod` is Ctrl on every system, because Cmd almost never reaches the program.
- No binding is an Alt chord, because the Option or Alt of a terminal is often Meta or types a character.
- No part takes `[` or `]` as its primary key. With Option as Meta, a Norwegian keyboard cannot type
  them. A part that offers one of them keeps a second key for it.
- Some moves are on Alt with an arrow in a spec (a place or a frame, earlier or later). Others are on
  buttons on a row that reads as a row of a menu. In a terminal, both kinds of move are on `,` and `.`.
- A move that a spec gives to the plain arrows on a focused handle keeps the arrows. It is on `,` and `.`
  too.
- A larger step on Shift with an arrow takes Shift where the terminal reports it. It also takes keys that
  reach every terminal unmodified: PageUp and PageDown. Where a point moves both ways, Home and End move
  it across (the cell rules in `index.json`).

### 18. Fix the part, never the example

**Rule.** When something looks wrong in one app or story, the fix goes into the part, or the part gets a
new option. An app never patches the size, spacing or shape of a part locally.

**Why.** A local patch fixes one screen and leaves the bug for the next screen, on every target.

**Renderer.** If a renderer cannot meet the spec, question the spec here. Never work around it in an
app.

### 19. The library knows no app

**Rule.** No renderer, spec or specimen names a product that uses it. Every example is the fictional
Tidevann workspace:

- jobs nightly-export, sync-inventory, rebuild-index, send-digest and import-orders
- run states
- people ada, grace, linus and margaret
- projects harbor, juniper and larkspur
- hosts on example.org.

**Why.** The design system is shared and will be open.

**Renderer.** Specimens use the fixtures in `specimens.json` only.

### 20. Paints come resolved

**Rule.** Every color and ring that a spec paints is drawn from the resolved paints
(`tokens.resolved.json`'s `paints`, keyed `<part>.<variant>.<state>.<piece>`). The renderer never mixes
them: it has no alpha, blend or `color-mix` of its own on those paths. Sizes stay in `sizes`, resolved
per density. A color that the app supplies at run time stays free (the color of a project, a chart
series, the fill of a row).

There is one exception, for a renderer that cannot blend (a terminal). It applies to the cells under a
layer with a scrim (a dialog, a drawer, the palette). The renderer flattens those cells under the
resolved color of the scrim at run time, because they can hold the app's own run-time colors. This is
the only blend that such a renderer does. It is sRGB source-over, as the browser composites
(`index.json`, `colorDepth.underLayer`).

**Why.** Two renderers that mix the same expression in different spaces draw different colors (a gamma
blend is not an oklch mix). When the expression is resolved once, the colors are the same.
`verify-colors` compares the resolved paints with what Chromium draws.

**Renderer.** sokkel-ui keeps its expressions in classes (`hover:bg-primary-hover`), and its parts test
checks that each one is the expression of the spec. sokkel-egui reads `paints`, and a check fails a
widget that mixes on a painted path.

### 21. In cells, a row is a line

**Rule.** A renderer with a cell grid (a terminal) lays parts out in rows and columns, never in px.

- **Heights.** A control, a row, a bar and a head is one row, whatever its px height.
- **Widths.** A horizontal length is `round(px / 8.4)` columns, and at least 1 where it is not 0.
- **Room.** The room between stacked pieces is whole blank rows. Density changes blank rows and side
  padding, never the height of a row.
- **Breakpoints.** The breakpoints are 90, 120 and 150 columns. Specimens are drawn at 60x20, 80x24,
  120x40 and 200x50.
- **Text.** Text keeps, from its role, what the cell table gives it: bold or not, italic or not, and the
  ink of the piece.
- **Corners.** Corners are rounded where the corner role is above 0, and square at 0.
- **Edges.** A one-row control has no room for an edge above and below it. It draws its edge as
  one-eighth blocks at its ends (`edge-start` and `edge-end`, `▏` and `▕`). They are inside its padding,
  in the flat color of the edge. In ASCII they are brackets.
- **Focus on a control.** Outside a cell there is no room for the focus outline either. Keyboard focus on
  a one-row control is a bar in `ring` (`focus-ring-start` and `focus-ring-end`, `┃`; `>` and `<` in
  ASCII). The bar is in the cell beside each end, outside the width of the control. That cell is the
  one-column gap that is kept between controls, as `focus-ring-offset` keeps the outline off the box.
  Without color, the control is in reverse video.
- **Focus on a row.** A row of a table or a list takes `focus-mark` in `ring` at its start. Thus a
  focused row and a selected row stay different, as they do on the web.
- **Pulses.** A pulse (the live pulse of a status dot or a glow) is drawn still, as where motion is
  reduced. It never steps between inks. A part that is drawn in this way is built.
- **Pictures.** A picture (the frame of a video, a poster, a crop) has no cell form. A renderer that
  cannot draw it leaves the cells of the picture to the app. It draws the rest of the part around and
  over them. A picture of a fixed shape takes its rows from its columns by the shape of the cell. A row
  is two columns tall (`pxPerRow`).
- **Held controls.** Some controls act while they are held. Where the terminal does not report the
  release of a key, such a control acts while presses continue to come. It stops 500 ms after the last
  press.

**Why.** A terminal has one type size and whole cells. If px divided a part, the part would be on half
rows. A cell cannot pulse without a blend. A terminal shows a picture only through a graphics protocol
that many terminals do not have. Most terminals report the press of a key and its repeats, but never its
release.

Without its edge, an outline button looks like a ghost button. A ring drawn in the control's own cells
would hide the edge where the ring and the ground are one color.

**Renderer.** Read the `cells` of `index.json` and the `cells` of each part. Draw glyphs from
`glyphs.json` in the form that the terminal can show.

### 22. Color at the terminal's depth, meaning without it

**Rule.** A renderer that cannot blend draws the opaque form of each paint. There are two forms:

- `flat` is each field laid over the surface that the piece stands on (the `standsOn` of its spec).
- `faded` is the paint drawn at the opacity of a fading state. It is never the faint attribute of the
  terminal.

A part can be drawn on a surface other than the one it stands on, where its spec names that surface in
`alsoStandsOn`. Its paints then take their opaque forms for that surface (`flatOn`, `fadedOn`).

The color depth of the terminal decides the colors:

- **256 colors.** Each opaque color is the nearest of xterm's fixed indices 16 to 255 in OKLab. It is
  never 0 to 15, which the terminal's own theme sets.
- **Sixteen colors.** The sixteen ANSI colors stand for the `ansi-*` tokens, the colors that a sokkel
  `TerminalView` shows for them. A paint takes its index by role, never by nearness
  (`colorDepth.ansi16.paints`), as the list below shows. Thus a part means the same, whatever the theme
  of the terminal.
- **No color** (`NO_COLOR`). Every state is shown by its words and its glyphs. Only bold, reverse and
  underline remain.

In sixteen colors, the roles take these colors:

- the critical tones: red
- warning: yellow
- good: green
- info, primary and the ring: blue
- the quiet inks: bright black
- grounds and inks: the terminal's own defaults
- hover, the accent and a selection: reverse video.

Under a layer with a scrim, truecolor and 256 colors flatten each cell at run time (the one exception of
principle 20). Sixteen colors and no color draw it in two fixed colors (`colorDepth.underLayer`).

**Why.** Principle 20 applies in a terminal too: the resolver makes the blend, and the blend is checked
against the browser. A state that only color shows is lost on a terminal without color, as principle 11
says of states in general.

**Renderer.** Read `paints[...].flat[field]`, or `flatOn[surface][field]` over another surface that the
spec names. If there is no such form, read the field. Take the depth from the environment (`NO_COLOR`,
`COLORTERM`). Never assume it.

### 23. A tip a renderer cannot float is said in the status line

**Rule.** This rule is for a renderer without floating boxes (a terminal, where there may be no
pointer). While a control has keyboard focus, the note of the status line shows the words of its
tooltip. For a disabled control, the note shows its reason (principle 13). The keys of the control come
after these words. The note shows the issues of a field in the same way while its control has focus.

**Why.** A reader never sees a tip under a pointer that never moves. A reason that no one can read does
not help the reader.

**Renderer.** The status line shows the tip of the focused control in the place of its note. When focus
moves on, it shows the note again.

In a frame with no foot, the status line stands over the foot rows of the content while it has something
to say. This can be a tip, a reason, the issues of a field, the note of a key sequence, or what a move
said. It is over the page, and under the sheets, the drawer and the dialogs. The page keeps its rows and
its place (the cells note of patterns/shell).

### 24. One catalog translates every renderer

**Rule.** Every word that a part says has a message id, `<part>.<word>` (`dataTable.rows`,
`callBar.leave`). Its English is an ICU MessageFormat string in the catalogs of sokkel-ui. The contract
carries those catalogs as `messages/en.json`, at the pinned commit. The `messages` of each spec name the
id and the English of each of its words.

Renderers key their strings by these ids and read the same ICU catalogs. The translation of an app is
spread over the English catalog. Thus one translation serves every renderer. A word that a part takes
from another part keeps the id of that part (`field.required`), so it is translated once.

A word that the app gives to a part has priority over the word of the catalog. Some renderers cannot
tell a word that the app gave from the English default that they hold (a words struct filled with
English). There, a word that is still at its English default is read from the catalog (sokkel-egui's
proposal f87).

**Why.** An app that ships in another language translates the library once, not once per renderer. The
words of a renderer cannot drift from the words of the web.

**Renderer.** sokkel-ui resolves words through `LocaleProvider` and `useWords` (the part's own `words`,
then the catalog, then English). sokkel-egui and sokkel-tui look up each word by its id in the catalog
that the app gives. If the word is not there, they use `messages/en.json`. They format the word with an
ICU MessageFormat library in the locale of the app. Plurals follow the rules of the locale, and
`{count, number}` is grouped as the locale groups.

sokkel-gpui looks up words in the same way, and formats them in the locale of the app with CLDR data
(ICU4X). Plurals, numbers and days follow the rules of the locale. A message that the catalog does not
have is in English, and so are its numbers and days.

### 25. A native renderer reaches the same meaning its own way

**Rule.** Where a platform forces it, a renderer reaches the meaning of the spec by its own means. The
spec names the allowance in the text of the part (its anatomy, options, states or keys). It names the
way of the renderer in `rendererSpecific`.

These are allowed:

- state that the app holds and hands in each pass, where the web holds it in the part. Examples are an
  open settings dialog, the hidden series of a legend and the clock of a narration
- events answered through the app's own values in place of callbacks (sokkel-egui's proposal f80)
- work that the app does, where the renderer has no platform for it (a recording, a microphone, a file
  export, full screen)
- files dropped over the window
- a touch screen learned from the first touch
- math or a diagram drawn as its source
- a part in a sentence drawn under its block
- allowed HTML drawn in markdown's own looks
- a held drag that lifts with its first move, where the drag engine starts on a move
- a remembered layout shared by the app's own windows
- a glow shaded at the vertices of a mesh, where there is no shading per pixel
- a glow drawn as stacked lines, where there is no blur
- a map that does not turn, where its engine cannot turn it, with its compass staying north
- the corners of a picture rounded by painting over them, where clipping is to rectangles only
- a quiet line of words taken as text in its look
- an overlay held to what senses no press, where presses cannot pass through it
- a row given to a screen reader as one node, in the words and order of the web
- a value held in the platform's own types (an instant as milliseconds, the days of a repeat rule as
  days)
- a title or a name the spec gives no control taken as text
- marks drawn in one pass that read the clock as they are drawn, for a shared clock
- a finger hit area taken by a trigger that the app draws itself, where a tooltip comes after the
  trigger is sensed
- the figures of the kiosk taken as the stats themselves
- in cells, the font of the terminal as the scale of the kiosk, and the sheet of the panel under the top
  bar
- emoji sequences left out, where text is not shaped
- a layout read a pass late
- the renderer's own story paths.

It is never allowed to show a reader fewer words or states. It is also never allowed to give a reader
less to reach them with. This includes what a screen reader hears, a keyboard stop, and a word or a
state that the spec names. Those stay drift, and the part stays partial for that renderer until they are drawn.

**Why.** A contract could ask every renderer to work as a browser does. Native renderers would then have
to do what their platform cannot do. A contract could also let renderers leave out what a reader needs.
The renderers would then mean different things.

**Renderer.** Read the allowance in the text of the part before you call a difference drift. A
difference that the text does not allow is drift. Record it with what is drawn today.

### 26. The keyboard keeps its place

**Rule.** When the control with the keyboard focus goes away, another control near it gets the focus. A
control goes away when its press removes it, replaces it, hides it or disables it. A part that knows
the best place moves the focus itself: a closed tab gives it to the tab shown next, and a closed dialog
gives it to the control that opened it. If the part does not, the frame of the app does.

- The focus moves only for a person who used a key last. After a press with a pointer it does not move.
- A held key acts one time. A held Enter does not press the next Remove button, and a held Delete does not
  remove the next row. The focus moves after the key is up, or the repeats of the key do nothing.
- A control that is disabled for a short time gets the focus back. An example is Save while it saves.
- The focus never goes from a text field to a button, because the person can still be typing.
- It stays in the same dialog. When the dialog or menu closes and the control that opened it is gone
  too, it goes to a control near that one. An example is the next row, after a dialog deletes a row.
- If nothing is left near it, it goes to the start of the page or to no control.

**Why.** Without this rule the focus goes to nothing. The next key then does nothing, and Tab can start
again at the top of the page.

**Renderer.** sokkel-ui does this in `useKeepFocus`, which `Shell` and the sign-in pages use. It takes
the nearest control on the screen in the smallest area that is still there. sokkel-gpui does this in
`root`, for each window. It takes the next control in the order of Tab, then the one before. A part names
a better place with `parts::keep_focus`.
