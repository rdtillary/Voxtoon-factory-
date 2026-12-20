// ===================== VOXTOON REEL FACTORY: generic one-take drone story driven by plan.js =====================
// plan.js (written by tools/build.py from reels/<name>/reel.yaml + the VO timing) holds PLAN = { total, lines: [...], cast: {...} }.
// Every line has frames a..b (VO), the shot to fly to, who speaks, the group mood, per-character acts, stamps, board/timer/ticket flags.
// Nothing here is reel-specific: change the reel by editing reel.yaml, never this file.

const C = (pos, look, fov = 42) => ({ pos, look, fov });
const HEADY = 1.27; // seated head centre
const LINES = PLAN.lines;
const lineAt = (f) => { let i = 0; while (i < LINES.length - 1 && f >= LINES[i + 1].a) i++; return i; };
const LN = (f) => LINES[lineAt(f)];

// ---------------- cast: GD circle seats ----------------
// PLAN.cast: { id: { seat 0..7, look: calm|loud|shy|a..e, bib } }; empty seats get the stock GD group
const SEATS = {}; const CASTOBJ = {};
{ const used = new Set(); for (const [id, c] of Object.entries(PLAN.cast || {})) { if (c.seat == null) continue; SEATS[id] = c.seat; used.add(c.seat);
    const base = CAND_BASE[c.look || "a"] || CAND_BASE.a; CASTOBJ[id] = withBib(base, c.bib ?? id.replace(/\D/g, "") ?? "0"); }
  let j = 0; for (let s = 0; s < 8; s++) if (!used.has(s)) { const id = "o" + s; SEATS[id] = s; CASTOBJ[id] = GD_OTHERS[j++ % GD_OTHERS.length]; } }
const IDS = Object.keys(SEATS);
const SP = (k) => GD_SEATS[SEATS[k] ?? 0];
const head = (k) => [SP(k)[0], HEADY, SP(k)[1]];
const faceCam = (k, { d = 1.25, side = 0, up = 0.05, fov = 36, lookUp = 0 } = {}) => { const p = SP(k), cx = GD[0] - p[0], cz = GD[1] - p[1], L0 = Math.hypot(cx, cz), a = Math.atan2(cx / L0, cz / L0) + side;
  return C([p[0] + Math.sin(a) * d, HEADY + up, p[1] + Math.cos(a) * d], [p[0], HEADY - 0.05 + lookUp, p[1]], fov); };

