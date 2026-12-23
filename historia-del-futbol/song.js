// LA MÚSICA: cada sonido sale de un evento de score.js.   node song.js
const path = require('path');
const { SR, Bus, OnePole, reverb } = require('./engine/audio/dsp');
const I = require('./engine/audio/instruments');
const MIX = require('./engine/audio/mix');
const Genre = require('./engine/audio/genres');
const Voice = require('./engine/audio/voice');
const sc = require('./score');
const { T, BEAT, DURATION, m, ev, clock, chordAt, S, bars, toques, cortes } = sc;

const N = Math.ceil(DURATION * SR), bus = () => new Bus(N);
const buses = { drums: bus(), bass: bus(), pad: bus(), keys: bus() };
const lead = bus(), fx = bus(), gente = bus(), verb = bus();
const put = (b, x, t, g, pan = 0, wet = 0) => { if (x.L) { b.addStereo(x.L, x.R, t, g); if (wet) verb.addStereo(x.L, x.R, t, g * wet); } else { b.addMono(x, t, g, pan); if (wet) verb.addMono(x, t, g * wet, pan); } };
const bed = (g, id, o = {}) => Genre.play(g, { clock, from: bars[id][0] + (o.desde || 0), to: bars[id][1] - (o.menos || 0), chordAt, buses, ...o });
// melodía: notas en octavos a partir de un compás ('-' = silencio)
const mel = (id, str, fn, g, { cada = 2, bar0 = 0, wet = 0.4, pan = 0 } = {}) => { const [a, b] = bars[id], ns = str.split(' '); const tot = (b - a - bar0) * 4 * cada; for (let i = 0; i < tot; i++) { const n = ns[i % ns.length]; if (n === '-') continue; put(lead, fn(m(n), i), T(a + bar0, i / cada), g, pan, wet); } };

// intro: caja de música y un reloj que retrocede
mel('intro', 'E5 G5 C6 B5 G5 E5 D5 G5', (n) => I.musicBox(n), 0.1, { cada: 2 });
bed('orchestral', 'intro', { gain: 0.45, drums: false });
for (let t = ev.atras; t < S.intro[1] - 0.05; t += BEAT / 2) put(fx, I.woodTick(1 + (t - ev.atras) * 0.2), t, 0.28);
// China: pentatónica en cuerda pulsada
mel('china', 'E4 G4 A4 C5 D5 C5 A4 G4 E5 D5 C5 A4 G4 A4 C5 -', (n, i) => I.guitar(n, 0.5, { bright: 0.8, seed: i % 7 }), 0.3, { pan: -0.2 });
bed('orchestral', 'china', { gain: 0.35, drums: false });
for (let b = bars.china[0]; b < bars.china[1]; b++) { put(buses.drums, I.tom(80, 0.4), T(b, 0), 0.5); put(buses.drums, I.woodTick(0.9), T(b, 1), 0.3); put(buses.drums, I.tom(105, 0.3), T(b, 2.5), 0.35); put(buses.drums, I.woodTick(1.1), T(b, 3), 0.3); }
// Mesoamérica: tambores de madera, sonajas y flauta
mel('meso', 'A4 - C5 A4 G4 - E4 G4 A4 - D5 C5 A4 - - -', (n) => I.triangle(n, 0.32), 0.17, { wet: 0.8, pan: 0.2 });
for (let b = bars.meso[0]; b < bars.meso[1]; b++) for (let s = 0; s < 8; s++) { put(buses.drums, I.shaker(s % 2 ? 0.5 : 1), T(b, s / 2), 0.22, 0.3); if ([0, 3, 4, 6].includes(s)) put(buses.drums, I.logDrum(m(s === 4 ? 'E3' : 'A2'), {}), T(b, s / 2), 0.4, -0.15); if (s === 0 || s === 5) put(buses.drums, I.tom(62, 0.45), T(b, s / 2), 0.55); }
// medieval: danza con bordón y tambor
mel('medieval', 'D5 E5 F5 D5 E5 C5 D5 A4 F5 G5 A5 F5 G5 E5 D5 -', (n, i) => I.guitar(n, 0.35, { bright: 0.9, seed: i % 5 }), 0.27, { pan: 0.15 });
for (let b = bars.medieval[0]; b < bars.medieval[1]; b++) { const cal = T(b) >= ev.decreto - 0.1; put(buses.pad, I.strings(m('D3'), BEAT * 3.9, {}), T(b), 0.09); put(buses.pad, I.strings(m('A3'), BEAT * 3.9, {}), T(b), 0.07); if (!cal) for (const [k, s] of [[0, 'both'], [1.5, 'tilli'], [2, 'dagga'], [3, 'tilli'], [3.5, 'tilli']]) put(buses.drums, I.dhol(s, { seed: b }), T(b, k), 0.35); }
// escuelas, taberna, regla, partido, mundo, mundial y final
bed('boombap', 'escuelas', { gain: 0.6 });
mel('escuelas', 'C5 - E5 - G5 E5 C5 - A4 - C5 - B4 G4 - -', (n) => I.pizz(n), 0.6);
bed('lofi', 'taberna', { gain: 0.65, drums: false });
mel('taberna', 'C4 E4 G4 E4 B3 D4 G4 D4 A3 C4 E4 C4 F3 A3 C4 A3', (n) => I.pizz(n + 12), 0.5);
bed('boombap', 'regla', { gain: 0.65 });
mel('regla', 'G4 - G4 A4 C5 - A4 -', (n) => I.marimba(n), 0.24);
bed('orchestral', 'partido', { gain: 0.65 });
for (let b = bars.partido[0]; b < bars.partido[1]; b++) for (const [k, g] of [[0, 1], [1, 0.6], [1.5, 0.5], [2, 1], [3, 0.6], [3.25, 0.4], [3.5, 0.5]]) put(buses.drums, I.snare({ tone: 200, snap: 0.7, decay: 0.09 }), T(b, k), 0.16 * g, 0.1);
mel('partido', 'C5 - G4 C5 E5 - D5 - C5 - E5 - G5 - - -', (n) => I.brassNote(n, 0.3, { stab: true }), 0.12, { wet: 0.5 });
bed('afrobeats', 'mundo', { gain: 0.8 });
mel('mundo', 'E5 G5 - C6 - G5 A5 -', (n) => I.marimba(n), 0.22);
bed('orchestral', 'mundial', { gain: 0.5, menos: 4, drums: false });
const { kicks } = bed('edm', 'mundial', { gain: 0.75, desde: 2 });
mel('mundial', 'C5 C5 - G5 - E5 F5 G5', (n) => I.brassNote(n, 0.22, { stab: true }), 0.1, { bar0: 2, wet: 0.4 });
bed('orchestral', 'final', { gain: 0.7, menos: 2 });
mel('final', 'E5 G5 C6 B5 G5 E5 D5 G5', (n) => I.musicBox(n), 0.2);

