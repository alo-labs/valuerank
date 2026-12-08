// Score decomposition: stacked contribution of each category to a model's overall score.
import { baseLayout, emptySpec, finite, makeSpec, nameOf, pick, renderSpec, resolveOptions, weightSuffix } from './common.js';
import { axisWith, categoryColor, textTicks } from './theme.js';

const COST_KEY = 'costComposite';

/** Plot height for `count` horizontal bars: about 26px a row plus room for the title, legend and axis. */
export const barHeight = (count) => Math.max(360, count * 26 + 150);

/**
 * Points each category adds to the model's overall score (the fixed cost-share rule of
 * valuerank.plan_costs.blend): cost takes its share when the model has a cost score and the
 * available quality dimensions split the rest in proportion to their weights.
 * costWeightPct overrides the published cost weight.
 */
export function contributions(model, dimensions, basis, costWeightPct) {
  const costDim = dimensions.find((d) => d.key === COST_KEY);
  const totals = Object.fromEntries(dimensions.map((d) => [d.category, 0]));
  const entries = dimensions.map((d) => ({
    category: d.category,
    cost: d.key === COST_KEY,
    value: d.key === COST_KEY ? pick(model.costDims, basis) : (model.dims?.[d.key] ?? null),
    weight: d.weightPct,
  })).filter((e) => finite(e.value));
  const quality = entries.filter((e) => !e.cost);
  const qualityWeight = quality.reduce((sum, e) => sum + e.weight, 0);
  if (!(qualityWeight > 0)) return totals;
  const cost = entries.find((e) => e.cost);
  const share = cost ? (costWeightPct ?? costDim.weightPct) / 100 : 0;
  if (cost) totals[cost.category] += cost.value * share;
  quality.forEach((e) => { totals[e.category] += (e.value * e.weight * (1 - share)) / qualityWeight; });
  return totals;
}

export function buildDecomposition(models, options) {
  const opts = resolveOptions(options);
  const { basis, costLabel } = opts;
  const rows = (models ?? []).filter((m) => finite(pick(m.overall, basis))).sort((a, b) => pick(a.overall, basis) - pick(b.overall, basis));
  const label = `Stacked bar chart of score contribution by category for ${rows.length} models, ${opts.basisLabel}.`;
  if (!rows.length) return emptySpec(opts, label, 'No ranked models are available.');

  const categoryKeys = [...new Set(opts.dimensions.map((d) => d.category))];
  const parts = rows.map((m) => contributions(m, opts.dimensions, basis, opts.costWeightPct));
  const traces = categoryKeys.map((key) => {
    const name = opts.categories[key] ?? key;
    return {
      y: rows.map(nameOf), x: parts.map((p) => Math.round(p[key] * 100) / 100), name, type: 'bar', orientation: 'h', showlegend: true,
      // A hairline in the surface colour separates the stacked segments (no outline ink).
      marker: { color: categoryColor(key, opts.tokens), line: { color: opts.tokens.bg, width: 1.5 } },
      hovertemplate: `<b>${name}</b>: %{x:.2f} pts<extra>%{y}</extra>`,
    };
  });
  const base = baseLayout(opts, `Score decomposition by category (${costLabel})${weightSuffix(opts)}`);
  const layout = {
    ...base, barmode: 'stack', bargap: 0.38,
    xaxis: axisWith(base.xaxis, 'Score contribution (points)', { range: [0, 100], showline: false, ticks: '' }),
    // Every model is named: the plot grows with the rows instead of skipping labels.
    yaxis: axisWith(base.yaxis, '', { showgrid: false, tickfont: textTicks(base.yaxis), dtick: 1 }),
    legend: { ...base.legend, y: 1, yanchor: 'bottom', traceorder: 'normal' },
    margin: { ...base.margin, t: 92, b: 48 },
    height: barHeight(rows.length),
  };
  const leader = rows[rows.length - 1];
  return makeSpec(opts, {
    traces, layout, label,
    summary: `${nameOf(leader)} leads with ${pick(leader.overall, basis).toFixed(1)} points on the ${opts.basisLabel}; bars split each score into ${categoryKeys.length} categories.`,
  });
}

export const renderDecomposition = (container, data, options, plotly) => renderSpec(container, buildDecomposition(data, options), options, plotly);
