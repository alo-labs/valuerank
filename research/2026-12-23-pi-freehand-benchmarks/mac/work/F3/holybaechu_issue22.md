Shellmode 1.0.0 is the cheapest of five modes on MCP tasks, and costs the same as Pi's built-in modes on coding tasks. Against [Freehand](https://github.com/microsoft/FreeHand) (3a712af), which also gives the model one `bash` tool, two gaps remain, both on Opus 5.5.

## 1. Opus solves fewer MCP tasks than under Freehand

`ab-fresh-opus-5-5-all`: 40 fresh AutomationBench tasks × 3 reps. Shellmode cost less (R = 0.781, p < 0.0001) but solved 39 runs to Freehand's 49. The solved gate fails (one-sided sign test p = 0.011), so under the preregistration this pair is a LOSS. On Sonnet the same comparison is a WIN (R 0.755, 32 vs 33 solved).

Freehand solved more on 8 tasks and shellmode on 2:

- Freehand +2: `support-1473`, `finance-4042`, `marketing-1072`, `marketing-1136`
- Freehand +1: `hr-5102`, `marketing-1132`, `finance-4021`, `marketing-1084`
- Shellmode +1: `sales-520`, `support-1425`

Codemode leans the same way on Opus (45 vs 39, gate p = 0.073).

## 2. Freehand is cheaper on Opus's shell tasks

`ab-confirm-opus-5-5-code-freehand`: 20 SWE-rebench and ShellBench tasks × 3 reps. Overall no difference (R 1.082, p = 0.09, 48 vs 48 solved). By source, Freehand is cheaper on ShellBench: R = 1.164, p = 0.002 over 12 tasks. Shellmode's runs write about 15% more output tokens per task (median 6,338 vs 5,438). Sonnet leans the same way (ShellBench R 1.076, p = 0.09).

## Next

1. Read the Opus transcripts of both arms on the tasks above. Candidates for the cause: Freehand's model reads a tool's schema (`freehand mcp tools <server> <tool>`) before calling it, and its ~200-word prompt keeps replies short.
2. Make the change in shellmode's description or system prompt.
3. Pre-register an A/B of the change against 1.0.0 on fresh tasks, with Freehand as a second baseline, on Opus and Sonnet.

Reports, runs and preregistrations: [results](https://github.com/holybaechu/pi-extensions/tree/764309ff5375/extensions/pi-shellmode/bench/results) (branch `bench/shellmode-vs-freehand`).