// cada toque de balón es una nota
const esc = ['C5', 'E5', 'G5', 'A5', 'G5', 'E5'];
Object.entries(toques).forEach(([id, ts]) => ts.forEach((t, i) => { put(fx, I.thud(130, 0.07), t, 0.4); put(lead, I.marimba(m(esc[i % 6])), t, 0.28, (i % 2 ? 0.3 : -0.3), 0.4); }));
// el balón que tapa la pantalla en cada cambio de época
for (const t of cortes) { put(fx, I.noiseSweep(0.4, 400, 2600, { q: 1 }), t - 0.52, 0.12); put(fx, I.thud(75, 0.16), t, 1.1); put(buses.drums, I.kick({ punch: 1.3 }), t, 0.9); put(fx, I.clap({ decay: 0.1 }), t, 0.35); }
// golpes de la historia
put(fx, I.pop(900), ev.red, 0.5); put(fx, I.crash(3), ev.red, 0.18);
put(fx, I.bell(m('A5') * 10, 0.8), ev.aro, 0.12); put(fx, I.pop(1300), ev.aro, 0.5); put(fx, I.crash(4), ev.aro, 0.15);
const golpe = (t, k = 1) => { put(fx, I.thud(70, 0.2), t, 1.2 * k); put(fx, I.woodTick(0.6), t, 0.5 * k); put(fx, I.clap({ decay: 0.08 }), t, 0.4 * k); };
golpe(ev.decreto); put(fx, I.timpani(m('D2'), {}), ev.decreto, 0.6);
for (const r of sc.reglas) put(fx, I.pop(700 + Math.round(r.t * 97) % 500), r.t, 0.4);
put(fx, I.boing(), ev.problema, 0.2);
golpe(ev.fundan, 1.2); put(fx, I.crash(6), ev.nace, 0.35);
[m('C4'), m('E4'), m('G4'), m('C5')].forEach((n) => put(lead, I.brassNote(n, 1, {}), ev.nace, 0.11, 0, 0.6));
put(fx, I.whistle(0.4), ev.prohibido + 0.12, 0.16); golpe(ev.prohibido, 1.3);
put(fx, I.pop(1000), ev.camino, 0.4);
golpe(ev.cero, 1.2); put(fx, I.whistle(0.7), ev.cero + 0.5, 0.14);
for (const d of sc.destinos) if (d.t < S.mundo[1] - 0.2) put(fx, I.pop(1100), d.t, 0.4, 0.2);
golpe(ev.fifa, 0.6); golpe(ev.uru, 0.9);
put(fx, I.crash(7), ev.gana, 0.4);
[0, 0.7, 1.3, 2].forEach((d, i) => put(fx, I.fireworkBurst(i + 2, 1), ev.gana + d, 0.22, i % 2 ? 0.5 : -0.5));
// patada final
golpe(ev.patada, 1.5); put(fx, I.crash(8), ev.fin, 0.45); put(fx, I.subBoom(1.2, 80, 34), ev.fin, 0.4);
[m('C4'), m('G4'), m('C5'), m('E5')].forEach((n) => put(lead, I.brassNote(n, 1.7, {}), ev.fin, 0.12, 0, 0.6));
put(buses.drums, I.kick({ punch: 1.2 }), ev.fin, 0.9);

