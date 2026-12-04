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
  const spec = buildBugHunt(rows, {});
  assert.equal(spec.layout.xaxis.type, 'log');
  assert.match(spec.layout.yaxis.title.text, /planted \+ unplanted/);
  const [board, frontier, curve] = spec.traces;
  assert.deepEqual(frontier.x, [0.5, 4]);
  assert.deepEqual(frontier.y, [15, 70.2]);
  assert.deepEqual(board.x, [20, 9], 'rows without a positive cost are not plotted');
  assert.equal(board.name, 'Board rows');
  assert.equal(frontier.name, 'Cost frontier');
  assert.deepEqual(curve.x, frontier.x);
  assert.equal(curve.line.shape, 'hv');
  assert.deepEqual(spec.layout.yaxis.range, [0, 80]);
});

test('hover names the cost kind in words, and keeps an unknown kind as given', () => {
  const spec = buildBugHunt(rows, { dark: true });
  assert.deepEqual(spec.traces[0].customdata.map((c) => c[4]), ['billed', 'mystery']);
  assert.deepEqual(spec.traces[1].customdata[0], ['Cheap (low effort)', 'Codex CLI', 7.5, 7.5, 'list-rate estimate', 'Acme']);
  assert.match(spec.traces[1].hovertemplate, /<extra>Frontier<\/extra>/);
  assert.equal(spec.traces[1].marker.line.color, '#064e3b');
  assert.deepEqual(spec.labels.points.map((p) => p.label), ['Cheap (low)', 'Mid (high)']);
  assert.match(spec.label, /4 Bug Hunt Bench rows/);
  assert.match(spec.summary, /Frontier: Cheap \(low\), Mid \(high\)\./);
});

test('labels drop the run count and the word effort; no priced row gives the empty state', () => {
  assert.equal(shortLabel('GPT-6.2 Sol (max effort) - mean of 3'), 'GPT-6.2 Sol (max)');
  assert.equal(shortLabel('Ox Alpha (stealth; free)'), 'Ox Alpha (stealth; free)');
  assert.match(buildBugHunt([], {}).empty, /No priced Bug Hunt/);
  assert.match(buildBugHunt(undefined, undefined).empty, /No priced Bug Hunt/);
  assert.match(buildBugHunt([row('X', 1, null, false)], {}).empty, /No priced Bug Hunt/);
});
