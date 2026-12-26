# Freshness

How fresh a reading is, as a console shows it for a track or a sensor. It is Live when the reading has just come, then 3 s ago, 2 min ago. It is quieter when the reading is stale, and in the warning tone when the reading is lost. The time of the reading is in its tooltip. Every mark reads one shared clock. The structured spec is [`freshness.json`](freshness.json).

Sources: sokkel-ui `packages/core/src/components/Freshness.tsx`, `packages/core/src/hooks/use-clock.ts`, `packages/core/src/lib/dates.ts`.

## Anatomy

| Piece | What it is |
|---|---|
| container | One line that never wraps, in tabular figures, text.help. While the state is live, stale or lost, a dot 6 square is before the words, 6 apart. |
| words | Live under the live threshold. Then the largest whole unit: seconds, minutes, hours, days, each with ago. No data if there is no reading. |
| dot | Live: good, with a pulse. Stale: hollow, edged in faint. Lost: warning. Recent: none. |
| tooltip | Updated and the time of the reading. When the reading is a day old or more, its date shows too. The date is before the time. The two are joined as the locale's short date and time join (Nov 17, 2026, 11:00:00 AM in English). |

## Options

- `at`: When the last reading came; none if there is no reading.
- `now`: The moment to count from. Without it, a clock that every mark shares. A renderer that draws every mark in one pass may let each mark read the clock when it is drawn. Each mark then asks for the next pass at its own tick. One pass draws them all again, so they change on the same frame, as with one clock (open questions, decision 15).
- `thresholds`: live, stale and lost, in milliseconds of age: 5000, 60000 and 300000 by default.
- `dot`: The dot before the words.

## States

- live: Younger than the live threshold.
- recent: The reading came a while ago.
- stale: The reading is becoming old: quieter.
- lost: Too old to trust, or no reading ever came: the warning tone.
- rest: The mark is drawn, before its age is known to be live, recent, stale or lost.

## Words

- `live` (`freshness.live`): "Live"
- `never` (`freshness.never`): "No data"
- `seconds` (`freshness.seconds`): "{count, number} s ago"
- `minutes` (`freshness.minutes`): "{count, number} min ago"
- `hours` (`freshness.hours`): "{count, number} h ago"
- `days` (`freshness.days`): "{count, number} d ago"
- `updated` (`freshness.updated`): "Updated {time}"

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. One line in text.help with tabular figures (egui's
  tabular_job). The live dot pulses as animate-live, and does not move with reduced motion (the app's or
  the system's). The tooltip's time is in the app's locale (or Freshness::locale), as Intl's medium forms
  (freshness_time_in). It is on Freshness::zone's wall clock, or UTC without one. Without now, the part
  reads the system clock and asks egui to repaint as often as the age needs.
- sokkel-tui, as of f137bfe: built. It follows proposal c15: one row, stale's dot hollow
  (sokkel-tui's own glyph), and the live pulse drawn still (principle 21). The status line shows the
  tooltip.
- sokkel-gpui, as of e224d77: built.
