// ===================== VOXTOON PRO STORY: the realistic IO room (io_pro.js), driven by plan.js =====================
// Used instead of factory_body.js when every shot of the reel is an iop_* shot. Nothing here is reel-specific.
// One camera move from first frame to last: every shot is a slow push, and neighbouring shots melt into each other with an eased pan.
// PLAN.tracks: { faceIo, faceHero, handIo, handHero, gazeIo, gazeHero } = [[frame, name], ...]   PLAN.cues = [[frame, name], ...]
const LINES = PLAN.lines, TR = PLAN.tracks || {}, CUES = PLAN.cues || [];
const cueAt = (n) => { const c = CUES.find((x) => x[1] === n); return c ? c[0] : 1e9; };
const ramp = (f, a, n) => smoother(clamp((f - a) / n));

// ---------------- shots, room coordinates: A = where the shot starts, B = where the slow push ends ----------------
const PC = (pos, look, fov) => ({ pos, look, fov });
const IH = IOP.ioHead, HH = IOP.heroHead, PH = IOP.phone, BD = IOP.board;
const PSHOT = {
  iop_io: { A: PC([0.42, 1.36, 1.52], [IH[0] - 0.13, 1.09, 0], 45), B: PC([0.5, 1.34, 1.36], [IH[0] - 0.12, 1.11, 0], 43) },
  iop_io_ecu: { A: PC([0.46, 1.28, 1.08], [IH[0] - 0.05, 1.18, 0.01], 42), B: PC([0.56, 1.28, 0.94], [IH[0] - 0.04, 1.2, 0.01], 38) },
  iop_io_desk: { A: PC([-0.25, 1.62, 0.98], [IH[0] - 0.2, 1.05, 0.02], 42), B: PC([-0.12, 1.55, 0.9], [IH[0] - 0.2, 1.07, 0.02], 39) },
  iop_over_hero: { A: PC([-1.75, 1.62, 0.62], [IH[0], 1.12, -0.05], 38), B: PC([-1.6, 1.55, 0.56], [IH[0], 1.14, -0.05], 36) },
  iop_hero: { A: PC([-0.22, 1.36, 1.55], [HH[0] + 0.06, 1.09, 0], 46), B: PC([-0.31, 1.34, 1.4], [HH[0] + 0.05, 1.11, 0], 44) },
  iop_hero_ecu: { A: PC([-0.3, 1.28, 1.14], [HH[0] - 0.01, 1.18, 0], 44), B: PC([-0.4, 1.28, 1.0], [HH[0] - 0.01, 1.2, 0], 41) },
  iop_board: { A: PC([-1.0, 1.74, -0.05], [BD[0], BD[1] - 0.16, BD[2] - 0.02], 50), B: PC([-1.22, 1.78, -0.32], [BD[0], BD[1] - 0.1, BD[2] - 0.05], 49) },
  iop_wide: { A: PC([-0.3, 1.8, 3.5], [0.17, 0.98, 0], 71), B: PC([0.05, 1.7, 3.42], [0.17, 1.0, 0], 69) },
  iop_phone: { A: PC([PH[0] - 0.72, PH[1] - 0.04, PH[2] + 0.1], [PH[0], PH[1] - 0.06, PH[2] - 0.01], 42), B: PC([PH[0] - 0.55, PH[1] - 0.045, PH[2] + 0.05], [PH[0], PH[1] - 0.058, PH[2] - 0.01], 42) },
  iop_lens: { A: PC([0.42, 1.36, 1.3], [IH[0] - 0.1, 1.12, 0], 44), B: PC([0.52, 1.34, 1.14], [IH[0] - 0.08, 1.15, 0], 42) },
};
const RX = IOP_X, V3 = (p) => [p[0] + RX, p[1], p[2]];
const pshot = (s) => { if (s && typeof s === "object") return { A: PC(s.pos, s.look, s.fov || 40), B: PC(s.pos2 || s.pos, s.look2 || s.look, s.fov2 || s.fov || 40) }; const k = PSHOT[String(s)]; if (!k) throw new Error("unknown pro shot " + s); return k; };
const BEATS = []; for (const b of PLAN.beats) { const key = JSON.stringify(b.shot), p = BEATS[BEATS.length - 1]; if (p && p.key === key) p.b = b.b; else BEATS.push({ key, a: b.a, b: b.b, s: pshot(b.shot), name: String(b.shot) }); }
// spherical camera: position, yaw, pitch, distance to the subject
const sph = (c) => { const d = sub(c.look, c.pos), r = Math.hypot(...d); return { p: c.pos, y: Math.atan2(d[0], d[2]), t: Math.asin(d[1] / r), r, v: c.fov }; };
const wrap = (a) => Math.atan2(Math.sin(a), Math.cos(a));
const mixS = (a, b, k) => ({ p: a.p.map((v, i) => lerp(v, b.p[i], k)), y: a.y + wrap(b.y - a.y) * k, t: lerp(a.t, b.t, k), r: lerp(a.r, b.r, k), v: lerp(a.v, b.v, k) });
const beatCam = (b, f) => mixS(sph(b.s.A), sph(b.s.B), clamp((f - b.a) / Math.max(60, b.b - b.a), -0.25, 1.15));
// a move between two lines uses the pause: it never leaves before the last word is out, and it has arrived when the next line begins
const leadOf = (b, n) => { const i = LINES.findIndex((l) => l.a === b.a); return i > 0 ? Math.round(clamp(b.a - LINES[i - 1].b + 1, n * 0.35, n * 0.95)) : Math.round(n * 0.5); };
// the move into beat i: longer for a longer way, starts a little before the line so the eye arrives with the voice
const MOVES = BEATS.map((b, i) => { if (!i) return null; const p = BEATS[i - 1], A = beatCam(p, b.a), B = beatCam(b, b.a), far = Math.abs(wrap(B.y - A.y)) / 2.1 + Math.hypot(...sub(A.p, B.p)) / 2.6, len = b.b - b.a;
  const n = Math.round(clamp(15 + far * 13, 16, Math.max(18, Math.min(36, len * 0.7)))); return { a: b.a - leadOf(b, n), n, far }; });
