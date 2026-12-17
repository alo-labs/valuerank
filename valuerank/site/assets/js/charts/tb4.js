// Terminal-Bench 4.0: resolution rate against total cost with the Pareto frontier (log x axis).
// Two cost bases, like the Bug Hunt chart (shared site-build pricing in valuerank/site/planpricing.py):
// API is the row's total cost; Plan is that cost divided by the selected route's Value Multiple
// (its lower bound when recorded, E74), showing only plan-priced rows with the Plan frontier.
import { baseLayout, emptySpec, finite, frontierIds, makeSpec, renderSpec, resolveOptions } from './common.js';
import { axisWith, dollarTick, logTicks, spikes } from './theme.js';
import { frontierLine, providerOf, providerTraces } from './providers.js';

export function buildTb4(data, options) {
  const opts = resolveOptions(options);
  const { tokens } = opts;
  const planMode = opts.basis === 'plan';
  const all = (data ?? []).filter((r) => finite(r.costUsd) && r.costUsd > 0 && finite(r.resolutionRatePct));
  const totalRows = finite(options?.totalRows) && options.totalRows > 0 ? options.totalRows : all.length;
  const rows = planMode
    ? all.filter((r) => r.plan && finite(r.plan.costUsd) && r.plan.costUsd > 0)
    : all;
  const label = planMode
    ? `Scatter chart of Terminal-Bench 4.0 resolution rate against plan cost per run for ${rows.length} official rows. ${rows.length} of ${totalRows} rows have a plan route.`
    : `Scatter chart of Terminal-Bench 4.0 resolution rate against total cost for ${rows.length} official rows.`;
  if (!rows.length) {
    return emptySpec(opts, label, planMode
      ? 'No Terminal-Bench 4.0 rows have a plan route.'
      : 'No Terminal-Bench 4.0 rows are available.');
  }

  const costOf = (r) => (planMode ? r.plan.costUsd : r.costUsd);
  // API mode keeps today's sweep frontier; Plan mode uses the server-side frontier on plan cost.
  const ids = planMode
    ? new Set(rows.filter((r) => r.planFrontier).map((r) => r.model))
    : frontierIds(rows, (r) => r.model, (r) => r.costUsd, (r) => r.resolutionRatePct, 'lower');
  const frontier = rows.filter((r) => ids.has(r.model)).sort((a, b) => costOf(a) - costOf(b));
  const custom = (r) => planMode
    ? [r.baseModel, r.agent, r.resolutionRatePct, r.plan.planLabel ?? '', r.tokens, r.rankLabel, r.model, r.plan.valueMultiple, r.plan.grade]
    : [r.baseModel, r.agent, r.resolutionRatePct, r.uncertaintyPct, r.tokens, r.rankLabel, r.model];
  const hover = planMode
    ? '<b>%{customdata[0]}</b><br>Resolution: %{customdata[2]:.1f}%<br>Plan cost: $%{x:,.0f} (%{customdata[3]}, %{customdata[7]}x, %{customdata[8]})<br>Agent: %{customdata[1]}<br>Tokens: %{customdata[4]}<br>Rank: %{customdata[5]}<br>Variant: %{customdata[6]}'
    : '<b>%{customdata[0]}</b><br>Resolution: %{customdata[2]:.1f}% ± %{customdata[3]:.1f}%<br>Cost: $%{x:,.0f}<br>Agent: %{customdata[1]}<br>Tokens: %{customdata[4]}<br>Rank: %{customdata[5]}<br>Variant: %{customdata[6]}';
  const traces = [
    frontierLine(frontier.map(costOf), frontier.map((r) => r.resolutionRatePct), tokens, 'linear', planMode ? 'Plan cost frontier (larger dots)' : 'Pareto frontier (larger dots)'),
    ...providerTraces(rows, {
      x: costOf, y: (r) => r.resolutionRatePct, provider: (r) => providerOf(r.baseModel, r.model),
      frontier: (r) => ids.has(r.model), custom, hover,
    }, tokens),
  ];
  const best = Math.max(...rows.map((r) => r.resolutionRatePct));
  // The card's own heading names the chart, so the plot carries no title of its own.
  const base = baseLayout(opts, '');
  const layout = {
    ...base,
    margin: { ...base.margin, t: 24, b: 80 },
    xaxis: axisWith(base.xaxis, planMode ? 'Plan cost (USD, log scale)' : 'Total cost (USD, log scale)', { type: 'log', autorange: false, ...logTicks(rows.map(costOf), dollarTick), ...spikes(tokens) }),
    yaxis: axisWith(base.yaxis, 'Resolution rate (%)', { range: [0, Math.max(64, Math.round(best * 1.1))], ticksuffix: '%', ...spikes(tokens) }),
    legend: { ...base.legend, y: -0.14 },
  };
  const frontierText = `Frontier: ${frontier.map((r) => r.baseModel).join(', ')}.`;
  return makeSpec(opts, {
    traces, layout, label,
    summary: planMode
      ? `Plan basis: Terminal-Bench 4.0 resolution rate against plan cost, ${rows.length} official rows. ${rows.length} of ${totalRows} rows have a plan route. ${frontierText}`
      : `Terminal-Bench 4.0 resolution rate against total cost, ${rows.length} official rows. ${frontierText}`,
    labels: {
      points: rows.map((r) => ({ id: r.model, label: r.baseModel, x: costOf(r), y: r.resolutionRatePct, frontier: ids.has(r.model) })),
      options: { fontSize: 9, markerRadius: 12, safety: 1.12 }, dark: tokens.dark,
    },
  });
}

export const renderTb4 = (container, data, options, plotly) => renderSpec(container, buildTb4(data, options), options, plotly);
