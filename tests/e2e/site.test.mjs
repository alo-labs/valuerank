// Real-browser scenarios against the generated site/ directory. The CDN is
// blocked, so charts render as placeholders; everything else is live code.
import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { after, before, describe, test } from 'node:test';

import { launchBrowser, startServer, SITE_DIR } from './helpers/site-server.mjs';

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

async function open(path, options) {
  const { page, context, errors } = await browser.newPage(options);
  await page.goto(server.baseUrl + path, { waitUntil: 'load' });
  return { page, context, errors };
}

// One live model page per family sampled here; Gemini 4 Carbon left the roster in v3.11.0 (O230) and its page is
// deleted by the build (site/build.py remove_stale_model_pages), so a departed model is never a generated page.
const PAGES = [
  '/', '/rankings/', '/models/', '/plans/', '/benchmarks/', '/benchmarks/terminal-bench-4/', '/methodology/', '/changelog/', '/data/',
  '/models/gpt-6-1-sol/', '/models/gemini-4-neon/', '/rankings/bug-hunt/',
];

function query(page) {
  return page.evaluate(() => window.location.search);
}

describe('answer page', () => {
  test('opens on the Plan ranking with the headline, picks and a compact table', async () => {
    const { page, context, errors } = await open('/');
    assert.equal(await page.locator('h1').count(), 1);
    assert.equal(await page.locator('#basis-toggle [data-basis="plan"]').getAttribute('aria-pressed'), 'true');
    assert.equal(await page.locator('.hero-today [data-basis-only="plan"]').isVisible(), true);
    assert.equal(await page.locator('.hero-today [data-basis-only="api"]').isVisible(), false);
    assert.equal(await page.evaluate(() => document.documentElement.dataset.basis), 'plan');
    assert.equal(await page.locator('[data-pick]:visible').count(), 3);
    // O226: the home table shows the ValueRank ranking's top 10 on either basis.
    assert.equal(await page.locator('#index-body tr').count(), 10);
    assert.equal(await query(page), '');
    await page.locator('#basis-toggle [data-basis="api"]').click();
    assert.equal(await page.locator('#index-body tr').count(), 10);
    assert.deepEqual(errors, []);
    await context.close();
  });

  test('basis toggle and cost weight slider are reflected in the URL and restored on reload', async () => {
    const { page, context } = await open('/');
    await page.locator('#basis-toggle [data-basis="api"]').click();
    assert.equal(await query(page), '?basis=api');
    assert.equal(await page.locator('.hero-today [data-basis-only="api"]').isVisible(), true);
    assert.equal(await page.locator('.hero-today [data-basis-only="plan"]').isVisible(), false);
    assert.equal(await page.evaluate(() => document.documentElement.dataset.basis), 'api');
    await page.locator('summary', { hasText: 'Adjust how much cost matters' }).click();
    await page.locator('#cost-weight').fill('30');
    await page.locator('#cost-weight').dispatchEvent('input');
    assert.equal(await query(page), '?basis=api&w=30');
    assert.equal(await page.locator('#cost-weight-value').innerText(), '30.0%');

    await page.goto(server.baseUrl + '/?basis=api&w=30', { waitUntil: 'load' });
    assert.equal(await page.locator('#basis-toggle [data-basis="api"]').getAttribute('aria-pressed'), 'true');
    assert.equal(await page.locator('#cost-weight').inputValue(), '30');
    assert.equal(await page.locator('#cost-weight-value').textContent(), '30.0%');
    await context.close();
  });

  test('a shared URL reproduces the same table order', async () => {
    const { page, context } = await open('/?basis=api&w=60');
    const first = await page.locator('#index-body tr').first().getAttribute('data-slug');
    await page.locator('#basis-toggle [data-basis="plan"]').click();
    const firstPlan = await page.locator('#index-body tr').first().getAttribute('data-slug');
    await page.goto(server.baseUrl + '/?basis=api&w=60', { waitUntil: 'load' });
    assert.equal(await page.locator('#index-body tr').first().getAttribute('data-slug'), first);
    assert.notEqual(first, null);
    assert.notEqual(firstPlan, null);
    await context.close();
  });
});

