// VOXTOON PRO CAST: real 3D characters (sculpted head, eyeballs + lids, brow and lip rig, IK arms, fingers).
// Used by the pro sets (io_pro.js). makeActor(THREE, spec, env) -> { root, meshes, decals, pose(p) }
// Local axes: +z = where the character faces, y up, metres. Seated: seat height 0.46.
// pose(p): every value is a number that can be blended, see FACES for the expression presets.

const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const ss = (a, b, v) => { const t = cl((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const ga = (v) => Math.exp(-v * v);
const mixN = (a, b, t) => a + (b - a) * t;
const D2R = Math.PI / 180;

// bi/bo inner/outer brow lift, br extra lift of the right brow, bf furrow, lu upper lid (0 wide, .3 normal, 1 shut), ll lower lid,
// sl lid slant (+ sad, - angry), sm smile(-frown), mw mouth width, pr lips pressed, sk smirk, mo resting mouth opening,
// hy/hp/hr head yaw/pitch/roll (deg, + pitch = down), ln lean forward (deg), gx/gy gaze (deg), sh shoulders up, sw sweat, te teeth clenched
export const ZERO = { bi: 0, bo: 0, br: 0, bf: 0, lu: 0.27, ll: 0.12, sl: 0, sm: 0, mw: 0, pr: 0, sk: 0, mo: 0, te: 0, hy: 0, hp: 0, hr: 0, ln: 0, gx: 0, gy: 0, sh: 0, sw: 0, tr: 0 };
const X = (o) => ({ ...ZERO, ...o });
export const FACES = {
  neutral: X({}),
  calm: X({ sm: 0.12, lu: 0.3 }),
  stern: X({ bi: -0.55, bo: 0.05, bf: 0.75, lu: 0.4, ll: 0.32, sl: -0.35, sm: -0.22, pr: 0.45, hp: 4 }),
  ask: X({ bi: 0.1, bo: 0.35, br: 0.25, bf: 0.2, lu: 0.24, sm: 0.05, hp: 2, ln: 4 }),
  doubt: X({ bi: -0.3, bo: 0.0, br: 1.0, bf: 0.5, lu: 0.4, ll: 0.38, sm: -0.05, sk: 0.55, hr: -7, hp: 7, gy: 5, ln: 9 }),
  cold: X({ bi: -0.35, bo: -0.1, bf: 0.5, lu: 0.5, ll: 0.4, sl: -0.2, sm: -0.12, pr: 0.6, hp: 5, gy: 4, ln: 6 }),
  unimpressed: X({ bi: -0.2, bo: -0.15, lu: 0.6, ll: 0.2, sm: -0.45, pr: 0.5, hr: 4, hp: 2 }),
  letdown: X({ bi: 0.25, bo: -0.25, lu: 0.58, ll: 0.15, sl: 0.25, sm: -0.4, pr: 0.55, hp: 12, gy: -8 }),
  knowing: X({ bi: 0.0, bo: 0.25, br: 0.65, lu: 0.42, ll: 0.42, sm: 0.5, sk: 0.55, hr: -5, hp: 4, gy: 3, ln: 6 }),
  confident: X({ bi: 0.15, bo: 0.25, lu: 0.22, ll: 0.2, sm: 0.42, mw: 0.2, hp: -4, sh: -0.2 }),
  startled: X({ bi: 0.75, bo: 0.8, lu: 0.0, ll: 0.0, sm: -0.12, mw: -0.35, mo: 0.16, hp: -5, ln: -5, sh: 0.5 }),
  nervous: X({ bi: 0.85, bo: -0.2, bf: 0.45, lu: 0.12, ll: 0.22, sl: 0.4, sm: -0.3, mw: 0.35, pr: 0.25, hp: 4, sh: 0.55, sw: 0.6 }),
  doubtself: X({ bi: 0.7, bo: -0.3, bf: 0.7, lu: 0.3, ll: 0.3, sl: 0.45, sm: -0.38, mw: 0.1, pr: 0.55, hy: 9, hp: 7, hr: 5, gx: 8, gy: -8, sh: 0.6, sw: 0.8 }),
  panic: X({ bi: 1.0, bo: 0.15, bf: 0.65, lu: 0.03, ll: 0.18, sl: 0.5, sm: -0.45, mw: 0.55, mo: 0.08, te: 0.6, hp: 2, hr: -4, sh: 0.8, sw: 1 }),
  crushed: X({ bi: 0.8, bo: -0.5, bf: 0.35, lu: 0.55, ll: 0.12, sl: 0.6, sm: -0.6, pr: 0.35, hp: 17, gy: -10, ln: 7, sh: -0.4, sw: 0.7 }),
  relief: X({ bi: 0.5, bo: 0.1, lu: 0.4, ll: 0.35, sm: 0.65, mw: 0.35, hp: -3 }),
  // collab reels
  sleep: X({ lu: 1, sm: 0.25, hp: 4 }),
  sleepy: X({ bi: 0.4, bo: -0.3, lu: 0.74, ll: 0.3, sl: 0.35, sm: -0.25, mo: 0.03, hp: 12, hr: 6 }),
  tired: X({ bi: 0.55, bo: -0.35, bf: 0.2, lu: 0.52, ll: 0.4, sl: 0.4, sm: -0.4, hp: 6, hr: -4 }),
  sad: X({ bi: 0.8, bo: -0.4, bf: 0.2, lu: 0.42, ll: 0.1, sl: 0.5, sm: -0.5, hp: 11, gy: -8, sh: -0.3 }),
  tears: X({ bi: 0.9, bo: -0.35, bf: 0.25, lu: 0.4, ll: 0.3, sl: 0.5, sm: -0.45, mw: 0.1, hp: 5, tr: 1 }),
  moved: X({ bi: 0.75, bo: 0.0, lu: 0.4, ll: 0.35, sl: 0.3, sm: 0.4, hp: 2, tr: 0.9 }),
  warm: X({ bi: 0.35, bo: 0.15, lu: 0.36, ll: 0.3, sm: 0.5, mw: 0.1, hp: 2 }),
  // story reels
  leer: X({ bi: -0.35, bo: 0.3, br: 0.7, lu: 0.4, ll: 0.4, sm: 0.7, sk: 0.7, mw: 0.35, hr: -6, hp: 5, ln: 7 }),
  laugh: X({ bi: 0.1, bo: 0.4, lu: 0.55, ll: 0.6, sm: 1, mw: 0.6, mo: 0.55, hp: -7, ln: -3 }),
  angry: X({ bi: -0.95, bo: 0.25, bf: 1, lu: 0.3, ll: 0.35, sl: -0.8, sm: -0.5, pr: 0.4, hp: 5, ln: 5 }),
  rage: X({ bi: -1, bo: 0.3, bf: 1, lu: 0.18, ll: 0.3, sl: -0.9, sm: -0.4, mw: 0.5, te: 0.7, hp: 3, ln: 6 }),
  scared: X({ bi: 1, bo: 0.1, bf: 0.5, lu: 0.02, ll: 0.1, sl: 0.5, sm: -0.5, mw: 0.1, mo: 0.12, hp: 3, sh: 0.8, sw: 0.9 }),
  dizzy: X({ bi: 0.6, bo: 0.2, lu: 0.0, ll: 0, sm: -0.5, mo: 0.4, hr: 16, gx: 14, gy: 10 }),
  happy: X({ bi: 0.2, bo: 0.35, lu: 0.3, ll: 0.4, sm: 0.8, mw: 0.3, hp: -3 }),
  heroic: X({ bi: -0.5, bo: 0.5, br: 0.4, bf: 0.4, lu: 0.35, ll: 0.3, sm: 0.5, sk: 0.7, hp: -6 }),
  resolve: X({ bi: -0.25, bo: 0.15, bf: 0.35, lu: 0.27, ll: 0.3, sm: 0.18, pr: 0.35, hp: -2, ln: 3 }),
};

/** tube with its own radius at every point; ry squashes it along `flat` */
const taper = (THREE, nP, nR = 10) => {
  const g = new THREE.BufferGeometry(), pos = new Float32Array((nP + 2) * nR * 3), uv = new Float32Array((nP + 2) * nR * 2), idx = [];
  for (let i = 0; i < nP + 1; i++) for (let j = 0; j < nR; j++) { const a = i * nR + j, b = i * nR + ((j + 1) % nR), c = a + nR, d = b + nR; idx.push(a, c, b, b, c, d); }
  for (let i = 0; i < nP + 2; i++) for (let j = 0; j < nR; j++) { uv[(i * nR + j) * 2] = j / nR; uv[(i * nR + j) * 2 + 1] = i / (nP + 1); }
  g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.BufferAttribute(uv, 2)); g.setIndex(idx);
  const T = new THREE.Vector3(), N = new THREE.Vector3(), B = new THREE.Vector3();
  g.userData.set = (P, R, up = new THREE.Vector3(0, 0, 1), sq = 1) => {
    for (let k = 0; k < nP + 2; k++) { const i = cl(k - 1, 0, nP - 1), r = k === 0 || k === nP + 1 ? 0.0001 : R[i];
      T.copy(P[Math.min(nP - 1, i + 1)]).sub(P[Math.max(0, i - 1)]).normalize(); B.crossVectors(T, up).normalize(); N.crossVectors(B, T).normalize();
      for (let j = 0; j < nR; j++) { const a = (j / nR) * Math.PI * 2, c = Math.cos(a) * r, s = Math.sin(a) * r * sq, o = (k * nR + j) * 3;
        pos[o] = P[i].x + B.x * c + N.x * s; pos[o + 1] = P[i].y + B.y * c + N.y * s; pos[o + 2] = P[i].z + B.z * c + N.z * s; } }
    g.attributes.position.needsUpdate = true; g.computeVertexNormals(); g.computeBoundingSphere(); };
  return g;
};

export const makeActor = (THREE, S, env = null) => {
  const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), col = (c) => new THREE.Color(c);
  const meshes = [], decals = [];
  const std = (o) => new THREE.MeshStandardMaterial({ roughness: 0.8, metalness: 0, envMap: env, envMapIntensity: 0.5, ...o });
  const add = (par, geo, mat, cast = true) => { const m = new THREE.Mesh(geo, mat); m.castShadow = cast; m.receiveShadow = true; par.add(m); meshes.push(m); return m; };
  const canvasTex = (w, h, draw) => { const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d"); draw && draw(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.userData = { g, c }; return t; };
  const root = new THREE.Group(), torso = new THREE.Group(), neck = new THREE.Group(), head = new THREE.Group();
  root.add(torso); torso.position.set(0, 0.5, 0); torso.add(neck); neck.position.set(0, 0.555, 0.012); neck.add(head); const HS = S.headScale ?? 1.14; head.scale.setScalar(HS); head.position.set(0, 0.17 * HS, 0.018);
  const skinC = col(S.skin), skin = std({ color: 0xffffff, vertexColors: true, roughness: 0.56, envMapIntensity: 0.35, emissive: skinC.clone().multiply(col("#ff9a80")), emissiveIntensity: 0.05 });
  const skinP = std({ color: skinC, roughness: 0.58, envMapIntensity: 0.35, emissive: skinC.clone().multiply(col("#ff9a80")), emissiveIntensity: 0.05 });

  // ---------- head surface: unit direction -> point (head local) ----------
  const K = { rx: 0.128, ry: 0.166, rz: 0.146, jaw: 0.27, nose: 1, cheek: 1, jw: 0.16, ...(S.head || {}) };
  const FP = { open: 0, sm: 0, mw: 0 };
  const surf = (x, y, z, out) => {
    let px = x * K.rx, py = y * K.ry * (1 - 0.055 * ga((y + 1) / 0.3)), pz = z * K.rz; const fr = ss(-0.05, 0.55, z), lo = ss(0.0, -0.95, y);
    px *= 1 - K.jaw * lo * lo * 0.35 + K.jw * ga((y + 0.66) / 0.27); pz *= z < 0 ? 1 - 0.3 * lo : 1 - 0.05 * lo; px *= 1 - 0.05 * ss(0.4, 1, y);
    const ax = Math.abs(x);
    let dz = 0.017 * ga(x / 0.25) * ga((y + 0.84) / 0.17) * fr - 0.012 * ga((ax - 0.37) / 0.2) * ga((y - 0.09) / 0.15) * fr + 0.0045 * ga(x / 0.55) * ga((y - 0.3) / 0.1) * fr + 0.004 * ga(x / 0.32) * ga((y + 0.42) / 0.16) * fr;
    const ny = y < -0.13 ? ga((y + 0.13) / 0.062) : Math.pow(cl(1 - (y + 0.13) / 0.36), 1.25), nw = 0.075 + 0.05 * ga((y + 0.13) / 0.09);
    dz += K.nose * (0.034 * ny * ga(x / nw) + 0.011 * ga((ax - 0.115) / 0.052) * ga((y + 0.155) / 0.055)) * fr;
    const ck = ga((ax - 0.52) / 0.2) * ga((y + 0.2 - 0.05 * FP.sm) / 0.17) * fr, sm = Math.max(0, FP.sm);
    dz += ck * (0.004 * K.cheek + 0.009 * sm); px += Math.sign(x) * ck * 0.005 * sm;
    // jaw drop
    const j = ss(-0.38, -0.58, y) * ss(-0.35, 0.4, z); py -= j * 0.034 * FP.open; pz -= j * 0.01 * FP.open;
    out.x = px; out.y = py; out.z = pz + dz; return out; };
  const a_ = V(), b_ = V(), c_ = V();
  const dirAt = (x, y) => Math.sqrt(Math.max(0.0001, 1 - x * x - y * y));
  const onFace = (x, y, lift, out) => { const e = 0.02; surf(x, y, dirAt(x, y), out); surf(x + e, y, dirAt(x + e, y), a_); surf(x, y + e, dirAt(x, y + e), b_); a_.sub(out); b_.sub(out); c_.crossVectors(a_, b_).normalize(); return out.addScaledVector(c_, lift); };

  const faceG = new THREE.SphereGeometry(1, 168, 128), dirs = faceG.attributes.position.array.slice();
  { const n = dirs.length / 3, C = new Float32Array(n * 3), warm = col(S.skin).multiply(col("#f59a86")), stub = col(S.skin).multiply(col(S.stubble || "#c4b6b0")), t = new THREE.Color();
    for (let i = 0; i < n; i++) { const x = dirs[i * 3], y = dirs[i * 3 + 1], z = dirs[i * 3 + 2], ax = Math.abs(x), f = ss(0, 0.5, z); t.copy(skinC);
      t.lerp(warm, cl(0.42 * ga((ax - 0.5) / 0.2) * ga((y + 0.2) / 0.18) * f + 0.45 * ga(x / 0.12) * ga((y + 0.14) / 0.12) * f));
      const beard = ss(-0.24, -0.45, y) * ss(-0.35, 0.1, z) * (1 - 0.75 * ga(x / 0.24) * ga((y + 0.42) / 0.1)); t.lerp(stub, cl(beard * (S.stubbleK ?? 0.6)));
      t.multiplyScalar(1 - 0.2 * ga((ax - 0.36) / 0.17) * ga((y - 0.08) / 0.11) * f); // socket shade
      C[i * 3] = t.r; C[i * 3 + 1] = t.g; C[i * 3 + 2] = t.b; } faceG.setAttribute("color", new THREE.BufferAttribute(C, 3)); }
  const face = add(head, faceG, skin);
  const deform = (geo, D, fn) => { const p = geo.attributes.position.array, o = V(); for (let i = 0; i < p.length; i += 3) { fn(D[i], D[i + 1], D[i + 2], o); p[i] = o.x; p[i + 1] = o.y; p[i + 2] = o.z; } geo.attributes.position.needsUpdate = true; geo.computeVertexNormals(); geo.computeBoundingSphere();
    // weld the seam normals of the sphere
    const N = geo.attributes.normal.array, W = geo.parameters.widthSegments + 1, H = geo.parameters.heightSegments + 1; for (let r = 0; r < H; r++) { const a = r * W * 3, b = (r * W + W - 1) * 3; for (let k = 0; k < 3; k++) { const m = (N[a + k] + N[b + k]) / 2; N[a + k] = N[b + k] = m; } } };

  // ---------- hair: a shell that dives under the skin at the hairline ----------
  { const hG = new THREE.SphereGeometry(1, 200, 110), HD = hG.attributes.position.array.slice(), h = { top: 0.024, side: 0.011, front: 0.6, quiff: 0.014, part: -0.32, ...(S.hair || {}) }, n = V();
    const line = (az) => { const a = Math.abs(az) / D2R; return a < 38 ? mixN(h.front, h.front - 0.03, a / 38) : a < 62 ? mixN(h.front - 0.03, 0.42, ss(38, 62, a)) : a < 74 ? mixN(0.42, -0.02, ss(62, 72, a)) : a < 90 ? mixN(-0.02, -0.12, ss(74, 90, a)) : a < 112 ? mixN(-0.12, 0.0, ss(90, 104, a)) : mixN(0.0, -0.52, ss(108, 140, a)); };
    const HC = new Float32Array(HD.length), base = col(S.hairCol || "#16100e"), grey = col(S.greyCol || S.hairCol || "#16100e"), t = new THREE.Color();
    deform(hG, HD, (x, y, z, o) => { surf(x, y, z, o); const az = Math.atan2(x, z), m = ss(-0.015, 0.13, y - line(az)), up = ss(0.35, 0.85, y);
      n.set(x / K.rx, y / K.ry, z / K.rz).normalize(); const part = 1 - 0.55 * ga((x - h.part) / 0.035) * ss(0.45, 0.6, y) * ss(-0.5, 0.1, z);
      const st = 0.0009 * Math.sin((x - h.part) * 62 + z * 9 + 2 * Math.sin(z * 7)) * up + 0.0005 * Math.sin(az * 38 + y * 9) * (1 - up);
      const T = (mixN(h.side, h.top, up) + h.quiff * ga((z - 0.62) / 0.3) * up * (0.75 + 0.5 * ss(h.part, 0.5, x)) + st) * part; o.addScaledVector(n, -0.005 + (T + 0.005) * m); });
    for (let i = 0; i < HD.length; i += 3) { const az = Math.abs(Math.atan2(HD[i], HD[i + 2])) / D2R, k = (S.grey || 0) * ss(40, 75, az) * ss(0.75, 0.2, HD[i + 1]) + (S.grey || 0) * 0.25 * (0.5 + 0.5 * Math.sin(HD[i] * 95)) * ss(0.45, 0.75, HD[i + 1]); t.copy(base).lerp(grey, cl(k)); HC[i] = t.r; HC[i + 1] = t.g; HC[i + 2] = t.b; }
    hG.setAttribute("color", new THREE.BufferAttribute(HC, 3)); add(head, hG, std({ vertexColors: true, roughness: 0.5, envMapIntensity: 0.7 })).receiveShadow = false; }

  // ---------- ears ----------
  for (const s of [-1, 1]) { const e = add(head, new THREE.SphereGeometry(1, 24, 18), skinP); e.scale.set(0.015, 0.038, 0.025); e.position.set(s * 0.129, -0.004, -0.012); e.rotation.set(-0.15, s * 0.42, s * -0.12);
    const i = add(head, new THREE.SphereGeometry(1, 18, 14), std({ color: skinC.clone().multiply(col("#f0c8b8")), roughness: 0.7 }), false); i.scale.set(0.008, 0.025, 0.015); i.position.set(s * 0.1395, -0.002, -0.006); i.rotation.copy(e.rotation); }

  // ---------- eyes ----------
  const ER = 0.0325, eyes = [], irisT = canvasTex(256, 256, (g) => { const c = 128, gr = g.createRadialGradient(c, c, 10, c, c, 126); const I = S.iris || ["#1a0c06", "#5a3016", "#2a140a"]; gr.addColorStop(0, I[0]); gr.addColorStop(0.42, I[0]); gr.addColorStop(0.5, I[1]); gr.addColorStop(0.8, I[1]); gr.addColorStop(1, I[2]); g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
    g.globalAlpha = 0.35; for (let i = 0; i < 70; i++) { const a = i * 2.39996; g.strokeStyle = i % 2 ? "#a8683a" : "#2a140a"; g.lineWidth = 2; g.beginPath(); g.moveTo(c + Math.cos(a) * 58, c + Math.sin(a) * 58); g.lineTo(c + Math.cos(a) * 112, c + Math.sin(a) * 112); g.stroke(); } });
  const lidM = std({ color: skinC.clone().multiply(col("#ecc9ba")), roughness: 0.6, envMapIntensity: 0.25, side: THREE.DoubleSide }), lash = std({ color: "#170d0a", roughness: 0.9 });
  for (const s of [-1, 1]) { const E = new THREE.Group(), p = onFace(s * 0.365, 0.075, 0, V()); E.position.set(p.x, p.y, p.z - ER * 0.56); E.rotation.y = s * 0.13; head.add(E);
    const ball = new THREE.Group(); E.add(ball); add(ball, new THREE.SphereGeometry(ER, 36, 26), std({ color: "#f4eee8", roughness: 0.22, envMapIntensity: 0.5 }), false);
    const capG = new THREE.SphereGeometry(ER * 1.012, 36, 14, 0, Math.PI * 2, 0, 0.56); { const u = capG.attributes.uv, q = capG.attributes.position; for (let i = 0; i < u.count; i++) u.setXY(i, 0.5 + q.getX(i) / (ER * 1.08), 0.5 + q.getZ(i) / (ER * 1.08)); } capG.rotateX(Math.PI / 2);
    add(ball, capG, std({ map: irisT, roughness: 0.12, envMapIntensity: 0.9 }), false);
    const spark = new THREE.Mesh(new THREE.SphereGeometry(ER * 0.135, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffffff })); spark.position.set(-ER * 0.24, ER * 0.34, ER * 0.95); spark.scale.z = 0.35; E.add(spark); decals.push(spark);
    const slU = new THREE.Group(), slD = new THREE.Group(); E.add(slU, slD); const R = ER * 1.085;
    const up = add(slU, new THREE.SphereGeometry(R, 36, 18, 0, Math.PI * 2, 0, Math.PI / 2), lidM), dn = add(slD, new THREE.SphereGeometry(R * 0.995, 36, 18, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), lidM);
    const lg = new THREE.TorusGeometry(R * 1.004, 0.0017, 8, 36, Math.PI); lg.rotateX(Math.PI / 2); add(up, lg, lash, false); const lg2 = new THREE.TorusGeometry(R * 1.0, 0.0007, 6, 30, Math.PI); lg2.rotateX(Math.PI / 2); add(dn, lg2, lash, false);
    eyes.push({ s, E, ball, slU, slD, up, dn, spark }); }

  // ---------- brows, moustache ----------
  const browM = std({ color: S.browCol || S.hairCol || "#16100e", roughness: 0.85 }), NB = 12;
  const brows = [-1, 1].map((s) => { const g = taper(THREE, NB, 10); add(head, g, browM, false); return { s, g, P: Array.from({ length: NB }, () => V()) }; });
  const must = S.moustache ? [-1, 1].map((s) => { const g = taper(THREE, NB, 12); add(head, g, std({ color: S.moustache, roughness: 0.8 }), false); return { s, g, P: Array.from({ length: NB }, () => V()) }; }) : [];

  // ---------- mouth: painted lips on a patch that follows the face ----------
  const MU = 26, MV = 18, mG = new THREE.PlaneGeometry(1, 1, MU, MV), mT = canvasTex(640, 480), mouthM = new THREE.Mesh(mG, new THREE.MeshStandardMaterial({ map: mT, transparent: true, depthWrite: false, roughness: 0.5, polygonOffset: true, polygonOffsetFactor: -4 }));
  mouthM.renderOrder = 2; mouthM.receiveShadow = true; head.add(mouthM); decals.push(mouthM);
  const lipC = "#" + col(S.skin).lerp(col(S.lip || "#8e3a34"), 0.42).getHexString(), lipD = "#" + col(S.skin).lerp(col("#5a2020"), 0.62).getHexString(), lipL = "#" + col(S.skin).lerp(col("#d8786a"), 0.45).getHexString();
  let mKey = "";
  const drawMouth = (p) => { const key = [p.o, p.sm, p.mw, p.pr, p.sk, p.te].map((v) => Math.round(v * 60)).join(); if (key === mKey) return; mKey = key;
    const g = mT.userData.g, W = 640, H = 480, cx = 320, cy = 196; g.clearRect(0, 0, W, H);
    const hw = 182 * (1 + 0.24 * p.mw + 0.2 * Math.max(0, p.sm)) , o = Math.max(0, p.o), open = 176 * o, lift = 40 * p.sm;
    const yl = cy - lift - 26 * Math.max(0, p.sk) * 0, yr = cy - lift - 34 * p.sk, xl = cx - hw, xr = cx + hw * (1 + 0.08 * p.sk), mid = cy + 10 * p.sm; // seam
    const curveU = () => { g.bezierCurveTo(cx - hw * 0.5, mid - 7, cx - 26, mid - 9 , cx, mid - 2); g.bezierCurveTo(cx + 26, mid - 9, cx + hw * 0.5, mid - 7, xr, yr); };
    const thick = 1 - 0.55 * p.pr, tU = 21 * thick, tL = 33 * thick;
    // soft shade below the lip + corner dimples
    g.save(); g.filter = "blur(9px)"; g.fillStyle = lipD; g.globalAlpha = 0.3; g.beginPath(); g.ellipse(cx, mid + open + tL + 22, hw * 0.5, 11, 0, 0, 7); g.fill(); g.globalAlpha = 0.22 + 0.4 * Math.abs(p.sm); for (const [x, y] of [[xl - 7, yl], [xr + 7, yr]]) { g.beginPath(); g.ellipse(x, y, 11, 16, 0, 0, 7); g.fill(); } g.restore();
    // lips
    const lg = g.createLinearGradient(0, mid - tU, 0, mid + open + tL); lg.addColorStop(0, lipD); lg.addColorStop(0.35, lipC); lg.addColorStop(0.8, lipL); lg.addColorStop(1, lipC);
    g.beginPath(); g.moveTo(xl, yl); g.bezierCurveTo(cx - hw * 0.55, mid - tU - 6, cx - 34, mid - tU - 14, cx, mid - tU - 3); g.bezierCurveTo(cx + 34, mid - tU - 14, cx + hw * 0.55, mid - tU - 6, xr, yr);
    g.bezierCurveTo(cx + hw * 0.62, mid + open * 1.1 + tL, cx + hw * 0.3, mid + open * 1.16 + tL + 4, cx, mid + open * 1.16 + tL + 4); g.bezierCurveTo(cx - hw * 0.3, mid + open * 1.16 + tL + 4, cx - hw * 0.62, mid + open * 1.1 + tL, xl, yl); g.fillStyle = lg; g.fill();
    // inside
    const inner = () => { g.beginPath(); g.moveTo(xl + 5, yl); curveU(); g.bezierCurveTo(cx + hw * 0.6, mid + open * 1.0, cx + hw * 0.3, mid + open * 1.12, cx, mid + open * 1.12); g.bezierCurveTo(cx - hw * 0.3, mid + open * 1.12, cx - hw * 0.6, mid + open * 1.0, xl + 5, yl); };
    if (open > 5) { g.save(); inner(); g.clip(); g.fillStyle = "#3a0f12"; g.fillRect(0, 0, W, H);
      g.fillStyle = "#b8544e"; g.beginPath(); g.ellipse(cx, mid + open * 1.16, hw * 0.5, open * 0.42, 0, 0, 7); g.fill();
      const th = p.te > 0.05 ? open : Math.min(36, 10 + open * 0.42); g.fillStyle = "#f6f0e6"; g.beginPath(); g.roundRect(cx - hw * 0.8, mid - 34, hw * 1.6, 26 + th, 16); g.fill(); g.strokeStyle = "rgba(120,80,70,0.28)"; g.lineWidth = 2; for (let i = -4; i <= 4; i++) { g.beginPath(); g.moveTo(cx + i * hw * 0.17, mid - 30); g.lineTo(cx + i * hw * 0.17, mid - 8 + th); g.stroke(); }
      if (p.te > 0.05) { g.strokeStyle = "rgba(90,40,36,0.7)"; g.lineWidth = 4; g.beginPath(); g.moveTo(cx - hw, mid + open * 0.5); g.lineTo(cx + hw, mid + open * 0.5); g.stroke(); }
      const sg = g.createLinearGradient(0, mid - 12, 0, mid + 22); sg.addColorStop(0, "rgba(40,8,10,0.6)"); sg.addColorStop(1, "rgba(40,8,10,0)"); g.fillStyle = sg; g.fillRect(0, mid - 40, W, 70); g.restore(); }
    g.beginPath(); g.moveTo(xl, yl); curveU(); g.strokeStyle = "#4a1c1a"; g.lineWidth = open > 5 ? 5 : 7.5 - 1.5 * p.pr; g.lineCap = "round"; g.stroke();
    mT.needsUpdate = true; };

  // ---------- glasses ----------
  if (S.glasses) { const m = std({ color: S.glasses, metalness: 0.85, roughness: 0.28, envMapIntensity: 1.1 }), G = new THREE.Group(); head.add(G); const y0 = 0.004, z0 = 0.148, hw = 0.036, hh = 0.0245, tube = (pts, r, closed) => add(G, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, closed, "centripetal"), 60, r, 8, closed), m, true);
    for (const s of [-1, 1]) { const pts = []; for (let i = 0; i < 28; i++) { const a = (i / 28) * Math.PI * 2, c = Math.cos(a), n = Math.sin(a), e = 0.55; const x = Math.sign(c) * Math.pow(Math.abs(c), e) * hw, y = Math.sign(n) * Math.pow(Math.abs(n), e) * hh; pts.push(V(s * 0.0475 + x, y0 + y - 0.004 * (n < 0 ? 0 : 0), z0 - 0.011 * Math.pow(Math.abs(s * 0.0475 + x) / 0.08, 2) + 0.008 * Math.max(0, -n))); } tube(pts, 0.0017, true);
      const ln = new THREE.Mesh(new THREE.PlaneGeometry(hw * 1.9, hh * 1.9), new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.07, roughness: 0.05, metalness: 0.2, envMap: env, envMapIntensity: 2.2, depthWrite: false })); ln.position.set(s * 0.0475, y0, z0 - 0.003); ln.rotation.y = s * 0.12; ln.renderOrder = 4; G.add(ln); decals.push(ln);
      tube([V(s * 0.083, y0 + 0.012, z0 - 0.013), V(s * 0.112, y0 + 0.014, z0 - 0.045), V(s * 0.133, y0 + 0.016, 0.05), V(s * 0.136, y0 + 0.012, -0.005), V(s * 0.134, y0 - 0.012, -0.03)], 0.0018, false); }
    tube([V(-0.012, y0 + 0.004, z0 + 0.001), V(0, y0 + 0.0095, z0 + 0.006), V(0.012, y0 + 0.004, z0 + 0.001)], 0.0018, false); }

  // ---------- torso ----------
  add(neck, new THREE.CylinderGeometry(0.056, 0.066, 0.16, 28), skinP).position.set(0, 0.02, -0.006);
  const RINGS = [[-0.05, 0.178, 0.128], [0.02, 0.18, 0.13], [0.1, 0.176, 0.126], [0.2, 0.184, 0.127], [0.29, 0.2, 0.13], [0.37, 0.215, 0.128], [0.43, 0.219, 0.118], [0.47, 0.206, 0.106], [0.5, 0.17, 0.092], [0.522, 0.122, 0.08], [0.54, 0.084, 0.072], [0.552, 0.07, 0.068]], wd = S.width ?? 1, dp = S.depth ?? 1;
  const TN = 64, TM = 44, tG = new THREE.BufferGeometry(); { const pos = [], uv = [], idx = [], ring = (t) => { const q = t * (RINGS.length - 1), i = Math.min(RINGS.length - 2, Math.floor(q)), k = q - i, c = (n) => { const p0 = RINGS[Math.max(0, i - 1)][n], p1 = RINGS[i][n], p2 = RINGS[i + 1][n], p3 = RINGS[Math.min(RINGS.length - 1, i + 2)][n]; return 0.5 * (2 * p1 + (p2 - p0) * k + (2 * p0 - 5 * p1 + 4 * p2 - p3) * k * k + (3 * p1 - p0 - 3 * p2 + p3) * k * k * k); }; return [c(0), c(1), c(2)]; };
    for (let r = 0; r <= TM; r++) { const [y, w, d] = ring(r / TM), nk = ss(0.5, 0.54, y); for (let i = 0; i <= TN; i++) { const a = (i / TN) * Math.PI * 2, s = -Math.sin(a), c = -Math.cos(a), e = 0.8; const x = Math.sign(s) * Math.pow(Math.abs(s), e) * w * mixN(wd, 1, nk), z = Math.sign(c) * Math.pow(Math.abs(c), e) * d * mixN(dp, 1, nk) - 0.012 * ss(0.3, 0.5, y); pos.push(x, y, z); uv.push(i / TN, (y + 0.05) / 0.602); } }
    for (let r = 0; r < TM; r++) for (let i = 0; i < TN; i++) { const a = r * (TN + 1) + i, b = a + 1, c = a + TN + 1, d = c + 1; idx.push(a, b, c, b, d, c); }
    tG.setAttribute("position", new THREE.BufferAttribute(new Float32Array(pos), 3)); tG.setAttribute("uv", new THREE.BufferAttribute(new Float32Array(uv), 2)); tG.setIndex(idx); tG.computeVertexNormals(); }
  // cloth painting: u 0.5 = chest centre, v up
  const cloth = (bump) => (g, W, H) => { const B = bump, Y = (v) => (1 - v) * H, fill = (c, b) => { g.fillStyle = B ? b : c; }; fill(S.top, "#808080"); g.fillRect(0, 0, W, H); let sd = 5; const R = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
    g.globalAlpha = B ? 0.35 : 0.05; for (let i = 0; i < 9000; i++) { g.fillStyle = R() > 0.5 ? "#fff" : "#000"; g.fillRect(R() * W, R() * H, 2, 5); } g.globalAlpha = 1;
    // folds: waist and armpits
    g.save(); g.filter = `blur(${B ? 7 : 11}px)`; g.lineCap = "round"; for (const [x0, y0, x1, y1, w] of [[0.27, 0.72, 0.36, 0.5, 13], [0.73, 0.72, 0.64, 0.5, 13], [0.3, 0.26, 0.42, 0.18, 12], [0.7, 0.26, 0.58, 0.18, 12], [0.28, 0.14, 0.44, 0.1, 12], [0.72, 0.14, 0.56, 0.1, 12], [0.1, 0.4, 0.2, 0.28, 14], [0.9, 0.4, 0.8, 0.28, 14]]) { g.strokeStyle = B ? "#3a3a3a" : "rgba(0,0,10,0.28)"; g.lineWidth = w; g.beginPath(); g.moveTo(x0 * W, Y(y0)); g.quadraticCurveTo(((x0 + x1) / 2) * W, Y((y0 + y1) / 2 - 0.05), x1 * W, Y(y1)); g.stroke(); g.strokeStyle = B ? "#c8c8c8" : "rgba(255,255,255,0.09)"; g.beginPath(); g.moveTo(x0 * W, Y(y0) + w * 1.5); g.quadraticCurveTo(((x0 + x1) / 2) * W, Y((y0 + y1) / 2 - 0.05) + w * 1.5, x1 * W, Y(y1) + w * 1.5); g.stroke(); } g.restore();
    const c = W / 2, poly = (pts, f) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(c + x * W, Y(y)) : g.moveTo(c + x * W, Y(y)))); g.closePath(); if (f) { g.fillStyle = f; g.fill(); } }, sh = (fn) => { g.save(); if (!B) { g.shadowColor = "rgba(0,0,12,0.55)"; g.shadowBlur = 16; g.shadowOffsetY = 5; } fn(); g.restore(); };
    const tie = () => { if (!S.tie) return; sh(() => poly([[-0.017, 0.93], [0.017, 0.93], [0.034, 0.42], [0, 0.37], [-0.034, 0.42]], B ? "#a8a8a8" : S.tie)); if (!B) { g.save(); poly([[-0.017, 0.93], [0.017, 0.93], [0.034, 0.42], [0, 0.37], [-0.034, 0.42]]); g.clip(); g.strokeStyle = S.tie2 || "rgba(255,255,255,0.28)"; g.lineWidth = 6; for (let i = 0; i < 26; i++) { g.beginPath(); g.moveTo(c - 60, Y(1) + i * 34); g.lineTo(c + 60, Y(1) + i * 34 - 60); g.stroke(); } g.restore(); } sh(() => poly([[-0.024, 0.965], [0.024, 0.965], [0.015, 0.9], [-0.015, 0.9]], B ? "#c8c8c8" : S.tie)); };
    if (S.suit) { poly([[-0.1, 1.0], [0.1, 1.0], [0.012, 0.4], [-0.012, 0.4]], B ? "#707070" : S.shirt); tie();
      for (const s of [-1, 1]) { sh(() => poly([[s * 0.075, 1.0], [s * 0.15, 0.93], [s * 0.168, 0.79], [s * 0.128, 0.785], [s * 0.142, 0.75], [s * 0.004, 0.385], [s * 0.03, 0.62]], B ? "#b4b4b4" : S.lapel)); if (!B) { g.strokeStyle = "rgba(0,0,10,0.5)"; g.lineWidth = 3; g.stroke(); } }
      g.strokeStyle = B ? "#404040" : "rgba(0,0,8,0.6)"; g.lineWidth = 5; g.beginPath(); g.moveTo(c + 3, Y(0.385)); g.lineTo(c + 12, Y(0)); g.stroke(); for (const v of [0.35, 0.2]) { g.fillStyle = B ? "#e8e8e8" : "#0d1018"; g.beginPath(); g.arc(c - 9, Y(v), 11, 0, 7); g.fill(); if (!B) { g.strokeStyle = "rgba(255,255,255,0.25)"; g.lineWidth = 2; g.stroke(); } }
      sh(() => poly([[0.175, 0.66], [0.255, 0.68], [0.255, 0.655], [0.175, 0.635]], B ? "#b0b0b0" : S.lapel)); if (S.square) sh(() => poly([[0.185, 0.668], [0.205, 0.72], [0.22, 0.688], [0.238, 0.715], [0.246, 0.682]], B ? "#c0c0c0" : S.square)); }
    else { g.strokeStyle = B ? "#505050" : "rgba(20,40,70,0.3)"; g.lineWidth = 4; for (const d of [-0.02, 0.02]) { g.beginPath(); g.moveTo(c + d * W, Y(1)); g.lineTo(c + d * W, Y(0)); g.stroke(); } for (let i = 0; i < 6; i++) { g.fillStyle = B ? "#d8d8d8" : "#f4f6f8"; g.beginPath(); g.arc(c, Y(0.36 - i * 0.11), 8, 0, 7); g.fill(); } tie();
      sh(() => { g.strokeStyle = B ? "#505050" : "rgba(20,40,70,0.38)"; g.lineWidth = 4; g.strokeRect(c + 0.115 * W, Y(0.68), 0.1 * W, 0.16 * H); }); if (S.belt) { g.fillStyle = B ? "#a0a0a0" : S.belt; g.fillRect(0, Y(0.1), W, 0.1 * H); } } };
  const bodyM = std({ map: canvasTex(2048, 1024, cloth(false)), bumpMap: (() => { const t = canvasTex(2048, 1024, cloth(true)); t.colorSpace = THREE.NoColorSpace; return t; })(), bumpScale: 1.6, roughness: S.suit ? 0.86 : 0.8, envMapIntensity: 0.25 });
  add(torso, tG, bodyM);
  // collar: one folded leaf per side wrapped round the neck, and a real tie knot between the points
  { const front = (x, y) => { let i = 0; while (i < RINGS.length - 2 && y > RINGS[i + 1][0]) i++; const k = cl((y - RINGS[i][0]) / (RINGS[i + 1][0] - RINGS[i][0])), nk = ss(0.5, 0.54, y), w = mixN(RINGS[i][1], RINGS[i + 1][1], k) * mixN(wd, 1, nk), d = mixN(RINGS[i][2], RINGS[i + 1][2], k) * mixN(dp, 1, nk), q = Math.pow(cl(Math.abs(x) / w), 1.25); return d * Math.pow(Math.sqrt(1 - q * q), 0.8) - 0.012 * ss(0.3, 0.5, y); };
    const collM = std({ color: 0xffffff, vertexColors: true, roughness: 0.8, envMapIntensity: 0.2, side: THREE.DoubleSide }), shC = col(S.shirt).multiplyScalar(0.8), t = new THREE.Color(), NU = 40, NV = 10;
    const tip = V(0.05, 0.492, 0); tip.z = front(tip.x, tip.y) + 0.009;
    for (const s of [-1, 1]) { const pos = [], cc = [], idx = []; for (let i = 0; i <= NU; i++) { const u = i / NU, a = mixN(0.16, Math.PI, Math.pow(u, 0.9)), b = ss(0, 0.42, u); const top = V(Math.sin(a) * 0.0735, 0.584 + 0.01 * u, Math.cos(a) * 0.0755 + 0.004), out = V(Math.sin(a) * 0.098, 0.543 + 0.008 * u, Math.cos(a) * 0.094 + 0.002), e = tip.clone().lerp(out, b);
        for (let j = 0; j <= NV; j++) { const v = j / NV, p = top.clone().lerp(e, v), bulge = 0.007 * Math.sin(v * Math.PI) + 0.0025 * Math.sin(Math.min(1, v * 3) * Math.PI); p.x += Math.sin(a) * bulge; p.z += Math.cos(a) * bulge + 0.004 * v * (1 - b); if (p.z > 0.02) p.z = Math.max(p.z, front(p.x, p.y) + 0.0045); pos.push(s * p.x, p.y, p.z); t.copy(shC).multiplyScalar(0.84 + 0.16 * ss(0, 0.3, v) - 0.1 * ss(0.12, 0, u) * (1 - v)); cc.push(t.r, t.g, t.b); } }
      for (let i = 0; i < NU; i++) for (let j = 0; j < NV; j++) { const a = i * (NV + 1) + j, b = a + 1, c = a + NV + 1, d = c + 1; s > 0 ? idx.push(a, b, c, b, d, c) : idx.push(a, c, b, b, c, d); }
      const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(pos), 3)); g.setAttribute("color", new THREE.BufferAttribute(new Float32Array(cc), 3)); g.setIndex(idx); g.computeVertexNormals(); add(torso, g, collM).receiveShadow = false; }
    const band = add(torso, new THREE.CylinderGeometry(0.069, 0.075, 0.05, 40, 1, true), std({ color: shC.clone().multiplyScalar(0.8), roughness: 0.85, side: THREE.DoubleSide })); band.position.set(0, 0.558, 0.003); band.receiveShadow = false;
    if (S.tie) { const g = new THREE.SphereGeometry(1, 28, 20), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), sq = (v) => Math.sign(v) * Math.pow(Math.abs(v), 0.72); P.setXYZ(i, sq(x) * (0.0205 + 0.0052 * (y + 1)), sq(y) * 0.031, sq(z) * 0.014); } g.computeVertexNormals();
      const k = add(torso, g, std({ color: S.tie, roughness: 0.6, envMapIntensity: 0.35 })); k.position.set(0, 0.526, front(0, 0.526) + 0.012); k.rotation.x = -0.5; k.receiveShadow = false; } }

  // ---------- arms + hands ----------
  const sleeve = std({ color: S.top, roughness: 0.86, envMapIntensity: 0.25 }), NA = 26;
  const mkHand = (s) => { const H = new THREE.Group(); root.add(H); const pl = add(H, new THREE.SphereGeometry(1, 24, 18), skinP); pl.scale.set(0.037, 0.0165, 0.046); pl.position.set(0, 0, 0.043); const F = [];
    const seg = (par, r, l) => { const m = add(par, new THREE.CapsuleGeometry(r, l, 6, 12), skinP); m.rotation.x = Math.PI / 2; m.position.z = l / 2; return m; };
    [[-0.026, 0.03, 0.0086], [-0.009, 0.035, 0.009], [0.009, 0.033, 0.0088], [0.025, 0.026, 0.0078]].forEach(([x, l, r], i) => { const a = new THREE.Group(), b = new THREE.Group(), c = new THREE.Group(); a.position.set(x * -s, 0.001, 0.08 - Math.abs(x) * 0.22); H.add(a); seg(a, r, l); b.position.z = l; a.add(b); seg(b, r * 0.93, l * 0.72); c.position.z = l * 0.72; b.add(c); seg(c, r * 0.86, l * 0.45); a.rotation.y = x * -s * 2.6; F.push([a, b, c]); });
    const t = new THREE.Group(), t2 = new THREE.Group(); t.position.set(s * 0.028, -0.002, 0.024); H.add(t); seg(t, 0.0105, 0.03); t2.position.z = 0.03; t.add(t2); seg(t2, 0.0095, 0.022); return { H, F, t, t2, s }; };
  const arms = [-1, 1].map((s) => { const g = taper(THREE, NA, 18); add(root, g, sleeve); const cuff = add(root, new THREE.CylinderGeometry(0.0335, 0.036, 0.03, 24), std({ color: S.suit ? S.shirt : S.cuff || S.top, roughness: 0.75 })); return { s, g, cuff, P: Array.from({ length: NA }, () => V()), hand: mkHand(s) }; });
  // x = character's own left is +x (facing +z)
  const E_ = V(), Sh = V(), W_ = V(), dir = V(), q0 = new THREE.Quaternion(), m4 = new THREE.Matrix4();
  const poseArm = (A, w, o = {}) => { torso.updateMatrix(); Sh.set(A.s * 0.196 * wd, 0.425 + 0.02 * (o.sh || 0), -0.012).applyMatrix4(torso.matrix); W_.copy(w); const L1 = 0.285, L2 = 0.262; dir.copy(W_).sub(Sh); let d = dir.length(); if (d > L1 + L2 - 0.004) { d = L1 + L2 - 0.004; dir.setLength(d); W_.copy(Sh).add(dir); } dir.normalize();
    const c = (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), h = L1 * Math.sqrt(Math.max(0, 1 - c * c)); const pole = V(A.s * (o.out ?? 0.55), -1, -0.35); pole.addScaledVector(dir, -pole.dot(dir)).normalize(); E_.copy(Sh).addScaledVector(dir, L1 * c).addScaledVector(pole, h);
    const R = []; for (let i = 0; i < NA; i++) { const T0 = i / (NA - 1), t = (T0 - 0.14) / 0.86, bl = 0.16, p = A.P[i]; if (t < 0) p.set(-A.s * 0.085, 0.012, 0).multiplyScalar(-t * 6.14).add(Sh); else if (t < 0.5 - bl) p.copy(Sh).lerp(E_, t / 0.5); else if (t > 0.5 + bl) p.copy(E_).lerp(W_, (t - 0.5) / 0.5); else { const k = (t - 0.5 + bl) / (2 * bl), a = V().copy(Sh).lerp(E_, (0.5 - bl) / 0.5), b = V().copy(E_).lerp(W_, bl / 0.5); p.copy(a).multiplyScalar((1 - k) * (1 - k)).addScaledVector(E_, 2 * k * (1 - k)).addScaledVector(b, k * k); }
      R.push((t < 0.06 ? mixN(0.024, 0.0605, ss(-0.163, 0.06, t)) : mixN(0.061, 0.0365, ss(0.1, 1, t))) * (S.armK ?? 1) * (1 + 0.022 * Math.sin(t * 40) * ga((t - 0.5) / 0.17))); } A.g.userData.set(A.P, R, V(0.3, 0.2, 1));
    const fd = V().copy(W_).sub(E_).normalize(); A.cuff.position.copy(W_).addScaledVector(fd, 0.004); A.cuff.quaternion.setFromUnitVectors(V(0, 1, 0), fd);
    const H = A.hand.H; const aim = o.aim ? V(...o.aim).normalize() : fd, n = V(...(o.up || [0, 1, 0])), x = V().crossVectors(n, aim).normalize(), y = V().crossVectors(aim, x); m4.makeBasis(x, y, aim); q0.setFromRotationMatrix(m4); H.position.copy(W_).addScaledVector(fd, 0.008); H.quaternion.copy(q0);
    const cu = o.curl ?? 0.25; A.hand.F.forEach(([a, b, c], i) => { const k = Array.isArray(cu) ? cu[i] : cu; a.rotation.x = k * 1.25; b.rotation.x = k * 1.6; c.rotation.x = k * 1.1; }); const th = o.thumb ?? 0.3; A.hand.t.rotation.set(0.25 + th * 0.4, A.s * (0.85 - th * 0.7), 0); A.hand.t2.rotation.set(th * 0.3, -A.s * th * 0.8, 0); };

  // ---------- legs ----------
  const trou = std({ color: S.pants, roughness: 0.88, envMapIntensity: 0.2 }), shoe = std({ color: S.shoe || "#120e0c", roughness: 0.25, envMapIntensity: 1 });
  for (const s of [-1, 1]) { const g = taper(THREE, 22, 18), H = V(s * 0.085, 0.53, 0.0), Kn = V(s * 0.115, 0.535, 0.43), A = V(s * 0.115, 0.1, 0.4), P = [], R = []; for (let i = 0; i < 22; i++) { const t = i / 21, p = V(); if (t < 0.4) p.copy(H).lerp(Kn, t / 0.5); else if (t > 0.6) p.copy(Kn).lerp(A, (t - 0.5) / 0.5); else { const k = (t - 0.4) / 0.2, a = V().copy(H).lerp(Kn, 0.8), b = V().copy(Kn).lerp(A, 0.2); p.copy(a).multiplyScalar((1 - k) * (1 - k)).addScaledVector(Kn, 2 * k * (1 - k)).addScaledVector(b, k * k); } P.push(p); R.push(mixN(0.092, 0.062, t)); } g.userData.set(P, R, V(0.2, 0.7, 0.7)); add(root, g, trou);
    const sh = add(root, new THREE.SphereGeometry(1, 24, 16), shoe); sh.scale.set(0.046, 0.042, 0.13); sh.position.set(s * 0.115, 0.036, 0.46); }

  // ---------- sweat ----------
  const swM = new THREE.MeshStandardMaterial({ color: "#e8f6ff", roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.8, envMap: env, envMapIntensity: 2 }), drops = [[0.52, 0.5, 0], [-0.6, 0.3, 0.4], [0.3, 0.62, 0.7], [-0.4, 0.56, 0.25]].map(([x, y, o]) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.0042, 12, 10), swM); m.scale.set(1, 1.5, 0.7); head.add(m); decals.push(m); return { m, x, y, o }; });

  let first = true, lastKey = "";
  /** p = blended expression (see ZERO) + { open 0..1, wide -1..1 (lip sync), blink 0..1, t seconds, arms: { L:{to,...}, R:{to,...} } } */
  const pose = (p) => {
    const t = p.t || 0, br = Math.sin(t * 1.9 + (S.seed || 0));
    torso.rotation.set((p.ln + 0.5 * br) * D2R, (p.ty || 0) * D2R, (p.tz || 0) * D2R); torso.scale.set(1, 1, 1 + 0.012 * br);
    neck.rotation.set((p.hp - p.ln * 0.75) * D2R, p.hy * D2R, p.hr * D2R, "YXZ");
    const op = cl(p.mo + (p.open || 0) * (1 - 0.2 * p.pr)), wide = p.mw + (p.wide || 0), sm = p.sm, pr = p.pr * (1 - cl((p.open || 0) * 4));
    FP.open = op; FP.sm = sm; FP.mw = wide; const fk = [op, sm].map((v) => Math.round(v * 80)).join();
    if (first || fk !== lastKey) { deform(faceG, dirs, surf); lastKey = fk; }
    { const a = mG.attributes.position, o = V(); let i = 0; for (let v = 0; v <= MV; v++) for (let u = 0; u <= MU; u++, i++) { onFace((u / MU - 0.5) * 1.02, -0.43 - (v / MV - 0.408) * 0.68, 0.0014, o); a.setXYZ(i, o.x, o.y, o.z); } a.needsUpdate = true; mG.computeVertexNormals(); }
    drawMouth({ o: op, sm, mw: wide, pr, sk: p.sk, te: p.te });
    for (const e of eyes) { const lu = Math.max(p.lu, p.blink || 0), sq = cl(p.ll + 0.35 * Math.max(0, sm) + 0.4 * (p.blink || 0)); e.up.rotation.x = -mixN(43, -17, lu) * D2R; e.dn.rotation.x = -mixN(-37, -10, sq) * D2R; e.slU.rotation.z = -e.s * p.sl * 15 * D2R; e.slD.rotation.z = e.s * p.sl * 3 * D2R; e.ball.rotation.set(-p.gy * D2R, p.gx * D2R - e.s * 0.13, 0, "YXZ"); e.spark.position.set(-ER * 0.24 + p.gx * 0.00016, ER * 0.34 + p.gy * 0.00012, ER * 0.95); e.spark.visible = lu < 0.62; }
    const up = V(0, 0, 1);
    for (const b of brows) { const R = [], ex = b.s < 0 ? p.br : 0; for (let i = 0; i < NB; i++) { const k = i / (NB - 1), x = mixN(0.13 - 0.045 * p.bf, 0.66, k), y = 0.305 + 0.075 * Math.sin(Math.pow(k, 0.8) * Math.PI) * (1 + 0.15 * ex) - 0.045 * k * k + 0.115 * (p.bi * (1 - k) * (1 - k) + p.bo * k) + 0.1 * ex * (0.55 + 0.45 * Math.sin(k * Math.PI)) - 0.03 * p.bf * (1 - k); onFace(b.s * x, y, 0.003, b.P[i]); R.push((S.browW || 0.0078) * (0.62 + 0.55 * Math.sin(Math.pow(k, 0.55) * Math.PI * 0.86)) * (k > 0.8 ? mixN(1, 0.35, (k - 0.8) / 0.2) : 1)); } b.g.userData.set(b.P, R, up, 0.62); }
    for (const b of must) { const R = []; for (let i = 0; i < NB; i++) { const k = i / (NB - 1); onFace(b.s * mixN(0.012, 0.36 + 0.05 * sm, k), -0.285 - 0.075 * k * k + 0.05 * sm * k, 0.0035, b.P[i]); R.push(0.0105 * (0.75 + 0.45 * Math.sin(k * Math.PI)) * (k > 0.6 ? mixN(1, 0.22, (k - 0.6) / 0.4) : 1)); } b.g.userData.set(b.P, R, up, 0.72); }
    drops.forEach((d, i) => { const v = cl(p.sw * 4 - i), sl = ((t * 0.13 + d.o) % 1), y = d.y - 0.75 * sl * sl; onFace(d.x * (1 + 0.1 * sl), y, 0.001, d.m.position); d.m.visible = v > 0.05; d.m.scale.set(v, 1.5 * v, 0.7 * v); });
    const ar = p.arms || {}; arms.forEach((A) => { const o = ar[A.s > 0 ? "L" : "R"] || { to: [A.s * 0.12, 0.62, 0.3] }; poseArm(A, V(...o.to), { sh: p.sh, ...o }); });
    first = false; };
  return { root, meshes, decals, pose, head, torso };
};