// ---------------- the shot library: each shot = arrive key A + end key B (pos, look, fov) and its zone ----------------
const TK = TICKET_AT;
const SHOTLIB = {
  station_board: { z: "station", A: C([-44.5, 6.5, 7.5], [-50.8, 3.0, -4.5], 52), B: C([-43.4, 3.3, -3.6], [-50.8, 3.0, -4.5], 56) },
  station_clock: { z: "station", A: C([-48.5, 2.5, -8.0], [-55, 3.1, -11], 44), B: C([-53.3, 3.25, -8.4], [-55, 3.1, -11], 40) },
  station_crowd: { z: "station", A: C([-51.2, 2.1, 6.5], [-57, 1.35, 1.5], 42), B: C([-52.0, 2.4, 6.2], [-57, 1.4, 0.5], 44) },
  ticket: { z: "station", A: C([-53.3, 1.28, 2.05], TK, 40), B: C([-53.6, 1.25, 1.9], TK, 40) },
  gate: { z: "station", A: C([-52.0, 5.7, 0.9], [-42, 5.8, 0], 56), B: C([-50.4, 5.7, 0.2], [-42, 5.8, 0], 56) },
  oir_desks: { z: "hall", A: C([-29.5, 3.0, 0.4], [-20, 1.8, 0], 50), B: C([-26.5, 2.9, 0.3], [-18, 1.6, 0], 50) },
  ppdt_screen: { z: "hall", A: C([-22.5, 3.0, 0.2], [-16, 3.0, 0], 54), B: C([-21.4, 3.05, 0.1], [-16, 3.05, 0], 54) },
  gd_wide: { z: "hall", A: C([-4.0, 2.4, 3.6], [-8.4, 1.1, -0.2], 48), B: C([-5.0, 2.0, -3.8], [-8.6, 1.1, 0.4], 48) },
  gd_top: { z: "hall", A: C([-12.5, 4.2, 3.5], [-7.5, 0.9, 0], 52), B: C([-4.2, 3.8, 4.2], [-7.4, 0.9, -0.3], 52) },
  assessor: { z: "hall", A: C([-8.9, 1.6, -2.6], [-8, 1.25, -5.6], 40), B: C([-8.6, 1.55, -2.9], [-8, 1.25, -5.6], 38) },
  blackboard: { z: "hall", A: C([-8, 2.5, -3.2], [-8, 2.5, -10.85], 50), B: C([-8, 2.6, -2.9], [-8, 2.45, -10.85], 50) },
  end_screen: { z: "hall", A: C([-6.8, 3.15, 0.3], [-0.15, 3.15, 0], 52), B: C([-5.4, 3.15, 0.0], [-0.15, 3.15, 0], 52) },
};
// parametric shots: "face c7", "two c7 c12", "turn c4" (everyone looks at c4, seen from behind the group)
const shotOf = (spec) => {
  if (typeof spec === "object" && spec) return { z: (spec.pos[0] < -38 ? "station" : "hall"), A: C(spec.pos, spec.look, spec.fov || 44), B: C(spec.pos2 || spec.pos, spec.look2 || spec.look, spec.fov2 || spec.fov || 44) };
  const [name, ...args] = String(spec || "gd_wide").trim().split(/\s+/);
  if (SHOTLIB[name]) return SHOTLIB[name];
  if (name === "face" && SEATS[args[0]] != null) return { z: "hall", A: faceCam(args[0], { d: 3.0, fov: 42, up: 0.4, lookUp: 0.1 }), B: faceCam(args[0], { d: 2.15, fov: 40, side: 0.14, up: 0.25, lookUp: 0.12 }) };
  if (name === "two" && SEATS[args[0]] != null && SEATS[args[1]] != null) { const a = head(args[0]), b = head(args[1]), m = [(a[0] + b[0]) / 2, 1.3, (a[2] + b[2]) / 2];
    const d = norm([GD[0] - m[0], 0, GD[1] - m[2]]); return { z: "hall", A: C([m[0] + d[0] * 3.4, 3.1, m[2] + d[2] * 3.4], m, 50), B: C([m[0] + d[0] * 3.0, 2.9, m[2] + d[2] * 3.0], m, 48) }; }
  if (name === "turn" && SEATS[args[0]] != null) { const h = head(args[0]), d = norm([GD[0] - h[0], 0, GD[1] - h[2]]), s = [-d[2], 0, d[0]];
    return { z: "hall", A: C([h[0] + d[0] * 5.0 + s[0] * 0.8, 2.7, h[2] + d[2] * 5.0 + s[2] * 0.8], [h[0], 1.35, h[2]], 50), B: C([h[0] + d[0] * 4.4 + s[0] * 0.4, 2.6, h[2] + d[2] * 4.4 + s[2] * 0.4], [h[0], 1.4, h[2]], 48) }; }
  return SHOTLIB.gd_wide;
};
// zone change = fly through the gate and in at the window (or back out)
const TO_HALL = [C([-50.4, 5.7, 0.2], [-42, 5.8, 0], 56), C([-36.5, 3.4, 0], [-30, 3.0, 0], 46), C([-29.5, 3.0, 0.4], [-20, 1.8, 0], 50)];
const TO_STATION = [C([-29.5, 3.0, 0.4], [-40, 3.0, 0], 50), C([-36.5, 3.4, 0], [-48, 3.4, 0], 50), C([-46, 4.5, 0.5], [-56, 2.5, 0], 52)];

