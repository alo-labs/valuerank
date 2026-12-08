// Terminal-Bench 4.0: resolution rate against total cost with the Pareto frontier (log x axis).
import { baseLayout, emptySpec, finite, frontierIds, makeSpec, renderSpec, resolveOptions } from './common.js';
import { axisWith, dollarTick, logTicks, spikes } from './theme.js';
import { frontierLine, providerOf, providerTraces } from './providers.js';

export function buildTb4(data, options) {
  const opts = resolveOptions(options);
  const { tokens } = opts;
  const rows = (data ?? []).filter((r) => finite(r.costUsd) && r.costUsd > 0 && finite(r.resolutionRatePct));
  const label = `Scatter chart of Terminal-Bench 4.0 resolution rate against total cost for ${rows.length} official rows.`;
  if (!rows.length) return emptySpec(opts, label, 'No Terminal-Bench 4.0 rows are available.');

  const ids = frontierIds(rows, (r) => r.model, (r) => r.costUsd, (r) => r.resolutionRatePct, 'lower');
  const frontier = rows.filter((r) => ids.has(r.model)).sort((a, b) => a.costUsd - b.costUsd);
  const custom = (r) => [r.baseModel, r.agent, r.resolutionRatePct, r.uncertaintyPct, r.tokens, r.rankLabel, r.model];
  const hover = '<b>%{customdata[0]}</b><br>Resolution: %{customdata[2]:.1f}% ± %{customdata[3]:.1f}%<br>Cost: $%{x:,.0f}<br>Agent: %{customdata[1]}<br>Tokens: %{customdata[4]}<br>Rank: %{customdata[5]}<br>Variant: %{customdata[6]}';
  const traces = [
    frontierLine(frontier.map((r) => r.costUsd), frontier.map((r) => r.resolutionRatePct), tokens),
    ...providerTraces(rows, {
      x: (r) => r.costUsd, y: (r) => r.resolutionRatePct, provider: (r) => providerOf(r.baseModel, r.model),
      frontier: (r) => ids.has(r.model), custom, hover,
    }, tokens),
  ];
  const best = Math.max(...rows.map((r) => r.resolutionRatePct));
  // The card's own heading names the chart, so the plot carries no title of its own.
  const base = baseLayout(opts, '');
  const layout = {
    ...base,
    margin: { ...base.margin, t: 24, b: 80 },
    xaxis: axisWith(base.xaxis, 'Total cost (USD, log scale)', { type: 'log', autorange: false, ...logTicks(rows.map((r) => r.costUsd), dollarTick), ...spikes(tokens) }),
    yaxis: axisWith(base.yaxis, 'Resolution rate (%)', { range: [0, Math.max(64, Math.round(best * 1.1))], ticksuffix: '%', ...spikes(tokens) }),
    legend: { ...base.legend, y: -0.14 },
  };
  return makeSpec(opts, {
    traces, layout, label,
    summary: `Terminal-Bench 4.0 resolution rate against total cost, ${rows.length} official rows. Frontier: ${frontier.map((r) => r.baseModel).join(', ')}.`,
    labels: {
      points: rows.map((r) => ({ id: r.model, label: r.baseModel, x: r.costUsd, y: r.resolutionRatePct, frontier: ids.has(r.model) })),
      options: { fontSize: 9, markerRadius: 12, safety: 1.12 }, dark: tokens.dark,
    },
  });
}

export const renderTb4 = (container, data, options, plotly) => renderSpec(container, buildTb4(data, options), options, plotly);
