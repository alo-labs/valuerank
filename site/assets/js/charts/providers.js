// Model provider colours, as Artificial Analysis draws its model creators (the "color" of each creator in the
// payloads captured from artificialanalysis.ai under research/), shared by every chart that plots models.
// The fill keeps AA's colour; every dot also gets an outline that holds 3:1 against the chart background
// (WCAG 1.4.11), and a fill that would all but vanish into the background (OpenAI's near-black on the dark
// theme) is lightened until it reads.

/** AA creator colours, keyed by the provider name the charts show in their legends. */
export const PROVIDER_COLORS = Object.freeze({
  Anthropic: '#cc785c',
  OpenAI: '#1f1f1f',
  Google: '#34A853',
  Meta: '#0089f4',
  xAI: '#736cd3',
  DeepSeek: '#2243e6',
  'Moonshot AI': '#047AFE',
  'Z AI': '#1c7ff8',
  Alibaba: '#ff7018',
  MiniMax: '#EB3568',
  Mistral: '#f32e02',
  Amazon: '#FF9900',
  Microsoft: '#0078D5',
  NVIDIA: '#76b900',
  Xiaomi: '#ff6900',
  ByteDance: '#3c8bff',
  Tencent: '#5CB9FF',
  StepFun: '#00F5E7',
});

/** Providers AA does not list keep a colour of their own. */
const OTHER_COLORS = Object.freeze({ Kay: '#6366f1' });

export const OTHER_PROVIDER = 'Other';
const OTHER_COLOR = '#64748b';

// A developer, vendor or model name -> provider. Checked in order; the first match wins.
const MATCHERS = [
  [/anthropic|claude|\bopus\b|\bsonnet\b|\bhaiku\b|\bfable\b/i, 'Anthropic'],
  [/openai|\bgpt|codex|\bo[1-9]\b/i, 'OpenAI'],
  [/google|gemini|gemma/i, 'Google'],
  [/\bmeta\b|\bmuse\b|llama/i, 'Meta'],
  [/spacexai|\bxai\b|grok/i, 'xAI'],
  [/deepseek/i, 'DeepSeek'],
  [/moonshot|kimi/i, 'Moonshot AI'],
  [/\bz[\s.-]?ai\b|zhipu|\bglm/i, 'Z AI'],
  [/alibaba|qwen/i, 'Alibaba'],
  [/minimax/i, 'MiniMax'],
  [/mistral|devstral|codestral/i, 'Mistral'],
  [/amazon|\baws\b|\bnova\b/i, 'Amazon'],
  [/microsoft|copilot|\bphi-?\d/i, 'Microsoft'],
  [/nvidia|nemotron/i, 'NVIDIA'],
  [/xiaomi|\bmimo\b/i, 'Xiaomi'],
  [/bytedance|doubao|\bseed\b/i, 'ByteDance'],
  [/tencent|hunyuan|\bhy\d/i, 'Tencent'],
  [/stepfun|\bstep-\d/i, 'StepFun'],
  [/\bkay\b/i, 'Kay'],
];

/** The provider of the first name that names one (developer, vendor, then model name), else "Other". */
export function providerOf(...names) {
  for (const name of names) {
    if (typeof name !== 'string') continue;
    const hit = MATCHERS.find(([pattern]) => pattern.test(name));
    if (hit) return hit[1];
  }
  return OTHER_PROVIDER;
}

