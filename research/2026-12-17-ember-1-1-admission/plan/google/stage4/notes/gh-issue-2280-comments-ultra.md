---
title: 'GitHub antigravity-cli #2280 comments Yuansamas3 and Pho3niX90 Ultra readings'
id: gh-issue-2280-comments-ultra
tags:
- google-plan-allowances-575231
source: https://github.com/google-antigravity/antigravity-cli/issues/2280
status: draft
type: note
tier: practitioner
content_type: article
deprecated: false
summary: 'Imported stage-4 gap-fill from stage1 archive (Meta route); raw bytes stay in stage1/archive.'
---

# GitHub antigravity-cli #2280 comments Yuansamas3 and Pho3niX90 Ultra readings

Source: https://github.com/google-antigravity/antigravity-cli/issues/2280 (imported from gh-issue-2280-comments-api.json; see stage1/MANIFEST.tsv for raw SHA-256)

--- by Yuansamas3 at 2026-12-11T14:55:16Z: ### Controlled Follow-Up Telemetry (Dec 11, 2026 — Google AI Ultra `$199.99/mo`, `agy v1.5.28` / Desktop `v2.39.0`)

> **TL;DR — The observed quota consumption cannot be reconciled with a single proportional conversion from published API token costs under the tested accounting assumptions.**
> Across 40 controlled, paired, tool-free requests (`< 200K` input tokens each), `Gemini 4 Carbon` incurred only **`1.393×`** the published API token cost of `Gemini 4 Neon`, including all reported thinking tokens. Even under adversarial `1%` quantization alignment, the observed checkpoints imply a `Carbon`-to-`Neon` quota consumption ratio exceeding **`2.13×` per `$1.00` of published API cost** (assuming settled accounting after each `20s` pause and stable conversion rates), and an additional **`3.00×`** `Carbon` weighting reproduces all six observed checkpoints. Could Google clarify what *"cost of the tokens"* means in `agy usage`, and whether model-specific quota multipliers are applied independently of published API pricing?

Following up with an isolated, single-device **4-phase interleaved (`ABAB`: `Neon → Carbon → Neon → Carbon`)** benchmark on a freshly reset `gemini-5h` window (`reset_time: 2026-12-11T18:37:24Z`), designed to separate:
1. **Published token-cost differences** (unit API pricing + higher `High`-effort thinking token volume on `Carbon`), from
2. **Unpublished model-specific quota multipliers per `$1.00` of published API token cost**, while mitigating potential time-of-day capacity effects and bounding `1%` step quantization.

---

#### 1. Experimental Protocol (`N1 → C1 → N2 → C2`, `20 vs 20` Stateless `High` Turns)
* **Isolation**: Pre-flight 22-second silent check across 24 `agy usage --json` reads showed no rung or cluster-constellation shift, and local SQLite `gen_metadata` logs confirmed `0` other local `agy` CLI or Desktop calls during the 15-minute window (`13:56:12Z – 14:11:18Z`, no external sessions active).
* **Matched Workload (`< 200K` tokens/turn)**: Each stateless turn piped a uniquely permuted 7,200-row modular-primality dataset (`~134K–146K` total input tokens including CLI system prompt, keeping all requests `< 200K` tokens). `Neon #k` and `Carbon #k` (`k = 1..20`) received **byte-identical prompts** with tools disabled (`0` tool calls), followed by a `20s` settlement wait before sampling `agy usage --json` (assuming quota accounting has settled within `20s`).
* **Interleaved Topology**:
  * `BASE` (`13:57:17Z`, 40 parallel quota samples)
  * **`N1`**: 10 stateless turns on `gemini-4-neon-high` (`seeds 1..10`) → 20s settle → 40 quota samples (`13:59:54Z`)
  * **`C1`**: 10 stateless turns on `gemini-4-carbon-high` (`seeds 1..10`) → 20s settle → 40 quota samples (`14:04:30Z`)
  * **`N2`**: 10 stateless turns on `gemini-4-neon-high` (`seeds 11..20`) → 20s settle → 40 quota samples (`14:07:08Z`)
  * **`C2`**: 10 stateless turns on `gemini-4-carbon-high` (`seeds 11..20`) → 20s settle → 40 quota samples (`14:11:18Z`)
