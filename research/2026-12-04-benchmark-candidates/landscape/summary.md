# Landscape (Quick, 2026-12-04)

A map, not evidence. No scores.

## Taxonomy
- Agentic issue resolution on real repositories (SWE-bench family, SWE-rebench, SWE-bench-Live, Senior SWE-bench, DeepSWE).
- Long-horizon and original engineering tasks (FrontierCode, DeepSWE, SWE-Serve, Dream-Folding-Bench style domain tasks).
- Terminal and DevOps operation (Terminal-Bench, ITBench).
- Code quality judged on real projects (AI Coding Daily), bug finding (Bug Hunt Bench).
- Contamination-limited mixed suites with coding categories (LiveBench, LiveCodeBench).
- App building and migration (Vals Vibe Code Bench, Code Migration; dropped by O221/O225).
- Aggregators that republish others' numbers (llm-stats, BenchLM, Klu, Epoch's benchmark hub): leads only, never a leaf source unless they ran the benchmark.

## Leaders and challengers
- Artificial Analysis runs FrontierCode and Terminal-Bench per configuration and names the effort (already ValueRank leaves).
- Vals AI runs many coding boards on its own harness, usually one effort per model.
- Independent maintainers: SWE-rebench (Nebius), SWE-bench-Live (Microsoft), Snorkel's Senior SWE-bench, Bug Hunt Bench, AI Coding Daily, LiveBench.

## Adjacent categories
Agent benchmarks outside code (browsing, tool use), and human-preference arenas (Code Arena WebDev: Elo, not task success).

## Vocabulary
"reasoning effort" (low, medium, high, xhigh, max), "thinking budget", "pass@1", "resolved rate", "harness", "scaffold", "agent", "contamination-free", "decontaminated", "live".

## Pitfalls
- Most boards run one effort per model, which caps exact-effort coverage (the October finding).
- Aggregators mix vendor self-reports with independent runs.
- Version churn: a new board version is a different benchmark.

## Sources
See sources.md.