/** "#rgb", "#rrggbb", "rgb(r, g, b)" -> [r, g, b], or null. */
export function parseColor(value) {
  const text = String(value ?? '').trim();
  const hex = text.match(/^#([0-9a-f]{3}|[0-9a-f]{6})$/i);
  if (hex) {
    const digits = hex[1].length === 3 ? [...hex[1]].map((d) => d + d) : hex[1].match(/../g);
    return digits.map((d) => parseInt(d, 16));
  }
  const rgb = text.match(/^rgba?\(\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)/i);
  return rgb ? rgb.slice(1, 4).map(Number) : null;
}

const toHex = (rgb) => `#${rgb.map((c) => Math.round(c).toString(16).padStart(2, '0')).join('')}`;

const luminance = (rgb) => {
  const [r, g, b] = rgb.map((c) => {
    const s = c / 255;
    return s <= 0.03928 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};

/** WCAG contrast ratio between two colours (1 to 21). */
export function contrastRatio(a, b) {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
}

/** Below this a fill all but disappears into the background, so it is lightened (or darkened). */
const MIN_FILL_CONTRAST = 1.6;
/** Where a lifted fill stops: well clear of the background and of the grey used for "Other". */
const TARGET_FILL_CONTRAST = 7;

const backgroundOf = (tokens) => parseColor(tokens?.bg) ?? (tokens?.dark ? [17, 24, 39] : [255, 255, 255]);

/** The provider's AA colour, lifted only when it would vanish into the chart background. */
export function providerColor(provider, tokens) {
  const base = PROVIDER_COLORS[provider] ?? OTHER_COLORS[provider] ?? OTHER_COLOR;
  const bg = backgroundOf(tokens);
  const rgb = parseColor(base);
  if (contrastRatio(rgb, bg) >= MIN_FILL_CONTRAST) return base;
  const toward = luminance(bg) < 0.5 ? 255 : 0;
  let mixed = rgb;
  for (let t = 0.05; t <= 1; t += 0.05) {
    mixed = rgb.map((c) => c + (toward - c) * t);
    if (contrastRatio(mixed, bg) >= TARGET_FILL_CONTRAST) break;
  }
  return toHex(mixed);
}

/**
 * Dot outline that holds at least 3:1 against the chart background in either theme. Given the dot's
 * fill, the ring is a deeper (light theme) or brighter (dark theme) tone of that same colour, so a dot
 * reads as one shape; without a fill it is the neutral ink ring.
 */
export function dotOutline(tokens, width = 1, fill) {
  const neutral = tokens?.dark ? 'rgba(241,245,249,0.8)' : 'rgba(15,23,42,0.65)';
  const rgb = parseColor(fill);
  if (!rgb) return { width, color: neutral };
  const bg = backgroundOf(tokens);
  const toward = luminance(bg) < 0.5 ? 255 : 0;
  let mixed = rgb.map((c) => c + (toward - c) * 0.3);
  for (let t = 0.35; contrastRatio(mixed, bg) < 3 && t <= 1; t += 0.05) mixed = rgb.map((c) => c + (toward - c) * t);
  return { width, color: toHex(mixed) };
}

/** The frontier line's light gray (owner ask 2026-12-08: light gray and dotted, not green), one step quieter than the axis text. */
export const frontierLineColor = (tokens) => (tokens?.dark ? '#7d8188' : '#b4b7bc');

/** Providers in legend order: most points first, then by name. */
export function providerOrder(providers) {
  const counts = new Map();
  providers.forEach((p) => counts.set(p, (counts.get(p) ?? 0) + 1));
  return [...counts.keys()].sort((a, b) => counts.get(b) - counts.get(a) || a.localeCompare(b));
}

/**
 * One marker trace per provider, coloured with its AA colour. Frontier points are larger and ringed in green.
 * The legend entries come after them as plain dots, so a provider whose first point is ringed still shows its colour.
 * rows: plotted rows; get: { x, y, provider, frontier?, custom, hover } accessors; sizes: { dot, frontier }.
 */
export function providerTraces(rows, get, tokens, sizes = {}) {
  const { dot = 11, frontier: frontierSize = 15 } = sizes;
  const isFrontier = (r) => Boolean(get.frontier?.(r));
  const order = providerOrder(rows.map(get.provider));
  const dots = order.map((provider) => {
    const own = rows.filter((r) => get.provider(r) === provider);
    return {
      x: own.map(get.x), y: own.map(get.y), mode: 'markers', type: 'scatter', name: provider, legendgroup: provider,
      marker: {
        size: own.map((r) => (isFrontier(r) ? frontierSize : dot)),
        color: providerColor(provider, tokens),
        opacity: 0.92,
        line: {
          // Every dot, frontier or not, wears its provider's colour; a frontier dot is larger with a firmer ring.
          width: own.map((r) => (isFrontier(r) ? 2 : 1.25)),
          color: dotOutline(tokens, 1, providerColor(provider, tokens)).color,
        },
      },
      customdata: own.map(get.custom),
      hovertemplate: own.map((r) => `${get.hover}<extra>${isFrontier(r) ? `${provider} · frontier` : provider}</extra>`),
      showlegend: false,
    };
  });
  return [...dots, ...order.map((provider) => legendEntry(provider, tokens))];
}

/** The dotted light-gray line through the frontier, drawn under the dots; its legend entry names the larger dots. */
export const frontierLine = (x, y, tokens, shape = 'linear', name = 'Pareto frontier (larger dots)') => ({
  x, y, mode: 'lines', type: 'scatter', name,
  line: { shape, dash: 'dot', color: frontierLineColor(tokens), width: 2 }, hoverinfo: 'skip', showlegend: true,
});

/** A legend-only entry (no points): a plain dot in the provider's colour. */
const legendEntry = (provider, tokens) => ({
  x: [null], y: [null], mode: 'markers', type: 'scatter', name: provider, legendgroup: provider, hoverinfo: 'skip', showlegend: true,
  marker: { size: 10, color: providerColor(provider, tokens), line: dotOutline(tokens, 1.25, providerColor(provider, tokens)) },
});

/** Legend-only entries (no points) naming each provider's colour, for charts that draw one trace per model. */
export const providerLegend = (providers, tokens) => providerOrder(providers).map((provider) => legendEntry(provider, tokens));
