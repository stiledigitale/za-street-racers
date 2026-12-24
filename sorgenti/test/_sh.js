const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
for (const [w, h, mob, n] of [[1280, 720, false, 'h'], [390, 844, true, 'v']]) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, isMobile: mob, hasTouch: mob }); const pg = await ctx.newPage(); pg.on('pageerror', e => console.log('ERR', e.message));
  await pg.goto('file://' + process.cwd() + '/dist/index.html?natale=1&splash=1'); await pg.waitForTimeout(3000); await pg.screenshot({ path: '/tmp/sp_' + n + '.png' });
  await pg.click('#splash'); await pg.waitForTimeout(600);
  if (!mob) { await pg.click('[data-act=shareGame]'); await pg.waitForTimeout(400); await pg.screenshot({ path: '/tmp/sg_h.png' }); }
  await ctx.close(); }
await b.close(); })();
