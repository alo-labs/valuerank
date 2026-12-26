# Reference: FrontierHarness Pareto charts (read 22 December 2026, built-in browser)

Screenshots in this folder:
- runta-v1.1-fig1-cost.jpg: Runta post v1.1, Figure 1 "Cost per task and pass rate of each harness", Cost view, All models.
- runta-v1.1-fig1-speed.jpg: the same figure, Speed view.
- frontierharness-org-v1.1-cost.jpg: frontierharness.org leaderboard, v1.1, Cost view, All models.
- frontierharness-org-v1.0-cost.jpg: frontierharness.org leaderboard, v1.0, Cost view.

## What the charts show

| Item | v1.1 (Runta Figure 1 and frontierharness.org v1.1) | frontierharness.org v1.0 |
|---|---|---|
| x axis | "Average cost per task", US dollars | "Median cost per task", US dollars |
| x scale | Linear (ticks $0.60, $0.70, $0.80, $0.90 evenly spaced) | Log (ticks $1, $2, $5, $10, $20) |
| y axis | "Pass rate", percent; linear; the org page puts its ticks at the data min and max with even steps (50.6%, 54.4%, 58.2%, 61.9%), Runta uses round 2-point ticks | "Pass rate", percent, linear, ticks at 50.0%, 55.6%, 61.1%, 66.7% |
| Direction | Better is top left: further left = cheaper, higher = more passes (the post says so in words). Axes not reversed. | Same |
| Cost per task or per pass | x is cost per TASK. Cost per pass is not plotted; it is used only for the "best value" cards and Figures 3, 6, 7. | x is cost per TASK (median). Note: the Runta v1.1 post calls the v1.0 figure "median cost per pass" ("the median cost per pass differed by 17 times"), while the v1.0 board labels the same numbers "Median cost per task" (Pi $2.43, OMP $4.75). Our report.md calls them median cost per pass. To settle in DATA. |
| Switch | A Cost / Speed toggle: Speed puts time per task on x, same y. Also a model filter (All models, GLM-5.3, GLM Flash, DeepSeek, Muse, Kimi-K3) on v1.1. No per task / per pass switch. Figure 3 (a table) has a Show switch: Cost per pass, Cost per task, Pass rate. | Cost / Speed toggle |
| Dots | One point per harness, a distinct shape and colour per harness (circle, diamond, square, triangle, hexagon), about 10 px, flat fill, thin outline | Same |
| Labels | Harness name in its own colour next to its point; the org page adds a second line "pass rate · cost" in grey monospace (for example "61.1% · $0.573"). Labels are placed by hand to avoid overlaps and are sometimes far from the point (Pi on the org v1.1 page). A legend of shapes sits above the chart as well. | Same, with name and "pass rate · cost" |
| Frontier line | One orange line (about #f0a050, 2 px, solid) that joins the frontier points in order of cost with straight segments, not a step line. No shaded area. | Same: Exo Harness, Pi, DSH Creator, Codex |
| Frontier rule | Runta: "The orange line joins the harnesses that no other harness beats in both cost and pass rate." That is the non-dominated set (lower cost and higher pass rate). v1.1 All models frontier: OpenCode v2, Pi, Codex CLI, ZCode. | Same rule |
| Theme | Dark background, light grid lines dashed, monospace axis numbers; org page has a light/dark toggle (◐) | Same |

## Definitions on the Runta page
- "Cost per pass: the average cost per task divided by the pass rate."
- Runta's reason for plotting cost per task: a line from the origin to a point has slope pass rate ÷ cost = passes per dollar, so cost per pass is the inverse of that slope.
- "Best value" rule (cards): lowest cost per pass, unless another harness costs at most 30% more per pass and passes at least 5 points more often.

## Implications for our chart
- The look to copy: shaped, coloured points with name and "pass rate · cost" labels, one orange straight-segment frontier line, top left = better, dashed grid.
- Runta plots cost per task, not cost per pass. The owner asked for pass rate against pass cost, so our x would be cost per pass; that is a deliberate difference from the reference to state in the chart, or we offer a per task / per pass switch.
- Runta uses a log x axis when costs spread widely (v1.0, 17x) and linear when they are close (v1.1).
