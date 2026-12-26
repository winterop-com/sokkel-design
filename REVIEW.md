# Reviewing the design system

This is a brief for a reviewer, a person or an agent, who reviews sokkel-design as a design system. It says
what to read, what is settled, what is not yet in scope, and how to report findings. A review reads and
reports. It changes no spec. The owner decides each finding. A finding that the owner accepts becomes a spec
change here and a component change in sokkel-ui in the same round.

## What is under review

The contract is under review: the tokens, the principles, the parts and the patterns, as `index.json` lists them
at its `version`. sokkel-ui draws every `stable` part, so its Storybook shows the contract as it is now. If
sokkel-ui is recorded `missing` for a `preview` part, that part started in sokkel-gpui, and the storybook of
sokkel-gpui shows it.

How far sokkel-egui, sokkel-tui and sokkel-gpui have built each part is progress, not design. It is not under
review.

## What to read, in order

1. `README.md`: the layers, the part format and how the contract is checked.
2. `principles.md`: the rules that every part keeps. Most findings are a part that breaks one of them, or two
   parts that apply one in different ways.
3. `index.json`: every part and pattern with its status, and the foundations they refer to
   (breakpoints, form-factor widths, statuses, cells).
4. `parts/<id>.json`, each with its `.md`. The JSON is the spec. When the two disagree, the JSON wins, and the
   `.md` is the file to fix. The `.md` cites the sokkel-ui source of each behavior.
5. `patterns/shell.json`: how the parts of the frame fit together.
6. `tokens/tokens.resolved.json`: every token and paint resolved, per theme, scheme and density.
7. `specimens.md`: the stories every renderer draws, and the theme and density matrices.

You can see it drawn here:

- The specs site: https://winterop-com.github.io/sokkel-design/
- sokkel-ui's Storybook: https://winterop-com.github.io/sokkel-ui/, with a viewport toolbar for
  the widths layouts are checked at (344 to 1920) and a theme, scheme and density switch.
- The example apps, every part in use on a simulated backend:
  https://winterop-com.github.io/sokkel-ui/examples/
- sokkel-ui's source (`packages/*/src`), which each `.md` cites.

## What is settled

`open-questions.md` records what is decided: the numbered decisions (D1 to D17), and every row of "Findings that
need a call" marked **Decided** or **Done**. Each record gives what was chosen and where it landed. Raise one of
them again only if you have something that the record did not consider. Say what that is.

These are deliberate, and are not findings:

- The writing. Specs, comments and docs use plain words in full sentences, without marketing or shorthand. Thus
  a person and a renderer read the same thing.
- No drafts. Every part is `stable` or `preview` and specified in full.
- One engine per job in sokkel-ui (ECharts, maplibre, React Flow, xterm.js, three.js) and one
  naming across parts, Base UI's (`value`, `defaultValue`, `onValueChange`, `selected`, `open`).
- Desktop comes first. Phones, foldables and tablets must work, and 768 is the one phone line.

## What to hold loosely

A part whose status is `preview` (listed in `index.json`) is new in its round. Its words, options, keys and
messages are settled enough. Review them as you review those of any other part. Its sizes, paints and layout may still
move while its looks settle. A finding on those is welcome, but it is read as input that helps to settle them.
Mark such a finding as input.

## What is out of scope

`open-questions.md` lists what is out of scope, under "Scope: what the contract does not cover yet". These are
out of scope:

- the map view of the maps add-on, with its controls and its country layer
- the graph add-on
- the media players
- the terminal add-on
- stage 4 of the chart family.

The parts over a map (`parts/map-area`, `parts/track-layer` and others) and stages 1 to 3 of the chart family
are in the contract. Review them as you review any other part.

A missing part in that list is known. If sokkel-ui has a part that is in neither the contract nor that list,
that is a finding.

## What to look for

- **One thing, two looks.** The same idea is drawn differently in two parts. Examples are a count, a focus ring,
  a highlight, an empty value, a disabled state and the edge of a popup.
- **A value with no token.** A spec gives a size, color, corner, gap or duration as a literal, where a token or the
  radius ladder should hold it.
- **States.** A part has no hover, focus, pressed, disabled, invalid, busy or empty state, but it can be in that
  state. Or a state has no paint.
- **Keyboard and focus.** Look for these faults:
    - Keys cannot reach an action.
    - There is more than one focus look.
    - Focus is not kept and returned when an overlay opens and closes.
    - A key is named by its physical code, not by the character it types.
    - A part has `[` or `]` as its primary key (principle 17).
- **Contrast.** Check text and edges against their grounds in every theme and scheme, from the resolved paints.
- **Words.** Look for these faults:
    - A word is built from pieces, not said as one message.
    - A word names a browser or a platform (principle 24).
    - A noun is repeated where its context already says it (principle 16).
- **Density and width.** A part breaks at compact density, or at a phone or foldable width.
- **Gaps.** An app must build its own version of a part, because no part or option covers it.

## How to hand findings back

Give one table, with one finding per row, most severe first:

| Where | Finding | Evidence | Severity | Suggested change |
|---|---|---|---|---|
| `parts/select.json` `layout.rowHeight` | ... | the story path, the paint, or the line in sokkel-ui | blocker, should or nit | ... |

- **Where**: a part id with the field's path in its JSON, a principle by number, or a story path.
- **Evidence**: what shows it, so that the owner can check it and does not have to do the review again.
- **Severity**: `blocker` (wrong for a user: unreadable, unreachable, broken), `should` (an
  inconsistency or a gap worth a change), `nit` (taste).
- One root cause is one finding, with every part it touches listed in Where.

## Checking the contract

Before a review starts, the contract's own checks pass on `main`:

```
uv run --with jsonschema python scripts/check.py
```

The command validates every spec against `schema/part.schema.json`, every paint and message id against the tokens
and catalogs, and the story paths of the specimens. A review does not repeat these checks. A finding is something
that the checks cannot see.
