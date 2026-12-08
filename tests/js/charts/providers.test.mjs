import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  OTHER_PROVIDER, PROVIDER_COLORS, contrastRatio, dotOutline, frontierLine, frontierLineColor, parseColor,
  providerColor, providerLegend, providerOf, providerOrder, providerTraces,
} from '../../../valuerank/site/assets/js/charts/providers.js';
import { themeTokens } from '../../../valuerank/site/assets/js/charts/theme.js';

const light = themeTokens();
const dark = themeTokens({ dark: true });

test('providers come from the developer, vendor or model name, first match wins', () => {
  assert.equal(providerOf('Google DeepMind'), 'Google');
  assert.equal(providerOf('Anthropic'), 'Anthropic');
  assert.equal(providerOf(undefined, 'Claude Opus 5.5'), 'Anthropic');
  assert.equal(providerOf(null, 'Fable 5.2'), 'Anthropic');
  assert.equal(providerOf('GPT-6.2 Sol (max)'), 'OpenAI');
  assert.equal(providerOf('SpaceXAI'), 'xAI');
  assert.equal(providerOf('Grok 4.7'), 'xAI');
  assert.equal(providerOf('Muse Spark 1.3'), 'Meta');
  assert.equal(providerOf('Moonshot AI'), 'Moonshot AI');
  assert.equal(providerOf('Kimi K3.1 Pro'), 'Moonshot AI');
  assert.equal(providerOf('Z.ai'), 'Z AI');
  assert.equal(providerOf('GLM-5.3'), 'Z AI');
  assert.equal(providerOf('Qwen4 Max'), 'Alibaba');
  assert.equal(providerOf('MiniMax M3'), 'MiniMax');
  assert.equal(providerOf('Mistral Large 4'), 'Mistral');
  assert.equal(providerOf('Amazon'), 'Amazon');
  assert.equal(providerOf('Copilot Fusion'), 'Microsoft');
  assert.equal(providerOf('Nemotron 3.5 Super VL'), 'NVIDIA');
  assert.equal(providerOf('MiMo V2.6 Pro'), 'Xiaomi');
  assert.equal(providerOf('Doubao Seed 2'), 'ByteDance');
  assert.equal(providerOf('Hy4 Flash'), 'Tencent');
  assert.equal(providerOf('Step-3'), 'StepFun');
  assert.equal(providerOf('DeepSeek V4 Pro'), 'DeepSeek');
  assert.equal(providerOf('Kay (alo-exp)'), 'Kay');
  assert.equal(providerOf('Unknown Lab', 'Inkling'), OTHER_PROVIDER);
  assert.equal(providerOf(), OTHER_PROVIDER);
});

test('colours parse from hex and rgb, and contrast follows WCAG', () => {
  assert.deepEqual(parseColor('#fff'), [255, 255, 255]);
  assert.deepEqual(parseColor(' #cc785c '), [204, 120, 92]);
  assert.deepEqual(parseColor('rgb(21, 23, 41)'), [21, 23, 41]);
  assert.deepEqual(parseColor('rgba(1,2,3,0.5)'), [1, 2, 3]);
  assert.equal(parseColor('teal'), null);
  assert.equal(parseColor(undefined), null);
  assert.equal(Math.round(contrastRatio([0, 0, 0], [255, 255, 255])), 21);
  assert.equal(contrastRatio([10, 10, 10], [10, 10, 10]), 1);
});

test('fills keep the AA colour unless it would vanish into the background', () => {
  assert.equal(providerColor('Anthropic', light), '#cc785c');
  assert.equal(providerColor('OpenAI', light), PROVIDER_COLORS.OpenAI);
  assert.equal(providerColor('Anthropic', dark), '#cc785c');
  const openaiDark = providerColor('OpenAI', dark);
  assert.notEqual(openaiDark, PROVIDER_COLORS.OpenAI, 'near-black is lifted on the dark theme');
  assert.ok(contrastRatio(parseColor(openaiDark), parseColor(dark.bg)) >= 7);
  const stepfun = providerColor('StepFun', light);
  assert.ok(contrastRatio(parseColor(stepfun), [255, 255, 255]) >= 7, 'pale cyan is darkened on white');
  assert.equal(providerColor('Kay', light), '#6366f1');
  assert.equal(providerColor('Nobody', light), '#64748b');
  // An unreadable background falls back to the theme's own; a missing token set reads as light.
  assert.equal(providerColor('OpenAI', { bg: 'var(--x)', dark: true }), openaiDark);
  assert.equal(providerColor('OpenAI'), PROVIDER_COLORS.OpenAI);
  // A fill that never reaches the target stops at the far end of the mix.
  assert.equal(providerColor('Nobody', { bg: '#64748b' }), '#f7f8f9');
});