// ---------------- the drone path, built from the lines ----------------
const KEYS = (() => {
  const K = [], push = (f, c) => { f = Math.round(f); if (K.length && f <= K[K.length - 1][0]) f = K[K.length - 1][0] + 1; K.push([f, c.pos, c.look, c.fov]); };
  // group consecutive lines with the same shot into one beat
  const beats = []; for (const s of PLAN.beats) { const key = JSON.stringify(s.shot); if (beats.length && beats[beats.length - 1].key === key) beats[beats.length - 1].b = s.b; else beats.push({ key, shot: s.shot, a: s.a, b: s.b }); }
  let zone = null;
  beats.forEach((bt, i) => {
    const S = shotOf(bt.shot), len = bt.b - bt.a;
    if (i === 0) { push(0, S.A); zone = S.z; push(bt.b, S.B); return; }
    const prev = K[K.length - 1];
    if (S.z !== zone) { const way = S.z === "hall" ? TO_HALL : TO_STATION, tr = Math.min(len * 0.6, 26 * (way.length + 1));
      way.forEach((w, j) => push(bt.a + (tr * (j + 1)) / (way.length + 1), w)); push(bt.a + tr + 6, S.A); }
    else { const d = Math.hypot(...sub(S.A.pos, prev[1])), tr = clamp(d * 3.2, 12, Math.max(12, len * 0.45)); push(bt.a + tr, S.A); }
    push(bt.b, S.B); zone = S.z;
  });
  return K;
})();
const herm = (p0, p1, m0, m1, t) => { const t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * p0 + (t3 - 2 * t2 + t) * m0 + (-2 * t3 + 3 * t2) * p1 + (t3 - t2) * m1; };
const pathAt = (f) => {
  const K = KEYS, n = K.length; if (n === 1) return { pos: K[0][1], look: K[0][2], fov: K[0][3] };
  let i = 0; while (i < n - 2 && f >= K[i + 1][0]) i++;
  const t0 = K[i][0], t1 = K[i + 1][0], t = clamp((f - t0) / (t1 - t0)), dt = t1 - t0;
  const tan = (j, c) => { const a = K[Math.max(0, j - 1)], b = K[Math.min(n - 1, j + 1)], va = c(a), vb = c(b); return va.map((v, q) => ((vb[q] - v) / Math.max(1, b[0] - a[0])) * 0.85); };
  const ev = (c) => { const A = c(K[i]), B = c(K[i + 1]), m0 = tan(i, c), m1 = tan(i + 1, c); return A.map((v, q) => herm(v, B[q], m0[q] * dt, m1[q] * dt, t)); };
  return { pos: ev((k) => k[1]), look: ev((k) => k[2]), fov: ev((k) => [k[3]])[0] };
};
const yawAt = (f) => { const c = pathAt(f); return Math.atan2(c.look[0] - c.pos[0], c.look[2] - c.pos[2]); };
const moodAt = (f) => LN(f).mood || "calm";
const camAt = (f) => {
  const c = pathAt(f);
  let dy = yawAt(f + 2) - yawAt(f - 2); dy = Math.atan2(Math.sin(dy), Math.cos(dy));
  const chaos = moodAt(f) === "chaos";
  const roll = clamp(-dy * 60, -14, 14) + (chaos ? 4 * Math.sin(f * 0.09) : 0);
  const hd = hand(f, 3, chaos ? 1.2 : 0.5);
  return jitterCam({ ...c, roll, near: 0.05 }, hd);
};
const speedAt = (f) => { const a = pathAt(f - 1), b = pathAt(f + 1); return Math.hypot(...sub(b.pos, a.pos)) / 2 + Math.hypot(...sub(b.look, a.look)) / 6; };

// ---------------- light: zone + mood, blended over 30 frames at each line ----------------
const STATION = { ...base, fog: [60, 600], az: 210, el: 48, sun: [1.32, 1.18, 0.96], amb: [0.5, 0.48, 0.54], gnd: [0.36, 0.32, 0.26], top: "#3f86dc", mid: "#9cc6ee", hor: "#f2e6cc", sat: 1.12, gain: [1.04, 1.0, 0.96], card: [1.03, 1, 0.96], disc: 0.003 };
const HALL = { ...base, fog: [40, 300], az: 150, el: 40, sun: [1.05, 0.98, 0.86], amb: [0.56, 0.55, 0.6], gnd: [0.34, 0.32, 0.3], top: "#6aa0e8", mid: "#b8d8f4", hor: "#f6eedc", sat: 1.08, gain: [1.04, 1.0, 0.96], card: [1.03, 1.0, 0.97], lift: [0.05, 0.05, 0.05] };
const HALLX = { ...HALL, sat: 1.18, gain: [1.08, 0.97, 0.92], card: [1.05, 0.98, 0.94] };
const HALLW = { ...HALL, sat: 1.14, gain: [1.06, 1.02, 0.94], card: [1.06, 1.02, 0.96] };
const HALLS = { ...HALL, sat: 0.9, gain: [0.98, 0.99, 1.04], card: [0.98, 0.99, 1.03] };
const zoneOf = (f) => (pathAt(f).pos[0] < -40 ? "station" : "hall");
const lightFor = (f) => { if (zoneOf(f) === "station") return STATION; const m = moodAt(f); return m === "chaos" || m === "tense" ? HALLX : m === "happy" || m === "hope" ? HALLW : m === "sad" ? HALLS : HALL; };
const lightAt = (f) => { const i = lineAt(f), a = LINES[i].a; if (i === 0 || f >= a + 30) return lightFor(f); return blendL(lightFor(a - 1), lightFor(f), smooth(lin(a, a + 30, f))); };

