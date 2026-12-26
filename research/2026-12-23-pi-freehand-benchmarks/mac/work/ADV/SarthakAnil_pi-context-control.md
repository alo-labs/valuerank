# pi-context-control

A [pi](https://github.com/earendil-works/pi) 1.8.0 extension that lets the model prune and restore its own old tool results. It ports the context self-management idea from Microsoft [Freehand](https://github.com/microsoft/FreeHand) ([arXiv:2612.02442](https://arxiv.org/abs/2612.02442)) onto pi's native `context_edit` session entries, with a cache-aware policy.

Needs pi >= 1.8.0 (`context_edit` entries and `turn_end` boundaries) and Node >= 22.19.

## Install
Install from GitHub; it is not published to npm. pi clones the repo with your own git credentials, so it works for any repo you can `git clone`.
```sh
pi install git:github.com/SarthakAnil/pi-context-control   # add @<tag> to pin
pi remove git:github.com/SarthakAnil/pi-context-control
pi -e /path/to/pi-context-control                          # one run, from a checkout
pi --ctxctl off                                            # loaded but a byte-identical no-op
```

## Settings
In `~/.pi/agent/settings.json` (or the project's `.pi/settings.json`). All keys optional; defaults shown. `--ctxctl on|off` overrides `enabled` (`off`, `false`, `0`, `no` all mean off).
```json
{ "contextControl": { "enabled": true, "meter": true, "minPruneTokens": 8000, "horizonTurns": 10, "minTurnsBetweenEdits": 5 } }
```
- `meter: false` drops the usage line (it shows the model its own $ cost).
- To keep the package installed but load nothing, use pi's per-package filter: `"packages": [{ "source": "git:github.com/SarthakAnil/pi-context-control", "extensions": [] }]`.
- The extension adds its two tools to the active tools at session start. If the `defaultTools` setting lists plain tool names (no `+`/`-` prefix), it adds nothing; add `+context_prune` and `+context_restore` to that list to use them. `--tools` and `--no-tools` are enforced by pi itself: only tools named in `--tools` are available.

## Providers
| Provider | Cache model | Behaviour |
|---|---|---|
| Anthropic (API key) | breakpoints | full: an anchor keeps the prefix before the edit cached |
| Anthropic with 4 breakpoints in use (OAuth/Max), Bedrock | breakpoints, no spare slot | rewrite counted from the start of history; prunes rarely pass |
| Gemini API, Vertex | token-prefix, implicit | rewrite counted from the first pruned result; no anchor, no `cache_control` |
| OpenAI and others with cache pricing | prefix, ~20 message-end lookback | rewrite counted from the start (conservative) |
| No cache pricing (`cacheRead` 0) | none | any prune over `minPruneTokens` applies |
| Unpriced (local, custom) | unknown | Claude-like 1:25 read:write ratio over the whole history |

Gemini and DeepSeek list `cacheWrite: 0` in pi's catalog; writes are billed at the input price, so that is what the gate uses. Gemini implicit caching is best effort: on a miss a prune saves more, never less. Caveat: Vertex bills Gemini 4 cache writes at 1.25x the input price from 12 Jan 2027, which the gate does not model (it uses 1x).

## Privacy
No network calls, no telemetry. Session entries it writes: `ctxctl` (queue and anchor), `ctxctl-decision` (numbers only), `context_edit` stubs holding the model's own note.

Uninstalling leaves existing sessions as they are: `⟨ctx N⟩` tags stay and pruned results stay pruned, because `context_edit` entries persist. To get one back, reinstall and `context_restore` it, or `/tree` to before the edit.

## What the model gets
- Every tool result ends with a handle, e.g. `⟨ctx 17 · ~4.2k tok⟩`. The last result of each batch also gets a meter: `⟨ctx turn 12 · context 48.2k · in 1.21M (cached 1.13M) · $0.41 · 9m⟩`.
- `context_prune {ids, note}` replaces those results with `[pruned at turn T by you: <note>. Was ~N tokens. context_restore <id> brings it back.]`.
- `context_restore {ids}` brings the original back byte-for-byte.

## How it works
- Edits are pi `context_edit` entries emitted from `turn_end`. The raw history is untouched, so resume, fork, `/tree` and replay work as usual.
- Prunes are queued and applied in one batch when all of these hold:
  - at least 8,000 tokens are pending;
  - the edit pays back its cache rewrite within `horizonTurns` (10): `S·r·10 ≥ R·(w−r)`, using the model's own `cost` from pi's catalog with `w = max(cacheWrite, input)` and R counted per provider (table above). With Claude 5.5 prices (ratio about 24) that is `R ≤ 0.42·S`; with Gemini 3.x (ratio 9) `R ≤ 1.1·S`. If the full batch fails, the deepest targets are dropped until the rest passes;
  - at least 5 turns have passed since the last edit;
  - the target is not in the last 2 turns.
- On an applied edit, an anchor is set on the last answered tool result before the first target. `before_provider_request` puts one extra `cache_control` there, so the prefix up to it stays cached. The anchor is never added when 4 breakpoints are already in use (OAuth), on a thread `continue`, or for non-Anthropic payloads. Prunes at or before the anchor are rejected; a restore there is allowed and drops the anchor.
- Extension state is one `custom` entry (`ctxctl`). It is rebuilt from the active branch on start, reload, resume, fork, `/tree` and compaction (compaction resets it).

## Develop
```sh
npm ci
npm test           # offline: local mock Anthropic endpoint + the real pi CLI, no key, no network
npm run typecheck
```

## A/B harness (paid, gated)
Results (stats only): `ab/RESULTS.md`. Runbook: `ab/task/README.md`. `ab/run.ts` refuses to start unless `AB_SPEND_APPROVED=1`. It kills a run over its per-run cap ($5 Opus 5.5 / $2.50 Sonnet 5.5) and stops the campaign at $22 total.
