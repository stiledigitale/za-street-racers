const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
for (const [vw, vh, mob] of [[1280, 720, false], [390, 844, true]]) {
  const ctx = await b.newContext({ viewport: { width: vw, height: vh }, isMobile: mob, hasTouch: mob }); const pg = await ctx.newPage();
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + process.cwd() + '/dist/index.html?natale=1'); await pg.waitForTimeout(1500);
  if (mob) await pg.screenshot({ path: '/tmp/xm_pt_menu.png' });
  await pg.evaluate(() => document.querySelector('[data-act=quick]').click());
  let t = 0; for (; t < 1500; t++) { const s = await pg.evaluate(() => { const Z = window.__ZSR, p = Z.G.player; return { ph: Z.G.phase, rpm: p.rpm, g: p.gear, sz: Z.G.sz, st: p.shiftT, f: p.finished }; });
    if (s.ph === 'red') await pg.keyboard.down('Space'); if (s.ph === 'race') { await pg.keyboard.up('Space'); if (s.g < 6 && s.st <= 0 && s.sz && s.rpm >= s.sz.c - 15) await pg.keyboard.press('Space'); }
    if (s.f) break; await pg.waitForTimeout(16); }
  await pg.waitForTimeout(3500); await pg.screenshot({ path: '/tmp/xm_res_' + vw + '.png' });
  console.log(vw + 'x' + vh, 'fine gara', t, 'errori', errs.length, errs.slice(0, 2)); await ctx.close(); }
await b.close(); })();