// ---------------- acting ----------------
const lookTo = (cam, from, to) => { const R = camRight(cam), d = norm([to[0] - from[0], 0, to[2] - from[2]]); return clamp((d[0] * R[0] + d[2] * R[2]) * 1.3, -1, 1); };
const VAR = { // per mood, a few faces so neighbours differ; [first half, second half] of the line
  calm: [["think", "calm"], ["calm", "think"], ["squint", "think"], ["think", "soft"], ["calm", "smile"]],
  sad: [["sad", "pained"], ["worried", "sad"], ["pained", "dazed"], ["sad", "blank"], ["dazed", "sad"]],
  tense: [["worried", "nervous"], ["think", "worried"], ["nervous", "squint"], ["squint", "worried"], ["worried", "think"]],
  happy: [["smile", "beam"], ["beam", "grin"], ["grin", "smile"], ["smile", "soft"], ["beam", "smile"]],
  hope: [["soft", "smile"], ["think", "smile"], ["smile", "beam"], ["soft", "think"], ["smile", "soft"]],
  shock: [["shock", "dazed"], ["gasp", "worried"], ["shock", "pained"], ["dazed", "shock"], ["gasp", "sad"]],
  chaos: [["sayA", "sayB"]],
};
const ACTS = ["talk", "shout", "scared", "cry", "happy", "speak", "stand", "write", "watch", "nod", "point"];
// opts for one character in line l at frame f; i = its index (variation), speaker gets lip sync
const actOf = (id, i, f, l, cam, seated = true, headPos = null) => {
  const half = f >= (l.a + l.b2) / 2, seed = 50 + i * 7;
  let act = (l.act && l.act[id]) || null, mood = l.mood || "calm";
  const watch = l.watch || (String(mood).startsWith("watch") ? String(mood).split(/[\s:]+/)[1] : null);
  if (String(mood).startsWith("watch")) mood = "calm";
  let o = { sit: seated, ...DEAD, armR: "hang", armL: "hang" };
  const v = (VAR[mood] || VAR.calm)[i % (VAR[mood] || VAR.calm).length];
  o.expr = v[half ? 1 : 0];
  if (mood === "chaos" && !act) act = "talk";
  if (act && !ACTS.includes(act)) { o.expr = act; act = null; } // a plain expression name
  if (act === "talk") o = { ...o, expr: talk(f + seed * 3, -1e9, 1e9, "calm"), ...(i % 2 ? { armR: "point" } : { armL: { to: [180 + 20 * Math.sin(f * 0.4 + i), 420], k: 1, front: true } }), headTilt: 6 * Math.sin(f * 0.3 + i) };
  if (act === "shout") o = { ...o, sit: false, expr: "angry", armR: f % 16 < 8 ? "flail" : "up", armL: f % 20 < 10 ? "up" : "point", headTilt: 9 * Math.sin(f * 0.5) };
  if (act === "scared") o = { ...o, expr: f % 60 < 30 ? "nervous" : "worried", look: f % 40 < 20 ? -0.7 : 0.7, headTilt: -6, armR: { to: [330, 640], k: 1, front: true }, armL: { to: [270, 640], k: 1, front: true } };
  if (act === "cry") o = { ...o, expr: half ? "wet" : "sad", tears: half ? 0.6 : 0.3, headTilt: -10 };
  if (act === "happy") o = { ...o, expr: half ? "beam" : "smile", headTilt: 4 };
  if (act === "stand") o = { ...o, sit: false };
  if (act === "nod") o = { ...o, expr: "smile", headTilt: (f % 24 < 8) ? 6 : 0 };
  if (act === "point") o = { ...o, armR: "point", expr: o.expr };
  if (act === "write") o = { ...o, armR: { to: [400 + 14 * Math.sin(f * 0.9), 560 + 6 * Math.sin(f * 1.3)], k: 1, front: true }, propR: "pen" };
  // the speaker of this line talks (lip sync from the VO); calm open hand unless shouting
  if (l.who === id) { const sh = act === "shout";
    o = { ...o, ...(sh ? {} : { expr: o.expr === "angry" ? "angry" : half ? "smile" : "calm", armR: { to: [snapKeys(f, [[l.a, 380], [l.a + 6, 470]]), snapKeys(f, [[l.a, 620], [l.a + 6, 520]])], k: 1, front: true }, headTilt: 4 * Math.sin(f * 0.07) }), ...say(f, l.a, l.b, { shout: sh }) }; }
  if (watch && watch !== id && SEATS[watch] != null && headPos) o.look = lookTo(cam, headPos, head(watch));
  if (l.who && l.who !== id && SEATS[l.who] != null && headPos && !watch && act !== "talk" && act !== "scared") o.look = lookTo(cam, headPos, head(l.who)) * 0.8;
  o.blink = blinkAt(f, seed);
  return { o, act };
};

