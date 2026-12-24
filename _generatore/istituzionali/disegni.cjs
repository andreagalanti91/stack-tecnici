/* Esporta le immagini delle cornici disegnate da cornice.js. Uso: node disegni.cjs (dopo orsi.py, che scrive orsi-cornici/cornice.js).
   Con dei nomi ridisegna solo quelle finiture: node disegni.cjs ulivo mogano */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const D = path.join(__dirname, '../../orsi-cornici'), out = (n, u) => fs.writeFileSync(path.join(D, 'img', n), Buffer.from(u.split(',')[1], 'base64'));
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.setContent('<body></body>'); await p.addScriptTag({ path: path.join(D, 'cornice.js') });
  const foto = n => 'data:image/webp;base64,' + fs.readFileSync(path.join(D, 'img', n)).toString('base64');
  /* bordi per border-image */
  for (const [n, prof, fin] of [['verdeoro', 'cassetta', 'verdeoro'], ['oro', 'classica', 'oro'], ['noce', 'gola', 'noce']])
    out(`cornice-${n}.webp`, await p.evaluate(([a, f]) => { const c = document.createElement('canvas'); Cornice.disegna(c, 2200, 1240, 132, a, f); return c.toDataURL('image/webp', .86); }, [prof, fin]));
  /* angoli: basso a sinistra, su una parete chiara */
  const angolo = (prof, fin, W, H) => p.evaluate(([a, f, W, H]) => {
    const c = document.createElement('canvas'), k = 9, T = Math.round(Cornice.P[a].w * k); Cornice.disegna(c, 2000, 1500, T, a, f);
    const o = document.createElement('canvas'), g = o.getContext('2d'); o.width = W; o.height = H;
    const m = Math.round(W * .1); g.fillStyle = '#dfe5e1'; g.fillRect(0, 0, W, H);
    g.save(); g.shadowColor = 'rgba(10,25,20,.45)'; g.shadowBlur = 40; g.shadowOffsetX = 14; g.shadowOffsetY = 22; g.fillStyle = '#fbfaf6'; g.fillRect(m, -200, 3000, H + 200 - m); g.restore();
    g.fillStyle = '#fbfaf6'; g.fillRect(m, 0, W, H - m);
    g.save(); g.beginPath(); g.rect(m + T, 0, W, H - m - T); g.clip(); g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 26; g.shadowOffsetX = 12; g.fillRect(m, -100, T, H + 200); g.restore();
    g.drawImage(c, m, H - m - 1500); return o.toDataURL('image/webp', .86);
  }, [prof, fin, W, H]);
  const gole = ['ulivo', 'mogano', 'pioppo'], fin = f => angolo(f === 'verdeoro' ? 'cassetta' : gole.includes(f) ? 'gola' : 'classica', f, 1400, 1000);
  const piccola = u => p.evaluate(async u => { const i = new Image(); i.src = u; await i.decode(); const o = document.createElement('canvas'); o.width = 640; o.height = Math.round(640 * i.height / i.width); const g = o.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(i, 0, 0, o.width, o.height); return o.toDataURL('image/webp', .8); }, u);
  const soli = process.argv.slice(2);
  if (soli.length) { for (const f of soli) { const u = await fin(f); out(`f-${f}.webp`, u); out(`f-${f}-m.webp`, await piccola(u)); } return b.close(); }
  const usi = { piatto: 'nero', bisello: 'rovere', gola: 'oro', toro: 'noce', rovescio: 'argento', gradini: 'gesso', cassetta: 'verdeoro', classica: 'oro' };
  for (const k in usi) out(`p-${k}.webp`, await angolo(k, usi[k], 1200, 900));
  for (const f of ['rovere', 'noce', 'nero', 'gesso', 'verde', 'bolo', 'oro', 'argento', 'verdeoro', ...gole]) out(`f-${f}.webp`, await fin(f));
  /* tre cornici per la home */
  out('esempi.webp', await p.evaluate(async (F) => {
    const o = document.createElement('canvas'), g = o.getContext('2d'); o.width = 1800; o.height = 1500;
    for (const [src, prof, fin, x, y, W, H] of [[F[0], 'classica', 'oro', 60, 60, 1010, 760], [F[1], 'bisello', 'rovere', 1130, 200, 600, 720], [F[2], 'cassetta', 'verdeoro', 430, 890, 760, 560]]) {
      const im = new Image(); im.src = src; await im.decode(); const T = Math.round(Cornice.P[prof].w * 1.75), c = document.createElement('canvas'); Cornice.disegna(c, W, H, T, prof, fin);
      g.save(); g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 40; g.shadowOffsetX = 12; g.shadowOffsetY = 26; g.fillStyle = '#f7f5ee'; g.fillRect(x + 2, y + 2, W - 4, H - 4); g.restore();
      const pp = prof === 'bisello' ? 70 : 0, w = W - 2 * T - 2 * pp, h = H - 2 * T - 2 * pp, s = Math.max(w / im.width, h / im.height);
      g.drawImage(im, (im.width - w / s) / 2, (im.height - h / s) / 2, w / s, h / s, x + T + pp, y + T + pp, w, h); g.drawImage(c, x, y);
    }
    return o.toDataURL('image/webp', .88);
  }, [foto('q-parco.webp'), foto('q-blu.webp'), foto('q-natura.webp')]));
  await b.close();
})();
