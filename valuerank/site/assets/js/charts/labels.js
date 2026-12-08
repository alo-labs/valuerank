// Collision-safe model labels for scatter charts. Everything here is pure: the
// caller supplies axis geometry and (for the repair pass) measured boxes, so the
// logic runs unchanged in Node tests and in the browser.

const clamp = (value, low, high) => Math.max(low, Math.min(high, value));
const positive = (value, fallback) => Number(value) || fallback;

export const labelLines = (value) => String(value ?? '')
  .replace(/<br\s*\/?\s*>/gi, '\n')
  .replace(/<[^>]*>/g, '')
  .split('\n');

/** The label on two lines, broken before a parenthesis, else at the space nearest its middle; unchanged without a space. */
export function wrapLabel(value) {
  const text = String(value ?? '');
  if (text.includes('<br')) return text;
  const paren = text.lastIndexOf(' (');
  if (paren > 0) return `${text.slice(0, paren)}<br>${text.slice(paren + 1)}`;
  const spaces = [...text.matchAll(/ /g)].map((match) => match.index);
  if (!spaces.length) return text;
  const middle = spaces.reduce((best, at) => (Math.abs(at - text.length / 2) < Math.abs(best - text.length / 2) ? at : best));
  return `${text.slice(0, middle)}<br>${text.slice(middle + 1)}`;
}

export const normalizeLabel = (value) => String(value ?? '')
  .replace(/<br\s*\/?\s*>/gi, '')
  .replace(/<[^>]*>/g, '')
  .replace(/\s+/g, ' ')
  .trim();

const LABEL_FONT = 'Hanken Grotesk, sans-serif';

/**
 * A `measureText(line, fontSize)` for readGeometry that measures with a canvas in the labels' font, or
 * undefined where there is no 2D canvas (placement then estimates widths from the character count).
 */
export function textMeasurer(doc) {
  const context = doc.createElement('canvas').getContext?.('2d');
  if (!context) return undefined;
  return (line, fontSize) => {
    context.font = `${fontSize}px ${LABEL_FONT}`;
    return context.measureText(line).width;
  };
}

/**
 * Axis geometry from a rendered Plotly graph div (`gd._fullLayout`), or null
 * while the plot has no layout. `env.measureText(line, fontSize)` is optional.
 */
export function readGeometry(gd, env = {}) {
  const full = gd && gd._fullLayout;
  if (!full) return null;
  const { xaxis: xa, yaxis: ya } = full;
  if (!xa || !ya || !xa._length || !ya._length) return null;
  const axis = (a) => ({ type: a.type, offset: a._offset, length: a._length, l2p: (value) => a.l2p(value) });
  return {
    width: full.width || 1100,
    height: full.height || 520,
    x: axis(xa),
    y: axis(ya),
    dark: Boolean(env.dark),
    measureText: env.measureText,
  };
}

function labelBox(pointX, pointY, ax, ay, labelWidth, labelHeight, xanchor, yanchor) {
  const anchorX = pointX + ax;
  const anchorY = pointY + ay;
  let left = anchorX - labelWidth / 2;
  let top = anchorY - labelHeight / 2;
  if (xanchor === 'left') left = anchorX;
  else if (xanchor === 'right') left = anchorX - labelWidth;
  if (yanchor === 'top') top = anchorY;
  else if (yanchor === 'bottom') top = anchorY - labelHeight;
  return { left, right: left + labelWidth, top, bottom: top + labelHeight };
}

function pointGapSquared(box, point) {
  const dx = point.x - clamp(point.x, box.left, box.right);
  const dy = point.y - clamp(point.y, box.top, box.bottom);
  return dx * dx + dy * dy;
}

const pointGap = (box, point) => Math.sqrt(pointGapSquared(box, point));

// Labels stay beside their dots and never cover one. A label prefers to end within MAX_GAP pixels of its
// marker's edge; when every slot that close would cover a dot or another label it may go out to FAR_GAP, and
// a label with no clear slot even there is hidden (its dot keeps its hover text) rather than drawn over anything.
const DEFAULT_MAX_GAP = 18;
const DEFAULT_FAR_GAP = 42;
const REACH_TOLERANCE = 1e-6;
const RING_STEPS = [0, 2, 4, 6, 9, 12, 16, 20, 26, 32, 40, 48, 56];
const shiftOf = (value) => Number(value) || 0;