export const IO_SPEC = { seed: 1, skin: "#c98f66", lip: "#7a3430", hairCol: "#2b2726", greyCol: "#a9a49e", grey: 0.85, browCol: "#2a2422", browW: 0.0076, moustache: "#3a3432", stubble: "#b8a8a2", stubbleK: 0.4, glasses: "#c9a45a", headScale: 1.13,
  hair: { top: 0.017, side: 0.008, front: 0.66, quiff: 0.006, part: 0.3 }, head: { jaw: 0.2, rx: 0.131, cheek: 1.4 }, iris: ["#120805", "#4a2812", "#1c0d06"],
  top: "#222c44", lapel: "#2b3753", suit: true, shirt: "#f2f1ec", tie: "#7c1f2a", tie2: "rgba(232,196,110,0.55)", pants: "#222c44", width: 1.08, depth: 1.14 };
export const HERO_SPEC = { seed: 4, skin: "#d59c70", lip: "#94443c", hairCol: "#15100f", browW: 0.0068, stubble: "#c8b4aa", stubbleK: 0.25, headScale: 1.15,
  hair: { top: 0.027, side: 0.0085, front: 0.6, quiff: 0.018, part: -0.34 }, head: { jaw: 0.29, jw: 0.095, cheek: 1.1 }, iris: ["#140904", "#5e3417", "#26120a"],
  top: "#a9c9e6", shirt: "#b4d2ec", cuff: "#b4d2ec", tie: "#1d2c4e", tie2: "rgba(190,205,235,0.5)", belt: "#1c1410", pants: "#2a2f3d", width: 0.94, depth: 0.92, armK: 0.93 };