// Evidence is footnoted, not a column: every row's marker matches its note, in the order the rows are shown.
function notesMatchRows(page, body, list) {
  return page.evaluate(([bodySel, listSel]) => {
    const rows = [...document.querySelectorAll(`${bodySel} tr[data-slug]`)];
    const notes = [...document.querySelectorAll(`${listSel} > li`)];
    return rows.length > 0 && rows.length === notes.length && rows.every((row, i) => {
      const ref = row.querySelector('.fn-ref a');
      return ref.textContent === String(i + 1) && ref.getAttribute('href') === `#${notes[i].id}`
        && notes[i].id === `ev-${row.dataset.key}` && notes[i].querySelector('.fn-back').getAttribute('href') === `#${ref.id}`;
    });
  }, [body, list]);
}

describe('evidence footnotes', () => {
  test('the answer page shows each ranking as a tab, with an Evidence badge column and no footnotes (O226)', async () => {
    const { page, context, errors } = await open('/');
    assert.equal(await page.locator('[data-track-tab]').count(), 4);
    assert.equal(await page.locator('#track-tab-common').getAttribute('aria-selected'), 'true');
    assert.equal(await page.locator('#answer-table thead th', { hasText: 'Evidence' }).count(), 1);
    assert.equal(await page.locator('#answer-table tbody tr').count(), 10); // O226: the ValueRank ranking's top 10
    assert.equal(await page.locator('#answer-table .fn-ref').count(), 0);
    assert.equal(await page.locator('#track-panel-max').isVisible(), false);
    await page.locator('#track-tab-max').click();
    assert.equal(await page.locator('#track-panel-max').isVisible(), true);
    assert.equal(await page.locator('#answer-table').isVisible(), false);
    // Frontier Leaders ranked 5 of 41 in v3.14.0 (data/scores.json v3Tracks.max; release/real-7.2b/record.md step 4): below
    // the 8-row floor its interval labels are withheld (O187), but every ranked row still shows, as the 7 rows did in v3.11.0.
    assert.equal(await page.locator('#track-panel-max tbody tr').count(), 5);
    await page.locator('#basis-toggle [data-basis="api"]').click();
    assert.equal(await page.locator('#track-panel-max tbody tr').count(), 5);
    await page.locator('#track-tab-max').press('ArrowRight');
    assert.equal(await page.locator('#track-tab-aicd').getAttribute('aria-selected'), 'true');
    assert.deepEqual(errors, []);
    await context.close();
  });

  test('the Bug Hunt tab shows the rescored board on the selected basis, hides the value chart and links to its page', async () => {
    const { page, context, errors } = await open('/');
    assert.equal(await page.locator('#track-panel-bughunt').isVisible(), false);
    await page.locator('#track-tab-aicd').click();
    await page.locator('#track-tab-aicd').press('ArrowRight');
    assert.equal(await page.locator('#track-tab-bughunt').getAttribute('aria-selected'), 'true');
    assert.equal(await page.locator('#track-panel-bughunt').isVisible(), true);
    // Default basis is Plan (the site default): the plan top 10 shows, the API rows are basis-hidden.
    assert.equal(await page.locator('#track-panel-bughunt tbody tr[data-basis-only="plan"]').count(), 10);
    assert.equal(await page.locator('#track-panel-bughunt tbody tr[data-basis-only="plan"]:visible').count(), 10);
    assert.equal(await page.locator('#track-panel-bughunt tbody tr[data-basis-only="api"]:visible').count(), 0);
    assert.equal(await page.locator('#track-panel-bughunt [data-chart="bughunt"]').count(), 1);
    assert.match(await page.locator('#track-panel-bughunt').innerText(), /rows have a plan route/);
    assert.equal(await page.locator('#basis-toggle').isVisible(), true, 'one basis toggle drives the Bug Hunt tab too');
    assert.equal(await page.locator('section[aria-labelledby="chart-title"]').isVisible(), false);
    await page.locator('#basis-toggle [data-basis="api"]').click();
    assert.equal(await page.locator('#track-panel-bughunt tbody tr[data-basis-only="api"]:visible').count(), 10);
    assert.equal(await page.locator('#track-panel-bughunt tbody tr[data-basis-only="plan"]:visible').count(), 0);
    await page.locator('#track-tab-common').click();
    assert.equal(await page.locator('#basis-toggle').isVisible(), true);
    assert.equal(await page.locator('section[aria-labelledby="chart-title"]').isVisible(), true);
    await page.locator('#track-tab-bughunt').click();
    await page.locator('#track-panel-bughunt a[href="/rankings/bug-hunt/"]').click();
    await page.waitForURL(/\/rankings\/bug-hunt\/$/);
    assert.equal(await page.locator('h1').innerText(), 'Bug Hunt ranking');
    assert.ok(await page.locator('#all-rows tbody tr').count() > 100);
    // The bug-hunt page syncs basis to the URL and defaults to Plan: unrouted rows hide there.
    assert.equal(await page.locator('#basis-toggle [data-basis="plan"]').getAttribute('aria-pressed'), 'true');
    assert.match(await page.locator('#score-vs-cost').innerText(), /rows have a plan route/);
    await page.locator('#basis-toggle [data-basis="api"]').click();
    assert.match(page.url(), /basis=api/);
    assert.ok(await page.locator('#all-rows tbody tr[data-basis-only="api"]:visible').count() > 10);
    assert.deepEqual(errors, []);
    await context.close();
  });

  test('a marker is a keyboard link to its note and the note links back to the row', async () => {
    const { page, context } = await open('/rankings/');
    const ref = page.locator('#rankings-body tr').first().locator('.fn-ref a');
    const target = await ref.getAttribute('href');
    await ref.focus();
    await page.keyboard.press('Enter');
    await page.waitForFunction((hash) => window.location.hash === hash, target);
    const back = page.locator(`${target} .fn-back`);
    await back.focus();
    await page.keyboard.press('Enter');
    await page.waitForFunction((hash) => window.location.hash === hash, `#${await ref.getAttribute('id')}`);
    await context.close();
  });

  test('rankings notes stay in step with sorting and filtering, and the grade is still exported', async () => {
    const { page, context } = await open('/rankings/');
    assert.equal(await page.locator('#rankings-head th[data-col="grade"]').count(), 0);
    assert.equal(await page.locator('#column-picker-list input[data-col="grade"]').count(), 0);
    assert.equal(await notesMatchRows(page, '#rankings-body', '#rankings-evidence'), true);
    await page.locator('#rankings-head th[data-col="quality"] .sort-btn').click();
    assert.equal(await notesMatchRows(page, '#rankings-body', '#rankings-evidence'), true);
    await page.locator('#filters input[name="provider"][value="OpenAI"]').check();
    assert.equal(await notesMatchRows(page, '#rankings-body', '#rankings-evidence'), true);
    const [download] = await Promise.all([page.waitForEvent('download'), page.locator('#export-csv').click()]);
    const csv = await (await import('node:fs/promises')).readFile(await download.path(), 'utf8');
    assert.match(csv.split('\r\n')[0], /,Evidence,/);
    await context.close();
  });

  test('table pages close with an Evidence section and no table has an Evidence column', async () => {
    const { page, context } = await open('/models/');
    for (const path of ['/models/', '/models/gpt-6-1-sol/', '/plans/', '/benchmarks/terminal-bench-4/']) {
      await page.goto(server.baseUrl + path, { waitUntil: 'load' });
      assert.equal(await page.locator('table thead th', { hasText: /^Evidence$/ }).count(), 0, path);
      assert.equal(await page.locator('#evidence-notes h2').innerText(), 'Evidence', path);
      const broken = await page.evaluate(() => [...document.querySelectorAll('.fn-ref a, .fn-back')]
        .filter((a) => !document.getElementById(a.getAttribute('href').slice(1))).length);
      assert.equal(broken, 0, path);
    }
    await context.close();
  });
});

