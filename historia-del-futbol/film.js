// LA PELÍCULA: once escenas; un balón que cambia de época tapa la pantalla en cada corte.
(function () {
  const { U, G, Ch, Data, Subs, Studio, SCORE: S } = globalThis;
  const { clamp, lerp, ease, pulse, invLerp } = U;
  const { T, BEAT, ev, clock, toques } = S;
  const W = G.W, H = G.H, INK = '#2A2320';
  const hop = (t, a) => a * Math.abs(Math.sin(Math.PI * clock.phase(t)));
  const stamp = (t, t0) => (t < t0 ? 0 : 1 + 0.4 * (1 - ease.outCubic(clamp((t - t0) / 0.2))));
  const pop = (t, t0, d = 0.3) => (t < t0 ? 0 : ease.outBack(clamp((t - t0) / d)));
  const at = (ctx, x, y, k, rot, fn) => { if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(rot); fn(); ctx.restore(); };
  const tx = (ctx, s, x, y, size, o = {}) => G.text(ctx, s, x, y, { size, align: 'center', ...o });

  // ---------- balones de cada época ----------
  function balon(ctx, kind, x, y, r, spin = 0, shadowY = null) {
    if (kind === 'moderno') return Ch.ball(ctx, x, y, r, spin, { shadowY });
    if (shadowY !== null) { ctx.fillStyle = 'rgba(40,25,15,0.28)'; ctx.beginPath(); ctx.ellipse(x, shadowY, r * 1.1, r * 0.28, 0, 0, 7); ctx.fill(); }
    ctx.save(); ctx.translate(x, y); ctx.rotate(spin);
    const lw = Math.max(2.5, r * 0.08), seam = { color: '#4A2A16', lw: Math.max(2, r * 0.06), seed: 5, amp: 0.4 };
    if (kind === 'hule') { G.ellipse(ctx, 0, 0, r, r, { fill: '#3A3431', lw, seed: 4, amp: 0.6 }); ctx.fillStyle = 'rgba(255,255,255,0.22)'; ctx.beginPath(); ctx.ellipse(-r * 0.35, -r * 0.4, r * 0.28, r * 0.16, -0.6, 0, 7); ctx.fill(); }
    else if (kind === 'vejiga') { G.poly(ctx, Array.from({ length: 14 }, (_, i) => { const a = i / 14 * Math.PI * 2, q = r * (1 + 0.09 * Math.sin(a * 3 + 1)); return [Math.cos(a) * q, Math.sin(a) * q]; }), { fill: '#B98A5A', lw, seed: 6, amp: 0.8 }); G.line(ctx, [[-r * 0.7, -r * 0.2], [r * 0.7, r * 0.15]], seam); for (let i = -2; i <= 2; i++) G.line(ctx, [[i * r * 0.25 - r * 0.05, i * r * 0.06 - r * 0.18], [i * r * 0.25 + r * 0.05, i * r * 0.06 + r * 0.16]], seam); }
    else if (kind === 'cuero') { G.ellipse(ctx, 0, 0, r, r, { fill: '#C4763A', lw, seed: 7, amp: 0.6 }); for (const k of [-0.72, -0.26, 0.26, 0.72]) { const p = []; for (let i = 0; i <= 14; i++) { const a = -Math.PI / 2 + Math.PI * i / 14; p.push([Math.cos(a) * r * k, Math.sin(a) * r * 0.96]); } G.line(ctx, p, seam); } for (const q of [-1, 1]) G.ellipse(ctx, 0, q * r * 0.86, r * 0.16, r * 0.09, { fill: '#8A4A22', lw: Math.max(1.5, r * 0.04), seed: 9 }); }
    else { G.ellipse(ctx, 0, 0, r, r, { fill: '#A8683A', lw, seed: 8, amp: 0.5 }); for (const k of [-0.33, 0.33]) { const w = Math.sqrt(1 - k * k) * r; G.line(ctx, [[-w, k * r], [w, k * r]], seam); } G.line(ctx, [[-r * 0.2, -r * 0.33], [-r * 0.2, r * 0.33]], seam); G.line(ctx, [[r * 0.35, -r * 0.93], [r * 0.35, -r * 0.33]], seam); G.line(ctx, [[-r * 0.4, r * 0.33], [-r * 0.4, r * 0.9]], seam); }
    ctx.restore();
  }
  // balón que rebota entre posiciones en los instantes `ts`
  function vuelo(t, ts, pos, alto) {
    let i = ts.length - 1; while (i > 0 && ts[i] > t) i--;
    const a = pos(i), b = pos(i + 1), t0 = ts[i], t1 = ts[i + 1] ?? t0 + BEAT * 2, u = clamp((t - t0) / (t1 - t0));
    return [lerp(a[0], b[0], u), lerp(a[1], b[1], u) - alto * 4 * u * (1 - u), i, u];
  }
  const letrero = (ctx, t, id, lugar, cuando) => { // etiqueta de época
    const k = pop(t, S.S[id][0] + 0.12, 0.35);
    at(ctx, 330, 118, k, -0.025, () => { G.tornPaper(ctx, -260, -66, 520, 132, { fill: '#FFF8E8', seed: 12 }); tx(ctx, lugar, 0, -2, 58, { color: '#B5482A' }); tx(ctx, cuando, 0, 44, 36, { fam: 'Patrick Hand', weight: 400, color: INK }); });
  };
  const suelo = (ctx, y, fill, seed = 4) => G.poly(ctx, [[-60, y], [W * 0.3, y - 8], [W * 0.7, y + 6], [W + 60, y - 4], [W + 60, H + 60], [-60, H + 60]], { fill, lw: 5, seed, hatch: { color: 'rgba(60,40,10,0.13)', gap: 10 } });
  const cerros = (ctx, y, fill, seed) => G.poly(ctx, [[-60, y], [300, y - 130], [620, y - 30], [980, y - 190], [1380, y - 40], [1700, y - 150], [W + 60, y - 20], [W + 60, H], [-60, H]], { fill, lw: 4, seed, hatch: { color: 'rgba(0,0,0,0.1)', gap: 11 } });
  const sol = (ctx, x, y, r, c = '#F2B84B') => { G.rays(ctx, x, y, { n: 18, r0: r * 1.25, r1: r * 1.7, color: c, lw: 7, seed: 2 }); G.ellipse(ctx, x, y, r, r, { fill: c, lw: 5, seed: 3 }); };
  const P = (ctx, o) => Ch.person(ctx, { pose: 'stand', ...o });

  // ---------- 1. ¿quién inventó el futbol? ----------
  const NINA = { outfit: 'jersey', shirt: '#3FA89B', trim: '#F2B84B', hairStyle: 'ponytail', hair: '#3A241A', skin: '#C98A62', shorts: '#27305C', number: 7, name: '' };
  const NINO = { outfit: 'jersey', shirt: '#E0703E', trim: '#FFF3DA', hairStyle: 'curlytop', hair: '#1E1714', skin: '#8D5A3B', shorts: '#27305C', number: 10, name: '' };
  function intro(ctx, t) {
    const viaje = clamp((t - ev.atras) / (S.S.intro[1] - ev.atras));
    G.bg(ctx, t < ev.atras ? '#CDE8EE' : '#2B2550');
    if (t < ev.atras) { cerros(ctx, 760, '#8CC7A1', 3); suelo(ctx, 850, '#5FAE6B'); }
    else { G.rays(ctx, 960, 540, { n: 40, r0: 170, r1: 1500, color: 'rgba(242,184,75,0.45)', lw: 14, seed: Math.floor(t * 10) % 5, spin: -t * 2.2 }); for (let i = 0; i < 5; i++) { const r = ((i / 5 + (1 - viaje) * 2.2) % 1) * 1100; G.ellipse(ctx, 960, 540, r, r * 0.7, { fill: null, stroke: 'rgba(255,255,255,0.28)', lw: 5, seed: i }); } }
    if (t < ev.atras) {
      const [x, y] = vuelo(t, toques.intro, () => [960, 790], 230);
      P(ctx, { x: 520, y: 930, s: 1, style: NINA, gesture: 'think', look: 1, eyes: 'normal', brows: 'up', mouth: 'o', seed: 100 });
      P(ctx, { x: 1400, y: 930, s: 1, style: NINO, gesture: 'shrug', look: -1, brows: 'up', mouth: 'smile', seed: 130 });
      balon(ctx, 'moderno', x, y, 62, t * 3, 860);
      const k = stamp(t, 0.1);
      at(ctx, 960, 250, k, -0.02, () => { tx(ctx, '¿Quién inventó', 0, -30, 120, { color: '#FFF8E8', stroke: INK, strokeW: 14 }); tx(ctx, 'el futbol?', 0, 100, 160, { color: '#F2B84B', stroke: INK, strokeW: 16 }); });
    } else {
      const n = ['moderno', 'antiguo', 'vejiga', 'hule', 'cuero'], i = Math.min(4, Math.floor(viaje * 5));
      balon(ctx, n[i], 960, 540, 150 + 14 * pulse(t, ev.atras + i * (S.S.intro[1] - ev.atras) / 5, 8), -t * 7);
      const a = Math.round(lerp(2026, -200, ease.inOutQuad(viaje)));
      tx(ctx, a >= 0 ? `año ${a}` : `${-a} a. C.`, 960, 230, 130, { color: '#FFF8E8', stroke: INK, strokeW: 14, boil: 0.4 });
    }
  }
  // ---------- 2. China ----------
  const SOLD = (c) => ({ outfit: 'kameez', shirt: c, bottoms: 'pants', shorts: '#4A3A3A', hairStyle: 'bun', hair: '#1C1715', skin: '#E6B48C', trim: '#E2B33C' });
  function pagoda(ctx, x, y, s) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); for (let i = 0; i < 3; i++) { const w = 190 - i * 45, yy = -i * 130; G.rrect(ctx, -w * 0.7, yy - 95, w * 1.4, 95, 3, { fill: '#D9573A', lw: 4, seed: 20 + i }); for (const k of [-0.4, 0, 0.4]) G.rrect(ctx, k * w - 14, yy - 72, 28, 50, 3, { fill: '#F6D58B', lw: 3, seed: 30 + i }); G.poly(ctx, [[-w * 1.15, yy - 100], [-w * 0.6, yy - 142], [w * 0.6, yy - 142], [w * 1.15, yy - 100], [w * 1.25, yy - 116], [w * 1.0, yy - 88], [-w * 1.0, yy - 88], [-w * 1.25, yy - 116]], { fill: '#35605A', lw: 4, seed: 40 + i }); } ctx.restore(); }
  function china(ctx, t) {
    G.bg(ctx, '#F7DFB8'); sol(ctx, 1080, 230, 80, '#E8613C'); cerros(ctx, 700, '#A9BE9B', 5); pagoda(ctx, 960, 770, 1.05);
    suelo(ctx, 780, '#DDBB82');
    // portería: dos postes de bambú con una red y su hueco
    const px = 1560, hy = 330;
    G.poly(ctx, [[px - 150, 190], [px + 150, 190], [px + 150, 480], [px - 150, 480]], { fill: 'rgba(255,248,232,0.55)', lw: 4, seed: 50 });
    for (let i = 1; i < 7; i++) { G.line(ctx, [[px - 150 + i * 43, 192], [px - 150 + i * 43, 478]], { color: 'rgba(70,50,30,0.45)', lw: 2.5, seed: 51 + i }); G.line(ctx, [[px - 148, 190 + i * 41], [px + 148, 190 + i * 41]], { color: 'rgba(70,50,30,0.45)', lw: 2.5, seed: 61 + i }); }
    G.ellipse(ctx, px, hy, 66, 66, { fill: '#F7DFB8', lw: 9, stroke: '#B5482A', seed: 70 });
    for (const s of [-1, 1]) G.limb(ctx, [[px + s * 155, 170], [px + s * 155, 880]], { color: '#7FA650', lw: 18, outline: 4, seed: 72 + s });
    const ts = toques.china, n = ts.length - 1;
    const pos = (i) => (i > n ? [px, hy] : [i % 2 ? 885 : 525, 770]);
    let [x, y, i, u] = vuelo(t, [...ts, ev.red], pos, t > ts[n] ? 130 : 300);
    if (t >= ev.red) { const d = t - ev.red; x = px + d * 60; y = Math.min(840, hy + 900 * d * d); }
    const patada = (k) => { let r = 0; ts.forEach((q, j) => { if (j % 2 === k) r = Math.max(r, clamp(1 - Math.abs(t - q) / 0.2)); }); return r; };
    const feliz = t > ev.red;
    [[390, 0, '#C8392E', 1], [1020, 1, '#2F5D8A', -1]].forEach(([px0, k, c, d]) => { const f = patada(k); P(ctx, { x: px0, y: 900 - (feliz ? hop(t, 30) : 0), s: 1, style: SOLD(c), feet: d > 0 ? [null, [f * 70, -f * 88]] : [[-f * 70, -f * 88], null], gesture: feliz ? 'cheer' : null, handL: feliz ? undefined : [-110, -230 - f * 40], handR: feliz ? undefined : [110, -230 - f * 40], look: clamp((x - px0) / 300, -1, 1), eyes: feliz ? 'happy' : 'normal', mouth: feliz ? 'open' : 'smile', seed: 100 + k * 30 }); });
    balon(ctx, 'cuero', x, y, 44, t * 4, 905);
    if (t >= ev.red && t < ev.red + 0.5) G.rays(ctx, px, hy, { n: 16, r0: 90, r1: 90 + 260 * (t - ev.red), color: '#E8613C', lw: 9, seed: 9 });
    letrero(ctx, t, 'china', 'China', 'dinastía Han · «cuju»');
  }
  // ---------- 3. Mesoamérica ----------
  const JUG = (c, sk) => ({ outfit: 'tee', shirt: sk, bottoms: 'shorts', shorts: c, sleeves: 'none', hairStyle: 'long', hair: '#17110F', skin: sk, shoes: '#7A4B2A' });
  function piramide(ctx, x, y, s) { for (let i = 0; i < 6; i++) { const w = (420 - i * 62) * s; G.poly(ctx, [[x - w, y - i * 62 * s], [x + w, y - i * 62 * s], [x + w - 34 * s, y - (i + 1) * 62 * s], [x - w + 34 * s, y - (i + 1) * 62 * s]], { fill: i % 2 ? '#D9B98A' : '#CFA974', lw: 4, seed: 20 + i }); } G.rrect(ctx, x - 85 * s, y - 470 * s, 170 * s, 100 * s, 4, { fill: '#C4553A', lw: 4, seed: 30 }); G.rrect(ctx, x - 24 * s, y - 440 * s, 48 * s, 70 * s, 2, { fill: '#3A2A22', lw: 3, seed: 31 }); G.poly(ctx, [[x - 62 * s, y], [x + 62 * s, y], [x + 46 * s, y - 370 * s], [x - 46 * s, y - 370 * s]], { fill: '#EBD3A6', lw: 4, seed: 32 }); for (let i = 1; i < 14; i++) G.line(ctx, [[x - 58 * s + i, y - i * 26 * s], [x + 58 * s - i, y - i * 26 * s]], { color: 'rgba(80,50,20,0.5)', lw: 2.5, seed: 33 + i }); }
  function meso(ctx, t) {
    G.bg(ctx, '#BFE3DC'); sol(ctx, 1130, 190, 76); cerros(ctx, 690, '#5E9E6E', 6); piramide(ctx, 760, 780, 1);
    suelo(ctx, 780, '#E0C48D', 7);
    // muro con aro de piedra
    const ax = 1500, ay = 370;
    G.poly(ctx, [[1420, 880], [1580, 230], [W + 60, 230], [W + 60, 940]], { fill: '#BFA27C', lw: 5, seed: 60, hatch: { color: 'rgba(60,40,20,0.2)', gap: 12 } });
    for (let i = 0; i < 5; i++) G.line(ctx, [[1560 - i * 30, 350 + i * 115], [W, 350 + i * 115]], { color: 'rgba(70,45,25,0.5)', lw: 3, seed: 62 + i });
    G.limb(ctx, [[1580, ay], [1530, ay]], { color: '#8F7B62', lw: 34, outline: 5, seed: 68 });
    const ts = toques.meso, n = ts.length - 1;
    const pos = (i) => (i > n ? [ax, ay] : [i % 2 ? 890 : 520, 718]);
    let [x, y] = vuelo(t, [...ts, ev.aro], pos, t > ts[n] ? 140 : 260);
    if (t >= ev.aro) { const d = t - ev.aro; x = ax + d * 90 - 0; y = Math.min(850, ay + 900 * d * d); }
    G.ellipse(ctx, ax, ay, 46, 88, { fill: '#8F7B62', lw: 6, seed: 69 });
    G.ellipse(ctx, ax, ay, 24, 54, { fill: '#5E8E68', lw: 5, seed: 70 });
    const golpe = (k) => ts.reduce((r, q, j) => (j % 2 === k ? Math.max(r, clamp(1 - Math.abs(t - q) / 0.25)) : r), 0);
    const gol = t > ev.aro;
    [[420, 0, '#C8392E', '#A8683F', 1], [990, 1, '#2C8C86', '#8D5A3B', -1]].forEach(([x0, k, c, sk, d]) => {
      const f = golpe(k), yy = 900 - (gol ? hop(t, 34) : 0);
      ctx.save(); ctx.translate(x0 + d * f * 34, yy); ctx.rotate(-d * f * 0.16);
      // penacho detrás de la cabeza
      for (let i = -3; i <= 3; i++) G.poly(ctx, [[i * 9, -400], [i * 34 - 11, -520 + Math.abs(i) * 16], [i * 38, -548 + Math.abs(i) * 18], [i * 34 + 11, -515 + Math.abs(i) * 16]], { fill: ['#2F9E6E', '#E0A33E', '#C8392E'][Math.abs(i) % 3], lw: 3, seed: 80 + i });
      P(ctx, { x: 0, y: 0, s: 1, style: JUG(c, sk), gesture: gol ? 'cheer' : null, handL: gol ? undefined : [-135, -250 - f * 40], handR: gol ? undefined : [135, -250 - f * 40], look: clamp((x - x0) / 300, -1, 1), eyes: gol ? 'happy' : 'normal', mouth: gol ? 'open' : 'smile', brows: 'determined', seed: 100 + k * 30 });
      // cinturón protector
      G.rrect(ctx, -70, -208, 140, 46, 20, { fill: '#E2B33C', lw: 5, seed: 90 + k });
      ctx.restore();
    });
    balon(ctx, 'hule', x, y, 42, t * 3, 905);
    if (gol && t < ev.aro + 0.5) G.rays(ctx, ax, ay, { n: 16, r0: 100, r1: 100 + 260 * (t - ev.aro), color: '#E0703E', lw: 9, seed: 9 });
    letrero(ctx, t, 'meso', 'Mesoamérica', 'hace más de 3000 años');
  }
  // ---------- 4. Inglaterra medieval ----------
  function casa(ctx, x, y, s, seed) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); G.rrect(ctx, -120, -190, 240, 190, 3, { fill: '#F1E4C8', lw: 5, seed }); for (const p of [[[-118, -190], [-20, 0]], [[118, -190], [20, 0]], [[-118, -95], [118, -95]]]) G.line(ctx, p, { color: '#6B4428', lw: 11, seed: seed + 1 }); G.poly(ctx, [[-160, -180], [0, -330], [160, -180]], { fill: '#B8863F', lw: 5, seed: seed + 2, hatch: { color: 'rgba(70,40,10,0.3)', gap: 9 } }); G.rrect(ctx, -30, -80, 60, 80, 3, { fill: '#6B4428', lw: 4, seed: seed + 3 }); ctx.restore(); }
  const PUEBLO = ['#8A5A3A', '#5E7A4A', '#A8483A', '#4F6688', '#C09A4A', '#7A5478', '#6E7F7A', '#B4683A'].map((c, i) => ({ outfit: 'kameez', shirt: c, bottoms: 'pants', shorts: '#54433A', hairStyle: ['short', 'long', 'bald', 'curly'][i % 4], hair: ['#7A4B2A', '#C98F3E', '#3A241A', '#9A4A26'][i % 4], facialHair: i % 3 === 0 ? 'beard' : i % 3 === 1 ? 'none' : 'mustache', skin: ['#F3D2B3', '#EBC09A'][i % 2] }));
  function medieval(ctx, t) {
    G.bg(ctx, '#D8DDD2'); cerros(ctx, 640, '#9DB08A', 8); casa(ctx, 200, 770, 1.05, 20); casa(ctx, 620, 740, 0.85, 26); casa(ctx, 1330, 745, 0.9, 32); casa(ctx, 1740, 775, 1.1, 38);
    suelo(ctx, 760, '#A99667', 9);
    const quieto = t >= ev.decreto, tt = quieto ? ev.decreto : t;
    const [bx, by] = vuelo(tt, toques.medieval, (i) => [960 + ((i * 53) % 5 - 2) * 130, 560], 260);
    PUEBLO.forEach((st, i) => {
      const fila = i % 2, x0 = 260 + i * 200, tira = (bx - x0) * 0.28;
      P(ctx, { x: x0 + tira + U.noise1(tt * 3, i) * 40, y: (fila ? 915 : 840) - Math.abs(Math.sin(tt * 7 + i * 1.7)) * (quieto ? 0 : 38), s: fila ? 0.95 : 0.85, rot: quieto ? 0 : Math.sin(tt * 6 + i * 2) * 0.13, style: st, gesture: quieto ? 'shrug' : null, handL: quieto ? undefined : [-95 + clamp((bx - x0) / 6, -50, 50), -400 + Math.sin(tt * 9 + i) * 40], handR: quieto ? undefined : [95 + clamp((bx - x0) / 6, -50, 50), -400 + Math.cos(tt * 8 + i) * 40], eyes: quieto ? 'wide' : i % 3 ? 'normal' : 'closed', brows: quieto ? 'worried' : 'determined', mouth: quieto ? 'o' : i % 2 ? 'open' : 'grin', look: clamp((bx - x0) / 300, -1, 1), seed: 200 + i * 30 });
    });
    if (!quieto) for (let i = 0; i < 9; i++) { const a = (t * 1.3 + i / 9) % 1; G.ellipse(ctx, 200 + i * 190 + U.noise1(t, i) * 50, 930 - a * 60, 40 + a * 70, 26 + a * 40, { fill: `rgba(222,205,165,${0.75 * (1 - a)})`, stroke: `rgba(90,70,40,${0.5 * (1 - a)})`, lw: 3, seed: i }); }
    balon(ctx, 'vejiga', bx, quieto ? 890 : by, 50, tt * 5);
    at(ctx, 960, 420, stamp(t, ev.decreto), -0.03, () => {
      G.tornPaper(ctx, -350, -250, 700, 500, { fill: '#F4E3B5', seed: 44 });
      tx(ctx, 'Londres, 1314', 0, -160, 64, { color: INK }); tx(ctx, 'PROHIBIDO', 0, -36, 92, { fam: 'Bungee', weight: 400, color: '#C8392E' }); tx(ctx, 'jugar a la pelota', 0, 60, 66, { color: INK });
      G.ellipse(ctx, 0, 160, 54, 54, { fill: '#B3261E', lw: 5, seed: 45 }); G.star(ctx, 0, 160, 28, { fill: '#E8785E' });
    });
    letrero(ctx, t, 'medieval', 'Inglaterra', 'Edad Media');
  }
  // ---------- 5. escuelas ----------
  const ESC = [['#27305C', '#E6B48C', 'short', '#7A4B2A'], ['#8C2F39', '#F3D2B3', 'quiff', '#C98F3E'], ['#2F6B4F', '#EBC09A', 'curlytop', '#3A241A'], ['#5B4A8A', '#F3D2B3', 'short', '#9A4A26']];
  function escuelas(ctx, t) {
    G.bg(ctx, '#DCE8F0'); cerros(ctx, 680, '#A8C79C', 11);
    G.rrect(ctx, 460, 330, 1000, 440, 4, { fill: '#C46A4A', lw: 5, seed: 20, hatch: { color: 'rgba(80,20,10,0.2)', gap: 12, angle: 0 } });
    G.poly(ctx, [[420, 340], [560, 250], [1360, 250], [1500, 340]], { fill: '#5A5F6E', lw: 5, seed: 21 });
    G.rrect(ctx, 860, 170, 200, 600, 4, { fill: '#D47B58', lw: 5, seed: 22 }); G.poly(ctx, [[840, 180], [960, 60], [1080, 180]], { fill: '#5A5F6E', lw: 5, seed: 23 });
    G.ellipse(ctx, 960, 260, 50, 50, { fill: '#FFF8E8', lw: 5, seed: 24 }); G.line(ctx, [[960, 260], [960, 224]], { lw: 5, seed: 25 }); G.line(ctx, [[960, 260], [986, 272]], { lw: 5, seed: 26 });
    for (let i = 0; i < 6; i++) for (let j = 0; j < 2; j++) G.rrect(ctx, 500 + (i % 3) * 115 + (i > 2 ? 580 : 0), 390 + j * 170, 70, 110, 6, { fill: '#F6E3A8', lw: 4, seed: 30 + i * 2 + j });
    suelo(ctx, 770, '#7DB36A', 12);
    const lio = t > ev.problema;
    ESC.forEach(([c, sk, hs, hc], i) => {
      const x = 330 + i * 420, r = S.reglas[i], habla = t >= r.t;
      P(ctx, { x, y: 925 - (habla ? hop(t + i * 0.1, lio ? 20 : 10) : 0), s: 0.9, style: { outfit: 'suit', robe: c, trim: '#E2B33C', hairStyle: hs, hair: hc, skin: sk, headwear: 'cap', headwearColor: c, bottoms: 'pants', shorts: '#4A4A55' }, gesture: habla ? ['shrug', 'akimbo', 'pointUp', 'cheer'][i] : null, brows: lio ? 'determined' : 'neutral', mouth: habla ? (Math.sin(t * 16 + i) > 0 ? 'open' : 'flat') : 'smile', look: i < 2 ? 1 : -1, seed: 100 + i * 30 });
      at(ctx, x, 372 + (i % 2) * 24, pop(t, r.t), i % 2 ? 0.03 : -0.03, () => { G.poly(ctx, [[-16, 40], [22, 40], [6, 88]], { fill: '#FFFDF5', lw: 5, seed: 60 + i }); G.rrect(ctx, -190, -52, 380, 104, 36, { fill: '#FFFDF5', lw: 5, seed: 50 + i }); ctx.fillStyle = '#FFFDF5'; ctx.fillRect(-11, 32, 28, 18); tx(ctx, r.text, 0, 18, 54, { color: c }); });
    });
    [540, 960, 1380].forEach((x, i) => balon(ctx, 'antiguo', x, 885 - hop(t + i * 0.15, 60), 34, t * 2 + i, 920));
    letrero(ctx, t, 'escuelas', 'Escuelas inglesas', 'siglo XIX');
  }
  // ---------- 6. la taberna ----------
  const CAB = [['#2C3550', 'beard', '#7A4B2A', 'short'], ['#5A3A2E', 'mustache', '#3A241A', 'quiff'], ['#3E4A3E', 'beard', '#9A9A9A', 'bald'], ['#4A2F4A', 'trimmed', '#C98F3E', 'short'], ['#2B2A35', 'mustache', '#1E1714', 'short']];
  function chistera(ctx, x, y, s, seed) { G.rrect(ctx, x - 48 * s, y - 100 * s, 96 * s, 100 * s, 6, { fill: '#26232B', lw: 4, seed }); G.rrect(ctx, x - 48 * s, y - 28 * s, 96 * s, 18 * s, 2, { fill: '#A8483A', lw: 2.5, seed: seed + 1 }); G.ellipse(ctx, x, y, 78 * s, 13 * s, { fill: '#26232B', lw: 4, seed: seed + 2 }); }
  function taberna(ctx, t) {
    const fiesta = t >= ev.nace;
    G.bg(ctx, '#6E4630');
    for (let i = 0; i < 13; i++) G.line(ctx, [[i * 160, 0], [i * 160, 800]], { color: 'rgba(40,20,10,0.4)', lw: 5, seed: i });
    G.rrect(ctx, 1450, 170, 300, 330, 8, { fill: '#2B3560', lw: 12, stroke: '#3A2418', seed: 20 }); G.ellipse(ctx, 1660, 260, 38, 38, { fill: '#F6E9B8', lw: 4, seed: 21 }); G.line(ctx, [[1600, 172], [1600, 498]], { color: '#3A2418', lw: 11, seed: 22 }); G.line(ctx, [[1452, 335], [1748, 335]], { color: '#3A2418', lw: 11, seed: 23 });
    if (fiesta) G.rays(ctx, 960, 420, { n: 36, r0: 120, r1: 1500, color: 'rgba(255,214,110,0.4)', lw: 18, seed: 9, spin: (t - ev.nace) * 0.3 });
    const g = ctx.createRadialGradient(960, 640, 40, 960, 640, 900); g.addColorStop(0, `rgba(255,205,110,${0.45 + 0.05 * Math.sin(t * 9)})`); g.addColorStop(1, 'rgba(255,190,90,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    CAB.forEach(([c, fh, hc, hs], i) => { const x = 290 + i * 335, y = 1010 - (fiesta ? hop(t + i * 0.09, 30) : 0), k = 1.02; P(ctx, { x, y, s: k, style: { outfit: 'suit', robe: c, trim: '#B5482A', facialHair: fh, hair: hc, hairStyle: hs, skin: ['#F3D2B3', '#EBC09A'][i % 2], bottoms: 'pants', shorts: '#2B2A35' }, gesture: fiesta ? 'cheer' : t > ev.fundan ? 'clap' : ['think', 'point', null, 'think', 'akimbo'][i], look: i < 2 ? 1 : i > 2 ? -1 : 0, lookY: 0.4, eyes: fiesta ? 'happy' : 'normal', mouth: fiesta ? 'open' : (Math.floor(t * 5) % 5 === i ? 'open' : 'smile'), seed: 100 + i * 30 }); if (i !== 2) chistera(ctx, x, y - 432 * k + 12, 0.95, 160 + i * 4); });
    // mesa, vela, tarros y el reglamento
    G.poly(ctx, [[120, 800], [1800, 800], [1870, 890], [50, 890]], { fill: '#A56B3E', lw: 6, seed: 60, hatch: { color: 'rgba(50,25,10,0.25)', gap: 10, angle: 0 } });
    G.rrect(ctx, 60, 888, 1800, 240, 4, { fill: '#7C4B2B', lw: 6, seed: 61 });
    for (const x of [330, 1560]) { G.rrect(ctx, x, 745, 70, 90, 8, { fill: '#D8A441', lw: 5, seed: 62 }); G.ellipse(ctx, x + 35, 745, 42, 17, { fill: '#FFF8E8', lw: 4, seed: 63 }); G.line(ctx, [[x + 70, 765], [x + 98, 775], [x + 94, 812], [x + 70, 818]], { lw: 8, seed: 64 }); }
    G.rrect(ctx, 1290, 730, 34, 105, 4, { fill: '#FFF8E8', lw: 4, seed: 65 }); G.poly(ctx, [[1307, 672 + Math.sin(t * 13) * 5], [1322, 710], [1307, 728], [1292, 710]], { fill: '#FFB02E', lw: 3, seed: 66 });
    balon(ctx, 'antiguo', 560, 790, 50, 0.2);
    const u = clamp((t - S.S.taberna[0] - 0.8) / (ev.fundan - S.S.taberna[0] - 1.2));
    G.poly(ctx, [[790, 812], [1120, 812], [1150, 880], [760, 880]], { fill: '#FFF8E8', lw: 4, seed: 67 });
    for (let i = 0; i < 4; i++) { const v = clamp(u * 4 - i); if (v > 0) G.line(ctx, [[800 - i * 4, 826 + i * 14], [lerp(800 - i * 4, 1105 + i * 5, v), 826 + i * 14]], { color: '#27305C', lw: 3.5, seed: 68 + i }); }
    const li = Math.min(3, Math.floor(u * 4)), lv = u * 4 - li; if (!fiesta) { const qx = lerp(800, 1105, clamp(lv)), qy = 826 + li * 14; G.poly(ctx, [[qx, qy], [qx + 30, qy - 60], [qx + 85, qy - 150], [qx + 70, qy - 70]], { fill: '#F4F0E6', lw: 4, seed: 73 }); }
    at(ctx, 1120, 240, stamp(t, ev.fundan), -0.02, () => { G.tornPaper(ctx, -520, -150, 1040, 270, { fill: '#FFF8E8', seed: 74 }); tx(ctx, fiesta ? '¡Nace el futbol moderno!' : 'Football Association', 0, -6, fiesta ? 104 : 104, { color: '#B5482A' }); tx(ctx, '26 de octubre de 1863', 0, 76, 58, { fam: 'Patrick Hand', weight: 400, color: INK }); });
    if (fiesta) G.confetti(ctx, t, ev.nace, { n: 140, seed: 6 });
    letrero(ctx, t, 'taberna', 'Londres', '1863');
  }
  // ---------- 7. la gran regla y el rugby ----------
  const EQA = { outfit: 'shirt', shirt: '#F4F0E6', bottoms: 'pants', shorts: '#3A3F55', hair: '#7A4B2A', hairStyle: 'quiff', facialHair: 'mustache', skin: '#EBC09A' };
  const EQB = { ...EQA, shirt: '#8C2F39', hair: '#3A241A', hairStyle: 'short', facialHair: 'beard', skin: '#F3D2B3' };
  function regla(ctx, t) {
    G.bg(ctx, '#CFE6EC'); cerros(ctx, 690, '#93BF93', 14); suelo(ctx, 780, '#6FB06A', 15);
    if (t < ev.camino) {
      const x = t < ev.prohibido ? lerp(420, 960, invLerp(S.S.regla[0], ev.prohibido, t)) : 960, alto = t >= ev.prohibido;
      const w = Ch.walk(t, { x0: 0, speed: 420, t0: 0 });
      P(ctx, { x, y: 915, s: 1.15, ...(alto ? {} : { pose: 'walk', walk: w.walk }), style: EQB, handL: [18, -225], handR: [66, -222], eyes: alto ? 'wide' : 'happy', brows: alto ? 'worried' : 'up', mouth: alto ? 'o' : 'grin', sweat: alto ? 1 : 0, seed: 100 });
      balon(ctx, 'antiguo', x + 46, 915 - 262, 54, 0.3);
      P(ctx, { x: 1530, y: 915, s: 1.1, style: { ...EQA, outfit: 'suit', robe: '#2B2A35', trim: '#B5482A', facialHair: 'beard', hair: '#9A9A9A' }, gesture: 'point', look: -1, brows: 'determined', mouth: alto ? 'open' : 'flat', seed: 140, sx: -1 });
      at(ctx, 960, 560, stamp(t, ev.prohibido), 0, () => { ctx.globalAlpha = 0.92; G.ellipse(ctx, 0, 0, 262, 262, { fill: null, stroke: '#D3261E', lw: 34, seed: 30 }); G.line(ctx, [[-184, -184], [184, 184]], { color: '#D3261E', lw: 34, seed: 31 }); });
    } else {
      const d = t - ev.camino, k = pop(t, ev.camino);
      G.poly(ctx, [[930, 1100], [990, 1100], [1000, 800], [1960, 780], [1960, 880]], { fill: '#E3C98F', lw: 4, seed: 40 }); G.poly(ctx, [[990, 1100], [930, 1100], [920, 800], [-40, 780], [-40, 880]], { fill: '#E3C98F', lw: 4, seed: 41 });
      G.limb(ctx, [[960, 880], [960, 270]], { color: '#8A5A3A', lw: 26, outline: 5, seed: 42 });
      at(ctx, 960, 330, k, 0, () => { G.poly(ctx, [[-20, -62], [-390, -62], [-460, 0], [-390, 62], [-20, 62]], { fill: '#23786E', lw: 6, seed: 43 }); tx(ctx, 'FUTBOL', -215, 26, 72, { fam: 'Bungee', weight: 400, color: '#FFF8E8' }); });
      at(ctx, 960, 480, pop(t, S.dice('regla', 'siguieron')), 0, () => { G.poly(ctx, [[20, -62], [390, -62], [460, 0], [390, 62], [20, 62]], { fill: '#8C2F39', lw: 6, seed: 44 }); tx(ctx, 'RUGBY', 215, 26, 72, { fam: 'Bungee', weight: 400, color: '#FFF8E8' }); });
      for (let i = 0; i < 2; i++) {
        const v = 95, xl = 800 - i * 250 - d * v * 0.75, xr = 1440 + i * 250 + d * v * 0.75;
        ctx.save(); ctx.translate(xl, 0); ctx.scale(-1, 1); P(ctx, { x: 0, y: 925, s: 0.95, pose: 'walk', walk: Ch.walk(t + i * 0.2, { x0: 0, speed: 320, t0: 0 }).walk, style: i ? { ...EQA, hair: '#C98F3E', facialHair: 'none' } : EQA, eyes: 'happy', mouth: 'smile', seed: 200 + i * 30 }); ctx.restore();
        P(ctx, { x: xr, y: 925, s: 0.95, pose: 'walk', walk: Ch.walk(t + i * 0.2, { x0: 0, speed: 320, t0: 0 }).walk, style: i ? { ...EQB, hair: '#C98F3E' } : EQB, ...(i === 0 ? { handL: [20, -225], handR: [70, -222] } : {}), eyes: 'happy', mouth: 'smile', seed: 260 + i * 30 });
        if (i === 0) { ctx.save(); ctx.translate(xr + 42, 925 - 222); ctx.rotate(-0.5); G.ellipse(ctx, 0, 0, 58, 36, { fill: '#A8683A', lw: 5, seed: 50 }); G.line(ctx, [[-54, 0], [54, 0]], { color: '#4A2A16', lw: 3, seed: 51 }); for (let j = -1; j < 2; j++) G.line(ctx, [[j * 14, -9], [j * 14, 9]], { color: '#FFF8E8', lw: 4, seed: 52 + j }); ctx.restore(); }
      }
      balon(ctx, 'antiguo', 800 - d * 95 * 0.75 - 110, 895 - hop(t, 30), 36, -t * 5, 925);
    }
    letrero(ctx, t, 'regla', 'La gran regla', '¡sin manos!');
  }
  // ---------- 8. Escocia 0 - 0 Inglaterra ----------
  let PUB = null;
  function publico(ctx, y0, filas, t, colores, seed = 1) {
    for (let f = 0; f < filas; f++) for (let i = 0; i < 40; i++) { const x = i * 50 + (f % 2) * 25 - 10, y = y0 + f * 46 - hop(t + G.rnd(i, f, seed) * 0.3, 9), c = colores[Math.floor(G.rnd(i, f, seed + 3) * colores.length)]; ctx.fillStyle = c; ctx.strokeStyle = INK; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.roundRect(x - 19, y, 38, 50, 12); ctx.fill(); ctx.stroke(); ctx.fillStyle = ['#F3D2B3', '#EBC09A', '#C98A62', '#8D5A3B'][Math.floor(G.rnd(i, f, seed + 5) * 4)]; ctx.beginPath(); ctx.arc(x, y - 8, 15, 0, 7); ctx.fill(); ctx.stroke(); }
  }
  function partido(ctx, t) {
    G.bg(ctx, '#C9D9E2'); cerros(ctx, 420, '#A9BFA6', 16);
    publico(ctx, 400, 4, t, ['#3A3F55', '#5A3A2E', '#4A4A55', '#6E7F7A', '#2F3A78', '#8A7A5A']);
    G.poly(ctx, [[-60, 570], [W + 60, 570], [W + 60, 1140], [-60, 1140]], { fill: '#66AD62', lw: 5, seed: 20 });
    for (let i = 0; i < 6; i++) { ctx.fillStyle = 'rgba(255,255,255,0.09)'; ctx.fillRect(i * 340, 575, 170, 520); }
    G.line(ctx, [[-20, 612], [W, 612]], { color: '#FFF', lw: 6, seed: 21 }); G.line(ctx, [[960, 612], [960, 1080]], { color: '#FFF', lw: 6, seed: 22 }); G.ellipse(ctx, 960, 800, 210, 105, { fill: null, stroke: '#FFF', lw: 6, seed: 23 });
    for (const s of [0, 1]) { const x = s ? 1800 : 120, d = s ? -1 : 1; G.line(ctx, [[x, 900], [x, 610], [x - d * 60, 540], [x - d * 60, 760]], { color: '#FFFDF5', lw: 13, seed: 24 + s }); }
    const ps = [[430, 770], [760, 860], [1120, 740], [1450, 850], [1000, 890], [620, 700]], ts = toques.partido, orden = [0, 2, 1, 3, 4, 5, 2];
    const pos = (i) => ps[orden[i % 7]].map((v, j) => v + (j ? 0 : 34)); const fin = t >= ev.cero;
    const [bx, by, i] = vuelo(Math.min(t, ev.cero), ts, pos, 170);
    ps.forEach(([x, y], k) => { const mio = orden[i % 7] === k, dt = t - (ts[i] ?? 0); Ch.player(ctx, { x: x + (fin ? 0 : U.noise1(t * 0.9, k) * 26), y, s: 2.1, kit: k % 2 ? 'home' : 'away', facing: bx > x ? 1 : -1, pose: fin ? 'stand' : mio && dt < 0.4 ? 'kick' : 'run', kick: clamp(dt / 0.35 + 0.35), phase: t * 9 + k, seed: [5, 8, 14, 16, 36, 43][k] }); });
    balon(ctx, 'antiguo', bx, fin ? 900 : by - 14, 24, t * 6, 905);
    // marcador
    at(ctx, 1130, 180, 1, 0, () => { G.rrect(ctx, -500, -105, 1000, 210, 18, { fill: '#2B3A34', lw: 10, stroke: '#7C4B2B', seed: 40 }); tx(ctx, 'ESCOCIA', -330, 22, 60, { color: '#9FC4F0' }); tx(ctx, 'INGLATERRA', 332, 22, 54, { color: '#FFF8E8' }); at(ctx, 0, 0, fin ? stamp(t, ev.cero) : 1, 0, () => tx(ctx, fin ? '0 - 0' : '-', 0, 34, 104, { fam: 'Bungee', weight: 400, color: '#F2B84B' })); });
    if (fin && t < ev.cero + 0.45) G.rays(ctx, 1130, 180, { n: 24, r0: 130, r1: 130 + 500 * (t - ev.cero), color: '#F2B84B', lw: 10, seed: 41 });
    letrero(ctx, t, 'partido', 'Glasgow', '1872');
  }
  // ---------- 9. por todo el mundo ----------
  let MAPA = null;
  function mundo(ctx, t) {
    G.bg(ctx, '#BFDDE6');
    MAPA = MAPA || Data.map({ region: [-128, -48, 165, 68], x: 40, y: 150, w: 1840, h: 760 });
    Data.drawMap(ctx, MAPA, { highlight: { 'United Kingdom': '#C8392E' }, land: '#EBD9AE', sea: 'rgba(0,0,0,0)', stroke: '#6B5A3C', lw: 2 });
    const o = MAPA.proj(-1.5, 53);
    S.destinos.forEach((d) => {
      const p = MAPA.proj(d.lon, d.lat); if (t < d.t0) return;
      const cx = (o[0] + p[0]) / 2, cy = Math.min(o[1], p[1]) - 60 + (d.lat < 0 ? 130 : 0), u = ease.inOutQuad(clamp((t - d.t0) / (d.t - d.t0)));
      const B = (v) => [(1 - v) ** 2 * o[0] + 2 * v * (1 - v) * cx + v * v * p[0], (1 - v) ** 2 * o[1] + 2 * v * (1 - v) * cy + v * v * p[1]];
      const pts = []; for (let i = 0; i <= 24; i++) pts.push(B(i / 24 * u)); if (u > 0.03) G.line(ctx, pts, { color: '#C8392E', lw: 6, seed: 5, amp: 0.6 });
      const q = B(u), k = t >= d.t ? 1 + 0.6 * pulse(t, d.t, 6) : 0.8; balon(ctx, 'antiguo', q[0], q[1], 24 * k, t * 5 * (u < 1));
      if (t >= d.t) { const izq = d.n === 'Sídney' || d.n === 'Pachuca'; const w = d.n.length * 17 + 36; at(ctx, clamp(p[0], w / 2 + 40, W - w / 2 - 40), p[1] + 58, pop(t, d.t), 0, () => { G.rrect(ctx, -w / 2, -26, w, 50, 12, { fill: '#FFF8E8', lw: 4, seed: 9 }); tx(ctx, d.n, 0, 12, 38, { color: INK }); }); }
    });
    G.ellipse(ctx, o[0], o[1], 15 + hop(t, 7), 15 + hop(t, 7), { fill: '#C8392E', lw: 5, seed: 3 });
    letrero(ctx, t, 'mundo', 'Por todo el mundo', 'en barcos y trenes');
  }
  // ---------- 10. FIFA y primer Mundial ----------
  const URU = (i) => ({ outfit: 'jersey', shirt: '#7CC3EA', trim: '#FFFFFF', shorts: '#22252E', hairStyle: ['short', 'quiff', 'curlytop', 'short', 'short'][i], hair: ['#1E1714', '#3A241A', '#1E1714', '#7A4B2A', '#1E1714'][i], skin: ['#E6B48C', '#F3D2B3', '#6B4430', '#EBC09A', '#C98A62'][i], number: [9, 5, 8, 10, 7][i], name: '', facialHair: i === 3 ? 'mustache' : 'none' });
  function copa(ctx, x, y, s) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); for (const d of [-1, 1]) G.line(ctx, [[d * 52, -128], [d * 98, -118], [d * 84, -62], [d * 36, -50]], { color: '#D9992B', lw: 13, seed: 80 + d }); G.poly(ctx, [[-62, -150], [62, -150], [46, -62], [14, -36], [14, -8], [-14, -8], [-14, -36], [-46, -62]], { fill: '#F6C443', lw: 5, seed: 82 }); G.rrect(ctx, -46, -10, 92, 34, 4, { fill: '#3E4A6A', lw: 5, seed: 83 }); G.star(ctx, 0, -100, 24, { fill: '#FFF3C4' }); ctx.restore(); }
  function mundial(ctx, t) {
    if (t < ev.uru) {
      G.bg(ctx, '#F3D9C6'); sol(ctx, 420, 420, 90, '#F2A65A'); 
      for (let i = 0; i < 12; i++) G.rrect(ctx, i * 165 - 20, 640 - (i * 37) % 90, 155, 340, 3, { fill: ['#D8C3A5', '#CDB295', '#E3CFB0'][i % 3], lw: 4, seed: 20 + i });
      suelo(ctx, 850, '#B9A88C', 17);
      const ex = 1480; for (const d of [-1, 1]) G.limb(ctx, [[ex + d * 190, 870], [ex + d * 95, 610], [ex + d * 40, 380], [ex + d * 8, 120]], { color: '#8A6A50', lw: 22, outline: 4, seed: 40 + d });
      [[300, 34], [430, 56], [610, 100], [740, 142]].forEach(([y, w], i) => G.rrect(ctx, ex - w, y, w * 2, 22, 3, { fill: '#8A6A50', lw: 4, seed: 44 + i })); G.line(ctx, [[ex, 130], [ex, 60]], { lw: 8, color: '#8A6A50', seed: 50 });
      at(ctx, 780, 450, stamp(t, ev.fifa), -0.03, () => { G.tornPaper(ctx, -390, -190, 780, 350, { fill: '#FFF8E8', seed: 51 }); tx(ctx, 'FIFA', 0, 10, 190, { fam: 'Bungee', weight: 400, color: '#27508A' }); tx(ctx, 'París, 21 de mayo de 1904', 0, 98, 58, { fam: 'Patrick Hand', weight: 400, color: INK }); });
      letrero(ctx, t, 'mundial', 'París', '1904'); return;
    }
    const gana = t >= ev.gana;
    G.bg(ctx, '#A9DCF2'); if (gana) G.rays(ctx, 960, 480, { n: 36, r0: 120, r1: 1500, color: 'rgba(255,255,255,0.5)', lw: 20, seed: 9, spin: (t - ev.gana) * 0.25 });
    publico(ctx, 400, 5, t, ['#7CC3EA', '#FFFFFF', '#5AA6D6', '#F2B84B', '#3A3F55'], 7);
    G.poly(ctx, [[-60, 630], [W + 60, 630], [W + 60, 1140], [-60, 1140]], { fill: '#5FAE5C', lw: 5, seed: 20 });
    for (let i = 0; i < 5; i++) { if (i === 2) continue; const x = 260 + i * 350; P(ctx, { x, y: 930 - (gana ? hop(t + i * 0.1, 46) : hop(t + i * 0.1, 8)), s: 0.98, style: URU(i), gesture: gana ? 'cheer' : ['akimbo', 'wave', 0, 'wave', 'akimbo'][i], eyes: gana ? 'happy' : 'normal', mouth: gana ? 'open' : 'smile', seed: 100 + i * 30 }); }
    const y = 940 - (gana ? hop(t, 40) : 0); P(ctx, { x: 960, y, s: 1.08, style: URU(2), ...(gana ? { handL: [-58, -455], handR: [58, -455] } : { gesture: 'akimbo' }), eyes: gana ? 'happy' : 'normal', mouth: gana ? 'open' : 'smile', seed: 160 });
    if (gana) copa(ctx, 960, y - 545, 1.1);
    if (!gana || t < ev.gana) at(ctx, 1160, 230, stamp(t, ev.uru), -0.02, () => { tx(ctx, 'Uruguay 1930', 0, 0, 150, { color: '#FFFFFF', stroke: INK, strokeW: 16 }); tx(ctx, 'primer Mundial', 0, 90, 74, { color: '#F2B84B', stroke: INK, strokeW: 10 }); });
    else { [430, 1490].forEach((x, i) => tx(ctx, ['Uruguay', '¡campeón!'][i], x, 260, 120, { color: i ? '#F2B84B' : '#FFFFFF', stroke: INK, strokeW: 14 })); G.confetti(ctx, t, ev.gana, { n: 200, seed: 8 }); }
    if (!gana || t < ev.gana) letrero(ctx, t, 'mundial', 'Montevideo', '1930');
  }
  // ---------- 11. final ----------
  const FILA = [['cuero', () => SOLD('#C8392E')], ['hule', () => JUG('#2C8C86', '#A8683F')], ['vejiga', () => PUEBLO[4]], ['antiguo', () => ({ ...EQA, outfit: 'suit', robe: '#2C3550' })], ['moderno', () => NINA]];
  function final(ctx, t) {
    const fin = t >= ev.fin;
    G.bg(ctx, fin ? '#F2B84B' : '#CDE8EE');
    if (fin) {
      G.rays(ctx, 960, 540, { n: 40, r0: 100, r1: 1500, color: 'rgba(255,248,232,0.6)', lw: 24, seed: 9, spin: (t - ev.fin) * 0.2 });
      at(ctx, 960, 400, stamp(t, ev.fin), -0.03, () => { tx(ctx, '¡A jugar!', 0, 60, 260, { color: '#FFF8E8', stroke: INK, strokeW: 22 }); });
      ['cuero', 'hule', 'vejiga', 'antiguo', 'moderno'].forEach((k, i) => balon(ctx, k, 460 + i * 250, 740 - hop(t + i * 0.09, 60), 82, t * 1.5 + i, 850));
      G.confetti(ctx, t, ev.fin, { n: 220, seed: 5 }); return;
    }
    cerros(ctx, 700, '#8CC7A1', 3); sol(ctx, 1640, 210, 80); suelo(ctx, 800, '#5FAE6B');
    const ts = toques.final, tr = (i) => { const k = i % 8; return k > 4 ? 8 - k : k; }, xs = (i) => 372 + tr(i) * 330;
    let [x, y, i, u] = vuelo(t, ts, (j) => [xs(j), 800], 330); const tipo = FILA[tr(u < 0.5 ? i : i + 1)][0];
    FILA.forEach(([, st], k) => { let f = 0; ts.forEach((q, j) => { if (tr(j) === k) f = Math.max(f, clamp(1 - Math.abs(t - q) / 0.2)); }); P(ctx, { x: 300 + k * 330 - 40, y: 925, s: 0.95, style: st(), feet: [null, [f * 55, -f * 80]], handL: [-105, -225 - f * 40], handR: [105, -225 - f * 40], look: clamp((x - (300 + k * 330)) / 300, -1, 1), eyes: f > 0.3 ? 'happy' : 'normal', mouth: f > 0.3 ? 'open' : 'smile', seed: 100 + k * 30 }); });
    let r = 40, kind = tipo;
    if (t >= ev.patada) { const d = (t - ev.patada) / (ev.fin - ev.patada), e = ease.inCubic(d); [x, y] = [lerp(xs(4), 960, d), lerp(800, 540, d)]; r = 60 + 1400 * e; kind = 'moderno'; }
    if (t >= ev.patada && t < ev.patada + 0.3) G.rays(ctx, xs(4), 800, { n: 20, r0: 60, r1: 200 + 900 * (t - ev.patada), color: '#FFF8E8', lw: 14, seed: 3 });
    const k = pop(t, S.S.final[0] + 0.15); at(ctx, 860, 190, k, -0.02, () => tx(ctx, 'Un juego de miles de años', 0, 0, 120, { color: '#FFF8E8', stroke: INK, strokeW: 14 }));
    balon(ctx, kind, x, y, r, t * 5);
  }

  const ESC_FN = { intro, china, meso, medieval, escuelas, taberna, regla, partido, mundo, mundial, final };
  const BALON = { intro: 'cuero', china: 'cuero', meso: 'hule', medieval: 'vejiga', escuelas: 'antiguo', taberna: 'antiguo', regla: 'antiguo', partido: 'antiguo', mundo: 'antiguo', mundial: 'moderno' };
  globalThis.CAST = { soldado: SOLD('#C8392E'), jugador: JUG('#C8392E', '#A8683F'), pueblo: PUEBLO[0], nina: NINA };
  Studio.film({
    fadeOut: 0.8,
    draw(ctx, t) {
      const id = S.ids.find((k) => t >= S.S[k][0] && t < S.S[k][1]) || 'final', [t0, t1] = S.S[id];
      const hits = [...S.cortes, ev.decreto, ev.fundan, ev.prohibido, ev.cero, ev.uru, ev.gana, ev.patada, ev.fin].filter((c) => t >= c).sort((a, b) => b - a)[0];
      const sh = hits === undefined ? 0 : 13 * Math.exp(-(t - hits) * 8), z = 1.012 + 0.03 * clamp((t - t0) / (t1 - t0));
      ctx.save(); ctx.translate(W / 2 + U.noise1(t * 30, 1) * sh, H / 2 + U.noise1(t * 30, 2) * sh); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2);
      ESC_FN[id](ctx, t); ctx.restore();
      if (hits !== undefined && t - hits < 0.16 && !S.cortes.includes(hits)) { ctx.fillStyle = `rgba(255,255,255,${0.55 * (1 - (t - hits) / 0.16)})`; ctx.fillRect(0, 0, W, H); }
      // el balón de la época vuela hacia la cámara y tapa la pantalla
      const d = t1 - t; if (id !== 'final' && d < 0.42) { const u = 1 - d / 0.42; balon(ctx, BALON[id], lerp(-250, 960, ease.outQuad(u)), lerp(900, 540, u), 90 + 1250 * ease.inCubic(u), u * 4); }
      Subs.draw(ctx, t, S.subtitles, { style: 'box', size: 52, y: 1000 });
    },
  });
})();