const camS = (f) => { let c = beatCam(BEATS[0], f); for (let i = 1; i < BEATS.length; i++) { const m = MOVES[i]; if (f <= m.a) break; const x = clamp((f - m.a) / m.n), k = smoother(x), n = beatCam(BEATS[i], f); c = mixS(c, n, k);
  if (x < 1) { const h = Math.sin(Math.PI * k) * clamp(m.far - 0.4); c.p = [c.p[0], c.p[1] + 0.05 * h, c.p[2] + 0.34 * h]; } } return c; };
const camAt = (f) => { const c = camS(f), t = f / 30, hy = 0.0022 * (Math.sin(t * 0.9) + 0.5 * Math.sin(t * 2.1 + 1)), hp = 0.0018 * (Math.sin(t * 1.1 + 2) + 0.5 * Math.sin(t * 2.4)), y = c.y + hy, p = c.t + hp;
  const w1 = camS(f + 1).y, w0 = camS(f - 1).y, roll = clamp(-wrap(w1 - w0) * 14, -2.6, 2.6);
  return { pos: V3(c.p), look: V3([c.p[0] + Math.sin(y) * Math.cos(p) * c.r, c.p[1] + Math.sin(p) * c.r, c.p[2] + Math.cos(y) * Math.cos(p) * c.r]), fov: c.v, roll, near: 0.03, r: c.r }; };
const swing = (f) => { const a = camS(f - 0.5), b = camS(f + 0.5); return Math.abs(wrap(b.y - a.y)) + Math.hypot(...sub(a.p, b.p)) * 0.35; };

// ---------------- acting: eyes and mouth react first, head and shoulders follow ----------------
const SLOW = ["hy", "hp", "hr", "ln", "sh", "sw"], FAST = { startled: 4, panic: 6, doubt: 11, knowing: 12 };
const faceOf = (tr, f) => { const K = tr && tr.length ? tr : [[0, "calm"]]; const o = { ...ZERO, ...(FACES[K[0][1]] || FACES.calm) };
  for (let i = 1; i < K.length; i++) { const [a, n] = K[i]; if (f < a) break; const T = FACES[n]; if (!T) throw new Error("unknown face " + n); const d = FAST[n] || 9, q1 = smooth(clamp((f - a) / d)), x2 = clamp((f - a - 1) / (d * 1.7)), q2 = smooth(x2) + 0.1 * Math.sin(x2 * Math.PI * 2) * (x2 < 1 ? x2 : 0); for (const k in o) o[k] = lerp(o[k], T[k], SLOW.includes(k) ? q2 : q1); } return o; };