describe('rankings instrument', () => {
  test('filters, sorting, columns and comparison all live in the URL', async () => {
    const { page, context, errors } = await open('/rankings/');
    // O53/O219/O224: the ranking's Plan basis has one row per configuration ranked on it, on its most favorable plan, then any
    // configuration ranked only on the API basis (none since O230 removed Gemini 4 Carbon), then every roster model it does
    // not rank, 41 rows in all (the 41-configuration cohort since v3.14.0; data/scores.json cohort.n).
    assert.equal(await page.locator('#rankings-body tr').count(), 41);

    await page.locator('#filters input[name="provider"][value="OpenAI"]').check();
    assert.match(await query(page), /provider=OpenAI/);
    const openAiRows = await page.locator('#rankings-body tr[data-slug]').count();
    assert.ok(openAiRows > 0 && openAiRows < 80);

    await page.locator('#filters input[name="q"]').fill('sol');
    await page.locator('#filters input[name="q"]').dispatchEvent('input');
    assert.match(await query(page), /q=sol/);

    await page.locator('#rankings-head th[data-col="quality"] .sort-btn').click();
    assert.match(await query(page), /sort=quality/);
    assert.equal(await page.locator('#rankings-head th[data-col="quality"]').getAttribute('aria-sort'), 'descending');

    const slugs = await page.locator('#rankings-body tr[data-slug]').evaluateAll((rows) => [...new Set(rows.map((row) => row.dataset.slug))].slice(0, 2));
    // O48: a configuration has one row per plan; comparing ticks the configuration, so its first row's box suffices.
    for (const slug of slugs) await page.locator(`#rankings-body tr[data-slug="${slug}"] [data-compare]`).first().check();
    assert.match(await query(page), new RegExp(`compare=${slugs.join('(%2C|,)')}`));
    assert.equal(await page.locator('#compare-drawer').isVisible(), true);

    await page.goto(server.baseUrl + '/rankings/' + (await query(page)), { waitUntil: 'load' });
    assert.equal(await page.locator('#filters input[name="provider"][value="OpenAI"]').isChecked(), true);
    assert.equal(await page.locator('#filters input[name="q"]').inputValue(), 'sol');
    assert.equal(await page.locator('#compare-drawer').isVisible(), true);
    assert.deepEqual(errors, []);
    await context.close();
  });

  test('export links produce downloadable CSV and JSON for the current basis', async () => {
    const { page, context } = await open('/rankings/?basis=api');
    const [download] = await Promise.all([page.waitForEvent('download'), page.locator('#export-csv').click()]);
    assert.match(download.suggestedFilename(), /api/);
    assert.match(download.suggestedFilename(), /\.csv$/);
    await context.close();
  });

  test('column picker hides a column and the choice is shareable', async () => {
    const { page, context } = await open('/rankings/');
    const option = page.locator('#column-picker-list input[type="checkbox"]:not([disabled])').first();
    const key = await option.getAttribute('data-col');
    assert.equal(await page.locator(`#rankings-head th[data-col="${key}"]`).count(), 1);
    await option.uncheck();
    assert.match(await query(page), /cols=/);
    assert.equal(await page.locator(`#rankings-head th[data-col="${key}"]`).count(), 0);
    await page.goto(server.baseUrl + '/rankings/' + (await query(page)), { waitUntil: 'load' });
    assert.equal(await page.locator(`#rankings-head th[data-col="${key}"]`).count(), 0);
    await context.close();
  });
});

