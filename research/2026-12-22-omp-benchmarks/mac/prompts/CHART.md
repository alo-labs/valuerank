LANE: CHART (design, first rung). Model: Claude Opus 5.5, thinking high, Pi --freehand.
Objective: write chart/index.html, a Pareto frontier chart page (pass rate against cost per pass) aggregating the six tests that ran all four agents (OMP, Pi, Claude Code, Codex), in the style of the FrontierHarness cost charts.

Inputs (read all first):
- chart/points.json (the combined points, 95% intervals, frontier, variant tally, per-test frontiers) and chart/compute-notes.md. These are the numbers. Never compute new ones by hand; if you need a derived value, compute it with a small python3 -I script in work/chart/ and say so in work/chart/notes.md.
- chart/data.json (24 records) and chart/data-notes.md (per-test pass rates, costs, units, task counts, models, source URLs).
- chart/ADVISOR.md (method, caveats, suggested title).
- chart/reference/reference.md and the four images in chart/reference/ (look at them: FrontierHarness style, orange staircase frontier).
- Data-visualization skill: read work/dataviz-skill/SKILL.md first; its references are in work/dataviz-skill/references/ (read palette.md, marks-and-anatomy.md, interaction.md, anti-patterns.md) and the validator is work/dataviz-skill/scripts/validate_palette.js. Run it: node work/dataviz-skill/scripts/validate_palette.js "<hex,hex,hex,hex>" --mode light, then --mode dark --surface <dark surface>, with --pairs all (scatter). Fix every FAIL. Record the commands and output in work/chart/notes.md. If node cannot run in your sandbox, record the exact error and use the palette.md slots that it says are validated.
Colour: the frontier line is orange (palette slot 2, #f47230 light / #e76624 dark). So the four agents must not use orange; pick four validated slots (e.g. blue, aqua, magenta, violet) and run the validator on exactly that set in both modes. Same colour per agent everywhere. Text is always in text colours (ink / secondary ink), never a series colour.

Page spec:
- One self-contained file, under 30 KB. Begins with <!DOCTYPE html>. <title> of 2 to 4 words in sentence case (e.g. "Agent cost frontier"). Right after it, <meta name="claude:search" content="..."> of two plain sentences on what the page is. Viewport meta width=device-width. No outside requests at all: no fonts, scripts or images from outside; use a system font stack.
- Inline SVG drawn by a small readable plain script from a data array (no minification, no library). Draw each SVG at its clientWidth with a named ResizeObserver. Script last in body, wrapped in { }.
- Themes: root data-theme="light", "dark", or none (then prefers-color-scheme). Use color-scheme light dark and light-dark() or equivalent; explicit body background. Dark is its own validated steps, not a flip.
- Main chart, large, at the top:
  x = combined cost per pass, axis label "Cost per pass, 1.0x = average of the four agents in the same test", log scale, cheaper on the left.
  y = average pass rate across the six tests (%).
  One dot per agent (>=8px), its name beside it in ink, thin 95% interval bars on both axes (from points.json).
  Frontier: an orange staircase through the frontier agents in FrontierHarness style, dashed because it is not stable.
  Choose the y range so all bars fit; do not zoom in so far that small gaps look large.
  Labels must never cover dots, bars or the line; place each in clear space (compute positions, then check).
- Title states the finding plainly: Pi costs the least per pass, and the four pass rates are too close to separate.
- Stability line beside or under the title: on the frontier in N of 16 ways of combining the tests (Pi 16, OMP 12, Codex 5, Claude Code 3), taken from points.json.
- Six small charts, one per test, each in its own units (dollars per pass; tokens for MiniMax; median dollars per pass for FH v1.0), each with its own frontier, task count, model(s) and source link (plain <a href>). Same colour per agent everywhere. Use a legend once plus direct labels.
- A plain table of all 24 pass rates and costs (with units), readable on a phone (wrap in an overflow-x:auto div or use the .stack pattern).
- At most six short notes, in full sentences:
  1. how the six tests were combined (each test counts equally; cost per pass divided by the geometric mean of the four agents in that test, then the geometric mean of the six ratios; pass rate is the plain mean of the six; intervals from the bootstrap described in compute-notes.md);
  2. MiniMax reports tokens, not dollars, and its score is a quality average, not a pass rate;
  3. the FH v1.0 cost is a median per pass;
  4. Composio Kimi K3 costs cover 24 of the 25 tasks;
  5. in Composio DeepSeek, Pi ran at a different reasoning setting from the others: verify the exact wording in data-notes.md / the source and state only what it says;
  6. leaving out Composio Kimi K3 takes OMP off the frontier.
  Leave out the Hugging Face / Oppi line entirely.
- Hover or keyboard focus on any dot shows its exact values (tooltip). Dots focusable (tabindex=0) with aria-label. Hit targets larger than the dot.
- Must read well at 360, 720 and 1240 px wide: no sideways page scroll, no overlap, no clipping. Small charts in a grid with minmax(0,1fr) tracks.
- No em-dashes anywhere (use commas, colons or "to"). No mention of how the work was done (no agents, models of the work, runs, checks). No names of people.
- Design: technology/data subject. Type: system sans stack, title 32 to 52px line-height 1.05; body 16 to 17px; nothing below 13px. White ground in light (#ffffff surface), deep near-black in dark (#191919 surface). Recessive grid and axes in secondary ink. No tracked capitals, no accent bars, no emoji.

Self-check before finishing: open the file with a tiny headless Playwright script if it is available (node -e with require('playwright'); chromium) at widths 360, 720, 1240 in light and dark, save screenshots to work/chart/, and look at them (read the PNG files). Fix overlaps. If Playwright is not available, record the exact error. Also: grep the file for "—" (must be none), check size < 30 KB, and that every number on the page matches points.json / data.json; list the check in work/chart/notes.md.

Output: chart/index.html, plus work/chart/notes.md (validator output, colour choice, checks done, anything unresolved). Pacing: write a first full version of chart/index.html within 15 minutes, then refine. Work limit 45 minutes.
