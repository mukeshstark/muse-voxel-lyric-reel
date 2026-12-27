// Headless frame capture for voxel-lyric-reel. Called by scripts/render.py.
// Usage: node capture.js <rootDir> <mode:stills|frames> <outDir> <durationSec> [stillTimesCsv]
// Env: PUPPETEER_CORE (path to puppeteer-core), CHROME_BIN (chromium executable)
const puppeteer = require(process.env.PUPPETEER_CORE || 'puppeteer-core');
const http = require('http'); const fs = require('fs'); const path = require('path');
const root = process.argv[2];
const mode = process.argv[3] || 'stills';
const outDir = process.argv[4] || '/tmp/voxel-reel';
const DUR = parseFloat(process.argv[5] || '30');
const stillTimes = (process.argv[6] || '1').split(',').map(Number);
fs.mkdirSync(outDir + '/frames', { recursive: true });
const server = http.createServer((req, res) => {
  const f = path.join(root, req.url === '/' ? 'index.html' : req.url.split('?')[0]);
  fs.readFile(f, (e, data) => { if (e) { res.writeHead(404); res.end(); return; }
    const type = f.endsWith('.js') ? 'text/javascript' : f.endsWith('.ttf') ? 'font/ttf'
      : f.endsWith('.json') ? 'application/json' : 'text/html';
    res.writeHead(200, { 'Content-Type': type }); res.end(data); });
});
(async () => {
  await new Promise(r => server.listen(0, r));
  const port = server.address().port;
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROME_BIN,
    args: ['--no-sandbox','--disable-gpu-sandbox','--use-gl=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1080, height: 1920 });
  page.on('pageerror', e => console.log('PAGEERROR:', e.message));
  await page.goto(`http://127.0.0.1:${port}/`, { waitUntil: 'load' });
  await page.waitForFunction('window.__ready === true', { timeout: 60000 });
  // warm-up renders so textures/fonts settle before capture
  for (const wt of stillTimes) { await page.evaluate(tt => window.renderAt(tt), wt); await new Promise(r=>setTimeout(r,120)); }
  const FPS = 30;
  if (mode === 'stills') {
    for (let i = 0; i < stillTimes.length; i++) {
      const t = stillTimes[i];
      await page.evaluate(tt => { window.renderAt(tt); window.renderAt(tt); }, t);
      await new Promise(r => setTimeout(r, 200));
      await page.screenshot({ path: `${outDir}/still${i + 1}.png` });
      console.log('still', i + 1, 't=' + t.toFixed(2));
    }
  } else {
    const total = Math.floor(DUR * FPS); const t0 = Date.now();
    for (let f = 0; f < total; f++) {
      await page.evaluate(tt => window.renderAt(tt), f / FPS);
      await page.screenshot({ path: `${outDir}/frames/f${String(f).padStart(5,'0')}.jpg`, type: 'jpeg', quality: 92 });
      if (f % 100 === 0) console.log(f, '/', total, ((Date.now()-t0)/1000).toFixed(0) + 's');
    }
    console.log('frames done', total, ((Date.now()-t0)/1000).toFixed(0) + 's');
  }
  await browser.close(); server.close();
})().catch(e => { console.error(e); process.exit(1); });