const wob = (t, s) => Math.sin(t * 0.83 + s) * 0.6 + Math.sin(t * 1.71 + s * 2.3) * 0.4;
const hsh = (n) => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); };
const blinkS = (f, s, rate) => { let v = 0; const P = rate; for (let i = Math.floor(f / P) - 1; i <= f / P + 1; i++) { if (i < 0) continue; const c = i * P + 6 + hsh(i + s * 31) * (P - 14); for (const cc of hsh(i * 7 + s) > 0.8 ? [c, c + 8] : [c]) { const d = f - cc; if (d > -2.5 && d < 4) v = Math.max(v, d < 0 ? smooth(1 + d / 2.5) : smooth(1 - d / 4)); } } return v; };
const sacc = (f, s) => { const P = 23, i = Math.floor(f / P + s), k = smooth(clamp((f / P + s - i) * 8)), g = (j) => [hsh(j + s * 9) - 0.5, hsh(j * 3 + s) - 0.5], a = g(i - 1), b = g(i); return [lerp(a[0], b[0], k), lerp(a[1], b[1], k)]; };
const MO = PLAN.mouth || []; const mouthAt = (f, id) => { const g = (i) => { const m = MO[i]; return m && m[2] === id ? m : [0, 0]; }, i = Math.floor(f), k = f - i, a = g(i), b = g(i + 1); return { open: lerp(a[0], b[0], k), wide: lerp(a[1], b[1], k) }; };
const mixH = (a, b, k) => { const o = {}; for (const s of ["L", "R"]) { const x = a[s], y = b[s]; o[s] = { to: x.to.map((v, i) => lerp(v, y.to[i], k)), curl: lerp(x.curl ?? 0.35, y.curl ?? 0.35, k), thumb: lerp(x.thumb ?? 0.3, y.thumb ?? 0.3, k), aim: (x.aim || [0, -0.2, 1]).map((v, i) => lerp(v, (y.aim || [0, -0.2, 1])[i], k)), up: (x.up || [0, 1, 0]).map((v, i) => lerp(v, (y.up || [0, 1, 0])[i], k)) }; } return o; };
const flat = (x, y, z, ix, c = 0.3) => ({ to: [x, y, z], aim: [ix, -0.12, 1], up: [0, 1, 0], curl: c });
const HANDS = { // root-local targets: L = the character's left
  io: { desk: (t) => ({ L: flat(0.17, 0.845, 0.4, -0.75), R: flat(-0.17, 0.845, 0.4, 0.75) }),
    steeple: (t) => ({ L: { to: [0.035, 0.95, 0.36], aim: [-0.35, 0.95, 0.25], up: [0.9, 0.1, -0.2], curl: 0.12 }, R: { to: [-0.035, 0.95, 0.36], aim: [0.35, 0.95, 0.25], up: [-0.9, 0.1, -0.2], curl: 0.12 } }),
    pen: (t) => ({ L: flat(0.17, 0.845, 0.4, -0.75), R: { to: [-0.17, 0.9 + 0.012 * Math.sin(t * 5), 0.42], aim: [0.35, 0.15, 1], up: [0, 1, 0], curl: 0.72, thumb: 0.8 } }),
    open: (t) => ({ L: flat(0.17, 0.845, 0.4, -0.75), R: { to: [-0.24, 0.98 + 0.015 * Math.sin(t * 4), 0.42], aim: [-0.15, 0.25, 1], up: [0.6, 0.8, 0], curl: 0.2, thumb: 0.1 } }),
    chin: (t) => ({ L: flat(0.13, 0.845, 0.38, -0.95), R: { to: [-0.04, 1.08, 0.2], aim: [0.25, 1, 0.1], up: [0, -0.2, 1], curl: 0.75, thumb: 0.2 } }) },
  hero: { lap: (t) => ({ L: flat(0.1, 0.645, 0.3, -0.4), R: flat(-0.1, 0.645, 0.3, 0.4) }),
    fidget: (t) => { const w = 0.012 * Math.sin(t * 9), v = 0.01 * Math.sin(t * 7 + 1); return { L: { to: [0.045 + w, 0.67 + v, 0.3], aim: [-0.8, -0.1, 0.8], up: [0, 1, 0.2], curl: 0.75 }, R: { to: [-0.045 + w, 0.69 - v, 0.32], aim: [0.8, -0.1, 0.8], up: [0, 1, 0.2], curl: 0.7 } }; },
    collar: (t) => ({ L: flat(0.1, 0.645, 0.3, -0.4), R: { to: [-0.02 + 0.006 * Math.sin(t * 8), 1.02, 0.17], aim: [0.45, 0.9, 0.1], up: [-0.3, 0.1, -1], curl: 0.6, thumb: 0.5 } }),
    fist: (t) => ({ L: { to: [0.11, 0.66, 0.29], aim: [-0.2, -0.1, 1], up: [0, 1, 0], curl: 1 }, R: { to: [-0.11, 0.66, 0.29], aim: [0.2, -0.1, 1], up: [0, 1, 0], curl: 1 } }),
    open: (t) => ({ L: flat(0.1, 0.645, 0.3, -0.4), R: { to: [-0.2, 0.86 + 0.012 * Math.sin(t * 5), 0.38], aim: [-0.1, 0.3, 1], up: [0.75, 0.6, 0], curl: 0.2, thumb: 0.1 } }) },
};
const handsOf = (id, tr, f) => { const t = f / 30, H = HANDS[id], K = tr && tr.length ? tr : [[0, id === "io" ? "desk" : "lap"]]; let o = H[K[0][1]](t); for (let i = 1; i < K.length; i++) { const [a, n] = K[i]; if (f < a) break; if (!H[n]) throw new Error("unknown hands " + n); o = mixH(o, H[n](t), smoother(clamp((f - a) / 16))); } return o; };
const gazeK = (tr, f, name) => { let v = 0; for (const [a, n] of tr || []) { if (f < a) break; v = lerp(v, n === name ? 1 : 0, smooth(clamp((f - a) / 9))); } return v; };
const R2D = 180 / Math.PI;
const actor = (id, f, cam) => { const io = id === "io", T = io ? TR.faceIo : TR.faceHero, G = io ? TR.gazeIo : TR.gazeHero, t = f / 30, s = io ? 1 : 5, p = faceOf(T, f), m = mouthAt(f, id), side = io ? 1 : -1, h = io ? IH : HH, ma = mouthAt(f - 2, id).open;
  // look at the camera / the file / down, on top of the face's own head pose
  const lens = gazeK(G, f, "lens"), file = gazeK(G, f, "file"), away = gazeK(G, f, "away"), cp = sub(cam.pos, V3(h)), yaw = Math.atan2(cp[2] * side, io ? -cp[0] : cp[0]) * R2D, pit = -Math.atan2(cp[1], Math.hypot(cp[0], cp[2])) * R2D;
  const [sx, sy] = sacc(f, s), cheat = side * 15 * (1 - lens) * (1 - file);
  p.hy += cheat + lens * yaw * 0.72 + 1.5 * wob(t, s) + side * away * 5; p.hp += (io ? -5 : -1) + lens * pit * 0.7 + file * 17 + 1.1 * wob(t * 1.13, s + 4) + ma * 2.2 - m.open * 1.6 + away * 5; p.hr += 0.9 * wob(t * 0.8, s + 9);
  p.gx = p.gx * (1 - lens) - cheat * 0.9 + lens * yaw * 0.3 + sx * (io ? 3.5 : 6) + side * away * 7; p.gy = p.gy * (1 - lens) - file * 12 + sy * 3 - lens * pit * 0.2 - away * 4;
  p.bi += m.open * 0.1 * (io ? 0.5 : 1); p.bo += ma * 0.12; p.ln += 0.6 * wob(t * 0.6, s + 2);
  const nerv = clamp(p.sw), hs = handsOf(id, io ? TR.handIo : TR.handHero, f);
  if (nerv > 0.05) { p.hy += nerv * 0.5 * Math.sin(t * 23); p.hr += nerv * 0.35 * Math.sin(t * 19 + 1); }
  return { ...p, t, open: m.open, wide: m.wide, blink: blinkS(f, s, io ? 95 : lerp(80, 38, nerv)) * (p.lu < 0.02 ? 0 : 1), arms: hs }; };

