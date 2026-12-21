// Captura o print real da página de avaliações (largura de celular): lista inteira a 3x e o topo (nota 4,9) a 7x para aguentar o zoom.
// Uso: node capturar_print.cjs
const pp = require("C:/Users/pes1m/AppData/Local/npm-cache/_npx/110f701c48e68d66/node_modules/puppeteer-core");
(async () => {
  const b = await pp.launch({ executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: "new" });
  const p = await b.newPage();
  for (const [dpr, nome, clip] of [[3, "print_full.png", null], [7, "print_topo.png", { x: 0, y: 0, width: 390, height: 190 }]]) {
    await p.setViewport({ width: 390, height: 2300, deviceScaleFactor: dpr, isMobile: true, hasTouch: true });
    await p.goto("https://app.cardapioweb.com/santo_burgerr_#avaliacoes", { waitUntil: "networkidle2", timeout: 60000 });
    await p.reload({ waitUntil: "networkidle2" });
    await new Promise(r => setTimeout(r, 3000));
    await p.evaluate(() => [...document.querySelectorAll("button")].find(x => x.innerText.trim() === "Comentários")?.click());
    await new Promise(r => setTimeout(r, 2500));
    await p.screenshot(clip ? { path: "assets/img/" + nome, clip } : { path: "assets/img/" + nome });
  }
  console.log(await p.evaluate(() => [...document.images].filter(i => /logo/i.test(i.alt)).map(i => [i.src, i.naturalWidth])));
  await b.close();
})();
