import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { chromium, devices } from 'playwright';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PORT = 8765;
const LOG = path.join(__dirname, 'debug-26d814.log');

function serve(req, res) {
  const url = req.url === '/' ? '/order.html' : req.url.split('?')[0];
  const file = path.join(__dirname, decodeURIComponent(url));
  if (!file.startsWith(__dirname) || !fs.existsSync(file)) {
    res.writeHead(404); res.end('not found'); return;
  }
  const ext = path.extname(file);
  const types = { '.html': 'text/html', '.js': 'application/javascript', '.css': 'text/css' };
  res.writeHead(200, { 'Content-Type': types[ext] || 'text/plain' });
  res.end(fs.readFileSync(file));
}

const server = http.createServer(serve);
await new Promise(r => server.listen(PORT, r));

const pixel5 = devices['Pixel 5'];
const browser = await chromium.launch({ channel: 'msedge', headless: true });
const viewports = [
  { name: 'pixel5', width: 393, height: 851 },
  { name: 'small-android', width: 360, height: 640 }
];

const cases = [
  { file: 'order.html', overlayId: 'feedbackOverlay' },
  { file: 'order.html', overlayId: 'importPopup' },
  { file: 'order.html', overlayId: 'confirmOverlay' },
  { file: 'order.html', overlayId: 'successOverlay' },
  { file: 'retailer.html', overlayId: 'rescheduleModal' },
  { file: 'retailer.html', overlayId: 'insightPopup' },
  { file: 'retailer.html', overlayId: 'optOverlay' },
  { file: 'route.html', overlayId: 'rescheduleSheet' },
];

const results = [];
for (const vp of viewports) {
  const ctx = await browser.newContext({ ...pixel5, viewport: { width: vp.width, height: vp.height } });
  const pg = await ctx.newPage();
  for (const c of cases) {
    await pg.goto(`http://127.0.0.1:${PORT}/${c.file}`, { waitUntil: 'networkidle' });
    await pg.waitForTimeout(300);
    await pg.evaluate((id) => document.getElementById(id)?.classList.add('open'), c.overlayId);
    await pg.waitForTimeout(400);
    const m = await pg.evaluate((id) => {
      const overlay = document.getElementById(id);
      if (!overlay) return { error: 'overlay missing', id };
      const sheet = overlay.querySelector('.popup-sheet,.confirm-sheet,.success-sheet,.fb-sheet,.modal-sheet,.opt-sheet,.reschedule-sheet');
      if (!sheet) return { error: 'sheet missing', id };
      const vh = window.innerHeight;
      const sr = sheet.getBoundingClientRect();
      const cta = sheet.querySelector('.fb-done-btn,.confirm-done-btn,.add-all-btn,.rsc-confirm-btn,.modal-confirm-btn,.sf-start');
      const cr = cta ? cta.getBoundingClientRect() : null;
      const ss = getComputedStyle(sheet);
      const scroll = sheet.querySelector('.popup-body,.fb-content,.success-scroll,.opt-scroll,.modal-content,.rsc-content');
      const footer = sheet.querySelector('.popup-footer,.fb-footer,.success-footer,.modal-footer,.rsc-footer');
      return {
        page: location.pathname,
        overlayId: id,
        sheetClass: sheet.className,
        innerHeight: vh,
        sheetHeight: Math.round(sr.height),
        sheetOverflowY: ss.overflowY,
        sheetMaxHeight: ss.maxHeight,
        sheetHeightStyle: ss.height,
        hasScrollArea: !!scroll,
        scrollMinHeight: scroll ? getComputedStyle(scroll).minHeight : null,
        ctaBelowFold: cr ? cr.bottom > vh : null,
        ctaTop: cr ? Math.round(cr.top) : null,
        ctaBottom: cr ? Math.round(cr.bottom) : null,
        sheetExceedsViewport: sr.height > vh,
        ctaInFooter: footer && cta ? footer.contains(cta) : false
      };
    }, c.overlayId);
    results.push({ viewport: vp.name, ...m });
    await pg.evaluate((id) => document.getElementById(id)?.classList.remove('open'), c.overlayId);
  }
  await ctx.close();
}

await browser.close();
server.close();

fs.writeFileSync(LOG, results.map(r => JSON.stringify({
  sessionId: '26d814',
  runId: 'automated-pre-fix',
  hypothesisId: 'AUTO',
  location: 'test-popup-layout.mjs',
  message: 'automated popup layout measurement',
  data: r,
  timestamp: Date.now()
})).join('\n') + '\n');

console.log(JSON.stringify(results, null, 2));
