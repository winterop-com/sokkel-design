# Map ruler

A ruler over a map. While it is on, a press sets its first point. The line follows the pointer to where a second press sets the other point. A chip at the line's middle shows the distance along the great circle and the bearing from the first point. Its button is among the map's own buttons. The structured spec is [`map-ruler.json`](map-ruler.json).

Sources: sokkel-ui `packages/maps/src/MapRuler.tsx`, `packages/maps/src/control.tsx`, `packages/maps/src/geodesy.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| button | One of the map's buttons (control-sm square, outline, card ground, a ruler icon), in a corner. By default, this is the top right, under the map's own. It is pressed while the ruler is on: an accent ground and a primary edge. Its tooltip opens away from its corner. |
| line | The great circle between the points, 48 steps. It is drawn 1.75 wide in foreground, dashed 3 on 2, over a 4 wide casing in card at 80 percent. Each end is a dot 3.5 in radius in foreground, with a ring 1.5 in card. |
| chip | Over the line's middle, 8 above it: words.measured with the distance and the bearing. It is text.xs at 450 in tabular figures on card, padded 6 across and 2 down, rounded by radius-control. It has the surface's elevation and a 1 ring of foreground at 10 percent. |

## Options

- `active`: Whether the ruler is on, when the app keeps it.
- `defaultActive`: Whether the ruler is on at the start.
- `defaultPoints`: Two points that it measures between at the start.
- `unit` (`km`, `mi`, `nmi`): The unit in which the distance is written. Under a kilometer, it is in whole meters.
- `corner` (`top-left`, `top-right`, `bottom-left`, `bottom-right`): The corner of its button.
- `button`: Draws its button. It is off for an app that turns the ruler on from its own toolbar.
- `onMeasure`: Called with each finished measurement, and with nothing when the measurement is cleared.

## Sizes

- button: height `density.control-sm`, width `density.control-sm`, radius `radius-control`, radiusMax `12`. 
- chip: padX `6`, padY `2`, text `text.badge`, radius `radius-control`. 

## States

- rest: The ruler is off: only its button.
- on: The ruler is on: presses on the map measure and do not select, and the pointer is a crosshair.
- hover: The pointer is over the button.

## Keyboard

- Escape (the ruler is on and the map has focus): Clears the measurement. If nothing is measured, it turns the ruler off.

## Words

- `measure` (`mapRuler.measure`): "Measure a distance"
- `measured` (`mapRuler.measured`): "{distance} · {bearing}"

## Where each renderer stands

- sokkel-egui, as of d9bd396: built. MapRuler follows sokkel-ui-maps'. The app keeps it between frames.
  It is drawn after MapView::show in the map's layer and in the map's scheme.
  - Its button is an IconButton on_card with Lucide's ruler, in its corner (MapCorner, the top right by
    default). It is 12 in from the map's edge and 8 under the map's own buttons (MapView::corner_place),
    and its tooltip opens away from the corner. It is pressed while on: the accent ground and
    accent-foreground ink in a primary edge.
  - While on, the ruler takes the map's presses (they choose no marker or area, and Escape does not leave
    full screen). The pointer over the map is then a crosshair. A press sets the first point. The line
    follows the pointer to where a second press sets the other point. A third press starts again.
  - The line is the great circle in 48 steps (geodesy::great_circle). It is 1.75 wide in foreground,
    dashed 5.25 on 3.5 (3 on 2 times its width), over a 4 wide casing in card at 80%. Each end is a dot
    3.5 in radius in foreground, with a ring 1.5 in card.
  - The chip is 8 over the line's middle. It shows words.measured with format_distance (three significant
    figures below 100, whole above, whole meters under a kilometer) and format_bearing (047°). It is
    text.xs at 450 in tabular figures in foreground on card. It is padded 6 across and 2 down,
    radius-control, with a 1 ring of foreground at 10% and elevation-surface. A screen reader reads it as
    a label.
  - Escape, while no widget has the keyboard, clears the measurement, and with nothing measured turns the
    ruler off.
  - active is a field that the app may keep. default_active, default_points, unit (km, mi, nmi), corner
    and button(false) are as the web's.
  - MapRulerResponse gives toggled (onActiveChange) and measured (onMeasure). measured is
    Some(Some(Measurement)) when a measurement finishes and Some(None) when it is cleared. MapRulerWords
    has measure and measured, a closure of the distance and the bearing.
- sokkel-tui, as of f137bfe: built. It follows proposal c17. The great circle is dashed through cells,
  its ends are status-dot, and its measure is a chip on the row above the middle.
- sokkel-gpui, as of e224d77: built.
