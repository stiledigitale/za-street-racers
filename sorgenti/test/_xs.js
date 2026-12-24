const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' }); const pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
pg.on('pageerror', e => console.log('ERR', e.message));
await pg.goto('file://' + process.cwd() + '/dist/index.html?natale=1'); await pg.waitForTimeout(2500);
const url = await pg.evaluate(async () => { const big = document.createElement('canvas'); big.width = 1280; big.height = 1440; const bc = big.getContext('2d');
  const sh = [['citta', 392, 402], ['garda', 300, 804]];
  for (let k = 0; k < 2; k++) { const [env, cx, d] = sh[k]; RENDER.setScene(env, 'giorno'); const c = document.createElement('canvas'); c.width = 1280; c.height = 720; const ctx = c.getContext('2d');
    const st = { crowd: { a: 0.3, b: 0.3, t: 3.3 }, camX: cx, phase: 'race', racers: [], player: null, dist: d, hud: false };
    RENDER.frame(ctx, Object.assign({}, st, { phase: 'stage' })); await new Promise(r => setTimeout(r, 600)); RENDER.frame(ctx, st); bc.drawImage(c, 0, k * 720); }
  return big.toDataURL(); });
fs.writeFileSync('/tmp/xs.png', Buffer.from(url.split(',')[1], 'base64')); await b.close(); })();
