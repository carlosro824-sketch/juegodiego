import * as T from 'three'
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js'
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js'
const { sin, cos, PI, min, max, abs, exp } = Math
const AZ = '#203F99', NV = '#261F46', TQ = '#09ABDD', BL = '#F9FAFA'
const cl = x => min(1, max(0, x)), ez = x => (x = cl(x), x * x * (3 - 2 * x)), lerp = (a, b, u) => a + (b - a) * u
const pop = x => (x = cl(x), 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2), inn = x => cl(x) ** 3
const TS = [10.75, 13.55, 16.35], FALL = 21.15, CARD = 22.65, HITS = [.5, ...TS, FALL]
const CAM = [[0, 3.8, 3.2, 13, 0, 2.7, 0], [2.2, 2.4, 2.6, 11.8, 0, 2.1, 0], [4, -2.2, 3, 15.5, 0, 2.1, 0], [7.4, -.6, 2.6, 14.4, 0, 1.9, 0], [9.6, 4.4, 3.2, 12, 0, 1.6, 0],
 [12.8, 2.4, 2.8, 13, 0, 1.9, 0], [15.6, -3, 3.4, 15, 0, 2.45, 0], [18, 2.4, 4, 17.6, 0, 2.9, 0], [20.4, .6, 3.4, 17.2, 0, 2.9, 0], [23.2, -2.4, 2.2, 15.5, .4, 2.4, 0]]
const CAPS = [[4.2, 3.2, 'UN CONTRATO|*PRIVADO*|NO TE PROTEGE|FRENTE A *TERCEROS*'], [7.9, 2.09, 'ANTES DE PAGAR|REVISA *3 COSAS*'],
 [10.4, 2.46, 'QUE QUIEN VENDE|SEA EL *DUEÑO*|EN LA *ESCRITURA*'], [13.2, 2.44, 'QUE ESTÉ *INSCRITA*|EN EL REGISTRO|*PÚBLICO*'],
 [16, 4.23, 'CERTIFICADO DE|*LIBERTAD DE GRAVAMEN*|AHÍ SALEN|*HIPOTECAS*|Y *EMBARGOS*'], [20.7, 1.75, '¿FALTA UNO?|*NO FIRMES*']]