const station = (f, li, cam) => {
  if (zoneOf(f) !== "station" && pathAt(f).pos[0] < -34) {} else if (zoneOf(f) !== "station") return [];
  const l = LN(f), out = [], spots = [[-57.2, -3.2], [-57.6, 4.4], [-56.6, 6.6], [-57.9, -6.4], [-56.8, -1.2], [-58.3, 8.6]];
  const lmood = l.mood === "chaos" || String(l.mood).startsWith("watch") ? "tense" : l.mood || "sad";
  spots.forEach(([x, z], i) => {
    const v = (VAR[lmood] || VAR.sad)[i % 5], half = f >= (l.a + l.b2) / 2;
    const arms = lmood === "tense" || lmood === "shock" ? (i % 2 ? { armR: "shrug", armL: "shrug" } : { armR: { to: [380, 300], k: 1, front: true }, propR: "letter", armL: "hang" }) : { armR: { to: [380, 560], k: 1, front: true }, propR: "letter", armL: i % 3 ? "bag" : "hang" };
    out.push(person("tr" + i, TRAVEL[i], x, z, 20 + i, f, li, { ...DEAD, expr: v[half ? 1 : 0], headTilt: half && i % 2 ? 8 : 0, ...arms }));
  });
  // the hero with the ticket: shock + tears when the ticket gets stamped
  const ts = PLAN.ticketAt ?? -1; let e = { expr: (VAR[lmood] || VAR.sad)[0][0] };
  if (ts >= 0 && f >= ts) e = f < ts + 14 ? { expr: "shock", tears: 0 } : f < ts + 40 ? { expr: "wet", tears: 0.7 } : { expr: "dazed", tears: 0.4 };
  out.push(person("hero", HERO_TRAVEL, -56.25, 1.45, 5, f, li, { ...DEAD, ...e, armR: { to: [380, 620], k: 1, front: true }, armL: { to: [220, 620], k: 1, front: true } }));
  return out;
};
const deskKids = (f, li) => {
  const x = pathAt(f).pos[0]; if (x > -14 || x < -40) return [];
  const l = LN(f), m = l.mood === "chaos" ? "tense" : l.mood || "calm";
  return DESKS.slice(0, 9).map(([dx, dz], i) => { const lk = ["a", "b", "c", "d", "e", "calm", "loud", "shy", "a"][i], v = (VAR[m] || VAR.calm)[i % 5];
    return person("dk" + i, withBib(CAND_BASE[lk], 30 + i, { key: CAND_BASE[lk].key + "D" + i }), dx - 0.75, dz, 40 + i, f, li,
      { sit: true, ...DEAD, expr: v[f >= (l.a + l.b2) / 2 ? 1 : 0], armR: { to: [372 + 10 * Math.sin((f + i * 7) * 0.5), 500 + 8 * Math.sin((f + i * 5) * 0.37)], k: 1, front: true }, propR: "pen", armL: { to: [240, 520], k: 1, front: true }, look: 0.2 }, { y: 0 }); });
};
const shouting = (f, id) => { const l = LN(f); return l.act && l.act[id] === "shout"; };
const gd = (f, li, cam) => {
  if (pathAt(f).pos[0] < -24) return [];
  const l = LN(f), out = [];
  IDS.forEach((id, i) => {
    const p = SP(id), { o } = actOf(id, i, f, l, cam, true, head(id));
    let outfit = CASTOBJ[id];
    if (shouting(f, id)) outfit = { ...outfit, key: outfit.key + "Red", skin: "#e8826a" };
    out.push(person("gd_" + id, outfit, p[0], p[1], 60 + i, f, li, o, { y: 0 }));
  });
  // the assessor: watches the speaker, writes on stamps / board lines
  { const [ax, az] = ASSESSOR_AT, a = (PLAN.cast && PLAN.cast.assessor) ? actOf("assessor", 3, f, l, cam, true).o : null;
    const tgt = l.who && SEATS[l.who] != null ? head(l.who) : [GD[0], HEADY, GD[1]];
    const writing = (l.act && l.act.assessor === "write") || (l.stamp && Object.keys(l.stamp).length) || l.board;
    const o = { ...DEAD, sit: true, blink: blinkAt(f, 33), expr: (l.act && l.act.assessor && !ACTS.includes(l.act.assessor)) ? l.act.assessor : l.mood === "chaos" ? "unimpressed" : l.mood === "happy" || l.mood === "hope" ? "smile" : "calm",
      armR: writing ? { to: [400 + 14 * Math.sin(f * 0.9), 560 + 6 * Math.sin(f * 1.3)], k: 1, front: true } : { to: [400, 580], k: 1, front: true }, propR: "pen", armL: { to: [230, 590], k: 1, front: true },
      look: lookTo(cam, [ax, 1.5, az], tgt), ...(l.who === "assessor" ? say(f, l.a, l.b) : {}) };
    out.push(person("assessor", ASSESSOR, ax, az, 33, f, li, a ? { ...o, ...a, sit: true } : o, { y: 0 }));
  }
  return out;
};
const seats = (f) => {
  const s = [], x = pathAt(f).pos[0];
  if (x > -24) { GD_SEATS.forEach((p, i) => s.push({ id: "gds" + i, kind: "chair", pos: p, y: 0 })); s.push({ id: "asc", kind: "chair", pos: ASSESSOR_AT, y: 0 }); }
  if (x <= -14 && x >= -40) DESKS.slice(0, 9).forEach(([dx, dz], i) => s.push({ id: "dks" + i, kind: "chair", pos: [dx - 0.75, dz], y: 0 }));
  return s;
};

