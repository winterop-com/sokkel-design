# Scripts

The contract reads sokkel-ui's `packages/core/tokens/tokens.json` at the commit that `sokkel-ui.json` pins (open
questions, D1). The TypeScript scripts run with bun and need no install of their own. `check.py` runs with uv.

## resolve.ts

`resolve.ts` (with `resolve-tokens.ts`, `paints.ts` and `sokkel-ui.ts`) resolves the tokens, and every paint that
the specs name, into `tokens/tokens.resolved.json`. The file holds:

- every theme in light and dark: its colors as sRGB hex, lengths in px, numbers, durations in ms, easing curves,
  elevations as layers, words and text roles
- every density level
- the `paints` with their `paintSources`.

For a renderer that cannot blend, each paint has two more forms:

- The `flat` form is each field that is not opaque, laid over the surface that its piece stands on (the `standsOn`
  of the spec).
- The `faded` form is the paint drawn at the opacity of a fading state.

The paint has the same two forms over each other surface that a spec names in `alsoStandsOn` (`flatOn`, `fadedOn`).
Every combination that a spec paints is resolved, whether or not its `states` lists it.

From the same commit, the script writes more files:

- `messages/en.json` is the English catalog of every package (`packages/<package>/messages/en.json`) as one. It has
  the ICU message of each word by its id. The `messages` of the specs name these, and `check.py` compares the two.
- `messages/nb.json` and `messages/fil.json` are the translations of sokkel-ui, by the same ids. `check.py` fails an
  id that only one of the files has.
- `vendor/json-schema-2020-12.json` is the JSON Schema 2020-12 meta-schema, flattened into one object as sokkel-ui
  carries it (`JSON_SCHEMA_2020_12`). The code editor of every renderer checks a schema against this copy
  (`THIRD_PARTY_NOTICES.md`).

The commands are:

- `bun scripts/resolve.ts` resolves from the pinned commit, fetched over git into `.sokkel-ui/` (ignored).
- `bun scripts/resolve.ts --ref main` moves the pin to a branch, tag or commit, then resolves. CI accepts only a
  pin that is a commit on main of sokkel-ui.
- `bun scripts/resolve.ts --from ../sokkel-ui` resolves from a sokkel-ui checkout as it is, with its uncommitted
  changes included. The pin does not change.
- `--check` with either fails when the file is not what the tokens and the specs make. It also fails when the
  catalog or the meta-schema is not the one of the commit.

The script fails on a token that it cannot settle and that `index.json`'s `tokens.cssOnly` does not list.

## verify-colors.ts

`verify-colors.ts --from <sokkel-ui>` draws the generated CSS of the checkout (`bun run tokens` there) in Chromium.
It compares these with the resolved file, for each theme in both schemes:

- every color token, every elevation and the colors of every paint, within 2/255
- the flat and faded forms of each paint (over each surface it names), laid on a canvas over the surface as the
  browser composites.

The channels of a partly transparent color must be within what a canvas reads back through premultiplied bytes,
255 / alpha. Playwright and its Chromium come from the checkout's own install.

## check.py

Run it as `uv run --with jsonschema python scripts/check.py`. The full form is
`check.py [<sokkel-design>] [<tokens.resolved.json>]`. It validates:

- every part and pattern against `schema/part.schema.json`
- the kind of token name of each key against the resolved file. Thus a spec that names a token that the pinned
  sokkel-ui does not have fails.
- painted states
- word samples. A word that interpolates or counts must have them.
- each status against `index.json`, and the version of the index
- the resolved paints against `schema/paints.schema.json`
- the `renderers` of each part. sokkel-ui must have built a stable part.
- the message id and the English of each word against `messages/en.json`, and the ids of the translations
- the `id` of each keyboard rule, which only one rule of a part has
- the status vocabulary
- the `standsOn` and `alsoStandsOn` of each part (opaque surfaces in every theme)
- the `cells` of each part and the glyphs that they name
- the page of each part and pattern (`<id>.md` beside the JSON). The page must be there, and it must name each
  option of the JSON in a code span.
- the `renderers`, `cells` and `colorDepth` of `index.json`, and the forms of `glyphs.json`
- the contrast of text in the resolved paints (see `contrast.py` below)
- that the resolved file was made from the pinned commit.

It also recounts the specimens from `specimens.json`. It fails when one of these is not up to date:

- the `count` of that file
- the count that `specimens.md` states
- the list of story paths in `specimens.md`

It also fails when these differ:

