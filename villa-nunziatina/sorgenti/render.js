const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1123, height: 794 } });
  await p.goto('file://' + path.join(dir, 'proposte.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(dir, 'Villa-Nunziatina-Proposte.pdf'), width: '297mm', height: '210mm', printBackground: true, preferCSSPageSize: true });
  if (process.argv[3]) {
    const n = await p.$$eval('section.page', e => e.length);
    const els = await p.$$('section.page');
    for (let i = 0; i < n; i++) await els[i].screenshot({ path: path.join(dir, `p${i + 1}.png`) });
  }
  await b.close();
})();