// ---------------- stamps, board, timer, end card from the lines ----------------
const STAMPS = []; // {id, kind, a, b}
LINES.forEach((l, i) => { for (const [id, kind] of Object.entries(l.stamp || {})) { if (id === "ticket") continue; const nx = LINES[Math.min(LINES.length - 1, i + 1)];
  STAMPS.push({ id, kind: kind === "in" ? "in" : "out", a: l.a + 8, b: (i + 1 < LINES.length ? nx.b2 : l.b2) }); } });
const boardAt = (f) => { let b = 0; for (const [fr, k] of PLAN.boards || []) if (f >= fr) b = Math.max(b, k); return b; };
const timerLine = LINES.find((x) => x.timer), timerStart = timerLine ? timerLine.a + 6 : null, timerRate = timerLine ? 240 / Math.max(30, timerLine.b2 - timerLine.a - 10) : 4;
const endStart = (() => { const s = PLAN.beats.find((x) => String(x.shot).startsWith("end_screen")); return s ? s.a : TOTAL - 90; })();
const shotNow = (f) => { let s = PLAN.beats[0]; for (const x of PLAN.beats) if (f >= x.a) s = x; return String(s.shot); };

const SH = (c, r = 9) => ({ c, r });
const SHOTS = [];
SHOTS.push({ id: "drone", a: 0, b: TOTAL, fn: (f) => {
  const cam = camAt(f), L = lightAt(f), li = lightAng(cam, L), l = LN(f), zone = zoneOf(f);
  const actors = [...station(f, li, cam), ...deskKids(f, li), ...gd(f, li, cam)];
  const fx = [];
  for (const id of IDS) {
    const h = [SP(id)[0], 1.55, SP(id)[1]];
    if (shouting(f, id)) fx.push(...earSteam(f, id + "s", h));
    if (l.act && l.act[id] === "scared") for (let a = l.a + 6; a < l.b2; a += 40) fx.push(...sweatAt(f, "sw" + id + a, [h[0] + 0.15, 1.38, h[2]], a, 18));
    if (l.act && l.act[id] === "happy") fx.push(...sparkleAt(f, "sp" + id, [h[0], 1.6, h[2]], { n: 3, r: 0.35, size: 0.16 }));
  }
  const stamps = [];
  for (const s of STAMPS) if (f >= s.a && f < s.b && SEATS[s.id] != null) { const p = SP(s.id), k = clamp((f - s.a) / 6);
    stamps.push({ kind: s.kind, at: [p[0] + (s.kind === "in" ? 0 : 0.3), s.kind === "in" ? 2.05 : 1.9, p[1] + 0.15], k, size: s.kind === "in" ? 0.65 : 0.55 });
    if (s.kind === "out") fx.push(...popAt(f, "pop" + s.id + s.a, s.a + 4, [p[0], 1.75, p[1]], 0.3)); else if (f > s.a) fx.push(...sparkleAt(f, "si" + s.id, [p[0], 1.6, p[1]], { n: 3, r: 0.35, size: 0.16 })); }
  const ticketK = PLAN.ticketAt >= 0 ? clamp((f - PLAN.ticketAt) / 7) : 0;
  if (PLAN.ticketAt >= 0) fx.push(...popAt(f, "phero", PLAN.ticketAt + 2, [-56.25, 1.9, 1.45], 0.25));
  const glowWho = l.who && SEATS[l.who] != null && (l.mood === "hope" || l.mood === "happy" || (l.act && l.act[l.who] === "happy")) ? l.who : null;
  const world = {
    camPos: cam.pos, seats: seats(f), train: zone === "station" ? -8 + f * 0.02 : 0,
    ticket: { stamp: ticketK }, timer: timerStart == null || f < timerStart ? 240 : Math.max(0, 240 - (f - timerStart) * timerRate), clock: PLAN.clock ?? 2,
    stamps, board: boardAt(f), endk: clamp((f - endStart) / 40),
    glow: zone === "station" ? [] : f < endStart ? [lampLight([ASSESSOR_AT[0] + 0.7, 1.15, ASSESSOR_AT[1] + 0.6], COL.lamp, 0.8, 3, 0.4), lampLight([-16.3, 3.0, 0], COL.tv, 0.5, 5, 0.3), ...(glowWho ? [lampLight([SP(glowWho)[0] - 0.6, 1.9, SP(glowWho)[1]], COL.gold, clamp((f - l.a) / 40) * 0.9, 2.4, 0.3)] : [])] : [lampLight([-0.6, 3.2, 0], COL.ice, clamp((f - endStart) / 60), 6, 0.5)],
    flakes: zone === "hall" ? { c: cam.look, box: [8, 5, 8], size: 6, fall: 0.04, col: [1, 0.95, 0.82], a: 0.4 } : null,
  };
  const lookD = zone === "station" ? 3 : shotNow(f).startsWith("face") ? 6 : 4;
  const fast = speedAt(f) > 0.6;
  const tint = zone === "station" ? COL_SH.navy : l.mood === "chaos" || l.mood === "tense" ? COL_SH.plum : l.mood === "happy" || l.mood === "hope" ? COL_SH.teal : COL_SH.navy;
  const kicks = []; for (const s of STAMPS) kicks.push({ f: s.a + 2, a: 0.02 }); if (PLAN.ticketAt >= 0) kicks.push({ f: PLAN.ticketAt + 2, a: 0.02 });
  for (const ln of LINES) if (ln.act && Object.values(ln.act).includes("shout")) kicks.push({ f: ln.a + 2, a: 0.02 });
  return { cam, L, actors, fx, world, dof: D(cam, cam.look, lookD), shadow: SH(cam.look, zone === "station" ? 18 : 12), blur: fast ? { n: 3, span: 0.3 } : null, vign: 0.2,
    look: { tint, halo: f > endStart ? 0.45 : 0.25, ...(glowWho ? { pool: { at: head(glowWho), r: 0.55, k: 0.7, col: [1, 0.86, 0.62] } } : {}) }, kicks };
} });
