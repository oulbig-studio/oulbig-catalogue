// usage: node render.js <scenes.json> <dossier images A/B/C> <voix.mp3> <sortie.mp4> [fps]
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const fs = require('fs'); const path = require('path');
(async () => {
  const [scenesF, imgDir, voix, out, fpsArg] = process.argv.slice(2); const FPS = +(fpsArg || 25);
  const data = JSON.parse(fs.readFileSync(scenesF, 'utf8')); const total = data.duree + 4;
  const imgs = {}; for (const c of ['A', 'B', 'C']) imgs[c] = 'file://' + path.resolve(imgDir, c + '.png');
  const browser = await chromium.launch(); const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto('file://' + path.resolve(__dirname, 'anim.html')); await page.evaluate(([d, i]) => setup(d, i), [data, imgs]);
  await page.evaluate(() => document.fonts.ready);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-i', voix,
    '-filter_complex', `[1:a]apad=pad_dur=4,afade=t=out:st=${data.duree + 2.5}:d=1.5[a]`, '-map', '0:v', '-map', '[a]',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  let closed = false, blank = null; ff.on('close', () => { closed = true; });
  const N = Math.round(total * FPS);
  for (let f = 0; f < N && !closed; f++) {
    const t = f / FPS;
    // les plans avatar seront remplacés par les rendus HeyGen : image noire réutilisée (rendu beaucoup plus rapide)
    const isAv = t > 3.7 && data.scenes.some(s => s.type === 'avatar' && t >= s.start + 0.35 && t < s.end - 0.35);
    let buf;
    if (isAv && blank) buf = blank;
    else { await page.evaluate(tt => render(tt), t); buf = await page.screenshot({ type: 'jpeg', quality: 88 }); }
    if (isAv && !blank) { await page.evaluate(() => { document.body.innerHTML = ''; document.body.style.background = '#000'; }); blank = await page.screenshot({ type: 'jpeg', quality: 50 });
      await page.goto('file://' + path.resolve(__dirname, 'anim.html')); await page.evaluate(([d, i]) => setup(d, i), [data, imgs]); await page.evaluate(() => document.fonts.ready); buf = blank; }
    if (closed) break;
    if (!ff.stdin.write(buf)) await new Promise(r => { if (closed) return r(); ff.stdin.once('drain', r); ff.once('close', r); const iv = setInterval(() => { if (closed) { clearInterval(iv); r(); } }, 500); });
    if (f % 500 === 0) console.log('image', f, '/', N);
  }
  if (!closed) { ff.stdin.end(); await new Promise(r => ff.on('close', r)); } await browser.close(); console.log('ok', out);
})();
