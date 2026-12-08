import { test } from 'node:test';
import assert from 'node:assert/strict';
import { PARETO_HEIGHT, basisCostUsd, buildPareto, costAxis } from '../../../valuerank/site/assets/js/charts/pareto.js';
import { models, baseOptions } from './_fixtures.mjs';

const byName = (spec, name) => spec.traces.find((t) => t.name === name);

const curveOf = (spec) => spec.traces[0];

test('plan basis plots the Plan cost in USD, one AA-coloured trace per provider, frontier ringed', () => {
  const spec = buildPareto(models, baseOptions);
  const curve = curveOf(spec);
  assert.match(curve.name, /^Pareto frontier/);
  assert.equal(curve.mode, 'lines');
  assert.deepEqual(curve.x, [101.08], 'the Plan cost, not the API cost (1081.55)');
  assert.deepEqual(curve.y, [74.6]);
  assert.equal(curve.line.shape, 'linear', 'straight segments, no spline overshoot');
  assert.deepEqual(spec.traces.filter((t) => t.showlegend).map((t) => t.name), [curve.name, 'Anthropic', 'DeepSeek', 'OpenAI', 'Other']);
  assert.equal(spec.traces.length, 9, 'line, four dot traces, four legend entries');
  const openai = byName(spec, 'OpenAI');
  assert.deepEqual(openai.x, [101.08]);
  assert.equal(openai.marker.color, '#1f1f1f');
  assert.deepEqual(openai.marker.size, [15]);
  assert.equal(openai.marker.line.color, '#161616', 'the frontier dot keeps its provider colour and ring');
  assert.deepEqual(openai.marker.line.width, [2]);
  assert.equal(byName(spec, 'Anthropic').marker.color, '#cc785c');
  assert.deepEqual(byName(spec, 'Anthropic').x, [62.4]);
  assert.deepEqual(byName(spec, 'Anthropic').marker.size, [11], 'off the plan frontier');
  assert.equal(byName(spec, 'Other').marker.color, '#64748b', 'unknown developers fall back');
  assert.match(spec.layout.xaxis.title.text, /^Plan cost, USD per basket run/);
});

test('api basis plots the API cost in USD', () => {
  const spec = buildPareto(models, { ...baseOptions, basis: 'api', dark: true });
  assert.deepEqual(curveOf(spec).x, [1081.55, 3000], 'frontier line is ordered from cheapest');
  assert.equal(curveOf(spec).line.color, '#7d8188', 'light gray, dotted');
  assert.equal(curveOf(spec).line.dash, 'dot');
  assert.notEqual(byName(spec, 'OpenAI').marker.color, '#1f1f1f', 'near-black is lifted on the dark theme');
  assert.match(spec.layout.xaxis.title.text, /^API cost, USD per basket run/);
  assert.match(spec.layout.title.text, /API cost/);
  assert.match(byName(spec, 'OpenAI').hovertemplate[0], /API cost/);
});

test('basisCostUsd reads the cost of the basis and tolerates a missing cost', () => {
  assert.equal(basisCostUsd(models[0], 'plan'), 101.08);
  assert.equal(basisCostUsd(models[0], 'api'), 1081.55);
  assert.equal(basisCostUsd({}, 'plan'), null);
  assert.equal(basisCostUsd({ cost: {} }, 'api'), null);
});

test('the cost axis is logarithmic, cheaper on the left, with dollar ticks', () => {
  const spec = buildPareto(models, baseOptions);
  const { xaxis } = spec.layout;
  assert.equal(xaxis.type, 'log');
  assert.equal(xaxis.autorange, false);
  assert.ok(xaxis.range[0] < Math.log10(62.4) && xaxis.range[1] > Math.log10(160), 'every point is inside the range');
  assert.deepEqual(xaxis.tickvals, [100]);
  assert.deepEqual(xaxis.ticktext, ['$100']);
  const wide = costAxis([0.6, 19550]);
  assert.deepEqual(wide.tickvals, [1, 3, 10, 30, 100, 300, 1000, 3000, 10000, 30000]);
  assert.deepEqual(wide.ticktext.slice(-3), ['$3k', '$10k', '$30k']);
  assert.deepEqual(costAxis([0.04, 0.3]).ticktext, ['$0.03', '$0.1', '$0.3']);
});

test('axes, hover data, height and label points', () => {
  const spec = buildPareto(models, baseOptions);
  assert.deepEqual(spec.layout.yaxis.range, [42, 88]);
  assert.equal(spec.layout.height, PARETO_HEIGHT);
  const frontier = byName(spec, 'OpenAI');
  assert.match(frontier.customdata[0][2], /^\$101\.08 per basket run$/);
  assert.equal(frontier.customdata[0][3], '80.0', 'the cost score is still in the hover');
  assert.equal(frontier.customdata[0][1], 75.7);
  assert.match(frontier.hovertemplate[0], /Overall: %\{customdata\[1\]:\.2f\}/, 'Overall to two decimals');
  assert.match(frontier.hovertemplate[0], /<extra>OpenAI · frontier<\/extra>/);
  assert.equal(spec.labels.points.length, 4);
  assert.deepEqual(spec.labels.points.filter((p) => p.frontier).map((p) => p.label), ['alpha']);
  assert.equal(spec.labels.points.find((p) => p.label === 'beta').x, 62.4);
  assert.equal(spec.labels.options.markerRadius, 10);
  assert.deepEqual(spec.labels.options.lines, [[{ x: 101.08, y: 74.6 }]], 'labels keep off the frontier line');
  const noScore = buildPareto([{ ...models[0], costDims: { api: null, plan: null } }], baseOptions);
  assert.equal(byName(noScore, 'OpenAI').customdata[0][3], '—');
});

test('summary and aria label state what is plotted', () => {
  const spec = buildPareto(models, baseOptions);
  assert.match(spec.label, /4 models/);
  assert.match(spec.label, /Plan ranking/);
  assert.match(spec.label, /Plan cost in USD per basket run/);
  assert.match(spec.summary, /Pareto frontier: alpha/);
  assert.match(buildPareto(models.slice(0, 2), { ...baseOptions, basis: 'api' }).summary, /alpha, beta/);
});

test('without plottable models the chart reports an empty state', () => {
  const spec = buildPareto([models[4]], baseOptions);
  assert.match(spec.empty, /No models with a quality score and a Plan cost/);
  assert.equal(buildPareto(undefined, undefined).traces.length, 0);
  const free = buildPareto([{ ...models[0], cost: { apiUsd: 0, planUsd: 0 } }], baseOptions);
  assert.ok(free.empty, 'a zero cost cannot sit on a log axis');
  const noFrontier = buildPareto([models[2]], baseOptions);
  assert.match(noFrontier.summary, /No model is on the frontier/);
});
