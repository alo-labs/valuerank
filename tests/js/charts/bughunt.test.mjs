import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildBugHunt, shortLabel } from '../../../valuerank/site/assets/js/charts/bughunt.js';

const row = (id, costUsd, total, frontier, extra = {}) => ({
  id, vendor: 'Acme', harness: 'Codex CLI', planted: total / 2, unplanted: total / 2, total, costUsd, costKind: 'list', frontier, ...extra,
});
const rows = [
  row('Mid (high effort) - mean of 3', 4, 70.2, true),
  row('Cheap (low effort)', 0.5, 15, true),
  row('Pricey (max effort)', 20, 60, false, { costKind: 'bill' }),
  row('Odd (max effort)', 9, 40, false, { costKind: 'mystery' }),
  row('Free (stealth)', 0, 3, false, { costKind: 'free' }),
  row('Unknown (max effort)', null, 41, false, { costKind: 'unknown' }),
];

test('bugs fixed against a log cost axis, frontier rows ordered by cost with a step line', () => {
  const spec = buildBugHunt(rows, { basis: 'api' });
  assert.equal(spec.layout.xaxis.type, 'log');
  assert.match(spec.layout.yaxis.title.text, /planted \+ unplanted/);
  const [curve, other] = spec.traces;
  assert.deepEqual(spec.traces.map((t) => t.name), [curve.name, 'Other', 'Other'], 'one dot trace and one legend entry: every fixture row is from an unknown vendor');
  assert.equal(other.showlegend, false);
  assert.deepEqual(curve.x, [0.5, 4]);
  assert.deepEqual(curve.y, [15, 70.2]);
  assert.match(curve.name, /^Cost frontier/);
  assert.equal(curve.line.shape, 'linear', 'point to point, like the Pareto frontier');
  assert.deepEqual(other.x, [4, 0.5, 20, 9], 'rows without a positive cost are not plotted');
  assert.equal(other.name, 'Other');
  assert.deepEqual(other.marker.size, [14, 14, 10, 10], 'frontier rows are the larger dots');
  const named = buildBugHunt([row('GPT-6.2 Sol (max effort)', 2, 30, true, { vendor: 'OpenAI' }), row('Claude Opus 5.5', 3, 20, false, { vendor: 'Anthropic' })], { basis: 'api' });
  assert.deepEqual(named.traces.slice(1, 3).map((t) => [t.name, t.marker.color]), [['Anthropic', '#cc785c'], ['OpenAI', '#1f1f1f']]);
  assert.deepEqual(spec.layout.yaxis.range, [0, 80]);
});

test('hover names the cost kind in words, and keeps an unknown kind as given', () => {
  const spec = buildBugHunt(rows, { dark: true, basis: 'api' });
  const dots = spec.traces[1];
  assert.deepEqual(dots.customdata.map((c) => c[4]), ['list-rate estimate', 'list-rate estimate', 'billed', 'mystery']);
  assert.deepEqual(dots.customdata[1], ['Cheap (low effort)', 'Codex CLI', 7.5, 7.5, 'list-rate estimate', 'Acme']);
  assert.match(dots.hovertemplate[0], /<extra>Other · frontier<\/extra>/);
  assert.equal(dots.marker.line.width, 0, 'a frontier dot keeps its provider colour, with no outline');
  assert.equal(spec.traces[0].line.dash, 'dot');
  assert.deepEqual(spec.labels.points.filter((p) => p.label).map((p) => p.label), ['Mid (high)', 'Cheap (low)']);
  assert.equal(spec.labels.points.length, 4, 'every plotted row is a dot the labels avoid');
  assert.match(spec.label, /4 Bug Hunt Bench rows/);
  assert.match(spec.summary, /Frontier: Cheap \(low\), Mid \(high\)\./);
});

test('labels drop the run count and the word effort; no priced row gives the empty state', () => {
  assert.equal(shortLabel('GPT-6.2 Sol (max effort) - mean of 3'), 'GPT-6.2 Sol (max)');
  assert.equal(shortLabel('Ox Alpha (stealth; free)'), 'Ox Alpha (stealth; free)');
  assert.match(buildBugHunt([], { basis: 'api' }).empty, /No priced Bug Hunt/);
  assert.match(buildBugHunt(undefined, { basis: 'api' }).empty, /No priced Bug Hunt/);
  assert.match(buildBugHunt([row('X', 1, null, false)], { basis: 'api' }).empty, /No priced Bug Hunt/);
});

test('plan basis plots plan cost with its own frontier and names the basis and counts', () => {
  const planRows = [
    row('Ember (max effort)', 10, 40, false, { plan: { costUsd: 1, valueMultiple: 10, routeId: 'r-ember', planLabel: 'Muse Code Power $50', grade: 'reports', flags: [] }, planFrontier: true }),
    row('Mid (high effort)', 20, 70, true, { plan: { costUsd: 2, valueMultiple: 10, routeId: 'r-mid', planLabel: 'ChatGPT Plus $20', grade: 'assumption', flags: [] }, planFrontier: true }),
    row('Pricey (max effort)', 30, 60, false, { plan: { costUsd: 3, valueMultiple: 10, routeId: 'r-pricey', planLabel: 'Claude Max 5x $100', grade: 'controlled', flags: [] }, planFrontier: false }),
    row('Unrouted (max effort)', 5, 90, true, { plan: null, planFrontier: false }),
  ];
  const spec = buildBugHunt(planRows, { basis: 'plan', totalRows: 4 });
  assert.match(spec.layout.xaxis.title.text, /Plan cost/);
  const [curve, dots] = spec.traces;
  assert.deepEqual(curve.x, [1, 2], 'plan frontier only, ordered by plan cost');
  assert.equal(dots.x.includes(5), false, 'unrouted row is hidden in plan mode');
  assert.deepEqual(dots.x.sort((a, b) => a - b), [1, 2, 3].sort((a, b) => a - b));
  assert.match(spec.summary, /3 of 4 rows have a plan route/);
  assert.match(spec.summary, /Plan basis/);
  assert.match(spec.summary, /Frontier: Ember \(max\)/);
  assert.equal(spec.labels.points.length, 3);
  const api = buildBugHunt(planRows, { basis: 'api', totalRows: 4 });
  assert.match(api.layout.xaxis.title.text, /Cost per run/);
  assert.equal(api.labels.points.length, 4, 'api mode keeps every priced row');
});

test('plan basis with no routed rows gives the plan empty state', () => {
  const spec = buildBugHunt([row('Unrouted (max effort)', 5, 90, true, { plan: null })], { basis: 'plan', totalRows: 1 });
  assert.match(spec.empty, /plan route/);
});

test('a plan row without a plan label plots with an empty label slot', () => {
  const bare = { costUsd: 1, valueMultiple: 2, routeId: 'r-bare', grade: 'reports', flags: [] };
  const spec = buildBugHunt([row('Bare (max effort)', 4, 20, true, { plan: bare, planFrontier: true })], { basis: 'plan' });
  assert.equal(spec.traces[1].customdata[0][4], '');
  assert.match(spec.summary, /1 of 1 rows have a plan route/);
});
