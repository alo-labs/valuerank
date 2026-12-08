import { test } from 'node:test';
import assert from 'node:assert/strict';
import * as theme from '../../../valuerank/site/assets/js/charts/theme.js';

test('rankColor and scoreColor thresholds', () => {
  assert.deepEqual([1, 2, 3, 4].map(theme.rankColor), ['var(--gold)', 'var(--silver)', 'var(--bronze)', 'var(--muted)']);
  assert.deepEqual([70, 55, 40, 10].map(theme.scoreColor), ['#22c55e', '#3b82f6', '#f59e0b', '#ef4444']);
});

test('themeTokens picks palette by theme and reads CSS variables when given', () => {
  assert.equal(theme.themeTokens().dark, false);
  assert.equal(theme.themeTokens({ dark: true }).bg, '#15171b');
  const read = theme.themeTokens({ getVar: (name) => (name === '--bg-card' ? ' #fafafa ' : ''), dark: false });
  assert.equal(read.bg, '#fafafa');
  assert.equal(read.text, '#585c64');
  const nullish = theme.themeTokens({ getVar: () => undefined });
  assert.equal(nullish.grid, '#ebebea');
});

test('layout, title, axis helper and theme update use the tokens', () => {
  const tokens = theme.themeTokens({ dark: true });
  const layout = theme.plotlyLayout(tokens);
  assert.equal(layout.paper_bgcolor, tokens.bg);
  assert.equal(layout.xaxis.gridcolor, tokens.grid);
  assert.notEqual(layout.xaxis.title, layout.yaxis.title);
  assert.deepEqual(theme.plotlyTitle(tokens), { color: tokens.title, size: 15, family: theme.FONT_FAMILY, weight: 600 });
  assert.equal(theme.plotlyTitle(tokens, 13).size, 13);
  assert.equal(theme.axisWith(layout.xaxis, 'Cost', { type: 'log' }).title.text, 'Cost');
  assert.equal(theme.axisWith(layout.xaxis, 'Cost').type, undefined);
  const update = theme.plotlyThemeUpdate(tokens);
  assert.equal(update['yaxis.gridcolor'], tokens.grid);
  assert.equal(update['font.color'], tokens.text);
  assert.equal(theme.PLOTLY_CONFIG.displaylogo, false);
});

test('category colours are chosen per theme, with a neutral fallback', () => {
  const light = theme.themeTokens();
  const dark = theme.themeTokens({ dark: true });
  assert.equal(theme.categoryColor('code', light), '#257de0');
  assert.equal(theme.categoryColor('code', dark), '#338ced');
  assert.equal(theme.categoryColor('mystery', light), theme.FALLBACK_COLOR);
  assert.equal(theme.categoryColor('cost'), '#00b894');
});

test('axes are quiet: hairline grid, baseline only on request, numbers in Geist Mono, names in Hanken Grotesk', () => {
  const tokens = theme.themeTokens();
  const x = theme.plotlyAxis(tokens, { line: true });
  const y = theme.plotlyAxis(tokens);
  assert.equal(x.showline, true);
  assert.equal(x.ticks, 'outside');
  assert.equal(y.showline, false);
  assert.equal(y.ticks, '');
  assert.equal(y.zeroline, false);
  assert.equal(y.tickfont.family, theme.MONO_FAMILY);
  assert.deepEqual(theme.textTicks(y), { ...y.tickfont, family: theme.FONT_FAMILY, size: 12 });
  assert.equal(theme.textTicks(y, 10).size, 10);
  const layout = theme.plotlyLayout(tokens);
  assert.equal(layout.hoverlabel.bgcolor, tokens.hover);
  assert.equal(layout.barcornerradius, 4);
  assert.equal(layout.legend.xanchor, 'left');
  assert.equal(theme.PLOTLY_CONFIG.displayModeBar, 'hover');
  const title = theme.titleBlock(tokens, 'T', 13);
  assert.equal(title.text, 'T');
  assert.equal(title.font.size, 13);
  assert.equal(title.xanchor, 'left');
  assert.equal(theme.spikes(tokens).spikecolor, tokens.text);
  assert.deepEqual(theme.themeTokens({ getVar: () => '' }).axis, '#dcdcdb');
});

test('long titles wrap at a colon, else before the last parenthesis, else stay whole', () => {
  assert.equal(theme.wrapTitle('Short'), 'Short');
  assert.equal(theme.wrapTitle('A<br>already wrapped and long enough to wrap again'), 'A<br>already wrapped and long enough to wrap again');
  assert.equal(theme.wrapTitle('ValueRank Pareto frontier: quality vs Plan cost'), 'ValueRank Pareto frontier:<br>quality vs Plan cost');
  assert.equal(theme.wrapTitle('Score decomposition by category (cost weight 25%)', 30), 'Score decomposition by category<br>(cost weight 25%)');
  assert.equal(theme.wrapTitle('Plain words without any break point at all in it', 10), 'Plain words without any break point at all in it');
  assert.equal(theme.wrapTitle(undefined), '');
});

