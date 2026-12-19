// Scroll-Raster für Playwright: mit browser_run_code (oder ähnlich) ausführen.
// Vorher PROJEKT (absoluter Pfad des Projektordners) und URL anpassen.
// Nur lokale Seiten prüfen (http.server), nie Formulare auf Live-Seiten absenden.
async (page) => {
  const PROJEKT = 'PROJEKT';
  const URL = 'http://localhost:8765/';
  if (PROJEKT === 'PROJEKT') throw new Error('PROJEKT-Pfad zuerst anpassen (Kopie im Projekt verwenden)');
  const dir = PROJEKT + '/pruefung/raster/';
  await page.emulateMedia({ reducedMotion: 'reduce' });
  const out = [];
  for (const [name, w, h] of [['handy', 390, 844], ['desktop', 1440, 900]]) {
    await page.setViewportSize({ width: w, height: h });
    await page.goto(URL + '?raster=' + Date.now());
    const H = await page.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < H; y += 400) { await page.evaluate(v => window.scrollTo(0, v), y); await page.waitForTimeout(60); }
    await page.waitForTimeout(500);
    const max = H - h;
    for (let i = 0; i < 6; i++) {
      await page.evaluate(v => window.scrollTo(0, v), Math.round(max * i / 5));
      await page.waitForTimeout(350);
      await page.screenshot({ path: `${dir}${name}-${i + 1}.png` });
    }
    out.push(`${name}: Höhe ${H}px`);
  }
  return out.join(', ');
}