// ---------------- props on cues: file (IO shuts it), board (row 1 lights up), app1..app4 (chat, free, price), end (COMMENT PRO) ----------------
const SHUT = cueAt("file"), OPEN2 = cueAt("fileopen");
const fileK = (f) => clamp(smoother(clamp((f - SHUT) / 13)) * 0.97 + (f > SHUT + 13 ? 0.03 : 0) - ramp(f, OPEN2, 16));
const ioAt = (f, cam) => { const p = actor("io", f, cam);
  if (f > SHUT - 16 && f < SHUT + 46) { const th = (1 - fileK(f)) * 3.02, z = 0.12 - 0.225 * Math.cos(th), y = 0.838 + 0.23 * Math.sin(th), g = { to: [z, y, IOP.io[0] - IOP.file[0] - 0.03], aim: [-0.25, -0.15 - 0.4 * Math.sin(th), 1], up: [0, 1, 0], curl: 0.35, thumb: 0.4 };
    const k = f < SHUT + 13 ? smoother(clamp((f - SHUT + 16) / 15)) : 1 - smoother(clamp((f - SHUT - 26) / 18)); p.arms = mixH(p.arms, { L: g, R: p.arms.R }, k); p.ln += 7 * k; }
  return p; };
const boardK = (f) => clamp((f - cueAt("board")) / 34);
const rowsK = (f) => [Math.max(boardK(f), clamp((f - cueAt("row1")) / 16)), ...[2, 3, 4, 5].map((n) => clamp((f - cueAt("row" + n)) / 16))]; // row1..row5: list rows light up one by one, without the tick
const appAt = (f) => { const k = (n, d) => Math.round(clamp((f - cueAt(n) - d) / 11) * 22) / 22, e = clamp((f - cueAt("end")) / 14); return { k1: k("app1", 0), k2: k("app1", 9), k3: k("app1", 24), k4: k("app2", 0), k5: k("app3", 0), k6: k("app4", 0), end: Math.round(e * 28) / 28 * 1.4, t: e > 0 ? Math.round(f) / 30 : 0 }; };
const penAt = (f, p) => { const R = p.arms.R; if ((R.curl ?? 0) < 0.55 || R.to[1] < 0.87 || R.to[1] > 1.0) return { at: [IOP.file[0] + 0.03, 0.812, -0.2], rot: [Math.PI / 2, 0, 0.5] }; return { at: [IOP.io[0] - R.to[2] - 0.055, R.to[1] + 0.012, R.to[0] + 0.03], rot: [0.5, 0.3, -0.9] }; };

