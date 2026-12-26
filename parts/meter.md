# Meter

A bar that shows how much of something there is on a known scale: a disk filled, a quota used, a battery left. With bounds, the bar takes a tone: good, warning or critical. The structured spec is [`meter.json`](meter.json).

Sources: sokkel-ui `packages/core/src/components/ui/meter.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| container | A row that wraps, 12 apart across and 6 down. The label and the value are on the first line, and the track is under them across the whole width. |
| label | At text.action. |
| value | At the line's end at text.sm in muted-foreground, in tabular figures. It is in warning-ink in the warning tone, and at 450 in critical-ink when critical. Without a format, it is the share as a whole percent. |
| track | 6 tall, rounded full, on muted. |
| indicator | The track filled from its start to the value over the scale, rounded full. It is primary without bounds, or else good, warning or critical. |

## Options

- `value`: How much there is.
- `min`: The scale's start.
- `max`: The scale's end.
- `low`: Where the scale stops being good.
- `high`: Where the scale turns critical.
- `optimum` (`low`, `high`): Which end is good. With low, a fuller bar reads worse. The other choice
  is high.
- `format`: Writes the value. The default is a whole percent of the scale.

## Sizes

- track: height `6`. 
- label: text `text.action`. 

## States

- rest: There are no bounds. The bar is in primary.
- good: The value is within the good end. The bar is in good.
- warning: The value is between the bounds. The bar is in warning, and the value in warning-ink.
- critical: The value is past the bad bound. The bar is in critical, and the value in critical-ink.

## Keyboard


## Words


## Where each renderer stands

- sokkel-egui: built as of f75a8a6.
- sokkel-gpui, as of e224d77: built.
