# Specimens

Specimens are a fixed list of stories that every renderer draws, and that a person compares by eye. **A
specimen's id is a Storybook story path**: title and story name, exactly as sokkel-ui's sidebar shows them
(`Primitives/Actions/Button/Variants`). The egui storybook has a story at the same path, so the two captures
pair by name with no mapping file. The list is [`specimens.json`](specimens.json).

Both sides capture only the canvas of the story, never the chrome of the storybook. Motion is stopped, the
scale is 2, and the file is `{slug}--{theme}-{scheme}-{density}.png`. The slug is the id in lower case, with `/`
and spaces turned into `_`. The snapshot test of sokkel-egui already names its files in this way.

A storybook can name its stories in its own way. sokkel-egui names them in words, grouped as the library's parts
are: `Primitives/Menus/Dropdown menu`. Such a renderer gives its path beside the id, in the `paths` of the
specimen, keyed by the repository of the renderer. The `sources` of a part name the files of a renderer in the
same way. The renderer names its captures by the slug of that path.

The id stays the id of sokkel-ui. The spec of a part names the story of a renderer in its `sources`
(sokkel-egui's proposal f50).

Specimens fail nothing. A person looks at them when a check passes but something still looks wrong. The owner
looks at them to judge whether egui follows the design.

## The matrices

| Matrix | Themes | Schemes | Densities | For |
|---|---|---|---|---|
| full | tidevann, paper, contrast | light, dark | regular, compact | Static states: does the part draw every theme and density the same |
| pair | tidevann | light, dark | regular | Interaction states (hover, focus, press) and narrow widths: does it behave the same |

The three themes are selected because they are very different. **tidevann** is the base that defines every token.
**paper** has warm surfaces and an amber ink, and takes its surfaces from `derived`. **contrast** has pure
grounds, strong edges, and the most colors outside sRGB. There, egui clips, and a P3 screen shows the web more
vivid.

## The list

Where an existing story already is the board, that story is used. The content is what the story of sokkel-ui
draws (its data and doc comment). The egui story at that path draws the same. Three are **new**: sokkel-ui adds
them under the real title, from the fixtures in `specimens.json`.

| Story path | Matrix | Shows |
|---|---|---|
| Primitives/Actions/Button/Variants | full; pair for 12 interaction captures | variants at rest; then hover on six, keyboard focus on three, press on three |
| Primitives/Actions/Button/States | full | disabled, disabled outline, invalid, busy |
| Primitives/Actions/Button/Busy | full | busy at each size, with and without an icon |
| Primitives/Actions/Button/Reason | full; pair with focus | reasoned buttons; with keyboard focus, the reason in its tooltip |
| Primitives/Actions/Button/Sizes (new) | full; pair at 390 | xs to lg by label, icon and label, icon at the end, icon only; at 390 the finger heights |
| Primitives/Actions/Icon button/Variants | full | each variant at each size |
| Primitives/Inputs/Text field/Plain | full; pair with hover and focus | a plain field |
| Primitives/Inputs/Text field/With help | full | help under the control |
| Primitives/Inputs/Text field/Error | full; pair with focus | the issue mark; with focus, the 3px ring (focus only) |
| Primitives/Inputs/Text field/Multiline | full | a text area |
| Primitives/Inputs/Text field/States (new) | full | placeholder, disabled, read only, warning |
| Primitives/Inputs/Text field/Issue open (new) | full | the popover open with a detail and an action |
| Patterns/Data table/Sorted | full; pair with hover and active | 500 runs sorted by duration; a hovered row; the active row with keyboard focus |
| Patterns/Data table/Selection | full | three selected and the bar |
| Patterns/Data table/Stack width | full | a list as cards below its own stack width |
| Patterns/Data table/Empty | full | the heads and the words |
| Patterns/Data table/Loading | full | placeholder rows |
| Patterns/Data table/Stacked cards | full | cards at every width, a lead that opens the row, cards as tall as their notes |
| Patterns/Data table/Bands | pair | columns in bands, and the list's own search in its bar |
| Patterns/States/In a table | full | a refused read in a table's place, with Try again |
| Patterns/Rail/Expanded | full; pair with hover and edge focus | titled groups, the active bar, counts and a dot, the account; an entry under the pointer; the edge's line on keyboard focus |
| Patterns/Rail/Collapsed | full | icons alone, counts over them, rules for the group titles |
| Patterns/Rail/Described | full | a second line under each label |
| Patterns/Rail/Nested | full | a parent unfolded over the active entry, another folded beside its chevron |
| Patterns/Rail/Counts | full | the strip: icons over labels, counts at their corners, a dot |
| Patterns/Rail/Places above | full | a body's tree under the places, no row back |
| Patterns/Top bar/Current | full; pair at 390; pair with hover and focus | the trail to the current screen and the palette's button; at 390 the last crumb and the icon; the button hovered and focused |
| Patterns/Top bar/Ancestors | full; pair at 390 | the trail ending at the screen above; at 390 the way back |
| Patterns/Status line/Tones | full | each tone, the live dot, code and plain facts |
| Patterns/Page header/Actions | full | a title with its count and two actions, the primary last |
| Patterns/Page header/Details | full; pair at 390 | the name over its code, a sentence, facts and three actions; at 390 the actions under the title |
| Patterns/Page header/Folding | full; pair at 390 | five items before the primary; at 390 they fold into More |
| Patterns/Sections/Boxed | full | a page of boxed sections, each with its head bar |
| Patterns/Sections/Flat | full | the same page with flat headings over rules |
| Patterns/Sections/Critical | full | the critical box's rule and mark; a body on the graph's dot grid |
| Patterns/States/Page state | full | loading, refused, missing, not answering, empty, an empty state with its way in |
| Patterns/States/Secondary read | full | a side read failing in the warning tone beside the page's own content |
| Patterns/States/Failed page | pair | the failure as the page's heading |
| Primitives/Inputs/Select/Variants | full; pair with hover and focus | default and sm triggers and a placeholder, each as wide as its widest label; the trigger hovered (a look only in dark) and focused |
| Primitives/Inputs/Select/States | full | disabled, invalid with its placeholder, no options yet |
| Primitives/Inputs/Select/Quiet | full | the quiet trigger at default and sm |
| Primitives/Inputs/Select/Open | full; pair at 390; pair with a row highlighted | the list open with the chosen row's check; at 390 finger-tall rows; a row under the pointer |
| Patterns/Board/Cards | full | cards from a title alone to the fullest: a code, labels, a due date overdue and due today, a finished one, the selected card |
| Patterns/Board/Columns | full | an empty column with its words, one under its limit, one past its limit in the warning tone; each with its Add item foot |
| Apps/Board/Swimlanes | pair | the board in lanes by project, each lane's header with its fold button and count |
| Primitives/Feedback/Toast/Plain | full | a toast with no type, its description and the close |
| Primitives/Feedback/Toast/Error With Action | full | an error toast with its mark, its description and an outline action |
| Primitives/Feedback/Toast/Stacked | full | three toasts stacked, the loading one in front and two peeking behind it, smaller |
| Primitives/Inputs/Select field/Icons and details | full | an option's icon in the trigger |
| Primitives/Inputs/Select field/Two-line options | full | the chosen option's detail in the trigger |
| Themes/Theme picker/Basic | full | the theme select with the chosen theme's swatch |
| Primitives/Overlays/Tooltip/Opened | full | the box above its trigger, with its arrow |
| Primitives/Overlays/Tooltip/With Shortcut | full | a box holding a key |
| Primitives/Overlays/Tooltip/Trigger | pair with hover and focus | the box after the delay, and at once on keyboard focus |
| Primitives/Menus/DropdownMenu/Row Actions | full; pair at 390; pair with highlight and destructive | icons, keys, a submenu row, a destructive row; at 390 finger-tall rows; a row and the destructive row under the pointer |
| Primitives/Menus/DropdownMenu/Items | full | check and radio rows, the gutter, inset, disabled and destructive rows |
| Primitives/Menus/DropdownMenu/Checks | full | checks and plain rows, as wide as the longest |
| Primitives/Menus/DropdownMenu/Submenus | full | two levels of submenus |
| Patterns/Dialogs/Confirm | full; pair at 390 | a ConfirmDialog, 384 wide, a destructive answer; at 390 still a box sized to its content |
| Patterns/Dialogs/Rename | full; pair with focus | a sm dialog with a shut confirm; with keyboard focus on it, its reason in the tooltip |
| Patterns/Dialogs/Busy | full | the confirm's spinner and busy label, Cancel disabled |
| Patterns/Dialogs/Run log | full | nothing to confirm: the corner close, actions alone in the footer |
| Patterns/Dialogs/Nested | full | a ConfirmDialog over a dialog that wears the nested shade |
| Patterns/Dialogs/Long content | pair; pair at 390 | a body that scrolls under its footer; at 390 a full-screen sheet |
| Apps/Settings/Dialog | full; pair at 390; pair with an entry hovered and the reset asked | the settings dialog on General; at 390 the section with Back; an entry under the pointer; the reset's ConfirmDialog over it |
| Apps/Settings/Search | full | the column and the pane narrowed by a search |
| Apps/Settings/No reset | full | a section with reset false: no Reset to defaults |
| Apps/Settings/Synced | full | the app's own footer note and a reset of every setting |
| Patterns/Command palette/Long | full; pair at 390 | groups, icons, hints, codes and keys, the list scrolling; at 390 finger-tall rows |
| Patterns/Command palette/Summaries | full; pair at 390 | a meta at each row's end, one in the critical ink (metaTone); at 390 folded under the label |
| Patterns/Command palette/Chooser | full | two-line rows, a critical second line, a hint in the warning ink |
| Patterns/Command palette/Foot | full | the strip at the foot |
| Patterns/Command palette/No match | full | No command matches. |
| Patterns/Command palette/Refused | pair with a row active and a command refused | the muted wash under the pointer; a refused command's words under the rows, the palette still open |
| Patterns/Shell/Search field | full; pair at 390 | the whole frame; at 390 the menu button, the last crumb, the palette icon |
| Patterns/Shell/Drawer | pair | the drawer open at 390 |
| Apps/Settings/Navbar | pair; pair at 390 | the settings dialog; at 390 a full-screen sheet on its list |
| Patterns/Run timeline/Month | full; pair at 390 | thirty days: the legend, day ticks, marks in each state's color, hollow upcoming runs, the Now line; at 390 the narrow names' column |
| Patterns/Run timeline/Day | full | one day: runs as bars as long as they took, hours along the ruler |
| Patterns/Run timeline/Shift | pair with a name hovered and the handle focused | a lane chosen with its handle and the hint; another name under the pointer; the handle with keyboard focus |
| Apps/Workspace/Schedules | pair | the timeline in a schedules page |
| Patterns/Clip timeline/Two tracks | full | a video and an audio track, read-only: the corner, the ruler, a waveform, the playhead |
| Patterns/Clip timeline/Editor | full; pair at 390 | four tracks with toggles, every kind's color, a dashed title, chosen clips; at 390 the narrow headers and sideways scroll |
| Patterns/Clip timeline/Locked tracks | full | a locked lane's shade, hidden and muted tracks' faint clips |
| Patterns/Clip timeline/Close zoom | full | frame ticks with minor ticks between |
| Patterns/Clip timeline/Short room | pair | the ruler, headers and corner pinned in a short room |
| Patterns/Emoji picker/Inline | full; pair with a cell hovered | Recent and the groups, the tone button, the current tab |
| Patterns/Emoji picker/Search | full | Search results for heart |
| Patterns/Emoji picker/No match | full | No emoji found |
| Patterns/Emoji picker/Skin tone | full | the medium tone chosen |
| Patterns/Emoji picker/Popover | pair | the picker in a popover over its trigger |
| Patterns/Reaction bar/Quick | full; pair with hover and focus | the quick reactions and the more button, framed |
| Patterns/Reaction bar/Selected | full | two given, pressed |
| Patterns/Reaction bar/Toolbar | full | sm, unframed |
| Patterns/Reaction bar/More | pair | the full picker open over the bar |
| Patterns/Reaction bar/Reaction counts | full | chips with counts, yours marked, the add button |
| Patterns/Composer/States | full; pair with focus in the text | stacked: empty, with files and a picture, busy, disabled; the edge and ring in `ring` with focus |
| Patterns/Composer/Inline | full; pair at 390 | the pill empty and with a short question; a wrapping question and a file open into the box; at 390 finger heights |
| Patterns/Composer/Uploads | full | upload rings and spinners, a recording and a video, Send waiting |
| Patterns/Composer/Mentions | pair | the suggestions at the caret |
| Patterns/Message composer/Empty | full; pair with hover and focus | the row with the toolbar hidden, Send faint; an action hovered, add focused |
| Patterns/Message composer/Formatting | full; pair at 390 | the toolbar, Write and Preview; at 390 More and one Preview action |
| Patterns/Message composer/Code languages | pair | the code block's menu open |
| Patterns/Message composer/JSON preview | full | a json fence in Preview |
| Patterns/Message composer/Thread reply | full | Also send to and the schedule chevron |
| Patterns/Call bar/Plain | full; pair with hover and focus; pair at 390 | every control on the floating bar, Leave as a pill; a control hovered, Mute focused; at 390 share and the hand in more |
| Patterns/Call bar/Muted and off | full | the microphone and the camera in the critical tone, share and the hand pressed |
| Patterns/Call bar/Device menu | pair | the microphone's devices, the ones in use checked |
| Patterns/Call bar/Reactions | pair | the reaction bar over the call bar |
| Patterns/Call bar/More menu | pair | the app's rows, captions checked |
| Patterns/Call bar/Docked | full | the strip on the background, a rule on top |
| Patterns/Call bar/Over a call | pair | the bar over a call's tiles |
| Patterns/Call tile/Picture | full | a tile, the picture sized to it |
| Patterns/Call tile/Muted and hand raised | full | the marks before the names; initials |
| Patterns/Call tile/Sizes | pair | small tiles, the pictures at 64 |
| Patterns/Call tile/Video | full | video filling the tile |
| Patterns/Letter/Folded | full; pair with focus | a folded letter's head on one line; its focus ring |
| Patterns/Letter/Open | full; pair at 390 | an open letter, its recipients, the paperclip; at 390 no address, no indent |
| Patterns/Letter/Thread | full | folded, open, and the latest with a head that is no button |
| Patterns/Detail pane/Facts | full | a run's facts |
| Patterns/Detail pane/Sections | full | facts, steps, then the verbs |
| Patterns/Detail pane/Summary | pair | a sentence over its facts, and a diff |
| Patterns/Board item panel/Checklist | full; pair with hover and focus | 2/4 done, the bar half full, done steps quiet and struck through |
| Patterns/Board item panel/Item | full | a work item in full |
| Primitives/Inputs/Date field/Plain | full; pair with focus | a date with a value, an empty optional one with its format as the placeholder, a required one and one read only |
| Primitives/Inputs/Date field/Formats | full | the same day as YYYY-MM-DD, DD.MM.YYYY and MM/DD/YYYY |
| Primitives/Inputs/Date field/Bounds | full | a date before min, said at once by the critical edge and the issue mark; one within the bounds |
| Primitives/Inputs/Date field/Open | pair | the calendar open on the chosen day: the day filled, today marked, the days outside the bounds shut |
| Patterns/Dashboard panels/Stat tiles | full; pair with phone | values inked by thresholds, tiles filled by them, a trend behind the value, a change with what it is against, one with no data; a title cut short |
| Patterns/Dashboard panels/Panel menus | pair | a panel's and a tile's menu buttons in their heads; one menu open at the button's end |
| Patterns/Dashboard panels/Panel states | full | no data, a failed query with Retry and the raw message folded away, and figures kept but stale, on a stat tile, a panel and a chart panel |
| Patterns/Dashboard panels/Chart panels | full | chart panels in the frame: heads with titles and subtitles, the tools, padded content |
| Patterns/Dashboard panels/Figure hierarchy | pair | the three hierarchy options side by side: inked values, a fill only past a threshold, a quiet strip over plain tiles |
| Patterns/Editor/Code editor | full; pair with focus | editors in fields: YAML with a line that fails the check, a read-only JSON record, plain text without line numbers |
| Patterns/Editor/One line | full; pair with phone | a query on one line at a control's height |
| Patterns/Editor/Folding | full | a JSON record with the fold gutter and search |
| Patterns/Editor/Search | full | a read-only run log at sm, the find bar open with matches washed, the current one stronger |
| Patterns/Editor/Marks at paths | full | findings underlined on their values in the tones, dots in the lint gutter |
| Patterns/Editor/jq | full | a jq filter: keywords, strings, fields and variables colored, a ranged error underlined |
| Patterns/Editor/Languages | pair | sQL, shell and Jinja, each loaded on first use |
| Patterns/Editor/Schema | full | yAML checked against a schema: issues underlined with messages |
| Patterns/Editor/Markdown | full | a note at lg, wrapped: headings, emphasis, code, lists, quotes, links, [[links]] and #tags colored |
| Patterns/Editor/Caret line | full | activeLine always beside the default: the caret's line shaded without focus |
| Foundations/Code colors/Languages | full | every code-* color across the sample languages |
| Patterns/Dashboard panels/Targets | full | readings toward a target: the meter under each value, the reading filled in, a tick at the target and its value written out; one over its target, one with its own range, one with no data and no meter |
| Charts/Chart/Stacked | full | runs per job stacked by state in each run state's status color (statuses) |
| Charts/Chart/Palette | pair | series and slices in an app's palette in place of the theme's order |
| Charts/Line/Two series | full; pair with hover and focus | two lines over the day, the axes, grid and the legend under the chart |
| Charts/Frame/Legend list | full | the legend as a wrapped row, one series switched off: hollow swatch, struck label, 60 percent |
| Charts/Frame/Legend table | full | the legend as a table of each series' min, max, avg and current |
| Patterns/Dashboard panels/Time series | full | lines over fading areas, percentiles with a dashed threshold line in critical and a legend table, stacked areas, and steps |
| Patterns/Dashboard panels/Variables bar | full | variables as labeled chips, two choosing from a list and one a toggle, then the range and the refresh at the bar's end |
| Patterns/Dashboard panels/Time range | full | the picker open: presets with the chosen one on secondary, the custom column over two months, Apply waiting |
| Patterns/Dashboard panels/Range with times | full | a custom span with times: its ends in primary, the days between on muted, Start time and End time, Apply ready |
| Patterns/Dashboard panels/Range limits | full | max and maxDays: the longer presets turned off, the longest words, the days after max shut |
| Patterns/Dashboard panels/Rows | full | an open row over its dense grid of tiles; a collapsed row with its count |
| Charts/Scorecard/Solid | pair | thresholdLegend as one strip (bar layout) under a scorecard |
| Patterns/Dashboard panels/Gauges | full | gauge panels on arcs: the threshold steps as a band outside each arc, the reading filled and written in its step's color with a word under it |
| Patterns/Dashboard panels/Gauges | full | a bar gauge beside the dials: a row a reading, the name, a gradient bar in its step's color and the figure |
| Charts/Gauges/Ring | pair | the ring dial: a full circle from the top, the figure on the center with its label under it |
| Charts/Gauges/Half | pair | the half dial for a row of stat tiles, the steps' band outside it |
| Charts/Gauges/Bands | pair | the bands dial: the steps' colors as the arc itself and a pointer at the reading in its color |
| Charts/Gauges/Needle | pair | the needle dial: the steps as a thin band, ticks with round figures, the needle over its anchor and the figure under it |
| Patterns/Dashboard panels/Heatmap | full | heatmap panels: runs by hour and duration on the one-token warning scale and on a scale of several tokens, and runs by weekday and hour with the first row at the top; the scale beside each grid |
| Charts/Heatmap/By hour | pair | runs per hour and duration, each cell shaded from the card toward warning, the scale at the end |
| Charts/Bars/Stacked | pair | bars stacked by run state in each state's status color, parted by the card's edge, the stack rounded at its top alone |
| Charts/Bars/Quiet | pair | quiet bars: no value axis and no grid lines, the runs named in the code face under them |
| Charts/Area/Stacked | pair | stacked areas, each its color at 55 percent over the card under its line |
| Patterns/Feedback/Banner | full | a critical banner with actions and the dismiss, a warning one, and an info one with actions: each tone's wash, its rule under it and its ink |
| Patterns/Feedback/Problem | pair | problems with a title, a detail with code, the technical words folded away, and actions |
| Patterns/Side panel/Tabs | full | a run's Details, Log and Outputs as the panel's tabs, the log shown |
| Patterns/Data/JSON tree | pair | a record drawn as a JSON tree |
| Primitives/Inputs/Secret field/Not set | full | a masked input with Show |
| Primitives/Inputs/Secret field/Set | pair | a secret already set: sealed, when it was set, and Replace |
| Primitives/Inputs/Time field/Plain | full | the time field as its Plain story draws it |
| Primitives/Inputs/Time field/Open | pair | the time field open, as its Open story draws it |
| Patterns/Answers/Unanswered | full | a yes or no question not answered yet |
| Patterns/Answers/Computed | pair | a value the form works out, read only |
| Patterns/Repeated group/Steps | full | a repeated group of steps, each a row the reader can add, remove and reorder |
| Patterns/Period picker/Every type | pair | a period picker for each type of period |
| Patterns/Tree/Tree select, open | pair | the tree select for one place open, its list unfolded at the chosen one |
| Primitives/Display/Badge/Variants | full | each badge variant at rest |
| Primitives/Display/Badge/Kinds | full | badges in each kind hue |
| Patterns/Chip/Tones | full | every tone, absent dashed |
| Patterns/Chip/Hues | full | the chart palette's five hues |
| Patterns/Chip/Kind hues | full | each kind color as a hue |
| Patterns/Chip/Control size | full | chips standing alone as controls, a toggle on |
| Patterns/Chip/Interactive | pair; with hover and focus | tags that filter, each with a remove button |
| Patterns/Chip/Toggles | full | toggles, those on edged in their ink |
| Patterns/Data/Stats | full | plain stats in a row: label, value, trend and dot |
| Patterns/Data/Stat tiles | full | stats as tiles, a large one among them |
| Patterns/Data/Description list | full | facts side by side, stacked and in a row; a missing value as a faint dash |
| Patterns/Data/Dense | pair | size sm in a narrow inspector |
| Patterns/States/Unfoldable | full | rows that unfold to their detail, one open |
| Primitives/Inputs/Choice list/Described | full | choices with a description under each, one chosen |
| Primitives/Inputs/Checkbox field/Plain | full | boxes with their labels, one ticked, one disabled |
| Primitives/Inputs/Checkbox field/List | full | a titled list of boxes, each with a line under its label |
| Primitives/Inputs/Checkbox field/Colored | pair | toggles with kind color dots, the label quiet while unticked |
| Primitives/Inputs/Checkbox field/Steps | pair | a checklist, the done step struck through and quiet |
| Primitives/Inputs/Checkbox field/Shut | pair; with focus | boxes shut with a reason, said in the tooltip on focus |
| Primitives/Inputs/Checkbox field/Critical | full | the acknowledgement a destructive step waits on |
| Primitives/Inputs/Checkbox/Variants | full | the bare box unchecked, checked, indeterminate, with a label |
| Primitives/Inputs/Switch field/Plain | full; with focus | settings on and off, a help mark with keyboard focus |
| Primitives/Inputs/Switch field/Reason | full | settings shut with a reason under the label |
| Primitives/Inputs/Switch/Variants | full | the bare switch off and on, at md and sm |
| Patterns/API link/Methods | full | an API path under each method |
| Patterns/Validation/Counts | full | issue counts: errors, warnings, both |
| Patterns/Server menu/Up | full | the server menu closed, the server up |
| Patterns/Server menu/Open | pair | the server menu open on its servers |
| Patterns/Server menu/Degraded | pair | the server menu with the server degraded |
| Patterns/Cards/Plain | full | item cards at rest: title, description, meta |
| Patterns/Cards/Selectable | pair | item cards to choose from, one chosen |
| Patterns/Drag and drop/Sortable grid | pair | a grid of tiles in the reader's order |
| Patterns/Drag and drop/Dashboard | full | arranging: each panel in its dashed outline, the grip, size and remove in its head |
| Patterns/Drag and drop/Widget palette | full | the palette over the arranged grid, the dashed end after the last panel |
| Patterns/Drag and drop/Edit mode | pair with Edit pressed | Reset shut at the default, Cancel and Done, the panels arranged with configure |
| Patterns/Prompt dialog/Open | full | the prompt asking for one value, open |
| Patterns/Prompt dialog/Validation | pair | the prompt refusing a value, its message under the field |
| Patterns/Prompt dialog/Secret | pair | the prompt asking for a secret, its value hidden |
| Charts/Candlestick/Candles | full | candles rising in good and falling in critical |
| Charts/Candlestick/With volume | pair | candles over volume bars |
| Charts/Candlestick/OHLC bars | pair | readings as open, high, low and close bars |
| Patterns/Docs/Callouts | full | each callout kind from its marker, and a plain quote |
| Patterns/Docs/Titled callouts | full | callouts titled by their first line, folded closed and open, further markers drawn as the nearest kind, an unknown one left a quote |
| Patterns/Docs/Vault note | pair | a note as a vault writes it: frontmatter left out, a comment not drawn, titled and folded callouts, a note embed, an image embed at a width, a highlight, Rust |
| Patterns/Docs/Linked notes | pair | links between notes, one to a missing note faint, and tags as chips |
| Patterns/Docs/Embeds | pair | a note's section drawn by the app, a note as a framed link, an image at a width, a file |
| Patterns/Docs/Properties | pair | frontmatter left out, and shown as YAML above the note |
| Patterns/Docs/Untrusted text | pair | text held to the app's rules: images as text, only listed schemes live, headings moved down |
| Patterns/Docs/From a tree | pair | a note drawn from its tree beside the tree |
| Primitives/Display/Group label/Over groups | full | labels over groups of entries, as a rail and a panel set them |
| Primitives/Display/Group label/On surfaces | full | the label on the page, a card, a well and an inset |

That is 169 stories across the full matrix (2028 captures) and 135 captures across the pair matrix
(270), **2298 per side**. A story counts once in the full matrix, however many entries name it. A pair entry
counts a capture per name in its `each`, or one capture without `each`. Each `also` of any entry counts in the
same way. `check.py` recounts them from `specimens.json`. It fails when the `count` there, this paragraph or this
list is not up to date.

## How a state is reached

Static states are what the story draws. A story cannot set a hover, a focus or a press. CSS cannot force `:hover`
or `:focus-visible`, and the stories of sokkel-ui must render the same without interaction. So the specimen gives
the steps, and the runner of each side does them. The file of the capture takes the name of the step
(`{slug}--{each}--...`).

| Step | Web (Playwright) | egui (egui_kittest) |
|---|---|---|
| hover | `locator.hover()` | the node's `hover()` |
| press | `mouse.down()` over it, held | a pointer-down held over the captured frame |
| click | `locator.click()` | the node's `click()`, frames run until settled |
| keyFocus | Tab until focused, so `:focus-visible` matches | Tab key events until the node has focus, so the last input kind is the keyboard |
| key | `keyboard.press` | a key event |
| resize | the viewport's width | the harness's size |

A target is a role and a name (`button:Run now`, `row:2`, `table`). Playwright's `getByRole` and kittest's
AccessKit queries both find it. If one side cannot find a part in this way, that is itself a finding.

## How each side renders

**sokkel-ui.** The stories already exist, except the three new ones. Those go into the existing story files. The
Playwright spec for this is a plan: `e2e/specimens.spec.ts` does not exist yet. It will go through the list and
do these steps:

1. It opens the iframe of each story with the globals
   `look:<theme>;theme:<scheme>;density:<density>;motion:reduce`, at the canvas size and `deviceScaleFactor: 2`.
2. It does the steps of the specimen.
3. It saves the canvas with `animations: 'disabled'` to `specimens/web/`.

The spec will run in CI on request, never locally, as the browser suites of sokkel-ui do.

**sokkel-egui.** This is a record: sokkel-egui is archived, and `tests/specimens.rs` was not made. There is one story per path in `examples/storybook`, which draws what the sokkel-ui story draws.
The snapshot test already renders one PNG per story path, so `tests/specimens.rs` only adds the matrix and the
steps. It does these things in order (egui proposal, Specimens):

1. `Harness::builder().with_size(canvas).with_pixels_per_point(2.0)`
2. the appearance
3. the steps
4. `run_steps`
5. the canvas into `specimens/egui/`.

**Side by side.** This is also a plan: `scripts/side-by-side.ts` does not exist yet. The script will read both
folders and `specimens.json`, and write one static page. There is a row per story and appearance, with web on
the left and egui on the right.

A toggle puts one over the other in the same place. This shows a shift of a pixel or a shade better than a
look from side to side. Filters select part, theme, scheme, density, and the captures missing on one side.

The page will first be a CI artifact of sokkel-design, and later a page beside the published Storybook of
sokkel-ui. Nothing is published today.
