// Linha de respiro: nenhum texto, caixinha ou selo pode encostar na borda do quadro. Mede cada elemento quadro a quadro
// (inclui o "pulo" da animação de entrada). Uso: node conferir_bordas.cjs <projeto>/index.html [lado=90] [topo=180] [base=300]
// Sai com código 1 se algo passar da linha. Fundos, fotos e vídeos em tela cheia não contam.
const path = require("path"), fs = require("fs");
const raiz = path.join(process.env.LOCALAPPDATA || "", "npm-cache", "_npx");
const achar = () => { try { return require("puppeteer-core"); } catch (e) { for (const d of fs.readdirSync(raiz)) { const p = path.join(raiz, d, "node_modules", "puppeteer-core"); if (fs.existsSync(p)) return require(p); } throw e; } };
const [arq, lado = 90, topo = 180, base = 300] = process.argv.slice(2);
(async () => {
  const b = await achar().launch({ executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: "new", args: ["--allow-file-access-from-files"] });
  const p = await b.newPage();
  await p.goto("file:///" + path.resolve(arq).replace(/\\/g, "/"), { waitUntil: "load", timeout: 45000 });
  const r = await p.evaluate(async (lado, topo, base) => {
    await document.fonts.ready;
    const root = document.querySelector("[data-composition-id]"), L = +root.dataset.width, A = +root.dataset.height, D = +root.dataset.duration;
    const tl = Object.values(window.__timelines)[0], R0 = root.getBoundingClientRect();
    const els = [...root.querySelectorAll("*")].filter(e => !/^(VIDEO|AUDIO|IMG|SCRIPT|STYLE|SOURCE|BR)$/.test(e.tagName)).filter(e => {
      if (e.closest('[data-livre]')) return false;   // toque sobre um print, por exemplo
      const c = getComputedStyle(e), txt = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      return txt || (c.backgroundColor !== "rgba(0, 0, 0, 0)") || c.backgroundImage !== "none"; });
    const vis = e => { let o = 1; for (let x = e; x && x !== root; x = x.parentElement) { const c = getComputedStyle(x); if (c.display === "none" || c.visibility === "hidden") return 0; o *= +c.opacity; } return o; };
    const pior = new Map(); let menor = 1e9;
    for (let t = 0; t < D; t += 1 / 30) {
      tl.time(t, true);
      for (const e of els) {
        const q = e.getBoundingClientRect(); if (!q.width || (q.width >= L * 0.98 && q.height >= A * 0.5) || vis(e) < 0.05) continue;
        const f = [q.left - R0.left, R0.left + L - q.right, q.top - R0.top, R0.top + A - q.bottom].map(Math.round);
        menor = Math.min(menor, f[0], f[1]);
        const falta = Math.max(lado - f[0], lado - f[1], topo - f[2], base - f[3]);
        if (falta > 0 && (!pior.has(e) || pior.get(e).falta < falta)) pior.set(e, { falta, t: +t.toFixed(2), folga: f, txt: e.textContent.trim().slice(0, 40), id: e.id || (e.parentElement && e.parentElement.id) || e.className });
      }
    }
    return { menor, erros: [...pior.values()] };
  }, +lado, +topo, +base);
  await b.close();
  for (const e of r.erros) console.log(`FORA ${e.t}s  #${e.id} "${e.txt}"  esq ${e.folga[0]} dir ${e.folga[1]} topo ${e.folga[2]} base ${e.folga[3]}`);
  console.log(r.erros.length ? `${r.erros.length} elemento(s) passando da linha de respiro` : `bordas ok: menor respiro lateral ${r.menor}px (mínimo ${lado})`);
  process.exit(r.erros.length ? 1 : 0);
})();
