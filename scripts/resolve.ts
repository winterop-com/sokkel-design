/**
 * Resolve sokkel-ui's tokens and the specs' paints into tokens/tokens.resolved.json, the plain values
 * a renderer that reads no CSS draws with: tokens.json read at the sokkel-ui commit sokkel-ui.json
 * pins (scripts/sokkel-ui.ts), and every part and pattern index.json lists. From the same commit it
 * writes messages/en.json, every package's English catalog (`packages/<package>/messages/en.json`)
 * as one: each word's ICU message by its id, which the specs' `messages` name. It writes the
 * translations, messages/fil.json and messages/nb.json, in the same way. It also writes
 * vendor/json-schema-2020-12.json, the JSON Schema 2020-12 meta-schema flattened into one object as
 * sokkel-ui carries it (`JSON_SCHEMA_2020_12`), so every renderer checks a schema against the same
 * copy (sokkel-tui's proposal c96).
 *
 *   bun scripts/resolve.ts                          write the resolved file from the pinned commit
 *   bun scripts/resolve.ts --ref main               move the pin to a branch, tag or commit, and write it from there
 *   bun scripts/resolve.ts --from ../sokkel-ui      write it from a sokkel-ui checkout as it stands, the pin left as it is
 *   bun scripts/resolve.ts --check [--from <dir>]   fail when the file is not what the tokens and the specs make
 *
 * Either way it fails when a token is left unresolved that is not in index.json's `tokens.cssOnly`:
 * a value written in a form the evaluator does not know yet, which would otherwise only show as a
 * renderer asking for a token that is not there.
 */
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'

import { paintsOf, type ResolvedPaint, type Spec } from './paints.ts'
import { resolveTokens, schemes, unresolved, type TokenSource } from './resolve-tokens.ts'
import { ROOT, sokkelUi } from './sokkel-ui.ts'

const TARGET = join(ROOT, 'tokens', 'tokens.resolved.json')
/** English first: the specs name its messages. The rest are translations of it. */
const LANGUAGES = ['en', 'fil', 'nb']
const catalogFile = (language: string) => join(ROOT, 'messages', `${language}.json`)
const META_SCHEMA = join(ROOT, 'vendor', 'json-schema-2020-12.json')
const index = JSON.parse(readFileSync(join(ROOT, 'index.json'), 'utf8')) as {
    tokens: { cssOnly: string[] }
    parts: { file: string }[]
    patterns: { file: string }[]
}

const source = sokkelUi()
const tokens = JSON.parse(source.read('packages/core/tokens/tokens.json')) as TokenSource
const result = resolveTokens(tokens, source)
const unknown = unresolved(tokens, result).filter((key) => !index.tokens.cssOnly.includes(key))
if (unknown.length > 0) {
    console.error(
        `tokens the resolver cannot settle: ${unknown.join(', ')}; teach scripts/resolve-tokens.ts their form, or list them in index.json's tokens.cssOnly`,
    )
    process.exit(1)
}

const specs = [...index.parts, ...index.patterns].map((entry) => JSON.parse(readFileSync(join(ROOT, entry.file), 'utf8')) as Spec)
// Each paint's expressions are the same in every theme, so they are kept once per scheme, beside the paints.
const sources: Record<'light' | 'dark', Record<string, Record<string, string>>> = { light: {}, dark: {} }
const withoutSource = (scheme: 'light' | 'dark', paints: Record<string, ResolvedPaint>) =>
    Object.fromEntries(
        Object.entries(paints).map(([key, { source, ...paint }]) => {
            const known = sources[scheme][key]
            if (known === undefined) sources[scheme][key] = source
            else if (JSON.stringify(known) !== JSON.stringify(source)) throw new Error(`${key}: its expressions differ between themes`)
            return [key, paint]
        }),
    )
try {
    result.paints = Object.fromEntries(
        Object.entries(schemes(tokens)).map(([theme, vars]) => [
            theme,
            {
                // A part that wears the dark scheme in either resolves in dark under both.
                light: withoutSource('light', {
                    ...paintsOf(specs.filter((spec) => spec.scheme !== 'dark'), vars.light, false),
                    ...paintsOf(specs.filter((spec) => spec.scheme === 'dark'), vars.dark, true),
                }),
                dark: withoutSource('dark', paintsOf(specs, vars.dark, true)),
            },
        ]),
    )
} catch (error) {
    // A spec that names a token this sokkel-ui lacks: the pin is behind the specs, or the spec is wrong.
    console.error(`${error instanceof Error ? error.message : String(error)} (sokkel-ui at ${source.commit})`)
    process.exit(1)
}
result.paintSources = sources