// 24 compass directions; the anchor keeps the label box on the far side of the offset point from the dot.
const DIRECTIONS = Array.from({ length: 24 }, (_, index) => {
  const angle = -Math.PI / 2 + (index * Math.PI) / 12;
  const ux = Math.cos(angle);
  const uy = Math.sin(angle);
  return { ux, uy, xa: ux > 0.18 ? 'left' : ux < -0.18 ? 'right' : 'center', ya: uy > 0.18 ? 'top' : uy < -0.18 ? 'bottom' : 'middle' };
});

/**
 * The distances a label may keep from its dot (centre to box). `reach` is the preferred limit, the marker
 * radius plus `maxGap`; `farReach`, the marker radius plus `farGap`, is the hard one. Neither undercuts the
 * adjacent distance itself.
 */
function resolveReach(options) {
  const fontSize = positive(options.fontSize, 9);
  const markerRadius = positive(options.markerRadius, 11);
  const labelGap = positive(options.labelGap, Math.max(3, fontSize * 0.45));
  const adjacentRadius = positive(options.adjacentRadius, markerRadius + labelGap);
  const reach = Math.max(markerRadius + positive(options.maxGap, DEFAULT_MAX_GAP), adjacentRadius);
  const farReach = Math.max(markerRadius + positive(options.farGap, DEFAULT_FAR_GAP), reach);
  return { fontSize, markerRadius, adjacentRadius, reach, farReach };
}

/** Ring distances from the adjacent radius out to `limit`, closest first. Requested radii are clamped into that range. */
function ringRadii(adjacentRadius, limit, requestedRadii) {
  return [...new Set([adjacentRadius, limit, ...RING_STEPS.map((step) => adjacentRadius + step), ...requestedRadii]
    .map(Number)
    .filter(Number.isFinite)
    .map((radius) => clamp(radius, adjacentRadius, limit)))].sort((a, b) => a - b);
}

function candidateOffsets(adjacentRadius, limit, requestedRadii, candidateStep) {
  const offsets = [];
  ringRadii(adjacentRadius, limit, requestedRadii).forEach((radius) => DIRECTIONS.forEach((d) => offsets.push({ ax: d.ux * radius, ay: d.uy * radius, xa: d.xa, ya: d.ya, radius })));
  const edge = candidateStep * 0.35;
  for (let ax = -limit; ax <= limit; ax += candidateStep) {
    for (let ay = -limit; ay <= limit; ay += candidateStep) {
      const radius = Math.hypot(ax, ay);
      if (radius >= adjacentRadius - 1 && radius <= limit) {
        offsets.push({ ax, ay, xa: ax > edge ? 'left' : ax < -edge ? 'right' : 'center', ya: ay > edge ? 'top' : ay < -edge ? 'bottom' : 'middle', radius });
      }
    }
  }
  return offsets.sort((a, b) => a.radius - b.radius);
}

/** True when the box comes closer than `radius` to any of the dots. */
const coversDot = (box, dots, radius) => dots.some((dot) => pointGapSquared(box, dot) < radius * radius);

/** True when the segment from a to b passes through the box (Liang-Barsky clipping). */
function crossesBox(box, a, b) {
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  let low = 0;
  let high = 1;
  const edges = [[-dx, a.x - box.left], [dx, box.right - a.x], [-dy, a.y - box.top], [dy, box.bottom - a.y]];
  for (const [p, q] of edges) {
    if (p === 0) {
      if (q < 0) return false;
    } else {
      const t = q / p;
      if (p < 0) low = Math.max(low, t);
      else high = Math.min(high, t);
      if (low > high) return false;
    }
  }
  return true;
}

/**
 * Label placement in pixel space: greedy over several orderings, keeping the best arrangement.
 * points: [{id?, label, x, y, frontier?}] in data coordinates; a point with an empty label is still a dot
 * that labels avoid. geometry: see readGeometry. Returns arrowless Plotly annotation objects (paper-anchored,
 * positioned with xshift/yshift, where yshift is positive upward), one per labelled point. Every shown label
 * sits inside the plot area, clear of every dot (`markerRadius` from its centre) and of every other label; it
 * ends within `maxGap` (default 18) pixels of its own marker's edge when it can and within `farGap` (default
 * 42) always. A label with no such slot carries `visible: false`.
 */
