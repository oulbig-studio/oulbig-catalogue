// usage: node overlay.js <scenes.json> <dossier sortie PNG>  -> ouverture (3,6 s) en PNG transparents, 25 i/s
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => { const [sc, out] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
  const d = JSON.parse(fs.readFileSync(sc, 'utf8')); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.resolve(__dirname, 'anim.html')); await p.evaluate(([x]) => { window.OVERLAY = true; setup(x, {}); }, [d]); await p.evaluate(() => document.fonts.ready);
  for (let f = 0; f < 90; f++) { await p.evaluate(t => render(t), f / 25); await p.screenshot({ path: `${out}/o${String(f).padStart(3, '0')}.png`, omitBackground: true }); }
  await b.close(); console.log('ok'); })();
