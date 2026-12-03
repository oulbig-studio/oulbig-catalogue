// Crée deux éditions de chaque PDF, avec une couverture déjà conçue en page 1 :
//   pdf-editions/<slug>-<langue>-cover-canva.pdf      (couverture Canva)
//   pdf-editions/<slug>-<langue>-cover-classique.pdf  (couverture portrait)
// La page de couverture intégrée est remplacée ; le reste du cahier est identique.
// Usage : node workbooks/src/editions.js   (après build.js et covers.js)
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const ROOT = path.join(__dirname, '..');
const OUT = path.join(ROOT, 'pdf-editions');
const TMP = path.join(OUT, '.tmp');
const LANGS = ['fr', 'en', 'es', 'ar', 'darija', 'de'];
const SLUGS = ['one-habit-a-day', 'old-remedies-handbook', 'digital-products-workbook'];
const VARIANTS = [['canva', (s, l) => path.join(ROOT, 'covers-canva', `${s}-${l}-canva.png`)],
  ['classique', (s, l) => path.join(ROOT, 'covers', `${s}-${l}-portrait.png`)]];

(async () => {
  fs.mkdirSync(TMP, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const s of SLUGS) for (const l of LANGS) for (const [v, img] of VARIANTS) {
    const html = path.join(TMP, 'c.html');
    // Image plein cadre A4 (object-fit: cover, ratios quasi identiques à A4)
    fs.writeFileSync(html, `<!DOCTYPE html><html><head><style>@page{size:A4;margin:0}html,body{margin:0}
      img{display:block;width:210mm;height:297mm;object-fit:cover}</style></head><body><img src="file://${img(s, l)}"></body></html>`);
    await page.goto('file://' + html);
    await page.waitForLoadState('load');
    const coverPdf = path.join(TMP, 'cover.pdf');
    await page.pdf({ path: coverPdf, format: 'A4', printBackground: true, preferCSSPageSize: true });
    const out = path.join(OUT, `${s}-${l}-cover-${v}.pdf`);
    execFileSync('python3', ['-I', '-c', `
import sys
from pypdf import PdfReader, PdfWriter
cover, book, out = sys.argv[1:4]
w = PdfWriter()
w.add_page(PdfReader(cover).pages[0])
for p in PdfReader(book).pages[1:]: w.add_page(p)
w.compress_identical_objects()
with open(out, 'wb') as f: w.write(f)`, coverPdf, path.join(ROOT, 'pdf', `${s}-${l}.pdf`), out]);
    console.log('✓', path.basename(out));
  }
  await browser.close();
  fs.rmSync(TMP, { recursive: true, force: true });
})();
