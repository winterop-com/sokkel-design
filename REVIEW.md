# Reviewing the design system

A brief for a reviewer, person or agent, asked to review sokkel-design as a design system. It says
what to read, what is settled, what is not yet in scope, and how to hand findings back. A review
reads and reports; it changes no spec. The owner decides each finding, and a finding taken becomes
a spec change here and a component change in sokkel-ui in the same round.

## What is under review

The contract: the tokens, the principles, the parts and the patterns, as `index.json` lists them at
its `version`. sokkel-ui draws every `stable` part, so its Storybook shows the contract as it stands;
a `preview` part it is `missing` started in sokkel-gpui, whose storybook shows it. How far sokkel-egui, sokkel-tui and sokkel-gpui
have built each part is progress, not design, and is not under review.

## What to read, in order

1. `README.md`: the layers, the part format and how the contract is checked.
2. `principles.md`: the rules every part keeps. Most findings are a part breaking one of them, or
   two parts reading one differently.
3. `index.json`: every part and pattern with its status, and the foundations they refer to
   (breakpoints, form-factor widths, statuses, cells).
4. `parts/<id>.json`, each with its `.md`. The JSON is the spec; when the two disagree, the JSON
   wins and the `.md` is the thing to fix. The `.md` cites the sokkel-ui source of each behavior.
5. `patterns/shell.json`: how the frame's parts stand together.
6. `tokens/tokens.resolved.json`: every token and paint resolved, per theme, scheme and density.
7. `specimens.md`: the stories every renderer draws, and the theme and density matrices.

Where to see it drawn:

- The specs site: https://winterop-com.github.io/sokkel-design/
- sokkel-ui's Storybook: https://winterop-com.github.io/sokkel-ui/, with a viewport toolbar for
  the widths layouts are checked at (344 to 1920) and a theme, scheme and density switch.
- The example apps, every part in use on a simulated backend:
  https://winterop-com.github.io/sokkel-ui/examples/
- sokkel-ui's source (`packages/*/src`), which each `.md` cites.

## What is settled

`open-questions.md` records what has been decided: the numbered decisions (D1 to D10) and every
row of "Findings that need a call" marked **Decided** or **Done**, each with what was chosen and
where it landed. Raise one of them again only with something the record did not weigh, and say
what that is.

These are deliberate, not findings:

- The writing. Specs, comments and docs use plain words in full sentences, without marketing or
  shorthand, so a person and a renderer read the same thing.
- No drafts. Every part is `stable` or `preview` and specified in full.
- One engine per job in sokkel-ui (ECharts, maplibre, React Flow, xterm.js, three.js) and one
  naming across parts, Base UI's (`value`, `defaultValue`, `onValueChange`, `selected`, `open`).
- Desktop first; phones, foldables and tablets must work, and 768 is the one phone line.

## What to hold loosely

A part whose status is `preview` (listed in `index.json`) is new in its round. Its words, options,
keys and messages are settled enough to review as any other part's; its sizes, paints and layout
may still move while its looks settle. A finding on those is welcome but read as input to settling
them, so mark it as such.

## What is out of scope

The families `open-questions.md` lists under "Scope: what the contract does not cover yet": the
maps and graph add-ons, the media players, and stages 2 to 4 of the chart family. A missing part
there is known. A part sokkel-ui has that is in neither the contract nor that list is a finding.

## What to look for

- **One thing, two looks.** The same idea (a count, a focus ring, a highlight, an empty value, a
  disabled state, a popup's edge) drawn differently in two parts.
- **A value with no token.** A size, color, corner, gap or duration a spec gives as a literal where
  a token or the radius ladder should hold it.
- **States.** A part missing hover, focus, pressed, disabled, invalid, busy or empty where it can be
  in that state, or a state with no paint.
- **Keyboard and focus.** Every action reachable by keys, one focus look, focus kept and returned
  when an overlay opens and closes; a key named by its physical code instead of the character it
  types, or `[` or `]` as a part's primary key (principle 17).
- **Contrast.** Text and edges against their grounds in every theme and scheme, from the resolved
  paints.
- **Words.** A word built from pieces instead of said as one message, a word that names a browser
  or a platform (principle 24), a noun repeated where its context already says it (principle 16).
- **Density and width.** A part that breaks at compact density or at a phone or foldable width.
- **Gaps.** A part an app needs to build its own version of, because no part or option covers it.

## How to hand findings back

One table, one finding per row, most severe first:

| Where | Finding | Evidence | Severity | Suggested change |
|---|---|---|---|---|
| `parts/select.json` `layout.rowHeight` | ... | the story path, the paint, or the line in sokkel-ui | blocker, should or nit | ... |

- **Where**: a part id with the field's path in its JSON, a principle by number, or a story path.
- **Evidence**: what shows it, so the owner can check it without redoing the review.
- **Severity**: `blocker` (wrong for a user: unreadable, unreachable, broken), `should` (an
  inconsistency or a gap worth a change), `nit` (taste).
- One root cause is one finding, with every part it touches listed in Where.

## Checking the contract

The contract's own checks pass on `main` before a review starts:

```
uv run --with jsonschema python scripts/check.py
```

It validates every spec against `schema/part.schema.json`, every paint and message id against the
tokens and catalogs, and the specimens' story paths. A review is not a rerun of it: a finding is
something the checks cannot see.