export function buildCollisionSafeLabelAnnotations(points, geometry, options = {}) {
  if (!geometry || !Array.isArray(points) || !points.length) return [];
  const { x: xa, y: ya } = geometry;
  const { fontSize, markerRadius, adjacentRadius, farReach } = resolveReach(options);
  const safety = positive(options.safety, 1.15);
  const labelPad = positive(options.labelPad, Math.max(4, fontSize * 0.55));
  const dark = geometry.dark;
  // Frontier names in the ink colour and semibold; the others in the secondary text colour. Text never takes a series colour.
  const textColor = options.textColor ?? (dark ? '#a2a6ad' : '#585c64');
  const frontierColor = options.frontierColor ?? (dark ? '#f1f1ee' : '#16171a');

  const coordinate = (axis, value) => {
    const numeric = Number(value);
    if (!Number.isFinite(numeric) || (axis.type === 'log' && numeric <= 0)) return NaN;
    return axis.type === 'log' ? axis.l2p(Math.log10(numeric)) : axis.l2p(numeric);
  };
  const estimateSize = (label) => {
    const lines = labelLines(label);
    const widest = geometry.measureText
      ? Math.max(...lines.map((line) => geometry.measureText(line, fontSize)))
      : Math.max(1, ...lines.map((line) => line.length)) * fontSize * 0.6;
    return { wPx: Math.ceil((widest + 7) * safety), hPx: Math.ceil((lines.length * fontSize * 1.35 + 5) * safety) };
  };

  const located = points.map((point, idx) => ({
    point, idx, px: { x: xa.offset + coordinate(xa, point.x), y: ya.offset + coordinate(ya, point.y) },
  })).filter(({ px }) => Number.isFinite(px.x) && Number.isFinite(px.y));
  const dots = located.map(({ px }) => px);
  // Polylines drawn on the chart (data coordinates), as segments in pixels: labels avoid them when they can.
  const toPx = (point) => ({ x: xa.offset + coordinate(xa, point.x), y: ya.offset + coordinate(ya, point.y) });
  const segments = (Array.isArray(options.lines) ? options.lines : []).flatMap((line) => line.slice(1).map((point, i) => [toPx(line[i]), toPx(point)]))
    .filter((segment) => segment.every((end) => Number.isFinite(end.x) && Number.isFinite(end.y)));
  // A label must read as its own dot's: no other dot may be as close to the box as its own.
  const ownsBox = (item, box, gap) => item.dots.every((dot) => dot === item.px || pointGap(box, dot) > gap + 2);
  const crossesLine = (box) => segments.some(([a, b]) => crossesBox(box, a, b));
  const items = located.filter(({ point }) => (point.label ?? '') !== '').map(({ point, idx, px }) => ({
    idx, label: point.label, px, onFront: Boolean(point.frontier),
    // The label on one line, and where it has a space, on two (narrower, for crowded neighbourhoods).
    forms: [point.label, wrapLabel(point.label)].filter((text, i, all) => all.indexOf(text) === i).map((text) => ({ text, size: estimateSize(text) })),
    paper: { x: (px.x - xa.offset) / xa.length, y: 1 - (px.y - ya.offset) / ya.length },
  }));
  if (!items.length) return [];

  const offsets = candidateOffsets(adjacentRadius, farReach, Array.isArray(options.radii) ? options.radii : [], Math.max(6, Number(options.candidateStep) || 8));
  // Labels and dots only interact with items near enough for a candidate inside the hard limit to reach them:
  // a label box lies within `item.span` of its dot, so two boxes can meet only if their dots are closer than the sum.
  items.forEach((item) => {
    item.span = farReach + Math.max(...item.forms.map(({ size }) => Math.hypot(size.wPx, size.hPx)));
    item.isolation = items.reduce((nearest, other) => (other === item ? nearest : Math.min(nearest, Math.hypot(item.px.x - other.px.x, item.px.y - other.px.y))), Infinity);
  });
  items.forEach((item) => {
    const distanceTo = (other) => Math.hypot(item.px.x - other.x, item.px.y - other.y);
    item.near = items.filter((other) => other !== item && distanceTo(other.px) <= item.span + other.span + 2 * labelPad);
    item.dots = dots.filter((dot) => distanceTo(dot) <= item.span + markerRadius);
  });
  // `slots[item.idx]` is the placement currently chosen for an item: a box, or hidden (no box).
  const overlapsLabels = (item, box, slots) => item.near.some((other) => {
    const p = slots[other.idx]?.box;
    return p !== undefined && !(box.right + labelPad < p.left || box.left - labelPad > p.right || box.bottom + labelPad < p.top || box.top - labelPad > p.bottom);
  });
  // Labels must sit inside the plot area, not merely inside the figure (which includes the axis margins).
  const area = { left: xa.offset + 2, right: xa.offset + xa.length - 2, top: ya.offset + 2, bottom: ya.offset + ya.length - 2 };
  const inBounds = (box) => box.left >= area.left && box.right <= area.right && box.top >= area.top && box.bottom <= area.bottom;

  // The closest slot (gap from the marker edge, then ring) in the best tier below, or null when none is within the hard limit.
  function findPlacement(item, slots) {
    // Every slot is inside the plot and clear of every dot and label. Best is one that reads as its own dot's and
    // stays clear of the drawn lines (tier 0), then one that reads as its own but crosses a line (1), then any (2);
    // within a tier, one line of text before two.
    for (const level of [0, 1, 2]) {
      for (const form of item.forms) {
        let best = null;
        for (const offset of offsets) {
          if (best && offset.radius > best.gap + 10) break;
          const { ax, ay, xa: xanchor, ya: yanchor, radius } = offset;
          const box = labelBox(item.px.x, item.px.y, ax, ay, form.size.wPx, form.size.hPx, xanchor, yanchor);
          const gap = pointGap(box, item.px);
          const score = gap + radius * 0.01;
          if ((!best || score < best.score) && inBounds(box) && !coversDot(box, item.dots, markerRadius) && !overlapsLabels(item, box, slots)
            && (level === 2 || ownsBox(item, box, gap)) && (level > 0 || !crossesLine(box))) {
            best = { ax, ay, xa: xanchor, ya: yanchor, box, gap, radius, score, text: form.text, level };
          }
        }
        if (best) return best;
      }
    }
    return null;
  }

  // Each label in turn takes the best slot the labels before it leave; the orderings below compete on the result.
  function placeInOrder(order) {
    const slots = [];
    return order.map((item) => {
      slots[item.idx] = { item, ...(findPlacement(item, slots) ?? { hidden: true }) };
      return slots[item.idx];
    });
  }
  // Fewest hidden labels first, then the fewest in worse tiers, then labels closest to their dots.
  const arrangementScore = (placed) => {
    const shown = placed.filter((entry) => !entry.hidden).map((entry) => entry.gap);
    const tiers = placed.reduce((total, entry) => total + (entry.hidden ? 0 : entry.level), 0);
    return (placed.length - shown.length) * 1e9 + tiers * 1e6 + shown.reduce((total, gap) => total + gap * gap, 0) + Math.max(0, ...shown) ** 2 * 2;
  };

  const byName = (l, r) => l.label.localeCompare(r.label);
  const orderings = [
    items.slice().sort((l, r) => (l.onFront !== r.onFront ? (l.onFront ? -1 : 1) : l.isolation - r.isolation || byName(l, r))),
    items.slice().sort((l, r) => l.isolation - r.isolation || byName(l, r)),
    items.slice().sort((l, r) => r.isolation - l.isolation || byName(l, r)),
    items.slice().sort((l, r) => l.px.x - r.px.x || l.px.y - r.px.y || byName(l, r)),
    items.slice().sort((l, r) => l.px.y - r.px.y || l.px.x - r.px.x || byName(l, r)),
  ];
  let best = null;
  let bestScore = Infinity;
  orderings.forEach((order) => {
    const candidate = placeInOrder(order);
    const score = arrangementScore(candidate);
    if (score < bestScore) { best = candidate; bestScore = score; }
  });

  return best.map(({ item, hidden, text = item.label, ax = 0, ay = 0, xa: xanchor = 'center', ya: yanchor = 'middle' }) => ({
    x: item.paper.x,
    y: item.paper.y,
    xref: 'paper',
    yref: 'paper',
    text,
    showarrow: false,
    ...(hidden ? { visible: false } : {}),
    align: xanchor === 'right' ? 'right' : xanchor === 'center' ? 'center' : 'left',
    xanchor,
    yanchor,
    font: { size: fontSize, color: item.onFront ? frontierColor : textColor, family: LABEL_FONT, weight: item.onFront ? 600 : 400 },
    bgcolor: 'rgba(0,0,0,0)',
    bordercolor: 'rgba(0,0,0,0)',
    borderwidth: 0,
    borderpad: 0,
    captureevents: false,
    // Pixel offsets above are screen-down; Plotly's yshift is positive upward.
    xshift: ax,
    yshift: 0 - ay,
  }));
}