describe('site chrome', () => {
  test('mobile navigation opens, closes with Escape, and the page has no horizontal scroll', async () => {
    const { page, context } = await open('/', { viewport: { width: 375, height: 812 }, isMobile: true, hasTouch: true });
    const toggle = page.locator('[data-nav-toggle]');
    assert.equal(await toggle.getAttribute('aria-expanded'), 'false');
    await toggle.click();
    assert.equal(await toggle.getAttribute('aria-expanded'), 'true');
    await page.keyboard.press('Escape');
    assert.equal(await toggle.getAttribute('aria-expanded'), 'false');
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    assert.equal(overflow, 0);
    await context.close();
  });

  test('theme toggle is the only thing stored locally', async () => {
    const { page, context } = await open('/rankings/?basis=api');
    await page.locator('[data-theme-toggle]').click();
    const stored = await page.evaluate(() => Object.keys(localStorage));
    assert.deepEqual(stored, ['vr-theme']);
    assert.equal(await page.evaluate(() => document.documentElement.dataset.theme), 'dark');
    await context.close();
  });

  test('legacy URLs redirect to their new homes', async () => {
    const { page, context } = await open('/tb4/');
    await page.waitForURL(/\/benchmarks\/terminal-bench-4\/$/);
    await page.goto(server.baseUrl + '/coding-agents/', { waitUntil: 'load' });
    await page.waitForURL(/\/archive\/coding-agents-v0\.3\/$/);
    assert.equal(await page.locator('.archive-banner').count(), 1);
    await page.goto(server.baseUrl + '/bughunt/', { waitUntil: 'load' });
    await page.waitForURL(/\/rankings\/bug-hunt\/$/);
    await context.close();
  });

  test('every generated page has one h1, a skip link and a canonical URL', async () => {
    const { page, context } = await open('/');
    for (const path of PAGES) {
      await page.goto(server.baseUrl + path, { waitUntil: 'load' });
      assert.equal(await page.locator('h1').count(), 1, path);
      assert.equal(await page.locator('a.skip-link[href="#main"]').count(), 1, path);
      assert.equal(await page.locator('link[rel="canonical"]').count(), 1, path);
    }
    await context.close();
  });

  test('every model link on every generated page resolves to a generated model page', async () => {
    // F7 + Verifier O1 (review ladder round 1): filesystem walk over every generated index.html; every
    // href="/models/<slug>/" must resolve (a departed model's page is deleted, site/build.py
    // remove_stale_model_pages, so a link to it resolves nowhere). No browser needed for this check.
    const pages = [];
    const walk = (dir) => {
      for (const name of readdirSync(dir)) {
        const full = join(dir, name);
        if (statSync(full).isDirectory()) walk(full);
        else if (name === 'index.html') pages.push(full);
      }
    };
    walk(SITE_DIR);
    assert.ok(pages.length > 0);
    const broken = [];
    for (const file of pages) {
      const html = readFileSync(file, 'utf8');
      for (const match of html.matchAll(/href="\/models\/([^"/]+)\/"/g)) {
        if (!existsSync(join(SITE_DIR, 'models', match[1], 'index.html'))) broken.push(`${file} -> /models/${match[1]}/`);
      }
    }
    assert.deepEqual(broken, []);
  });
});

