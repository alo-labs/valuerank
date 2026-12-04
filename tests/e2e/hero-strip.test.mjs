// Regression test for the home hero's stat strip. The strip draws its hairline dividers by showing its
// border-coloured background through a 1px gap, so any slot a cell does not cover shows as a grey block,
// and a cell that picks up a card style (its own border or rounded corners) shows grey corners.
// Both have broken the strip before: a model-page .stat rule leaking onto it, and a fifth cell in a
// four-column grid.
import assert from 'node:assert/strict';
import { after, before, describe, test } from 'node:test';

import { launchBrowser, startServer } from './helpers/site-server.mjs';

let server;
let browser;

before(async () => {
  server = await startServer();
  browser = await launchBrowser();
});

after(async () => {
  await browser?.close();
  await server?.close();
});

const WIDTHS = [375, 640, 768, 1024, 1280, 1600];

async function measure(page) {
  return page.$eval('.stat-strip', (strip) => {
    const box = strip.getBoundingClientRect();
    const style = getComputedStyle(strip);
    const inner = {
      left: box.left + parseFloat(style.borderLeftWidth),
      right: box.right - parseFloat(style.borderRightWidth),
      top: box.top + parseFloat(style.borderTopWidth),
      bottom: box.bottom - parseFloat(style.borderBottomWidth),
    };
    const cells = [...strip.children].map((cell) => {
      const r = cell.getBoundingClientRect();
      const cs = getComputedStyle(cell);
      return { left: r.left, right: r.right, top: r.top, bottom: r.bottom, radius: cs.borderTopLeftRadius, border: cs.borderTopWidth };
    });
    return { inner, cells };
  });
}

describe('home hero stat strip', () => {
  test('shows one cell per ranking and no Cost bases box', async () => {
    const { page, context } = await browser.newPage();
    await page.goto(server.baseUrl + '/', { waitUntil: 'load' });
    const labels = await page.$$eval('.stat-strip dt', (dts) => dts.map((dt) => dt.textContent.trim()));
    assert.deepEqual(labels, ['ValueRank', 'Frontier Leaders', 'AI Coding Daily', 'Bug Hunt']);
    await context.close();
  });

  for (const width of WIDTHS) {
    test(`cells cover the strip with no empty slot and no card styling at ${width}px`, async () => {
      const { page, context } = await browser.newPage({ viewport: { width, height: 900 } });
      await page.goto(server.baseUrl + '/', { waitUntil: 'load' });
      const { inner, cells } = await measure(page);
      assert.ok(cells.length >= 2, 'the strip has cells');
      for (const cell of cells) {
        assert.equal(cell.radius, '0px', 'a strip cell has no rounded corners of its own');
        assert.equal(cell.border, '0px', 'a strip cell has no border of its own');
      }
      // Group cells into rows by their top edge; each row must span the strip's inner width.
      const rows = new Map();
      for (const cell of cells) {
        const key = Math.round(cell.top);
        rows.set(key, [...(rows.get(key) ?? []), cell]);
      }
      const tops = [...rows.keys()].sort((a, b) => a - b);
      for (const top of tops) {
        const row = rows.get(top);
        const left = Math.min(...row.map((c) => c.left));
        const right = Math.max(...row.map((c) => c.right));
        assert.ok(Math.abs(left - inner.left) <= 1.5, `row at ${top} starts at the strip's left edge`);
        assert.ok(Math.abs(right - inner.right) <= 1.5, `row at ${top} reaches the strip's right edge (${right} vs ${inner.right})`);
        const heights = new Set(row.map((c) => Math.round(c.bottom)));
        assert.equal(heights.size, 1, `cells in the row at ${top} share a bottom edge`);
      }
      const lastBottom = Math.max(...cells.map((c) => c.bottom));
      assert.ok(Math.abs(lastBottom - inner.bottom) <= 1.5, 'the last row reaches the strip bottom');
      await context.close();
    });
  }
});