test('the compact layout wraps titles, tightens type and thins a crowded log ladder', () => {
  const tokens = theme.themeTokens();
  const base = theme.plotlyLayout(tokens);
  const crowded = theme.logTicks([0.05, 200], theme.dollarTick);
  const layout = {
    ...base, title: theme.titleBlock(tokens, 'ValueRank Pareto frontier: quality vs Plan cost'),
    xaxis: theme.axisWith(base.xaxis, 'Cost per run of the benchmark (USD, log scale)', { ...crowded }),
    yaxis: theme.axisWith(base.yaxis, 'Short', { tickvals: [1, 2], ticktext: ['1', '2'] }),
  };
  const out = theme.compactLayout(layout);
  assert.equal(out.title.text, 'ValueRank Pareto frontier:<br>quality vs Plan cost');
  assert.equal(out.title.font.size, 14);
  assert.equal(out.margin.t, 76);
  assert.equal(out.margin.l, 8);
  assert.equal(out.xaxis.title.text, 'Cost per run of the benchmark<br>(USD, log scale)');
  assert.ok(crowded.tickvals.length > 6);
  assert.deepEqual(out.xaxis.ticktext, ['$0.1', '$1', '$10', '$100']);
  assert.deepEqual(out.yaxis.tickvals, [1, 2]);
  assert.equal(out.legend.font.size, 11);
  const bare = theme.compactLayout({ xaxis: { tickvals: [1, 3, 10, 30, 100, 300, 1000] } });
  assert.deepEqual(bare.xaxis.tickvals, [1, 10, 100, 1000]);
  assert.deepEqual(bare.margin, { r: 12, l: 8 });
  assert.equal(bare.title, undefined);
  const untitledMargin = theme.compactLayout({ title: { text: 'T', font: {} } });
  assert.equal(untitledMargin.margin.t, 56);
  assert.equal(bare.legend, undefined);
});

test('log ticks follow a 1-3-10 ladder inside the range, formatted as dollars', () => {
  const ticks = theme.logTicks([100, 20000], theme.dollarTick);
  assert.deepEqual(ticks.tickvals, [100, 300, 1000, 3000, 10000]);
  assert.deepEqual(ticks.ticktext, ['$100', '$300', '$1k', '$3k', '$10k']);
  assert.equal(theme.dollarTick(0.03), '$0.03');
});

test('legends are placed by measure: rows from the entries, bottom or top margins sized to fit', () => {
  assert.equal(theme.legendRows([], 500), 0);
  assert.equal(theme.legendRows(['A', 'B'], 500), 1);
  assert.equal(theme.legendRows(['A long provider name', 'Another long provider', 'Third long one here'], 300), 3);
  assert.equal(theme.legendRowHeight(), 21);
  const tokens = theme.themeTokens();
  const base = theme.plotlyLayout(tokens);
  const traces = [{ name: 'One', showlegend: true }, { name: 'Two', showlegend: true }, { name: 'Hidden', showlegend: false }, { showlegend: true }];
  const bottom = theme.fitLegend({ ...base, xaxis: theme.axisWith(base.xaxis, 'X') }, traces, 900);
  assert.equal(bottom.legend.yref, 'container');
  assert.equal(bottom.legend.y, 0);
  assert.equal(bottom.margin.b, 54 + 27 + 8);
  assert.equal(bottom.height, 450);
  const untitled = theme.fitLegend({ ...base, margin: { t: 400 }, height: 500 }, traces, 100);
  assert.equal(untitled.margin.b, 30 + 27 + 8);
  assert.equal(untitled.height, 400 + 65 + 300, 'the plot keeps 300px for the data');
  const top = theme.fitLegend({ ...base, title: theme.titleBlock(tokens, 'T'), legend: { ...base.legend, y: 1, yanchor: 'bottom' }, height: 600,
    annotations: [{ yref: 'paper', y: 1, yanchor: 'bottom' }] }, traces, 900);
  assert.equal(top.margin.t, 42 + 27 + 20 + 8);
  assert.equal(top.legend.yanchor, 'top');
  assert.equal(top.legend.y, 1 - 42 / 600);
  const topBare = theme.fitLegend({ ...base, legend: { ...base.legend, y: 1.02, font: undefined } }, traces, 900);
  assert.equal(topBare.margin.t, 12 + 27 + 8);
  assert.equal(topBare.legend.y, 1 - 12 / 450);
  assert.equal(theme.fitLegend({ ...base, legend: undefined }, traces, 900).legend, undefined);
  const plain = theme.fitLegend({ legend: { font: { size: 12 } } }, traces, 900);
  assert.equal(plain.legend.y, 0, 'a legend with no position goes to the bottom');
  assert.equal(plain.height, 450);
  const none = { ...base };
  assert.equal(theme.fitLegend(none, [], 900), none);
  assert.equal(theme.fitLegend(none, undefined, 900), none);
});

test('a drawn legend refits the bottom margin when the estimate was off by more than 4px', () => {
  const layout = { margin: { t: 50, b: 89 }, height: 450, legend: { yref: 'container', y: 0 }, xaxis: { title: { text: 'X' } } };
  assert.equal(theme.refitLegend(layout, 27), null, 'estimate held');
  assert.deepEqual(theme.refitLegend(layout, 60), { 'margin.b': 122, height: 483 });
  assert.deepEqual(theme.refitLegend({ ...layout, height: 100 }, 60), { 'margin.b': 122, height: 472 });
  assert.equal(theme.refitLegend({ ...layout, legend: { y: 0 } }, 60), null);
  assert.equal(theme.refitLegend({ ...layout, legend: { yref: 'container', y: 1 } }, 60), null);
  assert.equal(theme.refitLegend({ ...layout, legend: undefined }, 60), null);
  assert.equal(theme.refitLegend(layout, undefined), null);
  assert.deepEqual(theme.refitLegend({ legend: { yref: 'container', y: 0 }, margin: { b: 10 }, height: 300 }, 40), { 'margin.b': 78, height: 378 });
});
