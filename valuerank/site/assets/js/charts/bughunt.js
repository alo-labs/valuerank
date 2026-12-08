// Bug Hunt ranking: bugs fixed (planted plus unplanted, O163) against the board's cost per run, log x axis.
// The frontier flag comes with each row (valuerank/build_bug_hunt_board.py); rows without a positive cost are not plotted.
import { baseLayout, emptySpec, finite, makeSpec, renderSpec, resolveOptions } from './common.js';
import { axisWith, dollarTick, logTicks, spikes } from './theme.js';
import { frontierLine, providerOf, providerTraces } from './providers.js';

const KIND = { list: 'list-rate estimate', bill: 'billed', floor: 'lower bound (floor)' };

/** "GPT-6.2 Sol (max effort) - mean of 3" -> "GPT-6.2 Sol (max)". */
export const shortLabel = (id) => id.replace(/ - mean of \d+/, '').replace(/ effort/, '');

export function buildBugHunt(data, options) {
  const opts = resolveOptions(options);
  const { tokens } = opts;
  const rows = (data ?? []).filter((r) => finite(r.costUsd) && r.costUsd > 0 && finite(r.total));
  const label = `Scatter chart of bugs fixed, planted plus unplanted, against cost per run for ${rows.length} Bug Hunt Bench rows.`;
  if (!rows.length) return emptySpec(opts, label, 'No priced Bug Hunt Bench rows are available.');

  const frontier = rows.filter((r) => r.frontier).sort((a, b) => a.costUsd - b.costUsd);
  const custom = (r) => [r.id, r.harness, r.planted, r.unplanted, KIND[r.costKind] ?? r.costKind, r.vendor];
  const hover = '<b>%{customdata[0]}</b><br>Total: %{y:.1f} = %{customdata[2]:.1f} planted + %{customdata[3]:.1f} unplanted<br>Cost per run: $%{x:,.2f} (%{customdata[4]})<br>Harness: %{customdata[1]}';
  const traces = [
    frontierLine(frontier.map((r) => r.costUsd), frontier.map((r) => r.total), tokens, 'hv', 'Cost frontier (green-ringed dots)'),
    ...providerTraces(rows, {
      x: (r) => r.costUsd, y: (r) => r.total, provider: (r) => providerOf(r.vendor, r.id),
      frontier: (r) => Boolean(r.frontier), custom, hover,
    }, tokens, { dot: 10, frontier: 14 }),
  ];
  const best = Math.max(...rows.map((r) => r.total));
  // The card's own heading names the chart, so the plot carries no title of its own.
  const base = baseLayout(opts, '');
  const layout = {
    ...base,
    height: 560,
    margin: { ...base.margin, t: 24, b: 80 },
    xaxis: axisWith(base.xaxis, 'Cost per run (USD, log scale)', { type: 'log', autorange: false, ...logTicks(rows.map((r) => r.costUsd), dollarTick), ...spikes(tokens) }),
    yaxis: axisWith(base.yaxis, 'Bugs fixed (planted + unplanted)', { range: [0, Math.ceil((best * 1.1) / 10) * 10], ...spikes(tokens) }),
    legend: { ...base.legend, y: -0.14 },
  };
  return makeSpec(opts, {
    traces, layout, label,
    summary: `Bugs fixed (planted plus unplanted) against cost per run, ${rows.length} rows. Frontier: ${frontier.map((r) => shortLabel(r.id)).join(', ')}.`,
    labels: {
      // Every row is a dot the labels keep clear of; only the frontier rows are named.
      points: rows.map((r) => ({ id: r.id, label: r.frontier ? shortLabel(r.id) : '', x: r.costUsd, y: r.total, frontier: Boolean(r.frontier) })),
      options: { fontSize: 9, markerRadius: 12, safety: 1.12 }, dark: tokens.dark,
    },
  });
}

export const renderBugHunt = (container, data, options, plotly) => renderSpec(container, buildBugHunt(data, options), options, plotly);
