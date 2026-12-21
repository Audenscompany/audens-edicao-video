// Print real do Santo Trio no cardápio (tela de celular). Uso: node capturar_trio.cjs
const pp = require("C:/Users/pes1m/AppData/Local/npm-cache/_npx/110f701c48e68d66/node_modules/puppeteer-core");
(async () => {
  const b = await pp.launch({ executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: "new" });
  const p = await b.newPage();
  await p.setViewport({ width: 390, height: 693, deviceScaleFactor: 3, isMobile: true, hasTouch: true });
  await p.goto("https://app.cardapioweb.com/santo_burgerr_", { waitUntil: "networkidle2", timeout: 45000 });
  await new Promise(r => setTimeout(r, 2000));
  await p.screenshot({ path: "assets/img/menu_a.png" });
  const ok = await p.evaluate(() => { const e = [...document.querySelectorAll("body *")].filter(x => !x.children.length && x.textContent.trim() === "Santo Trio"); if (!e.length) return 0; e[0].scrollIntoView({ block: "center" }); return e.length; });
  await new Promise(r => setTimeout(r, 1500));
  await p.screenshot({ path: "assets/img/menu_b.png" });
  await p.evaluate(() => { const e = [...document.querySelectorAll("body *")].filter(x => !x.children.length && x.textContent.trim() === "Santo Trio"); e[0].click(); });
  await new Promise(r => setTimeout(r, 2500));
  await p.screenshot({ path: "assets/img/menu_c.png" });
  console.log(ok); await b.close();
})();