test('outline and frontier ring follow the theme', () => {
  assert.deepEqual(dotOutline(light), { width: 1, color: 'rgba(15,23,42,0.65)' });
  assert.deepEqual(dotOutline(dark, 2), { width: 2, color: 'rgba(241,245,249,0.8)' });
  // Given a fill, the ring is a tone of it with 3:1 or more against the background.
  assert.deepEqual(dotOutline(light, 1, '#1f1f1f'), { width: 1, color: '#161616' });
  const pale = dotOutline(light, 1, '#e0f7ff');
  assert.ok(contrastRatio(parseColor(pale.color), [255, 255, 255]) >= 3, 'a pale dot is ringed deeper until it holds 3:1');
  const deep = dotOutline(dark, 1, '#101010');
  assert.ok(contrastRatio(parseColor(deep.color), parseColor(dark.bg)) >= 3, 'a near-black dot is ringed brighter on the dark theme');
  assert.equal(dotOutline().color, 'rgba(15,23,42,0.65)');
  assert.equal(frontierLineColor(light), '#b4b7bc');
  assert.equal(frontierLineColor(dark), '#7d8188');
  assert.equal(frontierLineColor(), '#b4b7bc');
});

test('legend order: most points first, then by name', () => {
  assert.deepEqual(providerOrder(['OpenAI', 'Google', 'Anthropic', 'Google', 'Anthropic', 'Meta']), ['Anthropic', 'Google', 'Meta', 'OpenAI']);
});

test('provider traces colour each provider and ring the frontier', () => {
  const rows = [
    { n: 'a', p: 'OpenAI', f: true, x: 1, y: 10 },
    { n: 'b', p: 'Anthropic', f: false, x: 2, y: 20 },
    { n: 'c', p: 'OpenAI', f: false, x: 3, y: 30 },
  ];
  const get = { x: (r) => r.x, y: (r) => r.y, provider: (r) => r.p, frontier: (r) => r.f, custom: (r) => [r.n], hover: 'H' };
  const traces = providerTraces(rows, get, light);
  assert.deepEqual(traces.map((t) => [t.name, t.showlegend]), [['OpenAI', false], ['Anthropic', false], ['OpenAI', true], ['Anthropic', true]]);
  assert.deepEqual(traces[2].x, [null], 'legend entries are plain dots with no points');
  const [openai, anthropic] = traces;
  assert.deepEqual(openai.x, [1, 3]);
  assert.deepEqual(openai.marker.size, [15, 11]);
  assert.deepEqual(openai.marker.line.width, [2, 1.25]);
  assert.equal(openai.marker.line.color, '#161616', 'one ring colour per provider, frontier or not');
  assert.equal(openai.marker.color, '#1f1f1f');
  assert.deepEqual(openai.hovertemplate, ['H<extra>OpenAI · frontier</extra>', 'H<extra>OpenAI</extra>']);
  assert.deepEqual(openai.customdata, [['a'], ['c']]);
  assert.equal(anthropic.marker.color, '#cc785c');
  assert.equal(anthropic.legendgroup, 'Anthropic');
  const noFrontier = providerTraces(rows, { ...get, frontier: undefined }, dark, { dot: 9, frontier: 13 });
  assert.deepEqual(noFrontier[0].marker.size, [9, 9]);
});

test('frontier line and legend-only entries', () => {
  const line = frontierLine([1, 2], [3, 4], dark);
  assert.equal(line.line.color, '#7d8188');
  assert.equal(line.line.dash, 'dot');
  assert.equal(line.line.shape, 'linear');
  assert.match(line.name, /larger dots/);
  assert.equal(line.showlegend, true);
  assert.equal(frontierLine([], [], light, 'hv', 'Cost frontier').name, 'Cost frontier');
  const legend = providerLegend(['Google', 'OpenAI', 'Google'], light);
  assert.deepEqual(legend.map((t) => t.name), ['Google', 'OpenAI']);
  assert.deepEqual(legend[0].x, [null]);
  assert.equal(legend[0].marker.color, '#34A853');
  assert.equal(legend[0].hoverinfo, 'skip');
});
