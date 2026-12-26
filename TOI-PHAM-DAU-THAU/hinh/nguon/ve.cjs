// Ve lai toan bo hinh: node hinh/nguon/ve.cjs   (can Playwright va Chromium)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = __dirname, out = path.join(dir, '..');
  const chon = process.argv.slice(2);
  const ds = fs.readdirSync(dir).filter(f => /^h\d\d-.*\.html$/.test(f) && (!chon.length || chon.some(c => f.startsWith(c))));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 760, height: 900 }, deviceScaleFactor: 3 });
  for (const f of ds) {
    await p.goto('file://' + path.join(dir, f));
    const tran = await p.evaluate(() => {
      const w = document.documentElement.clientWidth, xau = [];
      document.querySelectorAll('body *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && (r.right > w + 1 || r.left < -1)) xau.push(e.tagName + ':' + (e.textContent || '').trim().slice(0, 30)); });
      return xau.slice(0, 3);
    });
    const el = await p.$('body');
    await el.screenshot({ path: path.join(out, f.replace('.html', '.png')) });
    console.log(f, tran.length ? 'TRAN: ' + tran.join(' | ') : 'ok');
  }
  await b.close();
})();
