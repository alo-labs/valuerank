// Theme tokens, colour maps and Plotly layout defaults shared by every chart, on the Ālo Labs house
// system (alo-exp/design): Hanken Grotesk for text, Geist Mono for numbers, hairline grids one step
// off the surface, quiet axes and a surface-coloured tooltip. Light and dark are each chosen, not flipped.
export const PLOTLY_CONFIG = Object.freeze({
  responsive: true,
  // The toolbar appears on hover (or a tap), so it never sits on the title.
  displayModeBar: 'hover',
  modeBarButtonsToRemove: ['select2d', 'lasso2d', 'autoScale2d', 'zoomIn2d', 'zoomOut2d', 'toggleSpikelines', 'hoverClosestCartesian', 'hoverCompareCartesian'],
  displaylogo: false,
  toImageButtonOptions: { format: 'png', scale: 2 },
});

// Model colours live in providers.js (Artificial Analysis' provider colours).

/**
 * Score categories in a validated categorical order (dataviz six checks: every adjacent pair of the
 * stack, cost | software engineering | professional work | reliability | knowledge, clears CVD ΔE 8),
 * each stepped for its theme. The light steps below 3:1 on white are relieved by the legend and the table.
 */
export const CATEGORY_COLORS = Object.freeze({
  cost: '#00b894', code: '#257de0', prod: '#f47230', rely: '#6a4ce2', intel: '#f2a600', language: '#ee7fac',
});
export const CATEGORY_COLORS_DARK = Object.freeze({
  cost: '#00a888', code: '#338ced', prod: '#e76624', rely: '#9887ef', intel: '#d28e05', language: '#e24d8b',
});

export const FALLBACK_COLOR = '#64748b';
export const FONT_FAMILY = 'Hanken Grotesk,system-ui,sans-serif';
export const MONO_FAMILY = 'Geist Mono,ui-monospace,SFMono-Regular,Menlo,monospace';

/** A category's colour on the active theme. */
export const categoryColor = (key, tokens) => (tokens?.dark ? CATEGORY_COLORS_DARK : CATEGORY_COLORS)[key] ?? FALLBACK_COLOR;

export function rankColor(rank) {
  if (rank === 1) return 'var(--gold)';
  if (rank === 2) return 'var(--silver)';
  if (rank === 3) return 'var(--bronze)';
  return 'var(--muted)';
}

export function scoreColor(score) {
  if (score >= 65) return '#22c55e';
  if (score >= 50) return '#3b82f6';
  if (score >= 35) return '#f59e0b';
  return '#ef4444';
}

// Ālo Labs "Quiet dark" neutrals (alo-exp/design DESIGN.md and DESIGN.dark.md), hairlines composited over the surface:
// grid is --line-2 (the faint hairline), axis is --line; the tooltip sits on the surface (light) or --surface-2 (dark).
const PALETTE = {
  light: {
    bg: '#ffffff', text: '#585c64', grid: '#ebebea', title: '#16171a', dim: '#d4d4d1', missing: '#efeee9',
    axis: '#dcdcdb', hover: '#ffffff', good: '#1d6b42', bad: '#a3261f', accent: '#b5179e',
  },
  dark: {
    bg: '#15171b', text: '#a2a6ad', grid: '#26282c', title: '#f1f1ee', dim: '#3d3f43', missing: '#1c1f24',
    axis: '#383a3e', hover: '#1c1f24', good: '#5fc48d', bad: '#ff8a80', accent: '#cf68c0',
  },
};
const CSS_VARS = {
  bg: '--bg-card', text: '--text-secondary', grid: '--border-faint', title: '--text-primary', dim: '--border-hover', axis: '--border',
};

/**
 * Colour tokens for the active theme. `getVar(name)` may read a CSS custom
 * property; an empty answer falls back to the built-in palette.
 */
export function themeTokens({ dark = false, getVar } = {}) {
  const base = PALETTE[dark ? 'dark' : 'light'];
  const tokens = { ...base, dark: Boolean(dark) };
  if (getVar) {
    for (const [key, name] of Object.entries(CSS_VARS)) tokens[key] = String(getVar(name) ?? '').trim() || base[key];
  }
  return tokens;
}

/** Quiet axis: hairline grid, no zero line, a baseline only where `line` is asked for, numbers in Geist Mono. */
export function plotlyAxis(tokens, { line = false } = {}) {
  return {
    gridcolor: tokens.grid,
    gridwidth: 1,
    zeroline: false,
    zerolinecolor: tokens.axis,
    showline: line,
    linecolor: tokens.axis,
    linewidth: 1,
    ticks: line ? 'outside' : '',
    ticklen: 4,
    tickcolor: tokens.axis,
    tickfont: { color: tokens.text, size: 11, family: MONO_FAMILY },
    title: { font: { color: tokens.text, size: 12, family: FONT_FAMILY }, standoff: 14 },
    automargin: true,
  };
}