/** Moves an annotation by (dx, dy) screen pixels. Plotly's xshift is positive rightward and yshift positive upward. */
function shiftAnnotation(annotation, dx, dy) {
  annotation.xshift = shiftOf(annotation.xshift) + dx;
  annotation.yshift = shiftOf(annotation.yshift) - dy;
}

/**
 * Where the label's dot is in screen space. With a plot rectangle it follows from the annotation's paper
 * coordinates; otherwise it is recovered from the rendered box, the annotation's anchors and its shifts.
 */
function dotOf(annotation, rect, plot) {
  if (plot) return { x: plot.left + annotation.x * (plot.right - plot.left), y: plot.top + (1 - annotation.y) * (plot.bottom - plot.top) };
  const anchorX = annotation.xanchor === 'left' ? rect.left : annotation.xanchor === 'right' ? rect.right : (rect.left + rect.right) / 2;
  const anchorY = annotation.yanchor === 'top' ? rect.top : annotation.yanchor === 'bottom' ? rect.bottom : (rect.top + rect.bottom) / 2;
  return { x: anchorX - shiftOf(annotation.xshift), y: anchorY + shiftOf(annotation.yshift) };
}

/** One axis of a measured label: clamp into [low, high]; if that would cover its point, flip to the far side when that fits. */
function insideRange(start, size, anchor, low, high) {
  if (start >= low && start + size <= high) return start;
  const clamped = clamp(start, low, high - size);
  if (anchor < clamped || anchor > clamped + size) return clamped;
  const mirrored = 2 * anchor - (start + size);
  return mirrored >= low && mirrored + size <= high ? mirrored : clamped;
}

