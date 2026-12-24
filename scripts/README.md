# Scripts

The contract reads sokkel-ui's `packages/core/tokens/tokens.json` at the commit `sokkel-ui.json`
pins (open questions, D1). The TypeScript scripts run with bun and need no install of their own;
`check.py` runs with uv.

- `resolve.ts` (with `resolve-tokens.ts`, `paints.ts` and `sokkel-ui.ts`): resolves the tokens and
  every paint the specs name into `tokens/tokens.resolved.json`: every theme in light and dark, its
  colors as sRGB hex, lengths in px, numbers, durations in ms, easing curves, elevations as layers,
  words and text roles, every density level, and the `paints` with their `paintSources`: each
  paint's `flat` form (each field that is not opaque laid over the surface its piece stands on, the
  spec's `standsOn`) and `faded` form (drawn at a fading state's opacity), for a renderer that cannot
  blend, and the same over each other surface a spec names in `alsoStandsOn` (`flatOn`, `fadedOn`).
  Every combination a spec paints is resolved, whether or not its `states` lists it.
  From the same commit it writes `messages/en.json`: every package's English catalog
  (`packages/<package>/messages/en.json`) as one, each word's ICU message by its id, which the
  specs' `messages` name and `check.py` holds them to; and `vendor/json-schema-2020-12.json`, the
  JSON Schema 2020-12 meta-schema flattened into one object as sokkel-ui carries it
  (`JSON_SCHEMA_2020_12`), the copy every renderer's code editor checks a schema against
  (`THIRD_PARTY_NOTICES.md`).
  - `bun scripts/resolve.ts`: from the pinned commit, fetched over git into `.sokkel-ui/` (ignored).
  - `bun scripts/resolve.ts --ref main`: moves the pin to a branch, tag or commit, then resolves.
  - `bun scripts/resolve.ts --from ../sokkel-ui`: from a sokkel-ui checkout as it stands, its
    uncommitted changes included; the pin is left as it is.
  - `--check` with either: fails when the file is not what the tokens and the specs make, or the
    catalog or the meta-schema is not the commit's.
  It fails on a token it cannot settle that `index.json`'s `tokens.cssOnly` does not list.
- `verify-colors.ts --from <sokkel-ui>`: draws the checkout's generated CSS (`bun run tokens` there)
  in Chromium and compares every color token, every elevation and every paint's colors in the
  resolved file, each theme in both schemes, within 2/255 (a partly transparent color's channels
  within what a canvas reads back through premultiplied bytes, 255 / alpha), and each paint's flat
  and faded forms (over each surface it names), laid on a canvas over the surface as the browser composites. Playwright and its
  Chromium come from the checkout's own install.
- `check.py [<sokkel-design>] [<tokens.resolved.json>]`: validates every part and pattern against
  `schema/part.schema.json`, each key's kind of token name against the resolved file (so a spec that
  names a token the pinned sokkel-ui lacks fails), painted states, word samples (a word that
  interpolates or counts must have them), each status against `index.json`, the index's version,
  the resolved paints against `schema/paints.schema.json`, each part's `renderers` (a stable part
  sokkel-ui has built), each word's message id and English against `messages/en.json`, the status vocabulary, its `standsOn` and `alsoStandsOn` (opaque surfaces in every theme), its `cells` and the glyphs
  they name, `index.json`'s `renderers`, `cells` and `colorDepth`, and `glyphs.json`'s forms, and
  that the resolved file was made from
  the pinned commit. It recounts the specimens from `specimens.json` and fails when its `count`, the
  count `specimens.md` states or that file's list of story paths falls behind, and when the
  entries marked `new`, the rows marked (new) in that list and the number of new ones its prose gives
  differ. Run it as `uv run --with jsonschema python scripts/check.py`.
- `renderers.py --egui <sokkel-egui> --tui <sokkel-tui> --ui <sokkel-ui> --gpui <sokkel-gpui>` (or
  `SOKKEL_EGUI`, `SOKKEL_TUI`, `SOKKEL_UI`, `SOKKEL_GPUI`): holds each part's and
  pattern's `renderers` records to the renderers' code. For each id it looks for the public symbol a
  renderer draws it with, the id in PascalCase (`command-palette`, `CommandPalette`): `pub struct`, `enum`, `fn` or `type` under `crates/` in
  sokkel-egui, sokkel-tui and sokkel-gpui, an exported component under `packages/` in sokkel-ui.
  `renderer-symbols.json` gives the names where a renderer uses another (sokkel-egui's `DataTable`),
  or `null` where it draws a part with no symbol of its own (sokkel-tui's tooltip, said in the status
  line), each with its reason. A part recorded missing whose symbol exists fails, naming the file and
  the renderer's commit, and so does a path in its `sources` that is no file there;
  one recorded built or partial whose symbol is not found is a warning (a name to add, or removed
  code). It prints a count per renderer. With `--changed <path>...` (a pull
  request's files) only the parts those paths name fail and the rest are warnings, unless the paths
  include the script, its exceptions or its workflow. Run it as
  `uv run python scripts/renderers.py`; it needs nothing beyond the standard library.
- `site.ts`: builds the documentation site into `_site/` (ignored) from the files here: the home
  page, principles, specimens, open questions and changelog from their Markdown (bun's own renderer),
  every theme's tokens, the cells page (the grid, color depths, text roles and glyphs), and a page per
  part and pattern `index.json` lists, with each renderer's state, its surfaces, its cells and its
  resolved paints with their opaque forms; the parts index shows each renderer's state.
  Its stylesheet and page script are in `site/`. `bun scripts/site.ts`; `.github/workflows/pages.yaml`
  runs it on main and publishes `_site/` to GitHub Pages.
- `nerd-fonts.py <tag>`: vendors the codicons of Nerd Fonts' published `glyphnames.json` at a
  release tag into `vendor/nerd-fonts.json` (v3.5.1 now), which `check.py` holds every icon's
  `nerdFontName` and `nerdFont` codepoint to, so they cannot drift.
- `fmt.py <files>`: formats JSON with 4-space indents, keeping an object or array on one line when it
  fits in 120 columns.

`.github/workflows/contract.yaml` runs them in CI: it checks out sokkel-ui at the pinned commit into
`build/sokkel-ui`, installs it, generates its CSS, and runs `resolve.ts --check`, `check.py`,
`fmt.py` (failing on any change) and `verify-colors.ts`. Locally the same steps run against any
checkout with `--from`.

`.github/workflows/renderers.yaml` runs `renderers.py` against sokkel-egui, sokkel-tui, sokkel-ui
and sokkel-gpui at their default branch's head, one commit deep: each day, on a push to main and by
hand it fails on any record behind its code; on a pull request it passes the files the pull request
changes, so a renderer moving ahead does not block an unrelated change.
