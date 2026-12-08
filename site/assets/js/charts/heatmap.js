// Dimension heatmap (models x dimensions); also the data-section variant via options.height.
import { baseLayout, emptySpec, finite, makeSpec, nameOf, pick, renderSpec, resolveOptions } from './common.js';
import { MONO_FAMILY, axisWith, categoryColor, textTicks } from './theme.js';
import { contrastRatio, parseColor } from './providers.js';

/**
 * Scores are a magnitude, so one hue, light to dark (dataviz: sequential is a single-hue ramp). Each theme
 * has its own steps: on the light surface 0 is the palest blue; on the dark surface 0 recedes into it.
 */
export const COLORSCALES = {
  light: [[0, '#eef5fd'], [0.2, '#cce3fd'], [0.4, '#84b9f3'], [0.6, '#338ced'], [0.8, '#1b64be'], [1, '#0e3d7e']],
  dark: [[0, '#16202d'], [0.2, '#173558'], [0.4, '#1757ac'], [0.6, '#257de0'], [0.8, '#6aabf1'], [1, '#cce3fd']],
};
const INK = { light: '#ffffff', dark: '#16171a' };

/** The colour a 0–100 score takes on the scale. */
export function scaleColor(scale, value) {
  const at = Math.max(0, Math.min(1, value / 100));
  const upper = scale.findIndex(([stop]) => stop >= at);
  const [s1, c1] = scale[Math.max(0, upper - 1)];
  const [s2, c2] = scale[upper];
  const t = s2 === s1 ? 0 : (at - s1) / (s2 - s1);
  const [a, b] = [parseColor(c1), parseColor(c2)];
  return a.map((c, i) => Math.round(c + (b[i] - c) * t));
}

/** White or near-black cell text, whichever reads better on the cell's own colour. */
export function cellInk(scale, value) {
  const rgb = scaleColor(scale, value);
  return contrastRatio(rgb, [255, 255, 255]) >= contrastRatio(rgb, [22, 23, 26]) ? INK.light : INK.dark;
}
const COST_KEY = 'costComposite';

export function buildHeatmap(models, options) {
  const opts = resolveOptions(options);
  const { basis, costLabel, tokens } = opts;
  const rows = (models ?? []).filter((m) => finite(pick(m.overall, basis))).sort((a, b) => pick(b.overall, basis) - pick(a.overall, basis));
  const columns = [
    { label: costLabel, full: opts.dimensions.find((d) => d.key === COST_KEY)?.fullLabel ?? costLabel, category: 'cost', weight: opts.costWeightPct ?? opts.dimensions.find((d) => d.key === COST_KEY)?.weightPct ?? 0, value: (m) => pick(m.costDims, basis) },
    ...opts.dimensions.filter((d) => d.key !== COST_KEY).map((d) => ({ label: d.label, full: d.fullLabel ?? d.label, category: d.category, weight: d.weightPct, value: (m) => m.dims?.[d.key] ?? null })),
  ];
  const labelText = `Heatmap of normalised scores for ${rows.length} models across ${columns.length} dimensions, ${opts.basisLabel}.`;
  if (!rows.length) return emptySpec(opts, labelText, 'No ranked models are available.');

  const x = columns.map((c) => c.label);
  const y = rows.map(nameOf);
  const z = rows.map((m) => columns.map((c) => (finite(c.value(m)) ? c.value(m) : null)));
  const missingCount = z.flat().filter((v) => v === null).length;
  const scale = COLORSCALES[tokens.dark ? 'dark' : 'light'];
  const underlay = {
    type: 'heatmap', z: z.map((r) => r.map(() => 0)), x, y, zmin: 0, zmax: 1, showscale: false, hoverinfo: 'skip', xgap: 2, ygap: 2,
    colorscale: [[0, tokens.missing], [1, tokens.missing]],
  };
  const data = {
    type: 'heatmap', z, x, y, colorscale: scale, zmin: 0, zmax: 100, hoverongaps: false, xgap: 2, ygap: 2,
    customdata: rows.map((m, r) => columns.map((c, k) => ({
      model: m.name, dim: c.full, score: z[r][k] === null ? 'Not available' : z[r][k].toFixed(1), weight: c.weight.toFixed(2), missing: z[r][k] === null,
    }))),
    hovertemplate: '<b>%{customdata.model}</b> — %{customdata.dim}<br>Score: %{customdata.score}<br>Dimension weight: %{customdata.weight}%<extra></extra>',
    showscale: true,
    colorbar: {
      title: { text: 'Score', side: 'top', font: { color: tokens.text, size: 11 } }, thickness: 10, len: 0.6, outlinewidth: 0, ticks: '',
      tickfont: { color: tokens.text, size: 10, family: MONO_FAMILY }, tickvals: [0, 25, 50, 75, 100],
    },
  };
  const groups = [];
  columns.forEach((c, i) => {
    if (groups.length && groups[groups.length - 1].key === c.category) groups[groups.length - 1].end = i;
    else groups.push({ key: c.category, start: i, end: i });
  });
  // Each category is a coloured strip over its columns, named in the legend below the matrix (the legend
  // spaces the names, so a one-column category never runs into its neighbour).
  const shapes = groups.map((g) => ({
    type: 'rect', xref: 'x', x0: g.start - 0.5 + 0.06, x1: g.end + 0.5 - 0.06, yref: 'paper', ysizemode: 'pixel', yanchor: 1, y0: 4, y1: 8,
    fillcolor: categoryColor(g.key, tokens), line: { width: 0 },
  }));
  const groupKeys = groups.map((g) => ({
    type: 'scatter', mode: 'markers', x: [null], y: [null], name: opts.categories[g.key] ?? g.key, hoverinfo: 'skip', showlegend: true,
    marker: { symbol: 'square', size: 10, color: categoryColor(g.key, tokens) },
  }));
  const cellNotes = rows.flatMap((m, r) => columns.map((c, k) => {
    const value = z[r][k];
    const color = value === null ? tokens.text : cellInk(scale, value);
    return { x: c.label, y: nameOf(m), xref: 'x', yref: 'y', text: value === null ? '⊘' : value.toFixed(0), showarrow: false, font: { size: 10, color, family: MONO_FAMILY } };
  }));
  const base = baseLayout(opts, `Normalised score matrix (${rows.length} models × ${columns.length} dimensions)`);
  // Tall enough that every model row is named (about 24px a row), never shorter than the caller asks.
  const height = Number(opts.height);
  const fitted = Math.max(height, rows.length * 24 + 190);
  const layout = {
    ...base,
    xaxis: axisWith(base.xaxis, '', { side: 'top', tickangle: -30, showgrid: false, showline: false, ticks: '', tickfont: textTicks(base.xaxis, 11) }),
    yaxis: axisWith(base.yaxis, '', { autorange: 'reversed', showgrid: false, tickfont: textTicks(base.yaxis, 12) }),
    margin: { t: 118, r: 24, b: 56, l: 20, pad: 4 },
    shapes, annotations: cellNotes,
    legend: { ...base.legend, y: 0, yanchor: 'top', yref: 'paper' },
    height: Number.isFinite(height) ? fitted : undefined,
  };
  return makeSpec(opts, {
    traces: [underlay, data, ...groupKeys], layout, label: labelText,
    summary: `Normalised scores (0–100) for ${rows.length} models across ${columns.length} dimensions. ${missingCount ? `Cells without data: ${missingCount}.` : 'Every cell has a value.'}`,
  });
}

export const renderHeatmap = (container, data, options, plotly) => renderSpec(container, buildHeatmap(data, options), options, plotly);