/**
 * Pulls measured labels that spill out of the plot area back inside, unless that would carry a label
 * beyond `reach` from its dot. Returns true when any annotation moved.
 */
function keepInsidePlot(annotations, boxes, plot, reach) {
  let moved = false;
  boxes.forEach(({ index, rect }) => {
    const annotation = annotations[index];
    const dot = dotOf(annotation, rect, plot);
    const left = insideRange(rect.left, rect.right - rect.left, dot.x, plot.left, plot.right);
    const top = insideRange(rect.top, rect.bottom - rect.top, dot.y, plot.top, plot.bottom);
    if (left === rect.left && top === rect.top) return;
    const target = { left, right: left + rect.right - rect.left, top, bottom: top + rect.bottom - rect.top };
    if (pointGap(target, dot) > reach + REACH_TOLERANCE) return;
    shiftAnnotation(annotation, left - rect.left, top - rect.top);
    moved = true;
  });
  return moved;
}

const intersects = (a, b, pad) => a.left < b.right + pad && a.right > b.left - pad && a.top < b.bottom + pad && a.bottom > b.top - pad;
const shownCount = (annotations) => annotations.filter((annotation) => annotation.visible !== false).length;

/**
 * After the web font loads Plotly's text metrics change. Measure the rendered labels and move those that
 * now cover a dot or another label to the closest clear slot around their own dot, out to the hard limit
 * (`farGap`, default 42px from the marker edge); a label with no clear slot there is hidden
 * (`visible: false`) rather than left on top of anything. Dots are the annotations' own points, hidden
 * labels included, and need the plot rectangle; without it only the measured labels' dots are known.
 * io: { readBoxes() -> [{index, rect}], bounds() -> rect, plot?() -> rect, relayout(), waitForPaint() }
 * `plot()` is the plot-area rectangle; when present every label is also kept inside it.
 * Mutates (xshift/yshift and visible only, never an arrow) and returns `annotations`.
 */
