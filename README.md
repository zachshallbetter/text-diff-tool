# text-diff-tool

**Compare text from a browser, the command line, or your own application.** The React UI, CLI, and Express API use one TypeScript diff engine for additions, removals, and changes.

[![CI](https://github.com/zachshallbetter/text-diff-tool/actions/workflows/ci.yml/badge.svg)](https://github.com/zachshallbetter/text-diff-tool/actions/workflows/ci.yml) <br>
[![license](https://img.shields.io/badge/license-MIT-007ec6)](LICENSE) [![package](https://img.shields.io/badge/package-1.0.0-1bb39c)](package.json)

> This project runs from source and is not published to npm.

## How text reaches the diff engine

The browser sends requests to Express. The CLI and library call the diff engine directly.

![How text reaches the diff engine. The browser sends requests to Express. The CLI and library call the diff engine directly.](docs/diagrams/diff-entry-points/overview-dark.png)

[Source and refresh command](docs/diagrams/diff-entry-points/README.md) · [GitHub Next Projections](https://github.com/githubnext/projections)

## Install

```bash
git clone https://github.com/zachshallbetter/text-diff-tool.git
cd text-diff-tool
pnpm install
pnpm run build   # tsc into dist/, then the web UI into public/
```

Requires Node.js 20 or later (CI uses Node 20) and pnpm.

## Command line

```bash
node dist/cli.js [options] <original> <modified>
```

Each argument is a file path, `-` for stdin, or literal text (used when no file with that name exists).

| Option | Meaning |
| --- | --- |
| `-g, --granularity <level>` | `line` (default), `word` or `character` |
| `-w, --ignore-whitespace` | Ignore whitespace differences |
| `-i, --ignore-case` | Ignore case differences |
| `-o, --output <format>` | `text` (default, colored) or `json` |
| `-v, --version`, `-h, --help` | Version and usage |

```bash
node dist/cli.js -g word "the quick brown fox" "the slow brown dog"
node dist/cli.js -o json file1.txt file2.txt
```

The package declares a `text-diff` binary that points at `dist/cli.js`; `npm link` after building installs it under that name.

## Server and web UI

```bash
pnpm run serve            # http://localhost:3000, or PORT=<n>; picks a free port if busy
pnpm run dev              # Vite dev server for the web UI
```

`serve` runs `dist/server.js`, so build first. It serves the built UI from `public/` and the API under `/api`. Interactive API docs are at `/api-docs`; request and response details are in [API.md](API.md).

| Endpoint | Purpose |
| --- | --- |
| `POST /api/diff` | Diff two texts. Body: `{ "original", "modified", "options" }` |
| `POST /api/diff/advanced` | Diff plus computed insights |
| `POST /api/diff/semantic` | Diff with semantic analysis and a change summary |
| `POST /api/diff/stream` | Same diff delivered as Server-Sent Events with progress |
| `POST /api/diff/batch` | Several diffs in one request: `{ "diffs": [{ "original", "modified" }] }` |
| `POST /api/analyze` | Word, sentence and paragraph counts, a readability score and key terms for one text |
| `GET /api/health`, `/api/version`, `/api/metrics`, `/api/docs` | Status, version, request metrics, endpoint list |

```bash
curl -X POST http://localhost:3000/api/diff \
  -H 'content-type: application/json' \
  -d '{"original":"a b","modified":"a c","options":{"granularity":"word"}}'
```

Limits in the code: each text may be up to 10 MB, diff endpoints allow 200 requests per minute and the others 1000 per minute (per client), and results are cached in memory (up to 1000 entries).

The web UI has two Monaco editor panes, a diff view that can be filtered by change type with keyboard navigation between changes (Ctrl or Cmd with the arrow keys), a statistics panel, a semantic analysis panel, and light and dark themes.

## Library

`src/index.ts` exports the core functions: `diff`, `formatDiff`, `formatDiffJson`, `streamDiff`, `analyzeText`, `summarizeChanges`, `computeDiffInsights`, `generateMergedText`, `computeCharacterDiff`, `findNextChange`, `findPreviousChange`, `getAllChangeIndices`, and the types `DiffChange`, `DiffResult` and `DiffOptions`. The `package.json` `main` entry is `dist/index.js`.

```ts
import { diff, summarizeChanges } from './dist/index.js';

const result = diff('the quick brown fox', 'the slow brown dog', { granularity: 'word' });
console.log(result.stats);               // { added: 0, removed: 0, modified: 2, unchanged: 5 }
console.log(summarizeChanges(result).summary);
```

`DiffOptions`: `granularity` (`line`, `word`, `character`, `sentence`, `paragraph`), `ignoreWhitespace`, `ignoreCase`, `semanticAnalysis`, `similarityThreshold` (0 to 1). The diff is built on a longest-common-subsequence match; the similarity score for modified items is a word-overlap measure, not a language model.

## Project layout

```text
src/core.ts      diff, formatting, text analysis, streaming
src/utils.ts     version, cache, rate limiter, metrics
src/server.ts    Express app, validation, OpenAPI spec
src/cli.ts       command-line entry
src/index.ts     library exports
src/frontend/    React web UI (built by Vite into public/)
public/          built web UI (committed)
```

## Status and limitations

- There are no tests. `pnpm test` runs Jest, which finds no test files and exits with an error. `pnpm run lint` fails because the repository has no ESLint configuration. Type checking (`pnpm run type-check`) and the build pass.
- The web UI renders every change; there is no virtual scrolling, so very large diffs will be slow in the browser.
- Caching, rate limiting and metrics are in-process memory only. There is no authentication.
- The CLI does not validate `--granularity`; an unsupported value makes the core treat each text as a single item.
- The CLI treats an argument that is not an existing file as literal text, so a mistyped file name is diffed as text instead of reporting an error.

Further notes: [API.md](API.md), [IMPLEMENTED.md](IMPLEMENTED.md), [MODERNIZATION.md](MODERNIZATION.md), [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
