# Street map

A quiet ground of streets for a map, for zoom 10 to 17: water, green areas, roads by class, borders, the names of places and the names of streets along them. One fixed look made of the theme's card and foreground, light or dark, so what stands on the map is what is seen; there is no style language. It is drawn from vector tiles or from streets the app has itself. The structured spec is [`street-map.json`](street-map.json).

It is a `preview` part that starts in sokkel-gpui. sokkel-ui's Positron and Dark, which come from OpenFreeMap, are what it looks like.

## Anatomy

| Piece | What it is |
|---|---|
| ground | Fills the map: foreground at 6 percent on card, in the dark card itself. |
| park | Parks and grass kept as parks. |
| wood | Woods. |
| water | Seas, lakes and rivers wide enough to be areas; a stream is a line in the same color, 0.8 wide at zoom 10 and 8 at zoom 20. Water in a tunnel is not drawn. |
| path | A path: a line 1 wide at zoom 13 and 10 at zoom 20. |
| street | A minor street, a service road or a track: a line without a casing, 1.8 wide at zoom 13 and 20 at zoom 20. Main roads out to zoom 11 and motorways out to zoom 6 are drawn as this too, 2 and 1.3 wide. |
| road | A main road (trunk, primary, secondary, tertiary) from zoom 11, 2 wide at zoom 10 and 20 at zoom 20 in a casing 3 and 23 wide; a motorway from zoom 6, 1.3 wide at zoom 6 and 30 at zoom 20 in a casing 3 and 40 wide. Every casing lies under every road, so roads that meet run into each other, and a plainer road lies under a grander one. Ends and joins are round. |
| tunnel | A road in a tunnel, under all other roads: a main road or a motorway keeps its casing, a street has none. |
| border | A country's border, 1 wide at zoom 3 and 2.5 at zoom 12; a region's dashed 3 on 2 widths, 0.8 wide at zoom 7 and 1.5 at zoom 11. One at sea or in dispute is not drawn. |
| place | The name of a country, a capital, a city, a town or a village, upright and centered on its place over the layers' marks, in a halo of the ground 1.2 wide. Larger places come first, and a name that would touch a layer's label or a larger place's is left out. |
| part | The name of a state, or of a suburb, a quarter, an island or a hamlet, in capitals, as a place's name else. |
| streetName | The name of a street, written along it, its letters turned with it and never upside down: it reads from left to right, or upward on a street that stands straight up. In the halo of a place's name. Main roads and motorways are named from zoom 12, streets from 15 and paths from 16. A long street says its name again every 320 to 640, at places that stay the same as the map moves; two of the same name are never nearer than 200. It is left out where the street is shorter than its name, where it bends more than 30 degrees from one letter to the next or 45 within two and a half letter heights, where a letter would lean more than 100 degrees from upright, and where it would touch any other label, place names among them. |
| credits | Who made the tiles or the streets, always written in the map's lower right corner while the ground shows. A map cannot be given streets without them. |

Widths are in pixels at a zoom, and grow evenly in proportion between the two they name.

## Options

- `tiles`: Asked for the bytes of a tile, from the web or the app's own: Mapbox Vector Tiles in the OpenMapTiles schema. The deepest are zoom 14's; closer in the ground is drawn from those, as sharp.
- `streets`: In place of tiles, streets the app holds: each { road, line, name?, tunnel? }, the road path, street, main or motorway, the line its positions in order. A whole city of them, some 50,000, stands on a map without a server. No water, green area or place comes with them. Pieces that meet and share a name and a class are named as one street. Streets are drawn from zoom 11 and paths from 13, main roads and motorways always.
- `credits`: Whom the tiles or the streets are from, each { label, href? }. Asked for: at least one.
- `scheme` (`page`, `dark`): Light or dark as the page is, or always dark; what stands on a dark ground wears the dark scheme.
- `labelScale`: How large the names are written, from 0.5 to 4: more on a wall that is read from afar.

## Colors

Every color is `card`, or `foreground` in a share of it on `card`.

| Piece | Light | Dark |
|---|---|---|
| ground | ground `foreground/6` | ground `card` |
| park | ground `foreground/10` | ground `foreground/5` |
| wood | ground `foreground/14` | ground `foreground/8` |
| water | ground `foreground/24` | ground `foreground/11` |
| path | ground `foreground/9` | ground `foreground/7` |
| street | ground `foreground/13` | ground `foreground/9` |
| road | ground `card`, edge `foreground/18` | ground `foreground/5`, edge `foreground/20` |
| tunnel | ground `foreground/8`, edge `foreground/18` | ground `foreground/3`, edge `foreground/20` |
| border | rule `foreground/32` | rule `foreground/30` |
| place | edge `foreground/6`, ink `foreground` | edge `card` |
| part | edge `foreground/6`, ink `muted-foreground` | edge `card` |
| streetName | edge `foreground/6`, ink `muted-foreground` | edge `card` |
| credits | ground `card/85`, ink `muted-foreground` | the same |

## States

- rest: The ground as the view has it. It takes no pointer and no focus.

## Keyboard

None: the ground takes no focus.

## Words

None of its own. Names come from the tiles or the app, in Latin letters where the tiles have both.

## Where each renderer stands

- sokkel-ui: partial. OpenFreeMap's own styles through MapLibre, with `labelScale`; not made of tokens, and no streets of the app's own.
- sokkel-tui: missing; its maps stand on outlines.
- sokkel-egui: missing; it is deprecated and gets no new parts.
- sokkel-gpui: built in two rounds; recorded built once both have landed.