window.initFilm = async (W, H) => {
 const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }), S = new T.Scene(), cam = new T.PerspectiveCamera(38, W / H, .1, 200), K = W / 1080
 document.body.appendChild(R.domElement); R.setSize(W, H); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.autoClear = false
 S.environment = new T.PMREMGenerator(R).fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .42; S.fog = new T.Fog(NV, 18, 48)
 const logo = new Image(); logo.src = '/logo.png'; await logo.decode()
 const mat = (color, o = {}) => new T.MeshStandardMaterial({ color, roughness: .5, ...o })
 const mesh = (g, m, x = 0, y = 0, z = 0, p = S) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o }
 const box = (w, h, d, r = .04) => new RoundedBoxGeometry(w, h, d, 3, r)
 const paint = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d')); const x = new T.CanvasTexture(c); x.colorSpace = T.SRGBColorSpace; x.anisotropy = 8; return x }
 const txt = (g, s, x, y, px, col, al = 'center', wt = 900) => { g.font = `${wt} ${px}px Inter`; g.textAlign = al; g.textBaseline = 'middle'; g.fillStyle = col; g.fillText(s, x, y) }
 const mW = mat(BL), mA = mat(AZ, { roughness: .38 }), mT = mat(TQ), mN = mat(NV), glass = mat(BL, { emissive: BL, emissiveIntensity: .9 })
 const sun = new T.DirectionalLight(BL, 2.5); sun.position.set(6, 13, 9); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 5; sun.shadow.bias = -.0006
 Object.assign(sun.shadow.camera, { left: -8, right: 8, top: 9, bottom: -6 }); S.add(sun)
 const rim = new T.PointLight(TQ, 90, 30); rim.position.set(-5, 5, -5); S.add(rim)
 S.background = paint(4, 512, g => { const l = g.createLinearGradient(0, 0, 0, 512); l.addColorStop(0, NV); l.addColorStop(.62, AZ); l.addColorStop(1, NV); g.fillStyle = l; g.fillRect(0, 0, 4, 512) })
 mesh(new T.CylinderGeometry(5.2, 5.4, .5, 96), mA, 0, -.25); mesh(new T.CylinderGeometry(5.6, 5.7, .22, 96), mT, 0, -.5); mesh(new T.CircleGeometry(60, 64), mN, 0, -.7).rotation.x = -PI / 2
 for (const [x, z, s] of [[-3.5, -1.5, 1.1], [3.6, -1.9, 1.3], [-2.9, -3.1, 1.5], [2.5, -3.5, 1], [-4.3, .3, .7], [4.4, .1, .75]]) {
  mesh(new T.CylinderGeometry(.09 * s, .12 * s, .6 * s), mN, x, .3 * s, z); for (let i = 0; i < 3; i++) mesh(new T.ConeGeometry((.62 - i * .14) * s, .8 * s, 9), mT, x, (.85 + i * .42) * s, z)
 }
 const rnd = (s => () => (s = (s * 16807) % 2147483647) / 2147483647)(7)
 const bokeh = Array.from({ length: 60 }, (_, i) => { const m = mesh(new T.SphereGeometry(.03 + rnd() * .07, 8, 8), new T.MeshBasicMaterial({ color: i % 3 ? TQ : BL, transparent: true, opacity: .55 }), (rnd() - .5) * 20, rnd() * 11, -3 - rnd() * 10); m.castShadow = false; m.p = rnd() * 6; return m })

 const top = new T.Group(), house = new T.Group(), parts = []; S.add(top); top.add(house)
 const part = (o, ...e) => { house.attach(o); o.b = o.position.clone(); o.r = o.rotation.clone(); o.e = e; parts.push(o); return o }
 const gable = new T.Shape([[-1.3, 0], [1.3, 0], [1.3, 1.5], [0, 2.6], [-1.3, 1.5]].map(p => new T.Vector2(...p))), gg = new T.ExtrudeGeometry(gable, { depth: .12, bevelEnabled: false })
 const win = (x, y, z, p, ry = 0, s = 1) => { const g = new T.Group(); g.position.set(x, y, z); g.rotation.y = ry; p.add(g); mesh(box(.62 * s, .66 * s, .08), mN, 0, 0, 0, g); for (const i of [-1, 1]) for (const j of [-1, 1]) mesh(box(.24 * s, .26 * s, .06, .01), glass, i * .14 * s, j * .15 * s, .03, g) }
 part(mesh(box(2.9, .14, 2.8), mN, 0, .07, 0, house), 0, 0, 0, 0, 0, 0)
 const F = part(mesh(gg, mW, 0, .12, 1.1, house), .3, .2, 1.5, -.25, .2, .05); win(-.72, .88, .13, F); win(.72, .88, .13, F); win(0, 1.8, .13, F, 0, .8)
 part(mesh(gg, mW, 0, .12, -1.2, house), 0, .8, -1.6, .3, 0, 0)
 for (const s of [-1, 1]) { const w = part(mesh(box(.12, 1.5, 2.2, .01), mW, s * 1.24, .87, 0, house), s * 1.05, .35, 0, 0, s * .3, -s * .3); win(s * .07, 0, 0, w, s * PI / 2)
  const r = mesh(box(2.05, .13, 2.95, .03), mA, s * .78, 2.13, 0, house); r.rotation.z = -s * .702; part(r, s * .75, 1.35 + s * .25, 0, .15, s * .3, -s * .35) }
 const ch = mesh(box(.36, .95, .36, .02), mN, .72, 2.55, -.5, house); part(ch, .5, 2.1, -.3, .4, .5, .5)
 const door = mesh(box(.5, .95, .1), mT, 0, .6, 1.25, house); mesh(new T.SphereGeometry(.04, 12, 12), mW, .16, 0, .07, door); part(door, -.5, -.05, 1.1, -.3, -.7, .15)

 const slab = [['1', 'DUEÑO EN', 'ESCRITURA', AZ, BL, TQ], ['2', 'REGISTRO', 'PÚBLICO', TQ, BL, NV], ['3', 'LIBERTAD DE', 'GRAVAMEN', BL, NV, AZ]].map(([n, a, b, bg, fg, nc], i) => {
  const g = new T.Group(); mesh(box(3.5, .98, 2.9, .07), mat(bg, { roughness: .4 }), 0, .49, 0, g); (i == 2 ? top : S).add(g)
  mesh(new T.PlaneGeometry(3.3, .86), new T.MeshBasicMaterial({ transparent: true, map: paint(1320, 344, c => {
   c.fillStyle = nc; c.beginPath(); c.arc(170, 172, 128, 0, 7); c.fill(); txt(c, n, 170, 182, 190, BL); txt(c, a, 340, 105, 112, fg, 'left'); txt(c, b, 340, 238, 132, fg, 'left') }) }), 0, .49, 1.456, g).castShadow = false
  g.ck = mesh(new T.CircleGeometry(.36, 40), new T.MeshBasicMaterial({ transparent: true, map: paint(256, 256, c => {
   c.fillStyle = BL; c.fillRect(0, 0, 256, 256); c.fillStyle = i == 1 ? NV : i ? TQ : AZ; c.beginPath(); c.arc(128, 128, 112, 0, 7); c.fill(); c.strokeStyle = BL; c.lineWidth = 34; c.lineCap = c.lineJoin = 'round'; c.beginPath(); c.moveTo(74, 132); c.lineTo(114, 172); c.lineTo(186, 90); c.stroke() }) }), 1.6, .98, 1.6, g); g.ck.castShadow = false
  return g })

 const doc = new T.Group(); S.add(doc)
 mesh(box(2.9, 3.8, .05, .02), mW, 0, 0, 0, doc)
 mesh(new T.PlaneGeometry(2.9, 3.8), new T.MeshBasicMaterial({ transparent: true, map: paint(870, 1140, c => {
  txt(c, 'CONTRATO PRIVADO', 435, 120, 72, NV); txt(c, 'DE COMPRAVENTA', 435, 200, 60, AZ); c.fillStyle = TQ; c.fillRect(90, 255, 690, 8); c.fillStyle = NV; c.globalAlpha = .25
  for (let i = 0; i < 11; i++) c.fillRect(90, 320 + i * 48, i % 4 == 3 ? 430 : 690, 16); c.globalAlpha = 1; for (const x of [90, 500]) { c.fillRect(x, 1010, 280, 5); txt(c, x < 99 ? 'Vendedor' : 'Comprador', x + 140, 1048, 38, NV, 'center', 600)
   c.strokeStyle = AZ; c.lineWidth = 7; c.beginPath(); for (let k = 0; k < 60; k++) c.lineTo(x + 40 + k * 3.4, 965 + sin(k * .55 + x) * 30 * cos(k * .13)); c.stroke() } }) }), 0, 0, .03, doc).castShadow = false
 const seal = mesh(new T.PlaneGeometry(2.7, 1.05), new T.MeshBasicMaterial({ transparent: true, map: paint(1080, 420, c => { c.fillStyle = AZ; c.beginPath(); c.roundRect(14, 14, 1052, 392, 50); c.fill(); c.strokeStyle = BL; c.lineWidth = 12; c.beginPath(); c.roundRect(40, 40, 1000, 340, 34); c.stroke(); txt(c, 'NO BASTA', 540, 220, 190, BL) }) }), 0, -.1, .12, doc); seal.castShadow = false; seal.rotation.z = .2

 const dust = Array.from({ length: 34 }, (_, i) => { const m = mesh(new T.IcosahedronGeometry(.05 + rnd() * .09, 0), i % 2 ? mW : mT); m.a = i / 34 * 2 * PI + rnd() * .2; m.v = 2 + rnd() * 3; m.u = 1.5 + rnd() * 3; return m })

 const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d'), ot = new T.CanvasTexture(cv); ot.colorSpace = T.SRGBColorSpace
 const O = new T.Scene(), oc = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1); O.add(new T.Mesh(new T.PlaneGeometry(2, 2), new T.MeshBasicMaterial({ map: ot, transparent: true, depthTest: false }))); O.children[0].frustumCulled = false
 const rich = (s, x, y, px, sc = 1, rot = 0) => {
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(sc, sc); g.font = `900 ${px}px Inter`; const w = g.measureText(s.replaceAll('*', '')).width, f = min(1, 960 / w); g.scale(f, f); g.textAlign = 'left'; g.textBaseline = 'middle'; g.lineJoin = 'round'
  for (const st of [1, 0]) { let u = -w / 2; s.split('*').forEach((p, i) => { g.lineWidth = px * .24; g.strokeStyle = NV; g.fillStyle = i % 2 ? TQ : BL; st ? g.strokeText(p, u, 0) : g.fillText(p, u, 0); u += g.measureText(p).width }) } g.restore() }
 const pill = (x, y, w, h, r, c) => { g.fillStyle = c; g.beginPath(); g.roundRect(x - w / 2, y - h / 2, w, h, r); g.fill() }
 const logoAt = (x, y, w) => { const h = w * logo.height / logo.width; g.globalCompositeOperation = 'multiply'; g.drawImage(logo, x - w / 2, y - h / 2, w, h); g.globalCompositeOperation = 'source-over' }

 const overlay = t => {
  g.setTransform(K, 0, 0, K, 0, 0); g.clearRect(0, 0, 1080, 1920)
  let v = g.createLinearGradient(0, 0, 0, 1920); v.addColorStop(0, NV + 'cc'); v.addColorStop(.28, NV + '00'); v.addColorStop(.62, NV + '00'); v.addColorStop(1, NV + 'cc'); g.fillStyle = v; g.fillRect(0, 0, 1080, 1920)
  pill(540, 190, 250, 142, 26, BL); logoAt(540, 190, 214)
  if (t < 2.2) { const s = 1 + .012 * sin(t * 6); rich('PUEDES PAGAR', 540, 360, 112, s); rich('TU CASA *COMPLETA…*', 540, 480, 112, s) }
  else if (t < 4.05) { rich('Y AUN ASÍ', 540, 360, 112, lerp(1.6, 1, pop((t - 2.2) / .25))); if (t > 2.85) rich('*PERDERLA*', 540, 510, 190, lerp(2.2, 1, pop((t - 2.85) / .25)), -.04) }
  if (t > 8 && t < 20.6) { const a = pop((t - 8) / .35); g.save(); g.translate(0, (a - 1) * 400); rich('REVISA ESTO *ANTES DE PAGAR*', 540, 335, 62); TS.forEach((s, i) => { pill(540 + (i - 1) * 250, 410, 230, 16, 8, BL + '55'); const f = cl((t - s) / 2.2); f && pill(540 + (i - 1) * 250 - 115 * (1 - f), 410, 230 * f, 16, 8, TQ) }); g.restore() }
  for (const [t0, d, s] of CAPS) if (t >= t0 && t < t0 + d + .3) { const c = s.split('|'), n = c.map(x => x.length + 3), tot = n.reduce((a, b) => a + b); let u = t0; c.forEach((x, i) => { const e = i == c.length - 1 ? t0 + d + .3 : u + d * n[i] / tot; if (t >= u && t < e) rich(x, 540, 1500, 104, lerp(.7, 1, pop((t - u) / .16))); u = e }) }
  if (t > CARD) {
   const q = t - CARD, P = d => pop((q - d) / .4); g.save(); g.beginPath(); g.arc(540, 1000, 1200 * ez(q / .45), 0, 7); g.clip(); g.fillStyle = BL; g.fillRect(0, 0, 1080, 1920); pill(540, 0, 1080, 36, 0, AZ); pill(540, 1920, 1080, 36, 0, AZ)
   const Z = (y, a, f) => { if (a > 0) { g.save(); g.translate(540, y); g.scale(a, a); f(); g.restore() } }
   Z(330, P(.25), () => { txt(g, '¿VAS A COMPRAR?', 0, 0, 104, NV) }); Z(450, P(.4), () => txt(g, 'Llama antes de firmar', 0, 0, 74, TQ, 'center', 800))
   Z(780, P(.6), () => logoAt(0, 0, 860))
   Z(1170, P(1) * (1 + .025 * sin(max(0, q - 1.4) * 7)), () => { pill(0, 0, 880, 176, 88, AZ); txt(g, '55 8848 5444', 0, 6, 112, BL) })
   Z(1335, P(1.3), () => txt(g, 'ruzinmobiliaria.mx', 0, 0, 62, NV, 'center', 800)); Z(1420, P(1.4), () => txt(g, 'inmobiliariaruz@gmail.com', 0, 0, 48, NV, 'center', 600))
   Z(1510, P(1.5), () => { txt(g, 'Miguel Ángel de Quevedo 443-24', 0, 0, 36, NV, 'center', 500); txt(g, 'Col. Romero de Terreros, Coyoacán, CDMX', 0, 48, 36, NV, 'center', 500) })
   Z(1640, P(1.6), () => txt(g, 'Información general. No sustituye asesoría legal.', 0, 0, 30, NV, 'center', 400)); g.restore() }
  ot.needsUpdate = true }

 const draw = t => {
  const i = max(0, CAM.findLastIndex(c => c[0] <= t)), a = CAM[i], b = CAM[min(i + 1, CAM.length - 1)], u = b == a ? 0 : ez((t - a[0]) / (b[0] - a[0])), p = a.map((x, k) => lerp(x, b[k], u))
  let hit = -1; HITS.forEach((h, k) => { if (t >= h) hit = k }); const ht = hit < 0 ? 9 : t - HITS[hit], sh = exp(-ht * 9) * .16
  cam.position.set(p[1] + sin(t * 71) * sh, p[2] + sin(t * 93) * sh, p[3]); cam.lookAt(p[4], p[5] + cos(t * 83) * sh * .6, p[6])
  const e = pop((t - 2.8) / .5) * (1 - ez((t - 8.1) / .9)), lift = TS.map(s => pop((t - s + .4) / .4)), out = ez((t - 20.75) / .32), drop = inn((t - 20.95) / .2)
  for (const o of parts) { const [x, y, z, rx, ry, rz] = o.e, w = e * (1 + .06 * sin(t * 2 + x * 5)); o.position.set(o.b.x + x * w, o.b.y + y * w + .06 * e * sin(t * 2.3 + z * 3), o.b.z + z * w); o.rotation.set(o.r.x + rx * w, o.r.y + ry * w, o.r.z + rz * w) }
  const land = t < .5 ? 1.5 * (1 - (t / .5) ** 2) : .28 * abs(sin((t - .5) * 9)) * exp(-(t - .5) * 7)
  house.position.y = land + lift[2]; const sq = exp(-ht * 10) * sin(ht * 40) * .05; house.scale.set(1 - sq, 1 + sq, 1 - sq)
  const tip = inn((t - FALL) / 1.9); top.position.set(tip * 1.6, lift[0] + lift[1] - drop - .1 * tip, 0); top.rotation.z = -tip * .85 + (t > FALL ? .05 * sin(ht * 14) * exp(-ht * 2) : 0)
  slab.forEach((s, k) => { const x = 1 - ez((t - TS[k] + .3) / .3); s.visible = x < 1; s.position.set((k % 2 ? -11 : 11) * x + (k == 1 ? out * 12 : 0), k == 2 ? 0 : k, 0); s.ck.scale.setScalar(max(.001, pop((t - TS[k] - 1.3) / .3))) })
  const di = pop((t - 4.05) / .5), dx = inn((t - 7.6) / .5); doc.visible = t > 4.05 && t < 8.15; doc.position.set(-.3 - dx * 5, lerp(-4, 2.3, di) + dx * 7, 3.6); doc.rotation.set(-.05, -.2 + .1 * sin(t) + (1 - di) * 1.6, .04 * sin(t * 1.3) + dx * 1.5)
  seal.visible = t > 5.75; seal.scale.setScalar(lerp(3, 1, cl((t - 5.75) / .14)))
  glass.emissiveIntensity = t > 20.95 ? .25 + .6 * (sin(t * 60) > .3 && t < 21.7) : .9 - .5 * cl(e)
  bokeh.forEach(m => { m.material.opacity = .3 + .3 * sin(t * 1.4 + m.p); m.scale.setScalar(1 + .3 * sin(t + m.p)) })
  dust.forEach(m => { const L = hit < 0 ? 0 : cl(1 - ht / .8), r = 1.9 + m.v * ht * .8; m.visible = L > 0; m.position.set(cos(m.a) * r, max(.05, m.u * ht - 5 * ht * ht), sin(m.a) * r); m.scale.setScalar(max(.001, L)) })
  overlay(t); R.clear(); if (t < CARD + .5) R.render(S, cam); R.clearDepth(); R.render(O, oc) }
 return { draw, gl: R.getContext() }
}
