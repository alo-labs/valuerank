// Rank displacement between the quality-only rank and the overall rank on the active basis.
import { baseLayout, emptySpec, finite, makeSpec, nameOf, pick, renderSpec, resolveOptions, weightSuffix } from './common.js';
import { MONO_FAMILY, axisWith, textTicks } from './theme.js';
import { providerColor, providerLegend, providerOf } from './providers.js';
import { barHeight } from './decomposition.js';

const places = (n) => `${n} place${n === 1 ? '' : 's'}`;

export function buildDisplacement(models, options) {
  const opts = resolveOptions(options);
  const { basis, costLabel, tokens } = opts;
  const rows = (models ?? [])
    .filter((m) => finite(pick(m.rank, basis)) && finite(m.qualityRank) && finite(pick(m.overall, basis)))
    .sort((a, b) => pick(a.overall, basis) - pick(b.overall, basis));
  const label = `Bar chart of rank displacement for ${rows.length} models, ${opts.basisLabel}.`;
  if (!rows.length) return emptySpec(opts, label, 'No ranked models are available.');

  const disp = rows.map((m) => m.qualityRank - pick(m.rank, basis));
  const wording = (d) => (d > 0 ? `Cost bonus: rises ${places(d)}` : d < 0 ? `Cost penalty: falls ${places(-d)}` : 'No change');
  const provider = (m) => providerOf(m.developer, m.name);
  const trace = {
    y: rows.map(nameOf), x: disp, type: 'bar', orientation: 'h',
    // Each bar in its provider's colour; the bar's side (and the +/- label) shows the direction.
    marker: { color: rows.map((m) => providerColor(provider(m), tokens)), opacity: 0.92, line: { color: tokens.bg, width: 1 } }, showlegend: false,
    text: disp.map((d) => (d > 0 ? `+${d}` : `${d}`)), textposition: 'outside', cliponaxis: false, textfont: { size: 11, color: tokens.text, family: MONO_FAMILY },
    hovertemplate: rows.map((m, i) => `<b>${m.name}</b><br>Quality rank: #${m.qualityRank}<br>Overall rank: #${pick(m.rank, basis)}<br>${wording(disp[i])}<extra></extra>`),
  };
  const base = baseLayout(opts, `Rank displacement: quality rank vs ${opts.basisLabel}${weightSuffix(opts)}`);
  const layout = {
    ...base, bargap: 0.38,
    xaxis: axisWith(base.xaxis, `Places gained (right) or lost (left) once ${costLabel} is weighted`, {
      zeroline: false, showline: false, ticks: '', range: [Math.min(-3, Math.min(...disp) - 1.5), Math.max(3, Math.max(...disp) + 1.5)],
    }),
    yaxis: axisWith(base.yaxis, '', { showgrid: false, tickfont: textTicks(base.yaxis), dtick: 1 }),
    margin: { ...base.margin, t: 84 },
    legend: base.legend,
    height: barHeight(rows.length) + 40,
    // The no-change line: one solid hairline in the axis ink.
    shapes: [{ type: 'line', x0: 0, x1: 0, y0: -0.5, y1: rows.length - 0.5, line: { color: tokens.text, width: 1 } }],
    annotations: [
      { xref: 'paper', x: 1, xanchor: 'right', yref: 'paper', y: 1, yanchor: 'bottom', text: 'Cost bonus: rose →', font: { color: tokens.text, size: 11 }, showarrow: false },
      { xref: 'paper', x: 0, xanchor: 'left', yref: 'paper', y: 1, yanchor: 'bottom', text: '← Cost penalty: fell', font: { color: tokens.text, size: 11 }, showarrow: false },
    ],
  };
  const rises = disp.filter((d) => d > 0).length;
  const falls = disp.filter((d) => d < 0).length;
  return makeSpec(opts, {
    traces: [trace, ...providerLegend(rows.map(provider), tokens)], layout, label,
    summary: `Cost weight lifts ${rises} and lowers ${falls} of ${rows.length} models relative to their quality-only rank on the ${opts.basisLabel}.`,
  });
}

export const renderDisplacement = (container, data, options, plotly) => renderSpec(container, buildDisplacement(data, options), options, plotly);
