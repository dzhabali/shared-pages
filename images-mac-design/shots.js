async (page) => {
  const dir = "/Users/maxdzhabali/Documents/AI database/max_personal wiki/apps/shared-pages/images-mac-design/site/img/", base = "http://127.0.0.1:8977/";
  await page.setViewportSize({ width: 1440, height: 900 });
  const out = [];
  for (const m of ["a", "b", "c"]) {
    await page.goto(base + "mock-" + m + ".html", { waitUntil: "networkidle" });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: dir + "win-" + m + ".jpg", type: "jpeg", quality: 86 });
    await page.locator("#years").screenshot({ path: dir + "y-" + m + ".jpg", type: "jpeg", quality: 86 });
    await page.locator(".day").nth(1).screenshot({ path: dir + "d-" + m + ".jpg", type: "jpeg", quality: 86 });
    out.push([m, await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight, [...document.images].filter(i => !i.naturalWidth).length])]);
  }
  return out;
}
