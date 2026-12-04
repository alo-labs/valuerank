import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildLivebenchPareto } from '../../../valuerank/site/assets/js/charts/livebench-pareto.js';
import { livebench } from './_fixtures.mjs';

test('rings the frontier among provider-coloured dots, uses a log cost axis', () => {
  const spec = buildLivebenchPareto(livebench, {});
  const [curve, dots] = spec.traces;
  assert.deepEqual(curve.x, [0.05, 2], 'frontier sorted by cost');
  assert.equal(curve.mode, 'lines');
  assert.deepEqual(dots.y, [70, 60, 80]);
  assert.deepEqual(dots.marker.size, [14, 11, 14]);
  assert.equal(spec.layout.xaxis.type, 'log');
  assert.match(spec.layout.xaxis.title.text, /log scale/);
  assert.deepEqual(spec.layout.yaxis.range, [58, 82]);
  assert.match(dots.hovertemplate[0], /<extra>Other · frontier<\/extra>/);
  assert.equal(dots.customdata[0][0], 'Model A');
  const named = buildLivebenchPareto([{ ...livebench[0], name: 'Gemini 4 Neon' }], {});
  assert.equal(named.traces[1].marker.color, '#34A853');
});

test('rows without cost or score are ignored and labelled by name', () => {
  const spec = buildLivebenchPareto(livebench, { dark: true });
  assert.equal(spec.labels.points.length, 3);
  assert.deepEqual(spec.labels.points.map((p) => p.label), ['Model A', 'Model B', 'Model C']);
  assert.equal(spec.traces[1].marker.line.color[0], '#34d399');
  assert.match(spec.label, /3 models/);
  assert.match(spec.summary, /Model A/);
});

test('empty input reports an empty state', () => {
  assert.match(buildLivebenchPareto([], undefined).empty, /No matched LiveBench rows/);
  assert.match(buildLivebenchPareto(undefined, {}).empty, /No matched LiveBench rows/);
});