- the entries marked `new`
- the rows marked (new) in that list
- the number of new ones in its prose

The output also counts the words and the states that their page does not name. This count is not a failure.

## contrast.py

`check.py` runs the check of this script. For every theme and scheme, the script takes each resolved paint
whose ink and ground are colors. It lays the ink over its ground, and the ground over the surface that the
piece stands on. Text must keep 4.5:1. A disabled state is exempt.

`tokens/contrast-baseline.json` lists the pairs that were below 4.5:1 when the check started, each with its
ratio. `check.py` fails in these conditions:

- a pair is below 4.5:1 and is not in the list
- a pair in the list now passes, or is not in the resolved file
- the ratio of a pair in the list became lower.

The commands are:

- `python3 scripts/contrast.py` prints the pairs below 4.5:1, with the lowest ratio first.
- `python3 scripts/contrast.py --record` writes the list again after you corrected a pair. It only removes
  pairs. If a new pair fails, correct the paint.

## renderers.py

`renderers.py --egui <sokkel-egui> --tui <sokkel-tui> --ui <sokkel-ui> --gpui <sokkel-gpui>` compares the
`renderers` records of each part and pattern with the code of the renderers. You can also give the paths in
`SOKKEL_EGUI`, `SOKKEL_TUI`, `SOKKEL_UI` and `SOKKEL_GPUI`. Run it as `uv run python scripts/renderers.py`. It
needs only the standard library.

For each id, the script looks for the public symbol with which a renderer draws it. The symbol is the id in
PascalCase (`command-palette`, `CommandPalette`):

- in sokkel-egui, sokkel-tui and sokkel-gpui, a `pub struct`, `enum`, `fn` or `type` under `crates/`
- in sokkel-ui, an exported component under `packages/`.

`renderer-symbols.json` gives the name where a renderer uses another one (sokkel-egui's `DataTable`). It gives
`null` where a renderer draws a part with no symbol of its own (sokkel-tui's tooltip, said in the status line). Each
entry has its reason.

The results are:

- A part recorded missing whose symbol exists fails. The message names the file and the commit of the renderer.
- A path in the `sources` of a part that is no file there fails.
- A part recorded built or partial whose symbol is not found is a warning (a name to add, or removed code).

The script prints a count per renderer. With `--changed <path>...` (the files of a pull request), only the parts
that those paths name fail, and the rest are warnings. This does not apply if the paths include the script, its
exceptions or its workflow.

## site.ts

`bun scripts/site.ts` builds the documentation site into `_site/` (ignored) from the files here. The site has:

- the home page, principles, specimens, open questions and changelog, from their Markdown (bun's own renderer)
- the tokens of every theme
- the cells page (the grid, color depths, text roles and glyphs)
- the parts index, which shows the state of each renderer
- a page per part and pattern that `index.json` lists. It has the state of each renderer, the surfaces, the cells,
  and the resolved paints with their opaque forms.

The stylesheet and the page script of the site are in `site/`. `.github/workflows/pages.yaml` runs `site.ts` on main
and publishes `_site/` to GitHub Pages.

## nerd-fonts.py

`nerd-fonts.py <tag>` vendors the codicons of Nerd Fonts' published `glyphnames.json` at a release tag into
`vendor/nerd-fonts.json` (v3.5.1 now). `check.py` compares the `nerdFontName` and `nerdFont` codepoint of every icon
with this file, so they cannot drift.

## fmt.py

`fmt.py <files>` formats JSON with 4-space indents. It keeps an object or array on one line when it fits in 120
columns.

## In CI

`.github/workflows/contract.yaml` runs the scripts in CI:

1. It refuses a pin that is not a full commit id on main of sokkel-ui. The job runs code from the pinned checkout.
2. It checks out sokkel-ui at the pinned commit into `build/sokkel-ui`, installs it, and generates its CSS.
3. It runs `resolve.ts --check`, `check.py`, `fmt.py` (which fails on any change) and `verify-colors.ts`.

Locally, the same steps run against any checkout with `--from`.

`.github/workflows/sokkel-ui.yaml` runs the test that sokkel-ui has for the specs, on the specs of a change and the
newest sokkel-ui.

`.github/workflows/renderers.yaml` runs `renderers.py` against sokkel-egui, sokkel-tui, sokkel-ui and sokkel-gpui, at
the head of their default branch, one commit deep. Each day, on a push to main and by hand, it fails on any record
that is behind its code. On a pull request, it passes the files that the pull request changes. Thus a renderer that
moves ahead does not block an unrelated change.
