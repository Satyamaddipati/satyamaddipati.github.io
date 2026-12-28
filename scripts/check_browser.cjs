/* Real-browser checks. Serve the site first, then run:
     python3 -m http.server 8000 --bind 127.0.0.1 &
     PLAYWRIGHT_MODULE=/path/to/node_modules/playwright node scripts/check_browser.cjs
   Options: SITE_URL (default http://127.0.0.1:8000), SHOTS=<dir> to save screenshots. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');

const base = process.env.SITE_URL || 'http://127.0.0.1:8000';
const shots = process.env.SHOTS;
const routes = ['/', '/projects/', '/research/', '/about/', '/resume/', '/blog/', '/404.html',
  '/projects/production-ai/', '/projects/course-qa-rag/', '/projects/reason-guessr/',
  '/projects/privacy-labels/', '/projects/buzzer/', '/projects/ai-life-logger/'];
const widths = [320, 375, 390, 720, 721, 768, 1024, 1440];
const failures = [];
const check = (ok, message) => { if (!ok) failures.push(message); };

(async () => {
  const browser = await chromium.launch();
  if (shots) fs.mkdirSync(shots, { recursive: true });

  // 1. Every route at every width: assets load, no console errors, no overflow.
  for (const width of widths) {
    const context = await browser.newContext({ viewport: { width, height: 900 } });
    const page = await context.newPage();
    const problems = [];
    page.on('console', m => { if (m.type() === 'error') problems.push('console: ' + m.text()); });
    page.on('pageerror', e => problems.push('pageerror: ' + e.message));
    page.on('requestfailed', r => problems.push('failed: ' + r.url()));
    page.on('response', r => { if (r.status() >= 400) problems.push(r.status() + ': ' + r.url()); });
    for (const route of routes) {
      problems.length = 0;
      await page.goto(base + route, { waitUntil: 'load' });
      await page.evaluate(async () => {
        document.querySelectorAll('img[loading=lazy]').forEach(i => { i.loading = 'eager'; });
        await Promise.all([...document.images].map(i => i.complete ? null : new Promise(r => { i.onload = i.onerror = r; })));
      });
      const report = await page.evaluate(() => {
        const doc = document.documentElement;
        const wide = [...document.querySelectorAll('body *')].filter(el => {
          if (el.closest('.table-wrap')) return false;
          const r = el.getBoundingClientRect();
          return r.width > 0 && r.right > doc.clientWidth + 1;
        }).slice(0, 3).map(el => el.tagName + '.' + el.className);
        return {
          overflow: doc.scrollWidth - doc.clientWidth,
          wide,
          broken: [...document.images].filter(i => !i.naturalWidth).map(i => i.src),
          noAlt: [...document.images].filter(i => !i.hasAttribute('alt')).length,
          smallText: [...document.querySelectorAll('main p, main li, main dd, main td')]
            .filter(el => parseFloat(getComputedStyle(el).fontSize) < 12).length,
        };
      });
      const where = `${route} @${width}`;
      check(problems.length === 0, `${where}: ${problems.join('; ')}`);
      check(report.overflow <= 0, `${where}: horizontal overflow ${report.overflow}px ${report.wide.join(', ')}`);
      check(report.broken.length === 0, `${where}: broken images ${report.broken.join(', ')}`);
      check(report.noAlt === 0, `${where}: images without alt`);
      check(report.smallText === 0, `${where}: ${report.smallText} text blocks under 12px`);
      if (shots) {
        const name = (route === '/' ? 'home' : route.replace(/\W+/g, '-').replace(/^-|-$/g, '')) + `-${width}.png`;
        await page.screenshot({ path: path.join(shots, name), fullPage: true });
      }
    }
    await context.close();
  }

  // 2. Mobile menu: opens, closes on Escape with focus restored, closes after navigation.
  {
    const context = await browser.newContext({ viewport: { width: 375, height: 800 } });
    const page = await context.newPage();
    await page.goto(base + '/');
    const toggle = page.locator('.menu-toggle');
    const nav = page.locator('#main-nav');
    check(await toggle.isVisible(), 'mobile: menu button not visible');
    check(!(await nav.isVisible()), 'mobile: nav should start collapsed');
    await toggle.click();
    check(await nav.isVisible(), 'mobile: nav did not open');
    check(await toggle.getAttribute('aria-expanded') === 'true', 'mobile: aria-expanded not true');
    const targets = await nav.locator('a').evaluateAll(links => links.map(a => a.getBoundingClientRect().height));
    check(targets.every(h => h >= 44), `mobile: nav tap targets under 44px (${targets.join(', ')})`);
    await page.keyboard.press('Escape');
    check(!(await nav.isVisible()), 'mobile: Escape did not close nav');
    check(await page.evaluate(() => document.activeElement.classList.contains('menu-toggle')), 'mobile: focus not restored to toggle');
    await toggle.click();
    await nav.getByRole('link', { name: 'Contact' }).click();
    check(!(await nav.isVisible()), 'mobile: nav stayed open after in-page link');
    check(await page.evaluate(() => document.activeElement.id === 'contact'), 'mobile: focus did not move to #contact');
    await toggle.click();
    await nav.getByRole('link', { name: 'Experience' }).click();
    check(await page.evaluate(() => document.activeElement.id === 'experience'), 'mobile: Experience section did not receive focus');
    await toggle.click();
    await nav.getByRole('link', { name: 'Research' }).click();
    await page.waitForURL('**/research/');
    check(await page.locator('#main-nav a[aria-current="page"]').textContent() === 'Research', 'nav: current page not marked');
    await context.close();
  }

  // 3. Keyboard: skip link is first, focus is visible, primary links are reachable.
  {
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    const page = await context.newPage();
    await page.goto(base + '/');
    await page.keyboard.press('Tab');
    const first = await page.evaluate(() => {
      const el = document.activeElement, r = el.getBoundingClientRect();
      return { cls: el.className, top: r.top };
    });
    check(first.cls === 'skip-link' && first.top >= 0, 'keyboard: skip link is not first or not visible on focus');
    const seen = [];
    for (let i = 0; i < 14; i++) {
      await page.keyboard.press('Tab');
      seen.push(await page.evaluate(() => {
        const el = document.activeElement, s = getComputedStyle(el);
        return { text: el.textContent.trim().slice(0, 30), outline: s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) >= 2 };
      }));
    }
    check(seen.every(s => s.outline), 'keyboard: an element lacks a visible focus outline: ' + JSON.stringify(seen.filter(s => !s.outline)));
    for (const label of ['Projects', 'Research', 'Experience', 'About', 'Resume', 'Contact', 'GitHub', 'LinkedIn']) {
      check(seen.some(s => s.text.startsWith(label)), `keyboard: "${label}" not reachable in the first tab stops`);
    }
    await page.keyboard.press('Shift+Tab');
    await context.close();
  }

  // 4. The one résumé PDF is served as a PDF from every page's nav, and every internal link resolves.
  {
    const context = await browser.newContext();
    const res = await context.request.get(base + '/resume/resume.pdf');
    check(res.status() === 200 && (await res.body()).subarray(0, 5).toString() === '%PDF-', '/resume/resume.pdf: not a PDF');
    const page = await context.newPage();
    const pdfLinks = new Set();
    for (const route of routes) {
      await page.goto(base + route);
      check(await page.locator('#main-nav a[href="/resume/resume.pdf"][download]').count() === 1, `${route}: nav Resume link missing`);
      (await page.locator('a[href$=".pdf"]').evaluateAll(as => as.map(a => a.pathname))).forEach(p => pdfLinks.add(p));
    }
    check(pdfLinks.size === 1, 'more than one résumé PDF linked: ' + [...pdfLinks].join(', '));
    const internal = new Set();
    for (const route of routes) {
      await page.goto(base + route);
      (await page.locator('a[href]').evaluateAll(as => as.map(a => a.href))).forEach(h => {
        if (h.startsWith(location_origin(base))) internal.add(h.split('#')[0]);
      });
    }
    for (const url of internal) {
      const res = await context.request.get(url);
      check(res.status() === 200, `link ${url} returned ${res.status()}`);
    }
    console.log(`Internal links checked: ${internal.size}`);
    await context.close();
  }

  // 5. Reduced motion and no-JavaScript fallbacks.
  {
    const reduced = await browser.newContext({ reducedMotion: 'reduce' });
    const page = await reduced.newPage();
    await page.goto(base + '/');
    const motion = await page.evaluate(() => ({
      scroll: getComputedStyle(document.documentElement).scrollBehavior,
      transition: getComputedStyle(document.querySelector('.button')).transitionDuration,
    }));
    check(motion.scroll === 'auto' && parseFloat(motion.transition) === 0, 'reduced motion not honored: ' + JSON.stringify(motion));
    await reduced.close();

    const plain = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 375, height: 800 } });
    const noJs = await plain.newPage();
    await noJs.goto(base + '/');
    check(await noJs.locator('#main-nav').isVisible(), 'no-JS: navigation hidden');
    check(!(await noJs.locator('.menu-toggle').isVisible()), 'no-JS: inert menu button visible');
    check(!(await noJs.locator('#theme-toggle').isVisible()), 'no-JS: inert theme button visible');
    check(await noJs.locator('.prints a[href$=".jpg"]').count() === 3, 'no-JS: missing original photos');
    check(await noJs.locator('#work .card').count() === 4, 'no-JS: homepage should show 4 project cards');
    const overflow = await noJs.locator('html').evaluate(d => d.scrollWidth - d.clientWidth);
    check(overflow <= 0, `no-JS: horizontal overflow ${overflow}px`);
    const fork = 'https://github.com/Satyamaddipati/deep-search-agents';
    check(await noJs.locator(`#research a[href="${fork}"]`).count() === 1, 'no-JS: research code link missing');
    check((await noJs.locator('#research').textContent()).includes('Dheeraj Dhillon'), 'no-JS: co-author credit missing');
    await noJs.goto(base + '/research/');
    check(await noJs.locator(`main a[href="${fork}"]`).isVisible(), 'no-JS: research code missing');
    await plain.close();
  }

  // 6. Local theme preference persists, and the photo gallery works from the keyboard.
  {
    const context = await browser.newContext({ colorScheme: 'dark', viewport: { width: 375, height: 810 } });
    const page = await context.newPage();
    await page.goto(base + '/');
    const theme = () => page.locator('html').getAttribute('data-theme');
    check(await theme() === 'dark', 'theme: did not follow system');
    await page.getByRole('button', { name: 'Switch to light mode' }).click();
    await page.reload();
    check(await theme() === 'light', 'theme: choice lost after reload');
    const photos = page.locator('.prints a');
    const viewer = page.locator('#photo-viewer');
    const currentPhoto = async index => {
      const link = photos.nth(index);
      const frame = viewer.locator('img');
      await frame.evaluate(img => img.decode());
      check(await frame.getAttribute('src') === await link.evaluate(a => a.href), 'gallery: wrong full-size image');
      check(await viewer.locator('#photo-name').textContent() === await link.getAttribute('data-caption'),
        'gallery: unexpected caption');
    };
    await photos.first().focus();
    await page.keyboard.press('Enter');
    await currentPhoto(0);
    await page.keyboard.press('ArrowLeft');
    await currentPhoto(2);
    await page.keyboard.press('ArrowRight');
    await currentPhoto(0);
    await viewer.getByRole('button', { name: 'Next photo' }).click();
    await currentPhoto(1);
    await page.keyboard.press('Escape');
    await viewer.waitFor({ state: 'hidden' });
    check(await photos.first().evaluate(el => document.activeElement === el), 'gallery: focus lost on close');
    await page.goto(base + '/research/');
    check(await theme() === 'light', 'theme: choice lost navigating between pages');
    await context.close();
  }

  await browser.close();
  if (failures.length) {
    console.error('FAIL\n' + failures.join('\n'));
    process.exit(1);
  }
  console.log(`PASS: ${routes.length} routes × ${widths.length} widths; menu, keyboard, links, PDFs, reduced motion, no-JS, theme, gallery.`);
})().catch(error => { console.error(error); process.exit(1); });

function location_origin(url) { return new URL(url).origin; }