/** Category axes (model names, versions) read in the text face, not the number face. */
export const textTicks = (axis, size = 12) => ({ ...axis.tickfont, family: FONT_FAMILY, size });

export function plotlyLayout(tokens) {
  return {
    paper_bgcolor: tokens.bg,
    plot_bgcolor: tokens.bg,
    font: { family: FONT_FAMILY, color: tokens.text, size: 12 },
    margin: { t: 56, r: 20, b: 60, l: 20, pad: 4 },
    hovermode: 'closest',
    // The hover target is wider than the dot: the pointer only has to be near it.
    hoverdistance: 24,
    hoverlabel: {
      bgcolor: tokens.hover,
      bordercolor: tokens.axis,
      font: { family: FONT_FAMILY, size: 13, color: tokens.title },
      align: 'left',
      namelength: -1,
    },
    legend: {
      orientation: 'h', x: 0, xanchor: 'left', y: -0.16, yanchor: 'top', bgcolor: 'rgba(0,0,0,0)',
      font: { size: 12, color: tokens.text, family: FONT_FAMILY }, itemsizing: 'constant', itemclick: 'toggle', itemdoubleclick: 'toggleothers',
    },
    modebar: { bgcolor: 'rgba(0,0,0,0)', color: tokens.text, activecolor: tokens.accent },
    barcornerradius: 4,
    xaxis: plotlyAxis(tokens, { line: true }),
    yaxis: plotlyAxis(tokens),
  };
}

/** Chart title: left-aligned, semibold, in the ink colour. */
export const plotlyTitle = (tokens, size = 15) => ({ color: tokens.title, size, family: FONT_FAMILY, weight: 600 });

/** Title block: left-aligned to the card edge, at the top of the figure. */
export const titleBlock = (tokens, text, size) => ({
  text, font: plotlyTitle(tokens, size), x: 0, xref: 'container', xanchor: 'left', y: 1, yref: 'container', yanchor: 'top', pad: { t: 14, l: 4 },
});

/** Axis with a title string plus the themed defaults (Plotly 2 title object). */
export function axisWith(base, title, extra = {}) {
  return { ...base, ...extra, title: { ...base.title, text: title } };
}

/** Crosshair to the hovered point: hairline spikes to both axes. */
export const spikes = (tokens) => ({
  showspikes: true, spikemode: 'toaxis', spikesnap: 'data', spikethickness: 1, spikedash: 'dot', spikecolor: tokens.text,
});

/** Breaks a long title at a colon or before its last parenthesis so it wraps on a narrow screen. */
export function wrapTitle(text, limit = 36) {
  const value = String(text ?? '');
  if (value.length <= limit || value.includes('<br>')) return value;
  const colon = value.indexOf(': ');
  if (colon > 0) return `${value.slice(0, colon + 1)}<br>${value.slice(colon + 2)}`;
  const paren = value.lastIndexOf(' (');
  if (paren > 0) return `${value.slice(0, paren)}<br>${value.slice(paren + 1)}`;
  return value;
}

/** Below this container width (px) a chart takes its compact layout. */
export const COMPACT_WIDTH = 640;

/**
 * The layout for a narrow screen: titles wrap instead of running off the edge, type and margins tighten.
 * Leaves the layout unchanged when it has no title or axes to adjust.
 */
export function compactLayout(layout) {
  const out = { ...layout, margin: { ...layout.margin, r: Math.min(layout.margin?.r ?? 12, 12), l: Math.min(layout.margin?.l ?? 8, 8) } };
  if (layout.title?.text) {
    const text = wrapTitle(layout.title.text, 34);
    const lines = text.split('<br>').length;
    out.title = { ...layout.title, text, font: { ...layout.title.font, size: 14 } };
    out.margin.t = Math.max(layout.margin?.t ?? 0, 36 + lines * 20);
  }
  for (const key of ['xaxis', 'yaxis']) {
    const axis = layout[key];
    if (axis?.title?.text) out[key] = { ...axis, title: { ...axis.title, text: wrapTitle(axis.title.text, 30), font: { ...axis.title.font, size: 11 } } };
    // A crowded 1-3-10 log ladder keeps only its powers of ten on a phone.
    if (axis?.tickvals?.length > 6) {
      const keep = axis.tickvals.map((v, i) => i).filter((i) => Number.isInteger(Math.round(Math.log10(axis.tickvals[i]) * 1e6) / 1e6));
      out[key] = { ...(out[key] ?? axis), tickvals: keep.map((i) => axis.tickvals[i]), ticktext: keep.map((i) => (axis.ticktext ?? axis.tickvals)[i]) };
    }
  }
  if (layout.legend) out.legend = { ...layout.legend, font: { ...layout.legend.font, size: 11 } };
  return out;
}

/** Legend entries a figure shows: traces that set showlegend, named. */
const legendNames = (traces) => (traces ?? []).filter((t) => t.showlegend === true && t.name).map((t) => String(t.name));

