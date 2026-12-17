import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildTb4 } from '../../../valuerank/site/assets/js/charts/tb4.js';
import { tb4Rows } from './_fixtures.mjs';

test('log cost axis with frontier rows marked and a frontier line', () => {
  const spec = buildTb4(tb4Rows, { basis: 'api' });
  assert.equal(spec.layout.xaxis.type, 'log');
  assert.match(spec.layout.xaxis.title.text, /log scale/);
  const [curve, dots] = spec.traces;
  assert.deepEqual(curve.x, [1000, 3300]);
  assert.deepEqual(curve.y, [40, 58.2]);
  assert.match(curve.name, /^Pareto frontier/);
  assert.equal(curve.line.shape, 'linear');
  assert.equal(dots.name, 'Other');
  assert.deepEqual(dots.x, [3300, 1000, 1500], 'non-positive costs are not plotted');
  assert.deepEqual(dots.marker.size, [15, 15, 11], 'frontier rows are the larger dots');
  assert.equal(dots.marker.color, '#64748b');
  const named = buildTb4([{ ...tb4Rows[0], baseModel: 'Opus 5.5' }], { basis: 'api' });
  assert.equal(named.traces[1].name, 'Anthropic');
});

test('hover carries agent, uncertainty, tokens and rank; labels use the base model', () => {
  const spec = buildTb4(tb4Rows, { dark: true, basis: 'api' });
  const dots = spec.traces[1];
  assert.deepEqual(dots.customdata[0], ['A', 'Codex', 58.2, 2.8, '1.5B', '1', 'A (max)']);
  assert.match(dots.hovertemplate[0], /Resolution: %\{customdata\[2\]:\.1f\}% ± /);
  assert.match(dots.hovertemplate[0], /<extra>Other · frontier<\/extra>/);
  assert.equal(dots.marker.line.width, 0);
  assert.deepEqual(spec.labels.points.map((p) => p.label), ['A', 'B', 'C']);
  assert.deepEqual(spec.labels.points.map((p) => p.frontier), [true, true, false]);
  assert.equal(spec.layout.yaxis.ticksuffix, '%');
  assert.deepEqual(spec.layout.yaxis.range, [0, 64]);
});

test('y range stretches above the best row; summary and empty state', () => {
  const high = buildTb4([{ ...tb4Rows[0], resolutionRatePct: 80 }], { basis: 'api' });
  assert.deepEqual(high.layout.yaxis.range, [0, 88]);
  const spec = buildTb4(tb4Rows, { basis: 'api' });
  assert.match(spec.label, /3 official rows/);
  assert.match(spec.summary, /B, A/);
  assert.match(buildTb4([], {}).empty, /No Terminal-Bench/);
  assert.match(buildTb4(undefined, undefined).empty, /No Terminal-Bench/);
});

test('rows without a positive cost or a rate are skipped', () => {
  const rows = [...tb4Rows, { ...tb4Rows[0], model: 'X', costUsd: null }, { ...tb4Rows[0], model: 'Y', resolutionRatePct: null }];
  assert.equal(buildTb4(rows, { basis: 'api' }).labels.points.length, 3);
});

const planRow = (model, costUsd, pct, extra = {}) => ({
  model, baseModel: model.replace(/ \(.*\)$/, ''), agent: 'Codex', resolutionRatePct: pct,
  uncertaintyPct: 2, tokens: '1B', rankLabel: '1', costUsd, ...extra,
});
const planRows = [
  planRow('Ember (max)', 10000, 60, { plan: { costUsd: 1000, valueMultiple: 10, routeId: 'r-ember', planLabel: 'Muse Code Power $50', grade: 'reports', flags: [] }, planFrontier: true }),
  planRow('Mid (high)', 20000, 70, { plan: { costUsd: 2000, valueMultiple: 10, routeId: 'r-mid', planLabel: 'ChatGPT Plus $20', grade: 'assumption', flags: [] }, planFrontier: true }),
  planRow('Pricey (max)', 30000, 65, { plan: { costUsd: 3000, valueMultiple: 10, routeId: 'r-pricey', planLabel: 'Claude Max 5x $100', grade: 'controlled', flags: [] }, planFrontier: false }),
  planRow('Unrouted (max)', 500, 90, { plan: null, planFrontier: false }),
];

test('plan basis plots plan cost with its server frontier, hides unrouted rows and names the counts', () => {
  const spec = buildTb4(planRows, { basis: 'plan', totalRows: 4 });
  assert.match(spec.layout.xaxis.title.text, /Plan cost/);
  const [curve, dots] = spec.traces;
  assert.deepEqual(curve.x, [1000, 2000], 'plan frontier only, ordered by plan cost');
  assert.equal(dots.x.includes(500), false, 'unrouted row is hidden in plan mode');
  assert.deepEqual([...dots.x].sort((a, b) => a - b), [1000, 2000, 3000]);
  assert.match(spec.summary, /3 of 4 rows have a plan route/);
  assert.match(spec.summary, /Plan basis/);
  assert.match(spec.summary, /Frontier: Ember, Mid/);
  assert.equal(spec.labels.points.length, 3);
  assert.match(spec.label, /3 official rows/);
  const api = buildTb4(planRows, { basis: 'api', totalRows: 4 });
  assert.match(api.layout.xaxis.title.text, /Total cost/);
  assert.equal(api.labels.points.length, 4, 'api mode keeps every priced row');
});

test('plan basis with no routed rows gives the plan empty state', () => {
  const spec = buildTb4([planRow('Unrouted (max)', 500, 90, { plan: null })], { basis: 'plan', totalRows: 1 });
  assert.match(spec.empty, /plan route/);
});

test('a plan row without a plan label plots with an empty label slot', () => {
  const bare = planRow('Bare (max)', 400, 50, { plan: { costUsd: 200, valueMultiple: 2, routeId: 'r-bare', grade: 'reports', flags: [] }, planFrontier: true });
  const spec = buildTb4([bare], { basis: 'plan' });
  assert.equal(spec.traces[1].customdata[0][3], '');
  assert.match(spec.summary, /1 of 1 rows have a plan route/);
});

test('plan basis falls back to the priced row count without a usable totalRows', () => {
  const spec = buildTb4(planRows, { basis: 'plan', totalRows: 0 });
  assert.match(spec.summary, /3 of 4 rows have a plan route/);
  const badCost = buildTb4([planRow('Zero (max)', 500, 50, { plan: { costUsd: 0, valueMultiple: 2, routeId: 'r-z', planLabel: 'Z', grade: 'reports', flags: [] } })], { basis: 'plan' });
  assert.match(badCost.empty, /plan route/);
  const noCost = buildTb4([planRow('None (max)', 500, 50, { plan: { costUsd: null, valueMultiple: 2, routeId: 'r-n', planLabel: 'N', grade: 'reports', flags: [] } })], { basis: 'plan' });
  assert.match(noCost.empty, /plan route/);
});
