// Bug Hunt ranking: bugs fixed (planted plus unplanted, O163) against the board's cost per run, log x axis.
// The frontier flag comes with each row (valuerank/build_bug_hunt_board.py); rows without a positive cost are not plotted.
import { emptySpec, finite, makeSpec, renderSpec, resolveOptions } from './common.js';
import { DOMINATED_COLOR, FRONTIER_COLOR, FONT_FAMILY, frontierRing } from './theme.js';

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
  const dominated = rows.filter((r) => !r.frontier);
  const custom = (r) => [r.id, r.harness, r.planted, r.unplanted, KIND[r.costKind] ?? r.costKind, r.vendor];
  const hover = '<b>%{customdata[0]}</b><br>Total: %{y:.1f} = %{customdata[2]:.1f} planted + %{customdata[3]:.1f} unplanted<br>Cost per run: $%{x:,.2f} (%{customdata[4]})<br>Harness: %{customdata[1]}';
  const traces = [
    { x: dominated.map((r) => r.costUsd), y: dominated.map((r) => r.total), mode: 'markers', type: 'scatter', name: 'Board rows', marker: { size: 10, color: DOMINATED_COLOR, opacity: 0.6 }, customdata: dominated.map(custom), hovertemplate: `${hover}<extra></extra>` },
    { x: frontier.map((r) => r.costUsd), y: frontier.map((r) => r.total), mode: 'markers', type: 'scatter', name: 'Cost frontier', marker: { size: 14, color: FRONTIER_COLOR, line: { width: 2, color: frontierRing(tokens) } }, customdata: frontier.map(custom), hovertemplate: `${hover}<extra>Frontier</extra>` },
    { x: frontier.map((r) => r.costUsd), y: frontier.map((r) => r.total), mode: 'lines', type: 'scatter', name: 'frontier-curve', line: { shape: 'hv', dash: 'dot', color: '#94a3b8', width: 2 }, hoverinfo: 'skip', showlegend: false },
  ];
  const best = Math.max(...rows.map((r) => r.total));
  const axis = { gridcolor: tokens.grid, zeroline: false };
  const layout = {
    paper_bgcolor: 'rgba(0,0,0,0)', plot_bgcolor: 'rgba(0,0,0,0)', font: { family: FONT_FAMILY, color: tokens.text },
    height: 560, margin: { l: 64, r: 24, t: 28, b: 80 }, hovermode: 'closest',
    xaxis: { ...axis, type: 'log', title: { text: 'Cost per run (USD, log scale)' }, tickprefix: '$', tickformat: ',.2f' },
    yaxis: { ...axis, title: { text: 'Bugs fixed (planted + unplanted)' }, range: [0, Math.ceil((best * 1.1) / 10) * 10] },
    legend: { orientation: 'h', y: -0.18 },
  };
  return makeSpec(opts, {
    traces, layout, label,
    summary: `Bugs fixed (planted plus unplanted) against cost per run, ${rows.length} rows. Frontier: ${frontier.map((r) => shortLabel(r.id)).join(', ')}.`,
    labels: {
      points: frontier.map((r) => ({ id: r.id, label: shortLabel(r.id), x: r.costUsd, y: r.total, frontier: true })),
      options: { fontSize: 9, markerRadius: 12, safety: 1.12 }, dark: tokens.dark,
    },
  });
}

export const renderBugHunt = (container, data, options, plotly) => renderSpec(container, buildBugHunt(data, options), options, plotly);