// el público (ruido filtrado + voces)
const { mulberry32 } = require('./engine/util'); const r = mulberry32(11);
const publico = (a, b, g) => { const lp = new OnePole(), hp = new OnePole(), n = Math.floor((b - a) * SR), x = new Float32Array(n); for (let i = 0; i < n; i++) { const t = i / SR, env = Math.min(1, t / 0.4, (b - a - t) / 0.4); x[i] = hp.hp(lp.lp(r() * 2 - 1, 1100), 300) * env * g * (0.8 + 0.2 * Math.sin(t * 2.3)); } gente.addMono(x, a, 1); for (let k = 0; k < (b - a) * 5; k++) gente.addMono(I.voice(52 + Math.floor(r() * 14), 0.4 + r() * 0.4, { syl: ['o', 'e', 'a'][k % 3], type: k % 2 ? 'tenor' : 'alto', seed: k, shout: 0.6 }), a + 0.2 + r() * (b - a - 1), g * 0.35, r() * 1.4 - 0.7); };
publico(S.medieval[0] + 0.1, ev.decreto - 0.25, 0.3);
publico(S.partido[0] + 0.1, S.partido[1], 0.22);
publico(ev.uru + 0.2, S.mundial[1], 0.3); publico(ev.gana, S.mundial[1], 0.5);

// la narración, nivelada, y la música baja debajo de ella
const voz = bus(), hp = new OnePole();
for (const v of sc.vo) { const x = Voice.decode(path.join(__dirname, 'voz', v.id + '.wav')); let s = 0, c = 0; for (const y of x) if (Math.abs(y) > 0.01) { s += y * y; c++; } const g = 0.13 / Math.sqrt(s / c); for (let i = 0; i < x.length; i++) x[i] = hp.hp(x[i] * g, 90); voz.addMono(x, v.at, 1); }
MIX.sidechain([buses.pad, buses.keys], kicks, { depth: 0.4 });
MIX.duck([buses.drums, buses.bass, buses.pad, buses.keys, lead, gente], voz, { depth: 0.68 });
MIX.duck([fx], voz, { depth: 0.3 });
const stems = { ...buses, lead, fx, gente, voz, verb: reverb(verb, { room: 0.72, damp: 0.4 }) };
const GAIN = { drums: 0.7, bass: 0.6, pad: 0.8, keys: 0.8, lead: 0.8, fx: 0.75, gente: 1.5, voz: 2.2, verb: 0.35 };
const mix = MIX.mixdown(stems, GAIN, { stemDir: process.env.STEMS ? path.join(__dirname, 'out') : null });
MIX.highpass(mix, 28); MIX.fadeOut(mix, DURATION - 1, DURATION);
const res = MIX.master(mix, 0.8, undefined, { lufs: -14 });
MIX.writeWav(path.join(__dirname, 'out', 'music.wav'), mix);
console.log(`out/music.wav ${DURATION.toFixed(1)}s ${res.lufs.toFixed(1)} LUFS`);
