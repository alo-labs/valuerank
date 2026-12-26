The review of the brief is in `ADVISOR.md` (106 lines), with findings, risks, missed sources and one-line instructions for each lane. Scratch files are in `work/`.

**What changes the plan:**
- **L1:** the Hugging Face leaderboard has moved to `harness-hub/harness-leaderboard`, and its scores can be downloaded as JSON and CSV. Overall performance is Claude Code 51.4%, Pi 50.4%, Codex 48.5% and OMP 48.3%, with overlapping confidence intervals.
- **L2:** the FrontierHarness conflict is settled by the project's own v1.1 README: Pi 57.7%, OMP 57.3%, Claude Code 58.9%, Codex 61.1%, ZCode 61.9%. The 61.9% belongs to ZCode alone. An earlier v1.0 also includes OMP, at 56.7% against Pi's 60.0%.
- **L4 and L5:** the Kimi K3 test is almost certainly Composio's. The Reddit, deuts.org, Korean and Composio pages should count as one benchmark.

**Main risks flagged:**
- In the leaderboard capture, each score sits above its harness name, so it is easy to assign OMP the wrong number.
- `oppi` and `ompi` on that board are Hugging Face variants, not OMP.
- Vals and Arena cover Pi but not OMP, so the acceptance rule should allow "Pi, no OMP" as a valid result.

**Confirmed so far:** five tests from three groups include OMP. Pi is ahead of OMP in four of them, sometimes by very little; the exception is Composio's Kimi K3 test.

**Not read:**
- Reddit's JSON returned 403, and old.reddit.com returned a page without the post.
- The arXiv API returned 429, and I did not retry it.
- Lobsters returned a bot check.
- GitHub code search printed nothing, which may be a silent failure.
- I did not check the Artificial Analysis or productcompass pages, or the stencil.so figures. Those stay with L5.

<!-- tool calls: {"bash": 24} -->
