// ValueRank Pareto chart: quality against the cost of the active basis, in USD per run of the SDLC basket.
// The Plan basis plots the Plan cost (the basket's API cost divided by the route's Value Multiple), the API
// basis the API cost, so the axis always shows the cost the frontier is drawn on (viewmodel.pareto_set).
import { baseLayout, costText, emptySpec, finite, makeSpec, nameOf, pick, renderSpec, resolveOptions } from './common.js';
import { FRONTIER_COLOR, axisWith, developerColor, frontierRing } from './theme.js';

/** USD per basket run on the basis: the Plan cost on the Plan basis, the API cost on the API basis. */
export const basisCostUsd = (model, basis) => (basis === 'api' ? model.cost?.apiUsd : model.cost?.planUsd) ?? null;

/** Plot height in px: the default 450 leaves too little room to label ~30 configurations. */
export const PARETO_HEIGHT = 640;

const tickText = (value) => (value >= 1000 ? `$${value / 1000}k` : `$${value}`);

/** Log-axis range (log10 units) with a margin either side, and 1-3-10 ticks inside it. */
export function costAxis(costs) {
  const low = Math.log10(Math.min(...costs)) - 0.2;
  const high = Math.log10(Math.max(...costs)) + 0.2;
  const tickvals = [];
  for (let decade = Math.floor(low); decade <= Math.ceil(high); decade += 1) {
    [1, 3].forEach((step) => {
      const value = Number((step * 10 ** decade).toPrecision(1));
      if (Math.log10(value) >= low && Math.log10(value) <= high) tickvals.push(value);
    });
  }
  return { range: [low, high], tickvals, ticktext: tickvals.map(tickText) };
}

export function buildPareto(models, options) {
  const opts = resolveOptions(options);
  const { basis, costLabel, tokens } = opts;
  const x = (m) => basisCostUsd(m, basis);
  const rows = (models ?? []).filter((m) => finite(m.quality) && finite(x(m)) && x(m) > 0 && finite(pick(m.overall, basis)));
  const label = `Scatter chart of quality (vertical) against ${costLabel} in USD per basket run (horizontal, log scale) for ${rows.length} models, ${opts.basisLabel}.`;
  if (!rows.length) return emptySpec(opts, label, `No models with a quality score and a ${costLabel} are available.`);

  const isFrontier = (m) => Boolean(pick(m.pareto, basis));
  const frontier = rows.filter(isFrontier).sort((a, b) => x(a) - x(b));
  const dominated = rows.filter((m) => !isFrontier(m));
  const score = (m) => pick(m.costDims, basis);
  const custom = (m) => [m.name, pick(m.overall, basis), costText(m, basis), finite(score(m)) ? score(m).toFixed(1) : '—'];
  const hover = `<b>%{customdata[0]}</b><br>Quality: %{y:.1f}<br>${costLabel}: %{customdata[2]}<br>${costLabel} score: %{customdata[3]}<br>Overall: %{customdata[1]}`;
  const traces = [
    {
      x: dominated.map(x), y: dominated.map((m) => m.quality), mode: 'markers', type: 'scatter', name: 'Dominated',
      marker: { size: 11, color: dominated.map((m) => developerColor(m.developer)), opacity: 0.55 },
      customdata: dominated.map(custom), hovertemplate: `${hover}<extra></extra>`, showlegend: true,
    },
    {
      x: frontier.map(x), y: frontier.map((m) => m.quality), mode: 'markers', type: 'scatter', name: 'Pareto frontier',
      marker: { size: 14, color: FRONTIER_COLOR, line: { width: 2, color: frontierRing(tokens) } },
      customdata: frontier.map(custom), hovertemplate: `${hover}<extra>Frontier</extra>`, showlegend: true,
    },
    {
      // Straight segments: a spline bulges past the frontier points it joins.
      x: frontier.map(x), y: frontier.map((m) => m.quality), mode: 'lines', type: 'scatter', name: 'frontier-curve',
      line: { dash: 'dot', color: '#94a3b8', width: 2 }, hoverinfo: 'skip', showlegend: false,
    },
  ];
  const quality = rows.map((m) => m.quality);
  const base = baseLayout(opts, `ValueRank Pareto frontier: quality vs ${costLabel}`);
  const layout = {
    ...base,
    // Cheaper to the left, dearer to the right, on a log scale, as on AA's cost charts.
    xaxis: axisWith(base.xaxis, `${costLabel}, USD per basket run (log scale; cheaper ← · → dearer)`, { type: 'log', autorange: false, ...costAxis(rows.map(x)) }),
    yaxis: axisWith(base.yaxis, 'Quality sub-score (0–100)', { range: [Math.max(0, Math.min(...quality) - 8), Math.min(100, Math.max(...quality) + 8)], autorange: false }),
    annotations: [],
    legend: { orientation: 'h', y: -0.18 },
    margin: { ...base.margin, r: 24, b: 96 },
    // Tall enough that every model's name fits beside its dot without covering another.
    height: PARETO_HEIGHT,
  };
  const names = frontier.map(nameOf);
  return makeSpec(opts, {
    traces, layout, label,
    summary: `Quality against ${costLabel} (USD per basket run) for ${rows.length} models on the ${opts.basisLabel}. ${names.length ? `Pareto frontier: ${names.join(', ')}.` : 'No model is on the frontier.'}`,
    labels: {
      points: rows.map((m) => ({ id: m.slug, label: nameOf(m), x: x(m), y: m.quality, frontier: isFrontier(m) })),
      options: { fontSize: 9, markerRadius: 10, labelPad: 2, safety: 1.12, lines: [frontier.map((m) => ({ x: x(m), y: m.quality }))] },
      dark: tokens.dark,
    },
  });
}

export const renderPareto = (container, data, options, plotly) => renderSpec(container, buildPareto(data, options), options, plotly);
