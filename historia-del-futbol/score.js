// HISTORIA DEL FUTBOL: la línea de tiempo única que leen la música y la animación.
(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const MU = node ? require('./engine/music') : globalThis.MUSIC;
  const VOZ = node ? require('./voz/tiempos') : globalThis.VOZ;
  const { m, makeClock, makeChords } = MU;
  const FPS = 30, FORMAT = '16:9';
  const [W, H] = U.formatSize(FORMAT), SAFE = U.safeArea(W, H);
  const clock = makeClock({ bpm: 132, offset: 0.3 });
  const { T, BEAT, BAR } = clock;

  // cada escena dura los compases que necesita su narración
  const S = {}, bars = {}, vo = [], voz = {};
  let bar = 0;
  VOZ.forEach((v, i) => {
    const pre = i === 0 ? 0.35 : 0.45, post = { intro: 0.5, final: 3.6 }[v.id] ?? 0.5;
    const n = Math.ceil((pre + v.dur + post) / BAR);
    const t0 = i === 0 ? 0 : T(bar);
    bars[v.id] = [bar, bar + n];
    S[v.id] = [t0, T(bar + n)];
    const at = T(bar) + pre;
    const words = v.words.map((w) => ({ w: w.w, t: at + w.t, end: at + w.end }));
    voz[v.id] = { at, end: at + v.dur, words };
    vo.push({ id: v.id, at, end: at + v.dur });
    bar += n;
  });
  const DURATION = T(bar);
  S.final[1] = DURATION;
  // el instante en que se dice una palabra
  const dice = (id, w, k = 0) => { const h = voz[id].words.filter((x) => x.w.toLowerCase().includes(w)); if (!h[k]) throw new Error(`"${w}" no está en ${id}`); return h[k].t; };
  // el pulso (o medio pulso) más cercano a t, para que los golpes caigan en la música
  const q = (t, step = 1) => T(0, Math.round(((t - T(0)) / BEAT) / step) * step);

  // subtítulos: trozos cortos, cortados en la puntuación
  const subtitles = [];
  for (const v of VOZ) {
    const ws = voz[v.id].words; let cur = [];
    const push = () => { if (cur.length) subtitles.push({ t: cur[0].t, end: cur[cur.length - 1].end + 0.35, text: cur.map((w) => w.w).join(' '), words: cur }); cur = []; };
    ws.forEach((w, i) => {
      cur.push(w);
      const quedan = ws.length - 1 - i;
      const sig = ws.slice(i + 1).findIndex((x) => /[,.:;?!]$/.test(x.w)) + 1; // palabras hasta la próxima pausa
      if (/[.?!]$/.test(w.w) || (/[,:;]$/.test(w.w) && cur.length >= 4) || (cur.length >= 6 && sig > 2 && !/^(el|la|los|las|un|una|de|del|en|con|por|y|e|que|lo|se|su|sus|más|tan|entre|hasta)$/i.test(w.w)) || cur.length >= 9) { if (quedan) push(); }
    });
    push();
  }
  for (let i = 0; i + 1 < subtitles.length; i++) subtitles[i].end = Math.min(subtitles[i].end, subtitles[i + 1].t);

  const ids = VOZ.map((v) => v.id);
  const cortes = ids.slice(1).map((id) => S[id][0]);
  const ev = {
    atras: q(dice('intro', 'respuesta')),
    red: q(dice('china', 'red')),
    aro: q(dice('meso', 'cadera') + 0.5),
    decreto: q(dice('medieval', '1314')),
    problema: q(dice('escuelas', 'problema')),
    fundan: q(dice('taberna', 'fundaron')),
    nace: q(dice('taberna', 'así')),
    prohibido: q(dice('regla', 'prohibido')),
    camino: q(dice('regla', 'quienes')),
    cero: q(dice('partido', 'cero')),
    fifa: q(dice('mundial', 'nació')),
    uru: q(dice('mundial', '1930')),
    gana: q(dice('mundial', 'ganó')),
    patada: q(voz.final.end + 0.35),
  };
  ev.fin = ev.patada + BEAT * 2;
  // toques de balón: cada uno mueve un dibujo y toca una nota
  const pasos = (a, b, step) => { const r = []; for (let t = q(a); t < b - 0.01; t += BEAT * step) r.push(t); return r; };
  const toques = {
    intro: pasos(T(0), ev.atras, 2),
    china: [...pasos(S.china[0], ev.red - BEAT * 1.9, 2), ev.red - BEAT * 1.5],
    meso: [...pasos(S.meso[0], ev.aro - BEAT * 1.9, 2), ev.aro - BEAT * 1.5],
    medieval: pasos(S.medieval[0], ev.decreto - 0.1, 2),
    partido: pasos(S.partido[0], ev.cero - BEAT, 2),
    final: pasos(S.final[0], ev.patada - 0.1, 2),
  };
  const reglas = ['¡Con las manos!', '¡Sin manos!', '¡Vale patear!', '¡Somos 20!'].map((text, i) => ({ text, t: q(dice('escuelas', 'escuelas')) + i * BEAT * 3 }));
  const destinos = [['Bilbao', -2.93, 43.26], ['Buenos Aires', -58.4, -34.6], ['Pachuca', -98.7, 20.1], ['São Paulo', -46.6, -23.5], ['Calcuta', 88.4, 22.6], ['Johannesburgo', 28, -26.2], ['Sídney', 151.2, -33.9]]
    .map(([n, lon, lat], i) => ({ n, lon, lat, t0: T(0, Math.round((S.mundo[0] - T(0)) / BEAT) + 1 + i * 1.5), t: T(0, Math.round((S.mundo[0] - T(0)) / BEAT) + 3 + i * 1.5) }));

  const names = ['C', 'G', 'Am', 'F'];
  const { chords, chordAt } = makeChords(clock, {
    C: { notes: ['E3', 'G3', 'C4'], bass: 'C2' }, G: { notes: ['D3', 'G3', 'B3'], bass: 'G1' }, Am: { notes: ['E3', 'A3', 'C4'], bass: 'A1' }, F: { notes: ['F3', 'A3', 'C4'], bass: 'F1' },
  }, Array.from({ length: bar + 2 }, (_, b) => [b, 0, 4, b >= bar - 1 ? 'C' : names[b % 4]]));

  const markers = {};
  ids.slice(1).forEach((id, i) => { markers['corte_' + id] = { t: cortes[i], sync: 'av' }; });
  for (const k of ['decreto', 'fundan', 'prohibido', 'cero', 'patada']) markers[k] = { t: ev[k], sync: 'av' };
  for (const k of ['red', 'aro', 'camino', 'fifa', 'uru', 'gana', 'fin']) markers[k] = { t: ev[k] };
  const SCORE = { FPS, FORMAT, W, H, SAFE, DURATION, clock, T, BEAT, BAR, S, bars, m, chords, chordAt, vo, voz, dice, q, subtitles, ids, cortes, ev, toques, reglas, destinos, markers };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
