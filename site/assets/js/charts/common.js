// Helpers shared by the chart modules: option resolution, accessible summaries
// and the thin render pipeline (plot, then place collision-safe labels).
import { COMPACT_WIDTH, compactLayout, fitLegend, refitLegend, themeTokens, plotlyLayout, titleBlock, PLOTLY_CONFIG } from './theme.js';
import { buildCollisionSafeLabelAnnotations, createRepairIO, labelLines, readGeometry, repairCollisionSafeLabelAnnotations } from './labels.js';

export const finite = (value) => typeof value === 'number' && Number.isFinite(value);

/** A per-basis object ({api, plan}) or a plain value, read for `basis`. */
export const pick = (value, basis) => (value !== null && typeof value === 'object' ? (value[basis] ?? null) : (value ?? null));

const DEFAULT_COST_LABELS = { api: 'API cost', plan: 'Plan cost' };

export function resolveOptions(options = {}) {
  const basis = options.basis === 'api' ? 'api' : 'plan';
  const dark = Boolean(options.dark);
  return {
    ...options,
    basis,
    dark,
    costLabel: options.costLabel ?? options.bases?.[basis]?.costLabel ?? DEFAULT_COST_LABELS[basis],
    basisLabel: options.bases?.[basis]?.label ?? `${basis === 'api' ? 'API' : 'Plan'} ranking`,
    tokens: options.tokens ?? themeTokens({ dark }),
    dimensions: options.dimensions ?? [],
    categories: options.categories ?? {},
  };
}

export const money = (value, digits = 2) => (finite(value) ? `$${value.toLocaleString('en-US', { minimumFractionDigits: digits, maximumFractionDigits: digits })}` : '—');

/** One-line cost description in the unit of the active basis (USD per run of the SDLC basket). */
export function costText(model, basis) {
  const cost = model.cost ?? {};
  return `${money(basis === 'api' ? cost.apiUsd : cost.planUsd, 2)} per basket run`;
}

export const baseLayout = (opts, title, titleSize) => ({
  ...plotlyLayout(opts.tokens),
  title: titleBlock(opts.tokens, title, titleSize),
});

/** True when the chart's container is narrower than the compact breakpoint (a phone). */
export const isCompact = (container) => {
  const width = Number(container?.clientWidth);
  return width > 0 && width < COMPACT_WIDTH;
};

export function makeSpec(opts, { traces, layout, label, summary, labels, empty }) {
  return { traces, layout, config: PLOTLY_CONFIG, label, summary, labels, empty };
}

export const emptySpec = (opts, label, message) => makeSpec(opts, { traces: [], layout: {}, label, summary: message, empty: message });

/** Writes the chart's accessible label and its visible summary, naming any model whose label had no room. */
export function announce(container, spec, unlabelled = []) {
  container.setAttribute('role', 'img');
  container.setAttribute('aria-label', spec.label);
  const target = container.parentNode?.querySelector('[data-chart-summary]');
  const note = unlabelled.length ? ` Not labelled for lack of room (hover the dot to see it): ${unlabelled.join(', ')}.` : '';
  if (target) target.textContent = spec.summary + note;
}

export const defaultRaf = (callback) => setTimeout(callback, 0);

/** Plot the spec, then place and repair labels when the spec asks for them. */
export async function renderSpec(container, spec, options, plotly) {
  announce(container, spec);
  if (spec.empty) {
    container.textContent = spec.empty;
    return false;
  }
  const compact = isCompact(container);
  const width = Number(container?.clientWidth) || 900;
  const layout = fitLegend(compact ? compactLayout(spec.layout) : spec.layout, spec.traces, width);
  // On a phone the toolbar would sit on the title and zooming is a pinch anyway, so it is left off.
  const config = compact ? { ...spec.config, displayModeBar: false } : spec.config;
  await plotly.newPlot(container, spec.traces, layout, config);
  // The legend's drawn height replaces the estimate, so it never crowds the axis title or leaves a gap.
  const refit = refitLegend(layout, container._fullLayout?.legend?._height);
  if (refit) await plotly.relayout(container, refit);
  if (!spec.labels) return true;
  const geometry = readGeometry(container, { dark: spec.labels.dark, measureText: options?.measureText });
  if (!geometry) return true;
  const annotations = buildCollisionSafeLabelAnnotations(spec.labels.points, geometry, spec.labels.options);
  const base = spec.labels.base ?? [];
  const relayout = (items) => plotly.relayout(container, { annotations: [...base, ...items] });
  await relayout(annotations);
  const io = createRepairIO(container, annotations, { relayout: () => relayout(annotations), raf: options?.raf ?? defaultRaf });
  await repairCollisionSafeLabelAnnotations(annotations, io, spec.labels.options);
  // A label is hidden rather than drawn over a dot or another label; the summary under the chart names it.
  const unlabelled = annotations.filter((annotation) => annotation.visible === false).map((annotation) => labelLines(annotation.text).join(' '));
  if (unlabelled.length) announce(container, spec, unlabelled);
  return true;
}

/** Frontier of points that maximise both `x` and `y` (higher is better on each). */
export function frontierIds(rows, idOf, xOf, yOf, xBetter = 'higher') {
  const sign = xBetter === 'higher' ? -1 : 1;
  const sorted = [...rows].sort((a, b) => sign * (xOf(a) - xOf(b)) || yOf(b) - yOf(a));
  let best = -Infinity;
  const ids = new Set();
  sorted.forEach((row) => {
    if (yOf(row) > best) { ids.add(idOf(row)); best = yOf(row); }
  });
  return ids;
}

export const nameOf = (model) => model.shortName ?? model.name;

/** " (cost weight 18.9%)" when the caller supplies a weight, else nothing. */
export const weightSuffix = (opts) => (finite(opts.costWeightPct) ? ` (cost weight ${Number(opts.costWeightPct.toFixed(1))}%)` : '');
