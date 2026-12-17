// Bug Hunt ranking: bugs fixed (planted plus unplanted, O163) against cost per run, log x axis.
// Two cost bases (Advisor points 1-3, 9): API is the board's cost per run; Plan is the board cost divided by
// the selected route's Value Multiple (site-build pricing in valuerank/site/planpricing.py), showing only
// plan-priced rows with the Plan frontier. Frontier flags come with each row; unpriced rows are not plotted.
import { baseLayout, emptySpec, finite, makeSpec, renderSpec, resolveOptions } from './common.js';
import { axisWith, dollarTick, logTicks, spikes } from './theme.js';
import { frontierLine, providerOf, providerTraces } from './providers.js';

const KIND = { list: 'list-rate estimate', bill: 'billed', floor: 'lower bound (floor)' };

/** "GPT-6.2 Sol (max effort) - mean of 3" -> "GPT-6.2 Sol (max)". */
export const shortLabel = (id) => id.replace(/ - mean of \d+/, '').replace(/ effort/, '');

export function buildBugHunt(data, options) {
  const opts = resolveOptions(options);
  const { tokens } = opts;
  const planMode = opts.basis === 'plan';
  const all = (data ?? []).filter((r) => finite(r.costUsd) && r.costUsd > 0 && finite(r.total));
  const totalRows = finite(options?.totalRows) && options.totalRows > 0 ? options.totalRows : all.length;
  const rows = planMode
    ? all.filter((r) => r.plan && finite(r.plan.costUsd) && r.plan.costUsd > 0)
    : all;
  const pricedCount = planMode ? rows.length : all.length;
  const label = planMode
    ? `Scatter chart of bugs fixed, planted plus unplanted, against plan cost per run for ${rows.length} Bug Hunt Bench rows. ${rows.length} of ${totalRows} rows have a plan route.`
    : `Scatter chart of bugs fixed, planted plus unplanted, against cost per run for ${rows.length} Bug Hunt Bench rows.`;
  if (!rows.length) {
    return emptySpec(opts, label, planMode
      ? 'No Bug Hunt Bench rows have a plan route.'
      : 'No priced Bug Hunt Bench rows are available.');
  }

  const costOf = (r) => (planMode ? r.plan.costUsd : r.costUsd);
  const onFrontier = (r) => (planMode ? Boolean(r.planFrontier) : Boolean(r.frontier));
  const frontier = rows.filter(onFrontier).sort((a, b) => costOf(a) - costOf(b));
  const custom = (r) => planMode
    ? [r.id, r.harness, r.planted, r.unplanted, r.plan.planLabel ?? '', r.vendor, r.plan.valueMultiple, r.plan.grade]
    : [r.id, r.harness, r.planted, r.unplanted, KIND[r.costKind] ?? r.costKind, r.vendor];
  const hover = planMode
    ? '<b>%{customdata[0]}</b><br>Total: %{y:.1f} = %{customdata[2]:.1f} planted + %{customdata[3]:.1f} unplanted<br>Plan cost per run: $%{x:,.2f} (%{customdata[4]}, %{customdata[6]}x, %{customdata[7]})<br>Harness: %{customdata[1]}'
    : '<b>%{customdata[0]}</b><br>Total: %{y:.1f} = %{customdata[2]:.1f} planted + %{customdata[3]:.1f} unplanted<br>Cost per run: $%{x:,.2f} (%{customdata[4]})<br>Harness: %{customdata[1]}';
  const traces = [
    frontierLine(frontier.map(costOf), frontier.map((r) => r.total), tokens, 'linear', planMode ? 'Plan cost frontier (larger dots)' : 'Cost frontier (larger dots)'),
    ...providerTraces(rows, {
      x: costOf, y: (r) => r.total, provider: (r) => providerOf(r.vendor, r.id),
      frontier: onFrontier, custom, hover,
    }, tokens, { dot: 10, frontier: 14 }),
  ];
  const best = Math.max(...rows.map((r) => r.total));
  // The card's own heading names the chart, so the plot carries no title of its own.
  const base = baseLayout(opts, '');
  const layout = {
    ...base,
    height: 560,
    margin: { ...base.margin, t: 24, b: 80 },
    xaxis: axisWith(base.xaxis, planMode ? 'Plan cost per run (USD, log scale)' : 'Cost per run (USD, log scale)', { type: 'log', autorange: false, ...logTicks(rows.map(costOf), dollarTick), ...spikes(tokens) }),
    yaxis: axisWith(base.yaxis, 'Bugs fixed (planted + unplanted)', { range: [0, Math.ceil((best * 1.1) / 10) * 10], ...spikes(tokens) }),
    legend: { ...base.legend, y: -0.14 },
  };
  const frontierText = `Frontier: ${frontier.map((r) => shortLabel(r.id)).join(', ')}.`;
  return makeSpec(opts, {
    traces, layout, label,
    summary: planMode
      ? `Plan basis: bugs fixed (planted plus unplanted) against plan cost per run, ${rows.length} rows. ${pricedCount} of ${totalRows} rows have a plan route. ${frontierText}`
      : `Bugs fixed (planted plus unplanted) against cost per run, ${rows.length} rows. ${frontierText}`,
    labels: {
      // Every row is a dot the labels keep clear of; only the frontier rows are named.
      points: rows.map((r) => ({ id: r.id, label: onFrontier(r) ? shortLabel(r.id) : '', x: costOf(r), y: r.total, frontier: onFrontier(r) })),
      options: { fontSize: 9, markerRadius: 12, safety: 1.12 }, dark: tokens.dark,
    },
  });
}

export const renderBugHunt = (container, data, options, plotly) => renderSpec(container, buildBugHunt(data, options), options, plotly);