export async function repairCollisionSafeLabelAnnotations(annotations, io, options = {}) {
  if (!Array.isArray(annotations) || !annotations.length) return annotations;
  const pad = positive(options.repairPad, 1);
  const maxPasses = positive(options.repairPasses, 5);
  const edge = positive(options.repairEdge, 6);
  const { adjacentRadius, markerRadius, farReach } = resolveReach(options);
  const radii = ringRadii(adjacentRadius, farReach, []);
  let boxes = io.readBoxes();
  if (boxes.length < shownCount(annotations)) return annotations;
  const plot = io.plot ? io.plot() : null;
  if (plot && keepInsidePlot(annotations, boxes, plot, farReach)) {
    await io.relayout();
    await io.waitForPaint();
    boxes = io.readBoxes();
    if (boxes.length < shownCount(annotations)) return annotations;
  }

  for (let pass = 0; pass < maxPasses; pass += 1) {
    const dots = plot ? annotations.map((annotation) => dotOf(annotation, null, plot)) : boxes.map((box) => dotOf(annotations[box.index], box.rect, null));
    const onDot = (rect) => coversDot(rect, dots, markerRadius);
    const conflicting = new Set(boxes.filter((box) => onDot(box.rect)).map((box) => box.index));
    for (let l = 0; l < boxes.length; l += 1) {
      for (let r = l + 1; r < boxes.length; r += 1) {
        if (intersects(boxes[l].rect, boxes[r].rect, pad)) [boxes[l], boxes[r]].forEach((box) => conflicting.add(box.index));
      }
    }
    if (!conflicting.size) return annotations;
    const rect = io.bounds();
    const bounds = plot
      ? { left: plot.left + edge, right: plot.right - edge, top: plot.top + edge, bottom: plot.bottom - edge }
      : { left: rect.left + edge, right: rect.right - edge, top: rect.top + edge, bottom: rect.bottom - positive(options.repairBottom, 58) };
    if (bounds.bottom <= bounds.top) bounds.bottom = rect.bottom - edge;

    // Slots around the label's own dot, closest first; the hard limit holds by construction (ring radius <= farReach).
    const candidatesFor = (box) => {
      const width = box.rect.right - box.rect.left;
      const height = box.rect.bottom - box.rect.top;
      const dot = dotOf(annotations[box.index], box.rect, plot);
      return radii.flatMap((radius) => DIRECTIONS.map((d) => ({ radius, ...labelBox(dot.x, dot.y, d.ux * radius, d.uy * radius, width, height, d.xa, d.ya) })))
        .map((c) => ({ ...c, travel: Math.hypot(c.left - box.rect.left, c.top - box.rect.top) }))
        .sort((l, r) => l.radius - r.radius || l.travel - r.travel);
    };
    const inside = (c) => c.left >= bounds.left && c.right <= bounds.right && c.top >= bounds.top && c.bottom <= bounds.bottom;
    // Every label counts as an obstacle at its current (or already chosen) position while the others are placed.
    const positions = new Map(boxes.map((item) => [item.index, item.rect]));
    const blocked = (c, own) => onDot(c) || [...positions].some(([index, other]) => index !== own && intersects(c, other, pad));
    boxes.filter((item) => conflicting.has(item.index)).sort((l, r) => l.index - r.index).forEach((item) => {
      if (!blocked(item.rect, item.index)) return;
      const found = candidatesFor(item).find((c) => inside(c) && !blocked(c, item.index));
      if (found) {
        shiftAnnotation(annotations[item.index], found.left - item.rect.left, found.top - item.rect.top);
        positions.set(item.index, found);
      } else {
        annotations[item.index].visible = false;
        positions.delete(item.index);
      }
    });
    await io.relayout();
    await io.waitForPaint();
    boxes = io.readBoxes();
    if (boxes.length < shownCount(annotations)) return annotations;
  }
  return annotations;
}

/**
 * Browser glue for the repair pass: reads rendered SVG labels from `gd`. Every rectangle is relative to the
 * plot's own SVG (Plotly's `_size` margins are), read at the same moment: the page may scroll while labels
 * are repaired (the chart draws as it nears the viewport), and the container's loading state may still sit
 * above or around the plot, so neither the viewport nor the container is a fixed origin.
 * env: { relayout(annotations) -> Promise, raf(cb) }.
 */
export function createRepairIO(gd, annotations, env) {
  const index = new Map();
  annotations.forEach((annotation, i) => index.set(normalizeLabel(annotation.text), i));
  const frame = () => (gd.querySelector('.main-svg') ?? gd).getBoundingClientRect();
  return {
    readBoxes: () => {
      const origin = frame();
      return [...gd.querySelectorAll('g.annotation text')].map((node) => {
        const i = index.get(normalizeLabel(node.textContent));
        if (i === undefined) return null;
        const { left, right, top, bottom } = node.getBoundingClientRect();
        return { index: i, rect: { left: left - origin.left, right: right - origin.left, top: top - origin.top, bottom: bottom - origin.top } };
      }).filter((item) => item && item.rect.right > item.rect.left && item.rect.bottom > item.rect.top);
    },
    bounds: () => {
      const { left, right, top, bottom } = frame();
      return { left: 0, right: right - left, top: 0, bottom: bottom - top };
    },
    plot: () => {
      const size = gd._fullLayout._size;
      return { left: size.l, right: size.l + size.w, top: size.t, bottom: size.t + size.h };
    },
    relayout: () => env.relayout(annotations),
    waitForPaint: () => new Promise((resolve) => env.raf(() => env.raf(resolve))),
  };
}