* **Reference Published Gemini 4 API Rates**:
  * `Gemini 4 Neon`: `$3.00 / 1M` uncached input, `$0.15 / 1M` cache read, `$15.00 / 1M` output (including thinking tokens).
  * `Gemini 4 Carbon`: `$4.00 / 1M` uncached input, `$0.20 / 1M` cache read, `$20.00 / 1M` output (including thinking tokens).

---

#### 2. Raw Phase-by-Phase Telemetry (`40/40` Correct Answers)

| Phase (UTC) | Model (`High`) | Turns (Acc) | Avg Latency | Uncached Input | Cache Read | Total Output (`Thinking` + `Text`) | Published API Cost | `gemini-5h` Shard Mean (`Min` .. `Max`) | Integer `1%` Rung |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`BASE`** (`13:57:17Z`) | — | — | — | — | — | — | — | `96.6420%` (`95.9987%` .. `96.9850%`) | **`96%`** |
| **`N1`** (`13:59:54Z`) | `gemini-4-neon-high` | `10` (`10/10`) | `30.7s` | `1,350,097` | `0` | `29,127` (`29,089` + `38`) | **`$4.4872`** | `95.5765%` (`94.9983%` .. `95.9111%`) | **`95%`** (`-1`) |
| **`C1`** (`14:04:30Z`) | `gemini-4-carbon-high` | `10` (`10/10`) | `65.8s` | `1,274,189` | `63,434` | `57,658` (`57,620` + `38`) | **`$6.2626`** | `91.5397%` (`91.2895%` .. `91.6958%`) | **`91%`** (`-4`) |
| **`N2`** (`14:07:08Z`) | `gemini-4-neon-high` | `10` (`10/10`) | `31.3s` | `1,344,254` | `0` | `27,828` (`27,791` + `37`) | **`$4.4502`** | `91.4470%` (`91.1415%` .. `91.6640%`) | **`91%`** (`0`) |
| **`C2`** (`14:11:18Z`) | `gemini-4-carbon-high` | `10` (`10/10`) | `62.1s` | `1,256,107` | `93,357` | `57,405` (`57,368` + `37`) | **`$6.1912`** | `88.4350%` (`88.0199%` .. `88.9728%`) | **`88%`** (`-3`) |
| **`POST`** (`14:18:03Z`) | *(+$1.0842 Carbon)* | — | — | — | — | — | `+$1.0842` | `87.4609%` (`87.0199%` .. `87.9728%`) | **`87%`** (`-1`) |

**20-Turn Totals per Model (Identical 20 Prompts)**:
* **`Gemini 4 Neon (High)`**: `2,694,351` uncached input + `0` cache read + `56,955` output (`56,880` thinking) = **`$8.9374`** published API cost.
* **`Gemini 4 Carbon (High)`**: `2,530,296` uncached input + `156,791` cache read + `115,063` output (`114,988` thinking, **`2.02×` Neon**) = **`$12.4538`** published API cost (**`1.393×` Neon**).

---

#### 3. Root Cause of `/usage` `+1%` Non-Monotonic Bounce (`#2440` / `#2479`): `1%` Step Quantization + Static Offset Clusters

Comparing the response constellations at `C2` (`14:11:18Z`) vs `POST` (`14:18:03Z`, after `+$1.0842` Carbon usage crossed the `88% → 87%` boundary) reveals **5 recurring response clusters** shifting simultaneously by a **one-percentage-point step consistent with IEEE-754 `float32` subtraction rounding (`0.0099999905 = 167772 × 2^-24` near `0.88`)** while preserving each cluster's fractional offset:

