/**
 * Автоматическая проверка доступности (WCAG 2.2 A/AA) через Playwright + axe-core.
 *
 * Использование:
 *   BASE_URL=https://skaititaji.onrender.com node a11y.mjs
 *   (по умолчанию http://127.0.0.1:8000)
 *
 * Проходит по списку публичных и авторизованных страниц (демо-вход в один клик),
 * прогоняет axe-core и печатает отчёт. Завершается с кодом 1, если есть
 * нарушения serious/critical — это «ворота качества» для CI.
 */
import { chromium } from 'playwright';
import fs from 'node:fs';

const BASE = process.env.BASE_URL || 'http://127.0.0.1:8000';
const AXE = 'https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js';
const TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];

// Публичные + сценарии авторизованного демо-входа
const PAGES = [
  { url: '/', name: 'landing' },
  { url: '/login', name: 'login' },
  { url: '/demo', name: 'demo' },
  { url: '/palidziba', name: 'help-index' },
  { url: '/palidziba/iedzivotajs', name: 'help-resident' },
  { url: '/palidziba/apsaimniekotajs', name: 'help-manager' },
  { url: '/palidziba/administrators', name: 'help-admin' },
  { url: '/privatums', name: 'privacy' },
  { url: '/pieejamiba', name: 'accessibility' },
  { url: '/atbilstiba', name: 'compliance' },
  { url: '/koplietosana', name: 'share-qr' },
  { url: '/this-page-does-not-exist', name: '404' },
  { url: '/registreties', name: 'register' },
  { url: '/dzivoklis', name: 'resident-dashboard', role: 'resident' },
  { url: '/dzivoklis/vesture', name: 'resident-history', role: 'resident' },
  { url: '/dzivoklis/druka', name: 'resident-print', role: 'resident' },
  { url: '/parvalde', name: 'manager-dashboard', role: 'manager' },
  { url: '/parvalde/objekti', name: 'mgr-buildings', role: 'manager' },
  { url: '/admin', name: 'admin-dashboard', role: 'admin' },
  { url: '/admin/inbox', name: 'admin-console', role: 'admin' },
];

async function signInDemo(page, role) {
  await page.context().clearCookies();
  await page.goto(`${BASE}/login?demo=${role}`, { waitUntil: 'networkidle' });
  await page.locator('form[action="/login"] button[type="submit"]').click();
  await page.waitForURL((url) => url.pathname !== '/login');
}

async function auditCurrentPage(page) {
  await page.addScriptTag({ url: AXE });
  return page.evaluate(async (tags) => {
    const r = await window.axe.run(document, { runOnly: tags });
    return r.violations.map((v) => ({
      id: v.id, impact: v.impact, count: v.nodes.length, help: v.help,
    }));
  }, TAGS);
}

async function launch() {
  // На некоторых окружениях бандл-Chromium несовместим — фолбэк на системный Chrome.
  try {
    return await chromium.launch();
  } catch (e) {
    console.warn('Бандл-Chromium не запустился, пробую системный Chrome:', e.message);
    return await chromium.launch({ channel: 'chrome' });
  }
}

async function run() {
  const browser = await launch();
  const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await context.newPage();

  let totalSerious = 0;
  const report = [];
  let activeRole = null;

  for (const p of PAGES) {
    if (p.role && p.role !== activeRole) {
      await signInDemo(page, p.role);
      activeRole = p.role;
    }
    await page.goto(BASE + p.url, { waitUntil: 'networkidle' });
    const res = await auditCurrentPage(page);

    const serious = res.filter((v) => v.impact === 'serious' || v.impact === 'critical');
    totalSerious += serious.reduce((s, v) => s + v.count, 0);
    report.push({ page: p.name, url: p.url, violations: res });

    const mark = serious.length === 0 ? '✓' : '✗';
    console.log(`${mark} ${p.name.padEnd(20)} ${p.url}`);
    for (const v of res) {
      console.log(`    [${v.impact}] ${v.id} × ${v.count} — ${v.help}`);
    }

    if (p.name === 'admin-console') {
      const threadHref = await page.locator('a[href^="/admin/inbox/"]').first()
        .getAttribute('href').catch(() => null);
      if (threadHref) {
        await page.goto(BASE + threadHref, { waitUntil: 'networkidle' });
        const threadViolations = await auditCurrentPage(page);
        const threadSerious = threadViolations.filter(
          (v) => v.impact === 'serious' || v.impact === 'critical',
        );
        totalSerious += threadSerious.reduce((s, v) => s + v.count, 0);
        report.push({
          page: 'admin-console-thread',
          url: threadHref,
          violations: threadViolations,
        });
        const threadMark = threadSerious.length === 0 ? '✓' : '✗';
        console.log(`${threadMark} ${'admin-console-thread'.padEnd(20)} ${threadHref}`);
        for (const v of threadViolations) {
          console.log(`    [${v.impact}] ${v.id} × ${v.count} — ${v.help}`);
        }
      }
    }
  }

  // мобильная проверка: нет горизонтального скролла на 360px
  await page.setViewportSize({ width: 360, height: 780 });
  let overflow = 0;
  for (const p of PAGES.slice(0, 9)) {
    await page.goto(BASE + p.url, { waitUntil: 'networkidle' });
    const o = await page.evaluate(() =>
      document.documentElement.scrollWidth > document.documentElement.clientWidth + 1);
    if (o) { overflow++; console.log(`✗ MOBILE overflow: ${p.url}`); }
  }

  fs.writeFileSync('a11y-report.json', JSON.stringify(report, null, 2));
  await browser.close();

  console.log('\n─────────────────────────────');
  console.log(`Serious/critical нарушений: ${totalSerious}`);
  console.log(`Мобильный горизонтальный скролл: ${overflow} страниц`);
  console.log('Отчёт: a11y-report.json');

  if (totalSerious > 0 || overflow > 0) {
    console.error('\n❌ Ворота качества НЕ пройдены.');
    process.exit(1);
  }
  console.log('\n✅ Ворота качества пройдены (WCAG 2.2 AA, mobile).');
}

run().catch((e) => { console.error(e); process.exit(1); });