/** The objects written on one line: every paint and every paint's expressions. */
const oneLine = new Set<object>([
    ...Object.values(result.paints).flatMap((theme) => [...Object.values(theme.light), ...Object.values(theme.dark)]),
    ...Object.values(sources.light),
    ...Object.values(sources.dark),
])

/** The file as JSON with 4-space indents, each paint on a line of its own. */
function written(value: unknown, indent = ''): string {
    if (value === null || typeof value !== 'object') return JSON.stringify(value)
    const inner = `${indent}    `
    if (Array.isArray(value)) {
        if (value.every((one) => typeof one !== 'object' || one === null)) return JSON.stringify(value).replaceAll(',', ', ')
        return `[\n${value.map((one) => inner + written(one, inner)).join(',\n')}\n${indent}]`
    }
    const entries = Object.entries(value)
    if (entries.length === 0) return '{}'
    // A paint, its expressions, an elevation's layer: one line each.
    if (oneLine.has(value) || ('blur' in value && 'spread' in value)) return JSON.stringify(value).replaceAll('":', '": ').replaceAll(',"', ', "')
    return `{\n${entries.map(([key, one]) => `${inner}${JSON.stringify(key)}: ${written(one, inner)}`).join(',\n')}\n${indent}}`
}
const resolved = `${written(result)}\n`
const count = Object.values(result.paints).reduce((sum, theme) => sum + Object.keys(theme.light).length + Object.keys(theme.dark).length, 0)
/** Every package's catalog in one language as one, by id, sorted as sokkel-ui sorts its own. */
function catalogOf(language: string): string {
    const merged: Record<string, string> = {}
    for (const pkg of source.list('packages')) {
        let text: string
        try {
            if (!source.list(`packages/${pkg}`).includes('messages')) continue
            text = source.read(`packages/${pkg}/messages/${language}.json`)
        } catch {
            continue
        }
        for (const [id, message] of Object.entries(JSON.parse(text) as Record<string, string>)) {
            if (id in merged) throw new Error(`${id} is in two packages' catalogs`)
            merged[id] = message
        }
    }
    const sorted = Object.fromEntries(Object.entries(merged).sort(([a], [b]) => (a < b ? -1 : a > b ? 1 : 0)))
    return `${JSON.stringify(sorted, null, 4)}\n`
}
const catalogs = LANGUAGES.map((language) => ({ file: catalogFile(language), text: catalogOf(language) }))
const messageCount = Object.keys(JSON.parse(catalogs[0].text) as object).length
/** sokkel-ui's `JSON_SCHEMA_2020_12`, a plain object in a TypeScript module, as JSON. */
function metaSchemaOf(): string {
    const module = new Bun.Transpiler({ loader: 'ts' }).transformSync(source.read('packages/core/src/components/json-schema.ts'))
    const body = module.replace(/^export const JSON_SCHEMA_2020_12 =/m, 'return')
    if (body === module || /^\s*(import|export)\b/m.test(body)) throw new Error('json-schema.ts is no longer one exported object: teach scripts/resolve.ts its form')
    const schema = new Function(body)() as unknown
    return `${JSON.stringify(schema, null, 4)}\n`
}
const metaSchema = metaSchemaOf()
const said = `sokkel-ui at ${source.commit}${source.checkout === undefined ? '' : ` (${source.checkout})`}`

if (process.argv.includes('--check')) {
    if (!existsSync(TARGET) || readFileSync(TARGET, 'utf8') !== resolved) {
        console.error(`${TARGET} is not what ${said}'s tokens and the specs make: run bun scripts/resolve.ts`)
        process.exit(1)
    }
    for (const { file, text } of catalogs) {
        if (existsSync(file) && readFileSync(file, 'utf8') === text) continue
        console.error(`${file} is not ${said}'s catalogs: run bun scripts/resolve.ts`)
        process.exit(1)
    }
    if (!existsSync(META_SCHEMA) || readFileSync(META_SCHEMA, 'utf8') !== metaSchema) {
        console.error(`${META_SCHEMA} is not ${said}'s JSON_SCHEMA_2020_12: run bun scripts/resolve.ts`)
        process.exit(1)
    }
    console.log(
        `tokens/tokens.resolved.json matches ${said} and the specs: ${String(count)} paints; messages/ its catalogs; vendor/json-schema-2020-12.json its meta-schema`,
    )
} else {
    writeFileSync(TARGET, resolved)
    mkdirSync(join(ROOT, 'messages'), { recursive: true })
    for (const { file, text } of catalogs) writeFileSync(file, text)
    mkdirSync(dirname(META_SCHEMA), { recursive: true })
    writeFileSync(META_SCHEMA, metaSchema)
    console.log(
        `wrote tokens/tokens.resolved.json from ${said}: ${String(count)} paints; messages/: ${String(messageCount)} messages in ${LANGUAGES.join(', ')}; vendor/json-schema-2020-12.json`,
    )
}
