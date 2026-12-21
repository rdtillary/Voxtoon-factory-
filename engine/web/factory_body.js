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
// IO room + GTO ground shots
const IOH = [IO_AT[0], HEADY, IO_AT[1]], HEROH = [HERO_AT[0], HEADY, HERO_AT[1]];
Object.assign(SHOTLIB, {
  io_door: { z: "io", A: C([1.0, 1.75, 7.9], [6.5, 1.3, 6.0], 50), B: C([1.6, 1.7, 7.5], [6.6, 1.25, 6.0], 46) },
  io_wide: { z: "io", A: C([2.0, 2.55, 2.6], [6.0, 1.0, 6.1], 50), B: C([2.4, 2.35, 3.0], [6.0, 1.05, 6.1], 46) },
  io_side: { z: "io", A: C([3.0, 1.75, 9.9], [6.4, 1.2, 6.0], 48), B: C([3.4, 1.65, 9.5], [6.4, 1.2, 6.0], 44) },
  io_over: { z: "io", A: C([3.55, 1.62, 6.75], [7.5, 1.32, 5.95], 40), B: C([3.8, 1.58, 6.62], [7.5, 1.3, 5.95], 36) },
  io_cand: { z: "io", A: C([8.55, 1.62, 5.25], [4.55, 1.26, 6.05], 40), B: C([8.3, 1.58, 5.4], [4.55, 1.26, 6.05], 36) },
  io_piq: { z: "io", A: C([5.25, 1.55, 5.3], [6.0, 0.8, 5.55], 42), B: C([5.55, 1.3, 5.42], [6.0, 0.81, 5.55], 40) },
  io_lamp: { z: "io", A: C([5.0, 1.45, 7.9], [7.5, 1.3, 6.0], 44), B: C([5.35, 1.4, 7.6], [7.5, 1.3, 6.0], 40) },
  gto_wide: { z: "gto", A: C([-14.0, 9.5, 12.5], [-25.0, 0.6, 24.0], 54), B: C([-17.0, 7.0, 12.2], [-25.5, 0.6, 22.5], 52) },
  gto_pgt: { z: "gto", A: C([-27.5, 2.0, 13.6], [-24.5, 0.9, 22.0], 50), B: C([-29.8, 1.8, 15.0], [-24.0, 0.9, 22.5], 50) },
  gto_group: { z: "gto", A: C([-25.4, 2.3, 13.2], [-26.0, 1.2, 17.9], 46), B: C([-25.6, 2.0, 14.1], [-26.0, 1.25, 17.8], 44) },
  gto_officer: { z: "gto", A: C([-22.5, 1.75, 16.5], [-19.5, 1.5, 19.2], 42), B: C([-21.8, 1.7, 17.2], [-19.5, 1.52, 19.2], 38) },
  gto_obstacles: { z: "gto", A: C([-14.0, 5.8, 23.5], [-25.0, 0.8, 31.5], 54), B: C([-30.0, 5.4, 24.0], [-22.0, 0.8, 31.5], 54) },
  gto_snake: { z: "gto", A: C([-12.6, 1.6, 15.0], [-14.2, 0.3, 17.0], 44), B: C([-11.8, 2.0, 16.4], [-14.0, 0.3, 17.0], 46) },
  gto_sign: { z: "gto", A: C([-19.6, 2.4, 14.6], [-12.6, 2.0, 15.2], 52), B: C([-18.3, 2.2, 15.1], [-12.6, 2.0, 15.2], 52) },
});
const zoneAt = (p) => (p[0] < -40 ? "station" : p[0] > 0.2 && p[2] > 1.3 && p[2] < 11.2 ? "io" : p[0] > 0.2 && p[2] < -1.3 && p[2] > -11.3 ? "conf" : p[2] > 11.6 && p[0] < 5 ? "gto" : p[2] < -12 && p[0] < -10 ? "home" : "hall");
// Day 5 conference room, home, lecturette stage
const BH = (k) => [BOARD_SEATS[k][0], HEADY, BOARD_SEATS[k][1]], CHEROH = [CONF_HERO[0], HEADY, CONF_HERO[1]];
const MOMH = [HOME_MOM[0], HEADY + 0.03, HOME_MOM[1]], DADH = [HOME_DAD[0], HEADY + 0.03, HOME_DAD[1]], HHEROH = [HOME_HERO[0], 1.52, HOME_HERO[1]];
const LECTH = [PODIUM[0], 1.52 + STAGE_Y, PODIUM[1] + 0.42];
Object.assign(SHOTLIB, {
  conf_door: { z: "conf", A: C([1.0, 1.8, -7.6], [7.0, 1.3, -6.25], 50), B: C([1.6, 1.75, -7.2], [7.2, 1.25, -6.25], 46) },
  conf_wide: { z: "conf", A: C([1.4, 2.8, -1.9], [6.6, 1.0, -6.6], 52), B: C([1.9, 2.5, -2.3], [6.8, 1.05, -6.5], 48) },
  conf_board: { z: "conf", A: C([4.2, 1.7, -2.4], [7.8, 1.25, -6.25], 48), B: C([4.6, 1.6, -2.9], [7.8, 1.25, -6.6], 46) },
  conf_hero: { z: "conf", A: C([6.0, 1.6, -7.3], [3.9, 1.26, -6.2], 42), B: C([5.6, 1.5, -6.9], [3.9, 1.26, -6.25], 38) },
  conf_back: { z: "conf", A: C([1.6, 1.5, -5.6], [7.8, 1.3, -6.25], 42), B: C([2.2, 1.45, -5.9], [7.8, 1.3, -6.25], 38) },
  home_wide: { z: "home", A: C([-24.0, 3.2, -12.8], [-24.0, 1.0, -22.0], 52), B: C([-24.0, 2.4, -14.6], [-23.8, 1.1, -22.2], 50) },
  home_sofa: { z: "home", A: C([-23.6, 1.7, -19.2], [-25.6, 1.25, -23.4], 44), B: C([-24.0, 1.6, -20.0], [-25.6, 1.25, -23.4], 40) },
  home_door: { z: "home", A: C([-20.4, 1.7, -21.6], [-18.2, 1.4, -18.5], 48), B: C([-20.8, 1.65, -21.2], [-18.4, 1.4, -18.6], 46) },
  home_letter: { z: "home", A: C([-22.6, 1.6, -20.6], [-23.5, 0.47, -21.8], 44), B: C([-22.9, 1.35, -20.9], [-23.5, 0.47, -21.8], 42) },
  home_cal: { z: "home", A: C([-27.0, 2.05, -20.8], [-30, 2.0, -20.5], 46), B: C([-27.3, 2.05, -20.8], [-30, 2.0, -20.5], 44) },
  screen: { z: "hall", A: C([-7.2, 3.1, 0.6], [-0.15, 3.15, 0], 50), B: C([-5.6, 3.15, 0.25], [-0.15, 3.15, 0], 46) },
  screen_close: { z: "hall", A: C([-4.6, 3.3, -0.5], [-0.15, 3.25, 0], 44), B: C([-4.1, 3.2, 0.4], [-0.15, 3.2, 0], 42) },
  lect_wide: { z: "hall", A: C([-7.2, 2.6, 2.2], [-9.8, 1.5, 9.0], 48), B: C([-8.4, 2.3, 3.8], [-9.6, 1.6, 9.2], 46) },
  lect_board: { z: "hall", A: C([-10.8, 2.3, 5.6], [-11.6, 2.2, 8.4], 46), B: C([-11.2, 2.25, 6.3], [-11.6, 2.2, 8.4], 44) },
  
});
const gtoSpot = (k) => GTO_SPOTS[SEATS[k] ?? 0];
const faceAt = (h, to, { d = 1.6, up = 0.25, fov = 40, side = 0 } = {}) => { const dir = norm([to[0] - h[0], 0, to[2] - h[2]]), a = Math.atan2(dir[0], dir[2]) + side; return C([h[0] + Math.sin(a) * d, h[1] + up, h[2] + Math.cos(a) * d], [h[0], h[1] - 0.02, h[2]], fov); };
// parametric shots: "face c7", "two c7 c12", "turn c4" (everyone looks at c4, seen from behind the group)
const shotOf = (spec) => {
  if (typeof spec === "object" && spec) return { z: zoneAt(spec.pos), A: C(spec.pos, spec.look, spec.fov || 44), B: C(spec.pos2 || spec.pos, spec.look2 || spec.look, spec.fov2 || spec.fov || 44) };
  const [name, ...args] = String(spec || "gd_wide").trim().split(/\s+/);
  if (name === "lect_timer") return SHOTLIB.lect_board;
  if (SHOTLIB[name]) return SHOTLIB[name];
  if (name === "bface" && BOARD_SEATS[args[0]]) { const h = BH(args[0]); return { z: "conf", A: faceAt(h, CHEROH, { d: 2.0, up: 0.3, fov: 42, side: 0.2 }), B: faceAt(h, CHEROH, { d: 1.5, up: 0.18, fov: 40, side: 0.1 }) }; }
  if (name === "hface" && ["mom", "dad", "hero"].includes(args[0])) { const h = args[0] === "mom" ? MOMH : args[0] === "dad" ? DADH : HHEROH; const to = [-24, 1.4, -15]; return { z: "home", A: faceAt(h, to, { d: 2.0, up: 0.3, fov: 42 }), B: faceAt(h, to, { d: 1.5, up: 0.18, fov: 40, side: 0.12 }) }; }
  if (name === "lect_face") return { z: "hall", A: faceAt(LECTH, [-8, 1.5, 0], { d: 2.2, up: 0.2, fov: 42 }), B: faceAt(LECTH, [-8, 1.5, 0], { d: 1.6, up: 0.1, fov: 40, side: 0.12 }) };
  if (name === "face" && args[0] === "io") return { z: "io", A: faceAt(IOH, HEROH, { d: 1.9, up: 0.3, fov: 42, side: 0.25 }), B: faceAt(IOH, HEROH, { d: 1.45, up: 0.18, fov: 40, side: 0.12 }) };
  if (name === "face" && args[0] === "hero") return { z: "io", A: faceAt(HEROH, IOH, { d: 1.9, up: 0.3, fov: 42, side: -0.25 }), B: faceAt(HEROH, IOH, { d: 1.45, up: 0.18, fov: 40, side: -0.12 }) };
  if (name === "gface" && args[0] === "gto") { const h = [GTO_OFF[0], 1.52, GTO_OFF[1]]; return { z: "gto", A: faceAt(h, [GTO_C[0], 1.5, GTO_C[1] - 5], { d: 2.4, up: 0.3, fov: 42 }), B: faceAt(h, [GTO_C[0], 1.5, GTO_C[1] - 5], { d: 1.8, up: 0.2, fov: 40, side: 0.12 }) }; }
  if (name === "gface" && SEATS[args[0]] != null) { const p = gtoSpot(args[0]), h = [p[0], 1.52, p[1]]; return { z: "gto", A: faceAt(h, [p[0], 1.5, p[1] - 3], { d: 2.0, up: 0.7, fov: 42 }), B: faceAt(h, [p[0], 1.5, p[1] - 3], { d: 1.5, up: 0.55, fov: 40, side: 0.12 }) }; }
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
const H2IO = [C([-4.0, 2.2, 8.0], [0, 1.7, 8.0], 50), C([-0.3, 1.7, 8.0], [4.5, 1.5, 7.4], 50), C([2.2, 1.9, 7.4], [6.5, 1.3, 6.0], 48)];
const IO2H = [C([2.4, 1.9, 7.9], [-1, 1.7, 8.0], 50), C([0.3, 1.7, 8.0], [-4, 1.9, 7.4], 50), C([-3.5, 2.4, 6.4], [-8, 1.6, 2], 50)];
const H2G = [C([-29.5, 3.0, 0.4], [-40, 3.0, 0], 50), C([-36.2, 3.4, 0.2], [-35.5, 3.4, 9], 50), C([-34.5, 6.2, 9.5], [-25, 1.0, 21], 52)];
const G2H = [C([-34.5, 6.0, 9.5], [-36.2, 3.4, 0], 52), C([-36.4, 3.4, 0.4], [-30, 3.0, 0], 46), C([-29.5, 3.0, 0.4], [-20, 1.8, 0], 50)];
const S2G = [C([-50.4, 5.7, 0.2], [-42, 5.8, 0], 56), C([-43.5, 6.8, 6.5], [-30, 1.5, 20], 52)];
const G2S = [C([-40.5, 6.8, 8.0], [-50, 3.0, 0], 52), C([-46, 4.5, 0.5], [-56, 2.5, 0], 52)];
const H2C = [C([-4.0, 2.2, -8.0], [0, 1.7, -8.0], 50), C([-0.3, 1.7, -8.0], [4.5, 1.5, -7.4], 50), C([2.2, 1.9, -7.4], [7.0, 1.3, -6.25], 48)];
const C2H = [C([2.4, 1.9, -7.9], [-1, 1.7, -8.0], 50), C([0.3, 1.7, -8.0], [-4, 1.9, -7.4], 50), C([-3.5, 2.4, -6.4], [-8, 1.6, -2], 50)];
const H2HOME = [C([-29.5, 3.0, -0.4], [-40, 3.0, 0], 50), C([-36.2, 3.4, -0.2], [-35.5, 3.4, -9], 50), C([-33, 4.6, -11.5], [-24, 1.5, -20], 52)];
const HOME2H = [C([-33, 4.6, -11.5], [-36.2, 3.4, 0], 52), C([-36.4, 3.4, -0.4], [-30, 3.0, 0], 46), C([-29.5, 3.0, -0.4], [-20, 1.8, 0], 50)];
const ROUTE = { "hall>conf": H2C, "conf>hall": C2H, "hall>home": H2HOME, "home>hall": HOME2H, "station>hall": TO_HALL, "hall>station": TO_STATION, "hall>io": H2IO, "io>hall": IO2H, "hall>gto": H2G, "gto>hall": G2H, "station>gto": S2G, "gto>station": G2S,
  "station>io": [...TO_HALL, ...H2IO], "io>station": [...IO2H, ...TO_STATION], "io>gto": [...IO2H, ...H2G], "gto>io": [...G2H, ...H2IO] };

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
    if (S.z !== zone) { const way = ROUTE[zone + ">" + S.z] || [...(ROUTE[zone + ">hall"] || []), ...(ROUTE["hall>" + S.z] || [])], tr = Math.min(len * 0.6, 22 * (way.length + 1));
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
const IOL = { ...HALL, fog: [30, 200], sun: [0.92, 0.82, 0.66], amb: [0.5, 0.46, 0.48], sat: 1.12, gain: [1.08, 1.0, 0.9], card: [1.06, 0.99, 0.9], lift: [0.05, 0.04, 0.04] };
const IOX = { ...IOL, sat: 1.2, gain: [1.1, 0.96, 0.9], card: [1.07, 0.96, 0.92], amb: [0.44, 0.4, 0.46] };
const IOS = { ...IOL, sat: 0.92, gain: [0.98, 0.99, 1.04], card: [0.98, 0.99, 1.03] };
const GTOL = { ...STATION, az: 120, el: 52, sat: 1.14 };
const CONFL = { ...HALL, fog: [30, 200], sun: [0.95, 0.92, 0.86], amb: [0.52, 0.52, 0.58], sat: 1.06, card: [1.02, 1.0, 0.98] };
const HOMEL = { ...STATION, fog: [40, 400], az: 200, el: 40, sun: [1.15, 1.02, 0.82], amb: [0.52, 0.48, 0.5], sat: 1.12, gain: [1.06, 1.0, 0.93], card: [1.05, 1.0, 0.94] };
const zoneOf = (f) => zoneAt(pathAt(f).pos);
const lightFor = (f) => { const z = zoneOf(f); if (z === "station") return STATION; if (z === "gto") return GTOL; if (z === "conf") return moodAt(f) === "sad" ? { ...CONFL, sat: 0.9 } : CONFL; if (z === "home") return moodAt(f) === "sad" ? { ...HOMEL, sat: 0.9, gain: [0.98, 0.99, 1.04] } : HOMEL;
  if (z === "io") { const m = moodAt(f); return m === "chaos" || m === "tense" || m === "shock" ? IOX : m === "sad" ? IOS : IOL; } const m = moodAt(f); return m === "chaos" || m === "tense" ? HALLX : m === "happy" || m === "hope" ? HALLW : m === "sad" ? HALLS : HALL; };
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
const ACTS = ["enter", "talk", "shout", "scared", "cry", "happy", "speak", "stand", "write", "watch", "nod", "point"];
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
  const x = pathAt(f).pos[0]; if (x > -14 || x < -40 || zoneOf(f) === "gto") return [];
  const l = LN(f), m = l.mood === "chaos" ? "tense" : l.mood || "calm";
  return DESKS.slice(0, 9).map(([dx, dz], i) => { const lk = ["a", "b", "c", "d", "e", "calm", "loud", "shy", "a"][i], v = (VAR[m] || VAR.calm)[i % 5];
    return person("dk" + i, withBib(CAND_BASE[lk], 30 + i, { key: CAND_BASE[lk].key + "D" + i }), dx - 0.75, dz, 40 + i, f, li,
      { sit: true, ...DEAD, expr: v[f >= (l.a + l.b2) / 2 ? 1 : 0], armR: { to: [372 + 10 * Math.sin((f + i * 7) * 0.5), 500 + 8 * Math.sin((f + i * 5) * 0.37)], k: 1, front: true }, propR: "pen", armL: { to: [240, 520], k: 1, front: true }, look: 0.2 }, { y: 0 }); });
};
const shouting = (f, id) => { const l = LN(f); return l.act && l.act[id] === "shout"; };
const gd = (f, li, cam) => {
  if (pathAt(f).pos[0] < -24 || zoneOf(f) === "gto" || (zoneOf(f) === "io" && pathAt(f).pos[0] > 1.5)) return [];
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
// IO room: the IO behind the desk, the candidate (cast "hero", or chest 14) on the chair; act hero: enter = walks in from the door
const HERO = (() => { const c = (PLAN.cast || {}).hero || {}; return withBib(CAND_BASE[c.look || "calm"] || CAND_BASE.calm, c.bib ?? 14, { key: "ioHero" }); })();
const enterL = LINES.find((x) => x.act && x.act.hero === "enter");
const ioRoom = (f, li, cam) => {
  if (zoneOf(f) !== "io" && !(zoneOf(f) === "hall" && pathAt(f).pos[0] > -6)) return [];
  const l = LN(f), out = [];
  { const { o } = actOf("io", 2, f, l, cam, true, IOH); o.look = lookTo(cam, IOH, HEROH) * 0.9; if (l.who !== "io" && !(l.act && l.act.io)) o.expr = l.mood === "happy" || l.mood === "hope" ? "smile" : l.mood === "chaos" || l.mood === "tense" ? "squint" : "calm";
    if (!(l.act && l.act.io && l.act.io !== "write")) o.armL = { to: [230, 590], k: 1, front: true };
    out.push(person("io", IO, IO_AT[0], IO_AT[1], 77, f, li, o, { y: 0 })); }
  { const { o } = actOf("hero", 4, f, l, cam, true, HEROH); o.look = lookTo(cam, HEROH, IOH) * 0.9;
    if (enterL && f < enterL.a) return out;
    if (enterL && f < enterL.a + Math.round((enterL.b2 - enterL.a) * 0.6)) { const fb = enterL.a + Math.round((enterL.b2 - enterL.a) * 0.6); out.push(walkF("hero", HERO, [1.2, 8.0], [HERO_AT[0] - 0.05, HERO_AT[1] + 0.1], enterL.a, fb - 8, f, 79, li, { ...o, sit: false, expr: "nervous", armR: "hang", armL: "hang" })); return out; }
    out.push(person("hero", HERO, HERO_AT[0], HERO_AT[1], 79, f, li, o, { y: 0 })); }
  return out;
};
// Day 5 conference: board behind the table (pres, psych, io, gto, techo), the candidate (hero) alone on the chair
const BOARDO = { pres: PRESIDENT, psych: PSYCH, io: IO, gto: GTO, techo: TECHO };
const conference = (f, li, cam) => {
  if (zoneOf(f) !== "conf" && !(zoneOf(f) === "hall" && pathAt(f).pos[0] > -6 && pathAt(f).pos[2] < -3)) return [];
  const l = LN(f), out = [];
  Object.entries(BOARD_SEATS).forEach(([k, [x, z]], i) => { const h = BH(k), { o } = actOf(k, i + 1, f, l, cam, true, h); o.look = lookTo(cam, h, CHEROH) * 0.8;
    if (l.who !== k && !(l.act && l.act[k])) o.expr = l.mood === "happy" || l.mood === "hope" ? "smile" : l.mood === "tense" || l.mood === "chaos" ? "squint" : "calm";
    if (!(l.act && l.act[k])) { o.armR = { to: [400, 580], k: 1, front: true }; o.armL = { to: [230, 590], k: 1, front: true }; }
    out.push(person("b_" + k, BOARDO[k], x, z, 110 + i, f, li, o, { y: 0 })); });
  { const { o } = actOf("hero", 4, f, l, cam, true, CHEROH); o.look = lookTo(cam, CHEROH, BH("pres")) * 0.9;
    if (enterL && f < enterL.a) return out;
    if (enterL && f < enterL.a + Math.round((enterL.b2 - enterL.a) * 0.6)) { const fb = enterL.a + Math.round((enterL.b2 - enterL.a) * 0.6); out.push(walkF("hero", HERO, [1.2, -8.0], [CONF_HERO[0] - 0.05, CONF_HERO[1] - 0.1], enterL.a, fb - 8, f, 79, li, { ...o, sit: false, expr: "nervous", armR: "hang", armL: "hang" })); return out; }
    out.push(person("hero", HERO, CONF_HERO[0], CONF_HERO[1], 79, f, li, o, { y: 0 })); }
  return out;
};
// home: mother on the sofa, father in the armchair, the candidate (hero) standing (act hero: enter = comes in at the door)
const home = (f, li, cam) => {
  if (zoneOf(f) !== "home" && !(pathAt(f).pos[2] < -9 && pathAt(f).pos[0] < -10)) return [];
  const l = LN(f), out = [];
  const { o: om } = actOf("mom", 1, f, l, cam, true, MOMH); om.look = lookTo(cam, MOMH, HHEROH) * 0.7; out.push(person("mom", MOTHER, HOME_MOM[0], HOME_MOM[1], 120, f, li, om, { y: 0.03 }));
  const { o: od } = actOf("dad", 2, f, l, cam, true, DADH); od.look = lookTo(cam, DADH, HHEROH) * 0.7; out.push(person("dad", FATHER, HOME_DAD[0], HOME_DAD[1], 121, f, li, od, { y: 0.03 }));
  const { o } = actOf("hero", 4, f, l, cam, false, HHEROH); o.sit = false; o.look = lookTo(cam, HHEROH, MOMH) * 0.6;
  if (enterL && f < enterL.a) return out;
  if (enterL && f < enterL.a + Math.round((enterL.b2 - enterL.a) * 0.6)) { const fb = enterL.a + Math.round((enterL.b2 - enterL.a) * 0.6); out.push(walkF("hero", HERO, [-18.6, -18.6], HOME_HERO, enterL.a, fb - 8, f, 79, li, { ...o, expr: "sad", armR: "bag", armL: "hang" })); return out; }
  out.push(person("hero", HERO, HOME_HERO[0], HOME_HERO[1], 79, f, li, o, { y: 0 }));
  return out;
};
// lecturette: the candidate (hero) at the podium on the stage
const LECT = PLAN.beats.some((b) => String(b.shot).startsWith("lect"));
const lectStart = (() => { const b = PLAN.beats.find((x) => String(x.shot).startsWith("lect")); return b ? b.a : 0; })();
const lecturette = (f, li, cam) => {
  if (!LECT || zoneOf(f) !== "hall" || pathAt(f).pos[2] < -1) return [];
  const l = LN(f), { o } = actOf("hero", 4, f, l, cam, false, LECTH); o.sit = false; if (!(l.act && l.act.hero)) { o.armR = { to: [380, 520], k: 1, front: true }; o.armL = { to: [220, 520], k: 1, front: true }; }
  return [person("hero", HERO, PODIUM[0], PODIUM[1] + 0.42, 79, f, li, o, { y: STAGE_Y })];
};
// GTO ground: the cast (same faces as the GD circle) stand in a group, the GTO with a clipboard
const gtoGround = (f, li, cam) => {
  if (zoneOf(f) !== "gto" && !(pathAt(f).pos[2] > 8 && pathAt(f).pos[0] > -42)) return [];
  const l = LN(f), out = [];
  IDS.forEach((id, i) => { const p = gtoSpot(id), h = [p[0], 1.52, p[1]]; if (Math.hypot(p[0] - cam.pos[0], p[1] - cam.pos[2]) < 1.3) return; const { o } = actOf(id, i, f, l, cam, false, h); o.sit = false;
    if (l.who === "gto" && !(l.act && l.act[id])) o.look = lookTo(cam, h, [GTO_OFF[0], 1.52, GTO_OFF[1]]) * 0.8;
    out.push(person("g_" + id, CASTOBJ[id], p[0], p[1], 90 + i, f, li, o, { y: 0 })); });
  { const g = [GTO_OFF[0], 1.52, GTO_OFF[1]], { o } = actOf("gto", 1, f, l, cam, false, g); o.sit = false; if (!(l.act && l.act.gto)) { o.propR = "clipboard"; o.armR = { to: [380, 520], k: 1, front: true }; }
    if (l.who !== "gto" && !(l.act && l.act.gto)) o.expr = l.mood === "chaos" ? "unimpressed" : l.mood === "happy" || l.mood === "hope" ? "smile" : "squint";
    out.push(person("gto", GTO, GTO_OFF[0], GTO_OFF[1], 88, f, li, o, { y: 0 })); }
  return out;
};
const seats = (f) => {
  const s = [], x = pathAt(f).pos[0];
  if (zoneOf(f) === "io" || x > -6) s.push({ id: "heroCh", kind: "chair", pos: HERO_AT, y: 0 });
  if (zoneOf(f) === "gto") return s;
  if (x > -24) { GD_SEATS.forEach((p, i) => s.push({ id: "gds" + i, kind: "chair", pos: p, y: 0 })); s.push({ id: "asc", kind: "chair", pos: ASSESSOR_AT, y: 0 }); }
  if (x <= -14 && x >= -40) DESKS.slice(0, 9).forEach(([dx, dz], i) => s.push({ id: "dks" + i, kind: "chair", pos: [dx - 0.75, dz], y: 0 }));
  return s;
};

// ---------------- stamps, board, timer, end card from the lines ----------------
const STAMPS = []; // {id, kind, a, b}
LINES.forEach((l, i) => { for (const [id, kind] of Object.entries(l.stamp || {})) { if (id === "ticket") continue; const nx = LINES[Math.min(LINES.length - 1, i + 1)];
  STAMPS.push({ id, kind: kind === "in" ? "in" : "out", a: l.a + 8, b: (i + 1 < LINES.length ? nx.b2 : l.b2) }); } });
// where a character's head is in the current zone (null = not here)
const posOf = (id, zone) => {
  if (zone === "io") return id === "hero" ? [HERO_AT[0], HEADY, HERO_AT[1]] : id === "io" ? IOH : null;
  if (zone === "conf") return id === "hero" ? CHEROH : BOARD_SEATS[id] ? BH(id) : null;
  if (zone === "home") return id === "hero" ? HHEROH : id === "mom" ? MOMH : id === "dad" ? DADH : null;
  if (zone === "gto") return id === "gto" ? [GTO_OFF[0], 1.52, GTO_OFF[1]] : SEATS[id] != null ? [gtoSpot(id)[0], 1.52, gtoSpot(id)[1]] : null;
  if (zone === "hall") return id === "hero" && LECT ? LECTH : SEATS[id] != null ? head(id) : null;
  return null; };
const lectAt = (f) => { let q = 0; for (const x of LINES) if (x.lect && f >= x.a + 6) q = x.lect; return q; };
const scrL = LINES.filter((x) => x.screen), scrStart = scrL.length ? scrL[0].a : -1;
const scrAt = (f) => (scrStart < 0 || !LINES[lineAt(f)].screen ? -1 : Math.floor(Math.max(0, f - scrStart) / 6));  // 10 fps recording at half speed, loops
const piqAt = (f) => { let q = 0; for (const x of LINES) if (x.piq && f >= x.a + 6) q = x.piq; return q; };
const boardAt = (f) => { let b = 0; for (const [fr, k] of PLAN.boards || []) if (f >= fr) b = Math.max(b, k); return b; };
const timerLine = LINES.find((x) => x.timer), timerStart = timerLine ? timerLine.a + 6 : null, timerRate = timerLine ? 240 / Math.max(30, timerLine.b2 - timerLine.a - 10) : 4;
const endStart = (() => { const s = PLAN.beats.find((x) => String(x.shot).startsWith("end_screen")); return s ? s.a : TOTAL - 90; })();
const shotNow = (f) => { let s = PLAN.beats[0]; for (const x of PLAN.beats) if (f >= x.a) s = x; return String(s.shot); };

const SH = (c, r = 9) => ({ c, r });
const SHOTS = [];
SHOTS.push({ id: "drone", a: 0, b: TOTAL, fn: (f) => {
  const cam = camAt(f), L = lightAt(f), li = lightAng(cam, L), l = LN(f), zone = zoneOf(f);
  const actors = [...station(f, li, cam), ...deskKids(f, li), ...gd(f, li, cam), ...ioRoom(f, li, cam), ...gtoGround(f, li, cam), ...conference(f, li, cam), ...home(f, li, cam), ...lecturette(f, li, cam)];
  const fx = [];
  for (const id of [...IDS, "hero", "io", "gto", "pres", "psych", "techo", "mom", "dad"]) {
    const pp = posOf(id, zone); if (!pp) continue; const bp = [pp[0], pp[2]];
    const h = [pp[0], pp[1] + 0.28, pp[2]];
    if (shouting(f, id)) fx.push(...earSteam(f, id + "s", h));
    if (l.act && l.act[id] === "scared") for (let a = l.a + 6; a < l.b2; a += 40) fx.push(...sweatAt(f, "sw" + id + a, [h[0] + 0.15, 1.38, h[2]], a, 18));
    if (l.act && l.act[id] === "happy") fx.push(...sparkleAt(f, "sp" + id, [h[0], 1.6, h[2]], { n: 3, r: 0.35, size: 0.16 }));
  }
  const stamps = [];
  for (const s of STAMPS) if (f >= s.a && f < s.b && posOf(s.id, zone)) { const pp = posOf(s.id, zone), p = [pp[0], pp[2]], k = clamp((f - s.a) / 6);
    const sm = zone === "hall" || zone === "gto" ? 1 : 0.6, sy = pp[1] - HEADY + (zone === "io" ? 0.05 : 0);
    stamps.push({ kind: s.kind, at: [p[0] + (s.kind === "in" ? 0 : 0.3 * sm), (s.kind === "in" ? 2.05 : 1.9) + sy, p[1] + 0.15], k, size: (s.kind === "in" ? 0.65 : 0.55) * sm });
    if (s.kind === "out") fx.push(...popAt(f, "pop" + s.id + s.a, s.a + 4, [p[0], 1.75, p[1]], 0.3)); else if (f > s.a) fx.push(...sparkleAt(f, "si" + s.id, [p[0], 1.6, p[1]], { n: 3, r: 0.35, size: 0.16 })); }
  const ticketK = PLAN.ticketAt >= 0 ? clamp((f - PLAN.ticketAt) / 7) : 0;
  if (PLAN.ticketAt >= 0) fx.push(...popAt(f, "phero", PLAN.ticketAt + 2, [-56.25, 1.9, 1.45], 0.25));
  const glowWho = zone === "hall" && l.who && SEATS[l.who] != null && (l.mood === "hope" || l.mood === "happy" || (l.act && l.act[l.who] === "happy")) ? l.who : null;
  const world = {
    camPos: cam.pos, seats: seats(f), train: zone === "station" ? -8 + f * 0.02 : 0,
    ticket: { stamp: ticketK }, timer: timerStart == null || f < timerStart ? 240 : Math.max(0, 240 - (f - timerStart) * timerRate), clock: PLAN.clock ?? 2,
    stamps, board: boardAt(f), endk: clamp((f - endStart) / 40), piq: piqAt(f), scr: scrAt(f), lect: lectAt(f), lectT: LECT ? clamp(180 - Math.max(0, f - lectStart - 20) / 30, 0, 180) : 180,
    glow: zone === "station" || zone === "gto" || zone === "home" ? [] : zone === "conf" ? [lampLight([9.8, 2.6, -6.25], COL.ice, 0.4, 5, 0.3)] : zone === "io" ? [lampLight([6.4, 1.17, 5.1], COL.lamp, 0.9, 2.6, 0.5), lampLight([10.2, 1.9, 6.0], COL.ice, 0.5, 4, 0.3)] : f < endStart ? [lampLight([ASSESSOR_AT[0] + 0.7, 1.15, ASSESSOR_AT[1] + 0.6], COL.lamp, 0.8, 3, 0.4), lampLight([-16.3, 3.0, 0], COL.tv, 0.5, 5, 0.3), ...(glowWho ? [lampLight([SP(glowWho)[0] - 0.6, 1.9, SP(glowWho)[1]], COL.gold, clamp((f - l.a) / 40) * 0.9, 2.4, 0.3)] : [])] : [lampLight([-0.6, 3.2, 0], COL.ice, clamp((f - endStart) / 60), 6, 0.5)],
    flakes: zone === "hall" || zone === "io" || zone === "conf" || zone === "home" ? { c: cam.look, box: [8, 5, 8], size: 6, fall: 0.04, col: [1, 0.95, 0.82], a: 0.4 } : null,
  };
  const lookD = zone === "station" || zone === "gto" ? 3 : shotNow(f).startsWith("face") || zone === "io" || zone === "conf" || zone === "home" ? 6 : 4;
  const fast = speedAt(f) > 0.6;
  const tint = zone === "station" || zone === "gto" ? COL_SH.navy : l.mood === "chaos" || l.mood === "tense" ? COL_SH.plum : l.mood === "happy" || l.mood === "hope" ? COL_SH.teal : COL_SH.navy;
  const kicks = []; for (const s of STAMPS) kicks.push({ f: s.a + 2, a: 0.02 }); if (PLAN.ticketAt >= 0) kicks.push({ f: PLAN.ticketAt + 2, a: 0.02 });
  for (const ln of LINES) if (ln.act && Object.values(ln.act).includes("shout")) kicks.push({ f: ln.a + 2, a: 0.02 });
  return { cam, L, actors, fx, world, dof: D(cam, cam.look, lookD), shadow: SH(cam.look, zone === "station" || zone === "gto" ? 18 : zone === "io" || zone === "conf" || zone === "home" ? 8 : 12), blur: fast ? { n: 3, span: 0.3 } : null, vign: 0.2,
    look: { tint, halo: f > endStart ? 0.45 : 0.25, ...(glowWho ? { pool: { at: head(glowWho), r: 0.55, k: 0.7, col: [1, 0.86, 0.62] } } : {}) }, kicks };
} });
