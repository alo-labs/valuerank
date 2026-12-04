import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildTb4 } from '../../../valuerank/site/assets/js/charts/tb4.js';
import { tb4Rows } from './_fixtures.mjs';

test('log cost axis with frontier rows marked and a frontier line', () => {
  const spec = buildTb4(tb4Rows, {});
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
  const named = buildTb4([{ ...tb4Rows[0], baseModel: 'Opus 5.5' }], {});
  assert.equal(named.traces[1].name, 'Anthropic');
});

test('hover carries agent, uncertainty, tokens and rank; labels use the base model', () => {
  const spec = buildTb4(tb4Rows, { dark: true });
  const dots = spec.traces[1];
  assert.deepEqual(dots.customdata[0], ['A', 'Codex', 58.2, 2.8, '1.5B', '1', 'A (max)']);
  assert.match(dots.hovertemplate[0], /Resolution: %\{customdata\[2\]:\.1f\}% ± /);
  assert.match(dots.hovertemplate[0], /<extra>Other · frontier<\/extra>/);
  assert.equal(dots.marker.line.color[0], '#34d399');
  assert.deepEqual(spec.labels.points.map((p) => p.label), ['A', 'B', 'C']);
  assert.deepEqual(spec.labels.points.map((p) => p.frontier), [true, true, false]);
  assert.equal(spec.layout.yaxis.ticksuffix, '%');
  assert.deepEqual(spec.layout.yaxis.range, [0, 64]);
});

test('y range stretches above the best row; summary and empty state', () => {
  const high = buildTb4([{ ...tb4Rows[0], resolutionRatePct: 80 }], {});
  assert.deepEqual(high.layout.yaxis.range, [0, 88]);
  const spec = buildTb4(tb4Rows, {});
  assert.match(spec.label, /3 official rows/);
  assert.match(spec.summary, /B, A/);
  assert.match(buildTb4([], {}).empty, /No Terminal-Bench/);
  assert.match(buildTb4(undefined, undefined).empty, /No Terminal-Bench/);
});

test('rows without a positive cost or a rate are skipped', () => {
  const rows = [...tb4Rows, { ...tb4Rows[0], model: 'X', costUsd: null }, { ...tb4Rows[0], model: 'Y', resolutionRatePct: null }];
  assert.equal(buildTb4(rows, {}).labels.points.length, 3);
});