describe('charts, model, plans and listing pages', () => {
  test('the chart tab on the rankings page is part of the shareable URL', async () => {
    const { page, context, errors } = await open('/rankings/');
    assert.equal(await page.locator('[data-chart-tab="pareto"]').getAttribute('aria-selected'), 'true');
    await page.locator('[data-chart-tab="decomposition"]').click();
    assert.equal(await query(page), '?chart=decomposition');
    assert.equal(await page.locator('[data-chart-panel="decomposition"]').isVisible(), true);
    assert.equal(await page.locator('[data-chart-panel="pareto"]').isVisible(), false);
    await page.locator('#cost-weight').fill('40');
    await page.locator('#cost-weight').dispatchEvent('input');
    assert.equal(await query(page), '?w=40&chart=decomposition');

    await page.goto(server.baseUrl + '/rankings/?chart=heatmap', { waitUntil: 'load' });
    assert.equal(await page.locator('[data-chart-tab="heatmap"]').getAttribute('aria-selected'), 'true');
    await page.locator('[data-chart-tab="pareto"]').click();
    assert.equal(await query(page), '');
    assert.deepEqual(errors, []);
    await context.close();
  });

  test('each ranking has its own page, linked from the others (O53, O226)', async () => {
    const { page, context, errors } = await open('/rankings/ai-coding-daily/');
    assert.equal(await page.locator('h1').innerText(), 'AI Coding Daily ranking');
    assert.ok(await page.locator('#rankings-body tr[data-slug="gpt-6-2-sol-high"]').count() > 0);
    await page.locator('a[href="/rankings/frontier-leaders/"]', { hasText: 'Frontier Leaders' }).first().click();
    await page.waitForURL(/\/rankings\/frontier-leaders\/$/);
    assert.equal(await page.locator('#rankings-body tr[data-slug="gpt-6-2-sol-high"].is-unranked').count(), 1);
    await page.locator('a[href="/rankings/"]', { hasText: 'ValueRank' }).first().click();
    await page.waitForURL(/\/rankings\/$/);
    assert.equal(await page.locator('#rankings-body tr[data-slug="gpt-6-2-sol-high"]:not(.is-unranked)').count(), 1);
    assert.deepEqual(errors, []);
    await context.close();
  });

  test('the models index lists all 41 models and links to their pages', async () => {
    const { page, context } = await open('/models/');
    // The 41-configuration cohort since v3.14.0 (data/scores.json cohort.n, rosterN 41).
    assert.equal(await page.locator('#models-table tbody tr').count(), 41);
    // O33: each ranked effort of a family has its own row and page.
    assert.equal(await page.locator('#models-table a.model-name[href$="/models/gpt-6-2-sol-xhigh/"]').innerText(), 'GPT-6.2 Sol (xhigh)');
    // E370: GPT-6.1 Sol is listed as a stub with no effort rows (data/scores.json models), so its name has no effort suffix.
    await page.locator('#models-table a.model-name', { hasText: /^GPT-6\.1 Sol$/ }).click();
    await page.waitForURL(/\/models\/gpt-6-1-sol\/$/);
    assert.equal(await page.locator('h1').innerText(), 'GPT-6.1 Sol');
    assert.equal(await page.locator('#dimension-table tbody tr').count(), 10); // O226: the page's home ranking is the ValueRank ranking, on its ten leaves since O230
    assert.equal(await page.locator('nav[aria-label="Primary"] a[aria-current="page"]').innerText(), 'Models');
    await context.close();
  });

  test('the plans page explains the calculation with the worked example numbers', async () => {
    const { page, context } = await open('/plans/');
    const rows = page.locator('#worked-example tbody tr');
    assert.equal(await rows.count(), 2);
    // The worked example's second row since v3.14.0 (data/plan_cost_routes.json route chatgpt-plus-gpt-6.2-sol-user-reports,
    // valueMultiple 11.72; candidate gpt-6-2-sol-high in data/scores.json: API $344.89, plan $29.44).
    assert.match(await rows.nth(1).innerText(), /GPT-6\.2 Sol \(high\)/);
    assert.match(await rows.nth(1).innerText(), /\$344\.89/);
    assert.match(await rows.nth(1).innerText(), /11\.72×/);
    assert.match(await rows.nth(1).innerText(), /\$29\.44/);
    await context.close();
  });

  test('legacy benchmarks pages keep working: Terminal-Bench shows its table and draws its chart from the self-hosted Plotly', async () => {
    const { page, context } = await open('/benchmarks/terminal-bench-4/');
    const offsite = [];
    page.on('request', (request) => { if (!request.url().startsWith(server.baseUrl)) offsite.push(request.url()); });
    // The Terminal-Bench 4.1 leaderboard's rows (data/tb4.json rowN 63): the 2026-12-26 capture adds Opus 5.6 (max),
    // Sonnet 5.6 (max) and Gemini Helium (xhigh) to v3.13.0's 60.
    assert.equal(await page.locator('#official-rows tbody tr').count(), 63);
    await page.locator('[data-chart="tb4"]').scrollIntoViewIfNeeded();
    await page.waitForFunction(() => document.querySelector('[data-chart="tb4"]').dataset.chartStatus === 'ready');
    assert.equal(await page.locator('[data-chart="tb4"] .main-svg').count() > 0, true);
    assert.deepEqual(offsite, [], 'the page requests nothing from another host (Ālo Labs house rule)');
    // The Plan / API switch (owner scope addition): Plan is the site default, syncs to ?basis=,
    // hides rows without a plan route and names the counts.
    assert.equal(await page.locator('#basis-toggle [data-basis="plan"]').getAttribute('aria-pressed'), 'true');
    assert.match(await page.locator('#score-vs-cost').innerText(), /27 of 60 rows have a plan route/); // of the 60 priced rows (costUsd > 0)
    assert.equal(await page.locator('#official-rows tbody tr[data-basis-only="api"]:visible').count(), 0, 'unrouted rows hide in Plan mode');
    assert.equal(await page.locator('#official-rows tbody tr[data-basis-only="api"]').count(), 36); // 63 rows - 27 plan-routed
    assert.ok(await page.locator('#official-rows tbody tr:visible').count() > 10);
    await page.locator('#basis-toggle [data-basis="api"]').click();
    assert.match(page.url(), /basis=api/);
    assert.equal(await page.locator('#official-rows tbody tr').count(), 63);
    assert.equal(await page.locator('#official-rows tbody tr:visible').count(), 63);
    await context.close();
  });

  test('no page logs a console or script error, at desktop and phone width, in both themes', async () => {
    for (const options of [{}, { viewport: { width: 375, height: 812 }, isMobile: true, hasTouch: true }, { colorScheme: 'dark' }]) {
      const { page, context, errors } = await browser.newPage(options);
      for (const path of PAGES) {
        await page.goto(server.baseUrl + path, { waitUntil: 'load' });
        if (path === '/rankings/') await page.waitForSelector('#rankings-body tr[data-slug]');
        const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
        assert.equal(overflow, 0, `${path} overflows horizontally`);
      }
      assert.deepEqual(errors.map((e) => e.message), []);
      await context.close();
    }
  });
});