/** Rows a horizontal legend wraps to in `width` px, packing entries in order (a 40px key plus its text each). */
export function legendRows(names, width, fontSize = 12) {
  if (!names.length) return 0;
  let rows = 1;
  let used = 0;
  names.forEach((name) => {
    const item = name.length * fontSize * 0.62 + 52;
    if (used > 0 && used + item > width) { rows += 1; used = 0; }
    used += item;
  });
  return rows;
}

/** Legend row height for a font size, as Plotly draws it. */
export const legendRowHeight = (fontSize = 12) => fontSize + 9;

const lineCount = (text) => String(text).split('<br>').length;

/** Room under the plot for the x axis' ticks and title. */
const bottomAxisBlock = (layout) => (layout.xaxis?.title?.text ? 38 + lineCount(layout.xaxis.title.text) * 16 : 30);

/**
 * After Plotly has drawn a bottom legend, the margin and height that fit the legend as drawn
 * (`legendHeight`, px), or null when the estimate was already within 4px or the legend is not a bottom one.
 */
export function refitLegend(layout, legendHeight) {
  if (layout.legend?.yref !== 'container' || layout.legend.y !== 0 || !(legendHeight > 0)) return null;
  const b = bottomAxisBlock(layout) + legendHeight + 8;
  if (Math.abs(b - layout.margin.b) <= 4) return null;
  return { 'margin.b': b, height: Math.max(layout.height + b - layout.margin.b, (layout.margin.t ?? 0) + b + 300) };
}

/**
 * Places a horizontal legend by measure instead of a fraction of the plot, so it never runs into the axis
 * title above it on any screen: a bottom legend sits at the foot of the figure with the margin sized for
 * the axis block plus its rows; a top legend (y >= 1) sits between the title and the plot.
 */
export function fitLegend(layout, traces, width) {
  const legend = layout.legend;
  const names = legendNames(traces);
  if (!legend || !names.length) return layout;
  const size = legend.font?.size ?? 12;
  const rows = legendRows(names, Math.max(200, width - 40), size);
  const block = rows * legendRowHeight(size) + 6;
  const margin = { ...layout.margin };
  if ((legend.y ?? 0) >= 1) {
    const title = layout.title?.text ? 22 + lineCount(layout.title.text) * 20 : 12;
    const top = (layout.annotations ?? []).some((a) => a.yref === 'paper' && a.y === 1 && a.yanchor === 'bottom') ? 20 : 0;
    margin.t = title + block + top + 8;
    return { ...layout, margin, legend: { ...legend, yref: 'container', y: 1 - title / (layout.height ?? 450), yanchor: 'top' } };
  }
  margin.b = bottomAxisBlock(layout) + block + 8;
  // A legend that wraps to many rows takes height from the figure, not from the plot: at least 300px stay for the data.
  const height = Math.max(layout.height ?? 450, (margin.t ?? 0) + margin.b + 300);
  return { ...layout, margin, height, legend: { ...legend, yref: 'container', y: 0, yanchor: 'bottom', valign: 'top' } };
}

/** relayout payload that re-themes an existing plot without rebuilding it. */
export function plotlyThemeUpdate(tokens) {
  return {
    paper_bgcolor: tokens.bg,
    plot_bgcolor: tokens.bg,
    'font.color': tokens.text,
    'title.font.color': tokens.title,
    'hoverlabel.bgcolor': tokens.hover,
    'hoverlabel.bordercolor': tokens.axis,
    'hoverlabel.font.color': tokens.title,
    'legend.font.color': tokens.text,
    'modebar.color': tokens.text,
    'modebar.activecolor': tokens.accent,
    'xaxis.gridcolor': tokens.grid,
    'xaxis.zerolinecolor': tokens.axis,
    'xaxis.linecolor': tokens.axis,
    'xaxis.tickfont.color': tokens.text,
    'xaxis.title.font.color': tokens.text,
    'yaxis.gridcolor': tokens.grid,
    'yaxis.zerolinecolor': tokens.axis,
    'yaxis.linecolor': tokens.axis,
    'yaxis.tickfont.color': tokens.text,
    'yaxis.title.font.color': tokens.text,
  };
}

/** Log-axis ticks on a 1-3-10 ladder inside [min, max] with a margin, labelled by `format`. */
export function logTicks(values, format, margin = 0.15) {
  const low = Math.log10(Math.min(...values)) - margin;
  const high = Math.log10(Math.max(...values)) + margin;
  const tickvals = [];
  for (let decade = Math.floor(low); decade <= Math.ceil(high); decade += 1) {
    [1, 3].forEach((step) => {
      const value = Number((step * 10 ** decade).toPrecision(1));
      if (Math.log10(value) >= low && Math.log10(value) <= high) tickvals.push(value);
    });
  }
  return { range: [low, high], tickvals, ticktext: tickvals.map(format) };
}

/** "$0.03", "$3", "$300", "$3k" for a log cost axis. */
export const dollarTick = (value) => (value >= 1000 ? `$${value / 1000}k` : `$${value}`);