* Cluster A: `0.8801993728 → 0.8701993823` (`Δ = -0.0099999905`)
* Cluster B: `0.8808994293 → 0.8708994389` (`Δ = -0.0099999904`)
* Cluster C: `0.8853150010 → 0.8753150105` (`Δ = -0.0099999905`)
* Cluster D: `0.8861900568 → 0.8761900663` (`Δ = -0.0099999905`)
* Cluster E: `0.8897275925 → 0.8797276020` (`Δ = -0.0099999905`)
* *(Likewise across `N2 → C2`: `0.9161900878 → 0.8861900568`, `Δ = -0.0300000310`; `0.9166398644 → 0.8866399527`, `Δ = -0.0299999117`.)*

`RetrieveUserQuotaSummary` returns a `1%`-quantized rung (`0.01` step width, invariant whether quantized via `floor` or `round`) plus a recurring fractional offset observed across `≈ [-0.002%, +0.99%]` (`-0.00166%` on `BASE`/`N1` min values up to `+0.98496%` on `BASE` max value, consistent with per-replica or per-shard static `float32` dithering). When consecutive `/usage` calls hit a low-offset cluster (`0.8802 → 88%`) followed by a high-offset cluster (`0.8897 → 89%`), integer rounding produces a `+1%` upward bounce.

---

#### 4. Closed-Form Quantization-Bounded Proof of Per-Dollar & Per-Task Weighting

`agy usage --json` states: *"Quota is consumed proportionally to the cost of the tokens."*

Treating every checkpoint `k ∈ {0..5}` as an exact `1.00%`-wide quantization interval (`96% → 95% → 91% → 91% → 88% → 87%`), let `(α_N, α_C)` be the `gemini-5h` percentage consumed **per `$1.00` of published API token cost**:

1. **Strict Closed-Form Upper Bound on `Neon` (`N2` interleaved directly between `C1` and `C2`)**:
   In `N2`, `$4.4502` of `Neon High` did not cross a `1%` boundary (`91% → 91%`), proving total `N2` drain is `< 1.00%`:
   * `α_N < 1.00% / $4.450182 = 0.2247% per $1` *(implied 5h Neon cap `> $445.0`)*
2. **Strict Closed-Form Interval on `Carbon` (`C1` and `C2`)**:
   In `C1` (`95% → 91%`), `$6.2626` of `Carbon High` crossed 4 boundaries (`> 3.00%` minimum continuous drain), while across `C1 → C2` (`95% → 88%`), total drain is `< 8.00%`:
   * `α_C ∈ (3.00% / $6.262603, 8.00% / $12.453802) = (0.4790%, 0.6424%) per $1` *(implied 5h Carbon cap `$155.7 – $208.8`)*
3. **Strict Per-Dollar Lower Bound & Consistency with `3.00×`**:
   * **Closed-Form Mathematical Lower Bound**: Even under the most adversarial possible `1%` quantization alignment at every boundary:
     `α_C / α_N > (3 / 6.262603) / (1 / 4.450182) = 2.1318×` (**`≥ 2.13×` per `$1.00` of published API cost**)
   * **Consistent with `3.00×` (`#2199`)**: Assuming settled accounting after each `20s` wait and stable conversion rates across the 15-minute run, a `3.00×` per-dollar weight (`α_N = 0.1725% / $1`, `α_C = 0.5175% / $1`, starting at `96.0100%`) satisfies all 6 checkpoints simultaneously (`96.0100% → 95.2360% → 91.9951% → 91.2274% → 88.0235% → 87.4624%`). *(An earlier `16 × 16` peak-window run at `12:18–12:41Z` also observed `~2.95×–3.19×` per-task drain, though at `~1` vs `~3` rungs it is secondary to the quantization-bounded `ABAB` bounds above.)*