// ---------------- light ----------------
const IOPL = { ...base, fog: [40, 400], az: -103, el: 34, sun: [1.02, 0.86, 0.6], amb: [0.34, 0.335, 0.35], gnd: [0.22, 0.18, 0.15], top: "#8fb8ea", mid: "#cfe0f2", hor: "#f4ead8", sat: 1.16, gain: [1.05, 1.03, 1.0], card: [1, 1, 1], lift: [0.012, 0.012, 0.02], disc: 0 };
const IOPT = { ...IOPL, sat: 1.08, gain: [0.99, 0.995, 1.0] };
const tenseAt = (f) => { let v = 0; for (const l of LINES) { if (f < l.a) break; v = lerp(v, ["tense", "shock", "sad"].includes(l.mood) ? 1 : 0, smooth(clamp((f - l.a) / 30))); } return v; };

const SHOTS = [{ id: "pro", a: 0, b: TOTAL, fn: (f) => {
  const cam = camAt(f), io = ioAt(f, cam), hero = actor("hero", f, cam), sw = swing(f), tn = tenseAt(f), wide = clamp((cam.r - 1.6) / 1.4);
  return { cam, L: blendL(IOPL, IOPT, tn), actors: [], fx: [], world: { iop: { t: f / 30, io, hero, file: fileK(f), board: boardK(f), rows: rowsK(f), app: appAt(f), pen: penAt(f, io) }, glow: [], flakes: null },
    dof: { focus: cam.r, cInf: lerp(20, 7, wide), cMax: 20 }, shadow: { c: V3([0.2, 0.9, 0]), r: 3.4, tight: 9 }, blur: sw > 0.012 ? { n: Math.round(clamp(sw * 240, 6, 14)), span: 0.38 } : null,
    vign: 0.24 + 0.14 * tn, look: { ink: 0.12, depth: 0.25, shade: 0, halo: 0, film: 0.55, tint: [0, 0, 0] }, kicks: [] };
} }];
