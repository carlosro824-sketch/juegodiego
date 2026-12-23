// node tiempos.js : mide voz/*.wav y escribe voz/tiempos.js (duración y tiempo de cada palabra), que lee score.js
const fs = require('fs'), path = require('path');
const { SR } = require('./engine/audio/dsp');
const Voice = require('./engine/audio/voice');
const guion = require('./guion');
const vocales = (w) => (w.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').match(/[aeo]|[iuy]+(?![aeo])/g) || []).length || 1;
const num = { 26: 4, 1314: 6, 1863: 10, 1872: 10, 1904: 6, 1930: 6 };
const peso = (w) => num[w.replace(/\D/g, '')] || vocales(w);
const out = guion.map((g) => {
  const x = Voice.decode(path.join(__dirname, 'voz', g.id + '.wav'));
  const hop = SR / 100, n = Math.floor(x.length / hop), e = [];
  for (let i = 0; i < n; i++) { let s = 0; for (let j = 0; j < hop; j++) s += x[i * hop + j] ** 2; e.push(Math.sqrt(s / hop)); }
  const pk = Math.max(...e), sil = []; let a = -1, ini = e.findIndex((v) => v > pk * 0.03), fin = n;
  while (e[fin - 1] < pk * 0.03) fin--;
  for (let i = ini; i < fin; i++) { const q = e[i] < pk * 0.03; if (q && a < 0) a = i; if (!q && a >= 0) { if (i - a >= 6) sil.push([a, i]); a = -1; } }
  // frases separadas por puntuación: cada corte va al silencio real más cercano
  const ws = g.di.split(' '), frases = [[]];
  ws.forEach((w, i) => { frases[frases.length - 1].push(w); if (/[,.:;?!]$/.test(w) && i < ws.length - 1) frases.push([]); });
  const tot = ws.reduce((s, w) => s + peso(w), 0), cortes = [[ini, ini]];
  let acc = 0;
  for (const f of frases.slice(0, -1)) {
    acc += f.reduce((s, w) => s + peso(w), 0);
    const esp = ini + (fin - ini) * acc / tot, prev = cortes[cortes.length - 1][1];
    const c = sil.filter((s) => s[0] > prev + 10 && Math.abs((s[0] + s[1]) / 2 - esp) < 110).sort((p, q) => (q[1] - q[0] - Math.abs((q[0] + q[1]) / 2 - esp) * 0.4) - (p[1] - p[0] - Math.abs((p[0] + p[1]) / 2 - esp) * 0.4))[0];
    cortes.push(c || [Math.round(esp), Math.round(esp)]);
  }
  cortes.push([fin, fin]);
  const words = frases.flatMap((f, i) => {
    const s0 = cortes[i][1], s1 = cortes[i + 1][0];
    return Voice.fit(x.slice(s0 * hop, s1 * hop), f, f.map(peso)).map((w) => ({ w: (g.sub && g.sub[w.w]) || w.w, t: +(s0 / 100 + w.t).toFixed(2), end: +(s0 / 100 + w.end).toFixed(2) }));
  });
  console.log(g.id.padEnd(9), (n / 100).toFixed(2) + 's', frases.map((f, i) => f[0] + '@' + (cortes[i][1] / 100)).join(' '));
  return { id: g.id, dur: n / 100, words };
});
fs.writeFileSync(path.join(__dirname, 'voz', 'tiempos.js'), `(function () { const V = ${JSON.stringify(out)}; if (typeof module !== 'undefined') module.exports = V; else globalThis.VOZ = V; })();\n`);