4. **Output-Only / Thinking-Only Billing Also Ruled Out (`> 3.00×` Strict Per-Task Lower Bound)**:
   * Comparing 10-turn `C1` (`> 3.00%` drain, `> 0.300%`/turn) directly against adjacent 10-turn `N2` (`< 1.00%` drain, `< 0.100%`/turn) establishes a **strict per-task quota drain ratio `> 3.00×`** (consistent with `2.1318 × 1.3934 = 2.97×` across the 20-turn average, and `4.18×` at `3.00×` per-dollar weight).
   * Even if input tokens were weighted at zero and quota were billed **exclusively on output + thinking tokens** at published rates (`$20/M` vs `$15/M`), the expected per-task ratio would be only **`2.76×`** for `C1` vs `N2` (`$1.1532 ÷ $0.4174`) and **`2.69×`** across all 20 turns (`$2.3013 ÷ $0.8543`)—both strictly `< 3.00×`. Thus, output-heavy weighting alone cannot explain the measured `gemini-5h` depletion.

---

#### 5. Additional Telemetry Notes (`gemini-weekly` Rolling Behavior & Sub-TTL Prefix Cache Drops)
* **`gemini-weekly` 168h Rolling Recovery**: Between `12:41Z` and `13:48Z` on Dec 11, `gemini-weekly` `remaining_fraction` *increased* from `0.6965` (`69.24%–70.14%`) to `0.7207` (`71.93%–72.16%`) while displaying the same `reset_time` (`2026-12-12T22:03:27Z`), matching 81 local turns executed 168 hours earlier (`2026-12-04 13:10–13:49Z`) rolling out of the 7-day window.
* **Sub-TTL Prefix Cache Drops (`>100K` Context, Deduplicated)**: Filtering local protobuf `gen_metadata` strictly for consecutive same-model, same-effort, non-`/compact` turns at `>100K` context (`1,356` sub-60s turns) identified `2` strict `< 60s` complete cache drops (`cache_read = 0` at `Δt = 9.2s` and `10.6s`, `230K` and `125K` uncached re-bills) and `9` drops inside `60s – 240s` (below the 5-minute implicit cache TTL, including `Δt = 173.5s` at `230K` tokens during concurrent CLI activity).

#### Questions / Requests for `comp:billing/quota`
1. Could you clarify the **per-model quota weight multipliers** applied to `Gemini 4 Carbon` vs `Gemini 4 Neon` and `Hydrogen`, **or confirm that quota consumption is not strictly proportional to published API token cost** (contrary to the current `agy usage` description)?
2. Could `RetrieveUserQuotaSummary` / `agy usage` stabilize offset selection across polls or expose un-offset quantized percentages so `/usage` does not exhibit `+1%` non-monotonic bounces across the `[-0.002%, +0.99%]` offset cluster spread?
--- by Pho3niX90 at 2026-12-13T12:50:25Z: Adding an independent data point from another **Google AI Ultra** account on **`agy` 1.5.30** (Dec 13, 2026), measured with controlled single-turn ACP runs (`Gemini 4 Neon`, fresh nonces, 0 cache hits) and `agy usage --json` before/after each turn:

| Run | Mode | Tokens (in / out [thought] / total) | API-equiv ($3/$15) | `gemini-weekly` delta | `gemini-5h` delta |
| --- | --- | --- | ---: | ---: | ---: |
| A | `agy acp` (`agentScript=false`) | 9,469 / 8,563 [8,288] / 18,032 | $0.1569 | -0.06591% | -0.26366% |
| B | `agy acp` (`agentScript=true` via `systemPrompt.append`) | 9,503 / 8,576 [8,301] / 18,079 | $0.1572 | -0.06366% | -0.25465% |

Key takeaways matching this audit:
- **Implied Ultra weekly Gemini ceiling:** **~$238–$247/week** (`$0.1569 / 0.0006591`), closely matching the ~$230/week Dec 6 figure here (down from ~$1,144/week in Nov).
- **Implied 5-hour ceiling & ratio:** **~$60/5h**, with an exact **4.00×** weekly-to-5h ratio (`0.26366% / 0.06591% = 4.00`) — meaning 4 full 5-hour windows exhaust the entire 7-day weekly pool.
- **Ruled out #1890 regression:** `agentScript=true` via ACP `systemPrompt.append` (used by clients like T3 Code) is currently metered at ~1.0× (same as `agentScript=false`), so the fast weekly drain on Ultra is from the reduced weekly cap itself rather than the reverted 4× custom-agent multiplier.

