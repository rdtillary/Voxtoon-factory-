// ===================== VOXTOON STORY REELS: places outside the IO room (story_sets.js), driven by plan.js =====================
// Used when every shot of the reel is a story shot (trn_* psy_* stn_* hall_*). Same acting and caption system as factory_pro.js.
// A shot belongs to a STAGE (who stands where, doing what). Shots of one stage melt into each other; a new stage arrives with a whip pan.
// PLAN.tracks: faceSiddh, handGirl, gazeRd ... = [[frame, name], ...] on top of what the stage says.   PLAN.cues = [[frame, name], ...]
const LINES = PLAN.lines, TR = PLAN.tracks || {}, CUES = PLAN.cues || [];
const cueAt = (n) => { const c = CUES.find((x) => x[1] === n); return c ? c[0] : 1e9; };
const PC = (pos, look, fov) => ({ pos, look, fov }), DEG = 180 / Math.PI;

// ---------------- stages: at [x, z], ry = where they face in degrees (0 = towards the camera end), f face, h hands, g gaze ----------------
const HOSTS = { siddh: { at: [-0.2, 3.3], ry: 6, f: "confident", h: "idle", g: "lens" }, rd: { at: [0.62, 3.2], ry: -8, f: "calm", h: "folded", g: "lens" } };
const RIG_TR = { key: [0.3, 2.62, 2.7, 0.2, 1.0, -0.3, 30], r1: [1.2, 2.4, -3.4, 0.1, 1.2, -0.3, 26, "#ffb46a"], r2: [-0.3, 2.55, -2.9, 0.2, 1.2, -0.2, 18, "#9fc4ff"], fill: [0.2, 2.2, 3.0, 2.4] };
const RIG_HOST = { key: [0.3, 2.62, 6.0, 0.2, 1.2, 3.0, 26], r1: [1.3, 1.9, 1.7, 0.2, 1.4, 3.2, 24, "#ffb46a"], r2: [-0.3, 2.5, -2.6, 0.2, 1.2, -0.4, 26, "#ffd9a8"], fill: [0.3, 2.2, -0.2, 2.6] };
const crowdBg = { uncle: { at: [-1.15, -2.4], ry: 20, f: "nervous", h: "clasp" }, aunty: { at: [-0.85, 0.95], ry: 150, f: "scared", h: "cover" } };
const HARASS = { girl: { at: [0.22, 0.05], ry: 4, f: "scared", h: "bag" }, g1: { at: [0.82, -0.5], ry: -38, f: "leer", h: "hips" }, g2: { at: [-0.34, -0.52], ry: 32, f: "laugh", h: "point" }, g3: { at: [0.3, -1.15], ry: 0, f: "leer", h: "folded" }, uncle: { at: [-0.75, -2.3], ry: 20, f: "nervous", h: "clasp" }, student: { at: [0.9, -2.5], ry: -20, f: "nervous", h: "clasp" } };
const STAGES = {
  harass: { set: "train", rig: RIG_TR, who: { ...HARASS } },
  hosts: { set: "train", rig: RIG_HOST, who: { ...HARASS, ...HOSTS } },
  dream: { set: "train", rig: RIG_TR, burst: true, who: { hero: { at: [0.12, 0.1], ry: 20, f: "heroic", h: "power", kick: 1, y: 0.34 }, g1: { at: [0.74, -0.65], ry: -40, f: "dizzy", h: "flail", y: 0.3, rz: -28 }, g2: { at: [-0.36, -0.75], ry: 40, f: "dizzy", h: "flail", y: 0.42, rz: 32 }, g3: { at: [0.32, -1.1], ry: 0, f: "panic", h: "flail", y: 0.75, rz: 10 } } },
  rally: { set: "train", rig: { ...RIG_TR, key: [0.3, 2.62, 1.9, 0.25, 1.1, -1.2, 32] }, who: { siddh: { at: [0.24, -0.75], ry: 0, f: "angry", h: "stop" }, uncle: { at: [-0.28, -1.05], ry: 8, f: "angry", h: "hips" }, fauji: { at: [0.78, -1.1], ry: -8, f: "stern", h: "folded" }, aunty: { at: [-0.12, -1.75], ry: 6, f: "angry", h: "wag" }, girl: { at: [0.42, -1.65], ry: 0, f: "relief", h: "bag" }, student: { at: [0.98, -1.95], ry: -10, f: "resolve", h: "fists" }, g1: { at: [-0.42, 0.75], ry: 176, f: "startled", h: "surrender" }, g2: { at: [1.0, 0.65], ry: 188, f: "scared", h: "surrender" } } },
  call: { set: "train", rig: { ...RIG_TR, key: [0.3, 2.62, 1.9, 0.25, 1.1, -0.9, 32] }, who: { siddh: { at: [-0.06, -0.7], ry: 30, f: "resolve", h: "ear" }, tte: { at: [0.6, -0.8], ry: -34, f: "stern", h: "write", from: [0.5, -3.4], walk: 20 }, girl: { at: [0.24, -1.55], ry: 0, f: "relief", h: "bag" }, uncle: { at: [-0.45, -1.9], ry: 10, f: "calm", h: "clasp" }, fauji: { at: [0.85, -1.95], ry: -10, f: "stern", h: "folded" } } },
  after: { set: "train", rig: RIG_HOST, who: { siddh: { ...HOSTS.siddh, at: [-0.14, 3.3] }, rd: { ...HOSTS.rd, at: [0.55, 3.25] }, girl: { at: [0.24, 0.1], ry: 0, f: "happy", h: "wave" }, uncle: { at: [-0.42, -0.6], ry: 10, f: "happy", h: "clap" }, aunty: { at: [0.85, -0.7], ry: -10, f: "happy", h: "clap" }, fauji: { at: [0.25, -1.3], ry: 0, f: "confident", h: "folded" } } },
  phone: { set: "train", rig: RIG_HOST, who: {} },
  psych: { set: "psych", rig: { key: [0.5, 2.7, 2.6, 0, 1.0, -0.2, 30], r1: [-1.8, 2.5, -1.5, 0, 1.2, -0.45, 20, "#b9a4ff"], r2: [1.7, 2.5, -1.5, 0, 1.2, -0.45, 22, "#ffb46a"], fill: [0.75, 1.25, 0.4, 1.3] }, who: { psych: { at: [0, -0.5], ry: 0, f: "ask", h: "desk" } } },
  arrest: { set: "station", rig: { key: [0.6, 3.3, 3.6, 0, 1.0, 0, 46], r1: [-2.6, 3.0, -1.2, 0, 1.2, 0, 30, "#ffb46a"], r2: [2.8, 3.0, -1.2, 0, 1.2, 0, 26, "#9fc4ff"], fill: [0, 2.4, 2.4, 3] }, who: { g1: { at: [-0.34, 0.1], ry: 8, f: "crushed", h: "cuffs" }, g2: { at: [0.3, -0.05], ry: -4, f: "panic", h: "cuffs" }, g3: { at: [0.02, -0.5], ry: 0, f: "crushed", h: "surrender" }, rpf1: { at: [-0.92, 0.0], ry: 22, f: "stern", h: "grab" }, rpf2: { at: [0.9, 0.0], ry: -22, f: "confident", h: "grabR" }, siddh: { at: [-1.35, -0.85], ry: 14, f: "happy", h: "thumb" }, girl: { at: [1.42, -0.8], ry: -14, f: "happy", h: "clap" } } },
  study: { set: "study", rig: { key: [0.4, 3.0, 3.6, 0, 1.0, 0.1, 46], r1: [-2.2, 2.9, -0.9, -0.5, 1.2, 0, 22, "#ffd08a"], r2: [2.2, 2.9, -0.9, 0.5, 1.2, 0, 22, "#a8f0e4"], fill: [0, 2.0, 2.4, 2.6] }, who: { aarav: { at: [-0.62, -0.2], ry: 4, f: "stern", h: "exam", g: "down" }, kabir: { at: [0.62, -0.2], ry: -4, f: "resolve", h: "exam", g: "down" } } },
  duel: { set: "hall", duel: true, rig: { key: [0.7, 3.5, 4.6, 0, 1.1, 1.3, 46], r1: [-2.4, 3.0, 0.2, -0.3, 1.2, 1.3, 26, "#ffcf94"], r2: [2.4, 3.0, 0.2, 0.3, 1.2, 1.3, 26, "#bcd8ff"], fill: [0, 2.2, 3.2, 2.6] }, who: { aarav: { at: [-0.42, 1.12], ry: 3, f: "nervous", h: "exam", bib: 1 }, kabir: { at: [0.42, 1.12], ry: -3, f: "resolve", h: "exam", bib: 1 } } },
  copies: { set: "hall", duel: true, copies: true, rig: { key: [0.5, 3.6, 3.4, 0, 0.9, 2.2, 30], r1: [-2, 3, 1, 0, 0.9, 2.2, 10], r2: [2, 3, 1, 0, 0.9, 2.2, 10], fill: [0, 2.4, 3.0, 1.6] }, who: {} },
  stphone: { set: "study", rig: { key: [0.4, 3.0, 3.6, 0.6, 1.0, 0.3, 40], r1: [-2.2, 2.9, -0.9, 0.5, 1.2, 0, 22, "#ffd08a"], r2: [2.2, 2.9, -0.9, 0.5, 1.2, 0, 22, "#a8f0e4"], fill: [0.6, 1.8, 2.0, 2.0] }, phone: true, who: { kabir: { at: [0.62, -0.2], ry: 0, f: "confident", h: "lap", g: "lens" } } },
  hall: { set: "hall", rig: { key: [0.6, 3.9, 4.6, 0, 1.2, 1.0, 54], r1: [-3, 3.8, -3, 0, 1.0, 0, 40, "#ffcf94"], r2: [3, 3.8, -6, 0, 1.0, -4, 40, "#bcd8ff"], fill: [0, 3.4, -5, 9] }, who: { rd: { at: [-0.55, 1.9], ry: 12, f: "calm", h: "open", g: "lens" } } },
};

// collab reels bring their own stages and shots in texts.story (written by tools/collab/reels.py); shot: [stage, [pos, look, fov], [pos, look, fov]]
const UST = (TEXTS || {}).story || {}; Object.assign(STAGES, UST.stages || {});
// ---------------- shots: A = where the shot starts, B = where the slow push ends (set coordinates) ----------------
const PX_ = [1.08, 1.2, 4.35]; // the phone
const SHOTDEF = {
  trn_wide: ["harass", PC([-0.22, 1.46, 2.45], [0.36, 1.04, -0.4], 60), PC([-0.12, 1.42, 1.9], [0.34, 1.08, -0.4], 58)],
  trn_girl: ["harass", PC([-0.02, 1.36, 1.35], [0.27, 1.26, -0.1], 47), PC([0.05, 1.34, 1.15], [0.28, 1.29, -0.1], 45)],
  trn_goon: ["harass", PC([0.1, 1.34, 0.95], [0.72, 1.36, -0.5], 48), PC([0.16, 1.36, 0.8], [0.74, 1.39, -0.5], 46)],
  trn_siddh: ["hosts", PC([-0.1, 1.46, 4.98], [-0.13, 1.25, 3.3], 47), PC([-0.2, 1.46, 4.76], [-0.15, 1.28, 3.3], 45)],
  trn_rd: ["hosts", PC([0.08, 1.46, 4.85], [0.52, 1.26, 3.2], 46), PC([0.12, 1.46, 4.62], [0.55, 1.29, 3.2], 44)],
  trn_two: ["hosts", PC([0.2, 1.46, 5.6], [0.2, 1.2, 3.2], 50), PC([0.2, 1.44, 5.3], [0.2, 1.22, 3.2], 49)],
  trn_hero: ["dream", PC([0.3, 1.09, 2.5], [0.18, 1.34, -0.3], 60), PC([0.05, 1.04, 1.95], [0.17, 1.36, -0.3], 58)],
  trn_rally: ["rally", PC([0.26, 1.59, 2.75], [0.28, 1.14, -1.0], 54), PC([0.27, 1.44, 1.9], [0.28, 1.18, -1.0], 52)],
  trn_call: ["call", PC([0.2, 1.46, 1.75], [0.25, 1.2, -0.8], 50), PC([0.24, 1.44, 1.4], [0.26, 1.22, -0.8], 48)],
  trn_after: ["after", PC([0.2, 1.48, 5.7], [0.2, 1.2, 3.2], 53), PC([0.2, 1.46, 5.4], [0.2, 1.22, 3.2], 52)],
  trn_phone: ["phone", PC([PX_[0] - 0.54, PX_[1] + 0.02, PX_[2] + 0.365], [PX_[0], PX_[1] - 0.035, PX_[2]], 42), PC([PX_[0] - 0.455, PX_[1] + 0.01, PX_[2] + 0.305], [PX_[0], PX_[1] - 0.035, PX_[2]], 42)],
  psy_face: ["psych", PC([0.24, 1.5, 1.35], [0, 1.18, -0.4], 46), PC([0.17, 1.47, 1.15], [0, 1.2, -0.4], 45)],
  psy_sheet: ["psych", PC([0.05, 1.72, 0.98], [0, 0.9, 0.31], 50), PC([0.03, 1.66, 0.9], [0, 0.9, 0.31], 48)],
  stn_wide: ["arrest", PC([0.35, 1.7, 4.5], [0.04, 1.6, -0.3], 60), PC([0.1, 1.55, 3.6], [0.02, 1.52, -0.3], 58)],
  std_both: ["study", PC([0, 1.62, 4.35], [0, 1.72, -0.2], 57), PC([0, 1.58, 4.1], [0, 1.7, -0.2], 57)],
  std_aarav: ["study", PC([-0.42, 1.42, 2.3], [-0.66, 1.3, -0.2], 50), PC([-0.5, 1.4, 2.0], [-0.66, 1.32, -0.2], 49)],
  std_kabir: ["study", PC([0.5, 1.46, 2.35], [0.72, 1.42, -0.2], 52), PC([0.58, 1.44, 2.05], [0.72, 1.44, -0.2], 51)],
  std_phone: ["stphone", PC([0.68, 1.13, 1.6], [0.62, 1.05, 0.5], 41), PC([0.65, 1.11, 1.5], [0.62, 1.045, 0.5], 41)],
  duel_wide: ["duel", PC([0.1, 1.5, 4.25], [0, 1.5, 1.1], 52), PC([0.02, 1.46, 3.85], [0, 1.52, 1.1], 52)],
  duel_low: ["duel", PC([-0.12, 1.12, 3.7], [0, 1.5, 1.1], 56), PC([0, 1.16, 3.4], [0, 1.56, 1.1], 56)],
  duel_scr: ["duel", PC([0.04, 1.8, 3.75], [0, 1.92, 0.65], 50), PC([0, 1.84, 3.5], [0, 1.94, 0.65], 49)],
  duel_aarav: ["duel", PC([-0.28, 1.42, 2.95], [-0.34, 1.36, 1.1], 46), PC([-0.3, 1.4, 2.68], [-0.33, 1.38, 1.1], 46)],
  duel_kabir: ["duel", PC([0.9, 1.62, 2.9], [0.4, 1.08, 1.2], 47), PC([0.84, 1.62, 2.7], [0.41, 1.06, 1.22], 47)],
  duel_copya: ["copies", PC([-0.2, 2.42, 2.5], [-0.24, 0.93, 2.24], 41), PC([-0.24, 2.34, 2.42], [-0.26, 0.93, 2.24], 41)],
  duel_copyb: ["copies", PC([0.2, 2.42, 2.5], [0.24, 0.93, 2.24], 41), PC([0.24, 2.34, 2.42], [0.26, 0.93, 2.24], 41)],
  duel_copies: ["copies", PC([0, 3.3, 2.75], [0, 0.93, 2.26], 41), PC([0, 3.22, 2.7], [0, 0.93, 2.26], 41)],
  hall_rd: ["hall", PC([-0.05, 1.46, 3.7], [-0.4, 1.28, 1.8], 46), PC([-0.1, 1.46, 3.5], [-0.42, 1.3, 1.8], 45)],
  hall_wide: ["hall", PC([1.1, 3.1, 2.6], [0, 1.5, -6], 62), PC([0.5, 2.6, 0.6], [0, 1.75, -7], 60)],
  hall_clock: ["hall", PC([0.2, 2.5, -4.2], [0, 2.3, -11.8], 40), PC([0, 2.6, -5.9], [0, 2.35, -11.8], 40)],
};
for (const k in UST.shots || {}) { const [st, a, b] = UST.shots[k]; SHOTDEF[k] = [st, PC(...a), PC(...b)]; }
const sdef = (s) => { const k = SHOTDEF[String(s)]; if (!k) throw new Error("unknown story shot " + s); return { stage: k[0], A: k[1], B: k[2] }; };
const BEATS = []; for (const b of PLAN.beats) { const n = String(b.shot), p = BEATS[BEATS.length - 1]; if (p && p.name === n) p.b = b.b; else { const s = sdef(n); BEATS.push({ name: n, a: b.a, b: b.b, s, stage: s.stage, X: SETX[STAGES[s.stage].set] }); } }
// spherical camera: position, yaw, pitch, distance to the subject
const sph = (c) => { const d = sub(c.look, c.pos), r = Math.hypot(...d); return { p: c.pos, y: Math.atan2(d[0], d[2]), t: Math.asin(d[1] / r), r, v: c.fov }; };
const wrap = (a) => Math.atan2(Math.sin(a), Math.cos(a));
const mixS = (a, b, k) => ({ p: a.p.map((v, i) => lerp(v, b.p[i], k)), y: a.y + wrap(b.y - a.y) * k, t: lerp(a.t, b.t, k), r: lerp(a.r, b.r, k), v: lerp(a.v, b.v, k) });
const beatCam = (b, f) => mixS(sph(b.s.A), sph(b.s.B), clamp((f - b.a) / Math.max(50, b.b - b.a), -0.25, 1.15));
const leadOf = (b, n) => { const i = LINES.findIndex((l) => l.a === b.a); return i > 0 ? Math.round(clamp(b.a - LINES[i - 1].b + 1, n * 0.35, n * 0.95)) : Math.round(n * 0.5); };
// same stage: an eased pan. new stage: a whip pan, the cut hides in its fastest frame
const WOUT = 6, WIN = 7;
const SWING = UST.stages ? 0.45 : 0.95; // the collab places are narrow: a shorter whip never shows their edges
const MOVES = BEATS.map((b, i) => { if (!i) return null; const p = BEATS[i - 1]; if (p.stage !== b.stage && STAGES[b.stage].cut && STAGES[p.stage].set === STAGES[b.stage].set) return { whip: true, at: b.a - Math.min(3, Math.max(0, leadOf(b, 6))), dir: 0 }; /* a clean cut inside one place */ if (p.stage !== b.stage) { const l = LINES.findIndex((q) => q.a === b.a), gap = l > 0 ? b.a - LINES[l - 1].b : 0; return { whip: true, at: b.a - Math.min(4, Math.max(0, gap)), dir: i % 2 ? 1 : -1 }; } const A = beatCam(p, b.a), B = beatCam(b, b.a), far = Math.abs(wrap(B.y - A.y)) / 2.1 + Math.hypot(...sub(A.p, B.p)) / 2.6, len = b.b - b.a, n = Math.round(clamp(15 + far * 13, 16, Math.max(18, Math.min(36, len * 0.7)))); return { a: b.a - leadOf(b, n), n, far }; });
const segOf = (f) => { let i = 0; for (let k = 1; k < BEATS.length; k++) if (MOVES[k].whip && f >= MOVES[k].at) i = k; return i; }; // first beat of the running stage
const camS = (f, seg) => { const s = seg ?? segOf(f); let c = beatCam(BEATS[s], f), i = s + 1; for (; i < BEATS.length && !MOVES[i].whip; i++) { const m = MOVES[i]; if (f <= m.a) continue; const x = clamp((f - m.a) / m.n), k = smoother(x); c = mixS(c, beatCam(BEATS[i], f), k); if (x < 1) c.p = [c.p[0], c.p[1] + 0.05 * Math.sin(Math.PI * k) * clamp(m.far - 0.4), c.p[2]]; }
  if (s > 0) { const m = MOVES[s], x = 1 - clamp((f - m.at) / WIN); c.y -= m.dir * SWING * x * x * x; } let e = s + 1; while (e < BEATS.length && !MOVES[e].whip) e++; if (e < BEATS.length) { const m = MOVES[e], x = clamp((f - m.at + WOUT) / WOUT); c.y += m.dir * SWING * x * x * x; } return c; };
const HITS = CUES.filter((c) => /^(hit|stamp|up|.*S)$/.test(c[1])).map((c) => c[0]);
const camAt = (f, seg) => { const c = camS(f, seg), t = f / 30, tr = STAGES[BEATS[seg].stage].set === "train" ? 1 : 0; let sh = 0; for (const h of HITS) if (f >= h && f < h + 10) sh += Math.pow(1 - (f - h) / 10, 2);
  const y = c.y + 0.0022 * (Math.sin(t * 0.9) + 0.5 * Math.sin(t * 2.1 + 1)) + sh * 0.012 * Math.sin(f * 2.4), p = c.t + 0.0018 * (Math.sin(t * 1.1 + 2) + 0.5 * Math.sin(t * 2.4)) + tr * 0.0016 * Math.sin(t * 7.3) + sh * 0.016 * Math.cos(f * 2.9), w = wrap(camS(f + 1, seg).y - camS(f - 1, seg).y), X = BEATS[seg].X;
  return { pos: [c.p[0] + X, c.p[1], c.p[2]], look: [c.p[0] + X + Math.sin(y) * Math.cos(p) * c.r, c.p[1] + Math.sin(p) * c.r, c.p[2] + Math.cos(y) * Math.cos(p) * c.r], fov: c.v, roll: clamp(-w * 14, -2.6, 2.6) + tr * 0.35 * Math.sin(t * 2.2), near: 0.03, r: c.r }; };
const swing = (f, seg) => { const a = camS(f - 0.5, seg), b = camS(f + 0.5, seg); return Math.abs(wrap(b.y - a.y)) + Math.hypot(...sub(a.p, b.p)) * 0.35; };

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
const HN = { // root-local targets: L = the character's left (+x), z = in front
  idle: (t) => ({ L: { to: [0.215, 0.53 + 0.006 * Math.sin(t * 2), 0.06], curl: 0.4 }, R: { to: [-0.215, 0.53 + 0.006 * Math.sin(t * 2 + 1), 0.06], curl: 0.4 } }),
  open: (t) => ({ L: { to: [0.215, 0.53, 0.06], curl: 0.4 }, R: { to: [-0.33, 0.93 + 0.03 * Math.sin(t * 5), 0.24], aim: [-0.4, 0.8, 0.2], curl: 0.1 } }),
  both: (t) => ({ L: { to: [0.3, 0.86 + 0.03 * Math.sin(t * 5.2), 0.26], aim: [0.4, 0.75, 0.2], curl: 0.1 }, R: { to: [-0.3, 0.86 + 0.03 * Math.sin(t * 5.2 + 0.7), 0.26], aim: [-0.4, 0.75, 0.2], curl: 0.1 } }),
  ask: (t) => ({ L: { to: [0.215, 0.53, 0.06], curl: 0.4 }, R: { to: [-0.2, 0.98 + 0.02 * Math.sin(t * 6), 0.42], aim: [0.1, 0.35, 1], curl: 0.5 } }),
  one: (t) => ({ L: { to: [0.215, 0.53, 0.06], curl: 0.4 }, R: { to: [-0.27, 1.06 + 0.015 * Math.sin(t * 6), 0.22], aim: [0, 1, 0.1], curl: 0.45 } }),
  folded: () => ({ L: { to: [-0.09, 0.87, 0.17], aim: [-1, 0.25, 0], curl: 0.7 }, R: { to: [0.09, 0.82, 0.19], aim: [1, 0.25, 0], curl: 0.7 } }),
  hips: () => ({ L: { to: [0.19, 0.66, 0.05], aim: [-1, -0.2, 0], curl: 0.8 }, R: { to: [-0.19, 0.66, 0.05], aim: [1, -0.2, 0], curl: 0.8 } }),
  point: (t) => ({ L: { to: [0.215, 0.53, 0.06], curl: 0.4 }, R: { to: [-0.02 + 0.02 * Math.sin(t * 7), 0.98, 0.46], aim: [0.1, 0.1, 1], curl: 0.5 } }),
  clasp: (t) => ({ L: { to: [0.04, 0.72 + 0.006 * Math.sin(t * 8), 0.2], aim: [-1, 0.2, 0], curl: 0.8 }, R: { to: [-0.04, 0.72, 0.2], aim: [1, 0.2, 0], curl: 0.8 } }),
  cover: (t) => ({ L: { to: [0.07, 1.07 + 0.005 * Math.sin(t * 11), 0.22], aim: [-0.3, 1, 0], curl: 0.3 }, R: { to: [-0.07, 1.07, 0.22], aim: [0.3, 1, 0], curl: 0.3 } }),
  bag: (t) => ({ L: { to: [0.075, 0.9 + 0.005 * Math.sin(t * 13), 0.2], aim: [-0.9, 0.5, 0], curl: 0.75 }, R: { to: [-0.27, 0.99 + 0.012 * Math.sin(t * 12), 0.3], aim: [-0.1, 1, 0.1], curl: 0.05 } }),
  stop: (t) => ({ L: { to: [0.24, 0.98, 0.4], aim: [0, 1, 0.1], curl: 0.05 }, R: { to: [-0.24, 1.0 + 0.01 * Math.sin(t * 6), 0.42], aim: [0, 1, 0.1], curl: 0.05 } }),
  wag: (t) => ({ L: { to: [0.19, 0.66, 0.05], aim: [-1, -0.2, 0], curl: 0.8 }, R: { to: [-0.26 + 0.04 * Math.sin(t * 9), 1.1, 0.25], aim: [0.4 * Math.sin(t * 9), 1, 0], curl: 0.45 } }),
  fists: (t) => ({ L: { to: [0.15, 0.96 + 0.01 * Math.sin(t * 8), 0.28], aim: [-0.2, 1, 0.3], curl: 1 }, R: { to: [-0.15, 0.94, 0.3], aim: [0.2, 1, 0.3], curl: 1 } }),
  surrender: (t) => ({ L: { to: [0.3, 1.27 + 0.012 * Math.sin(t * 10), 0.05], aim: [0.1, 1, 0], curl: 0.05 }, R: { to: [-0.3, 1.27 + 0.012 * Math.sin(t * 10 + 1), 0.05], aim: [-0.1, 1, 0], curl: 0.05 } }),
  flail: (t) => ({ L: { to: [0.4, 1.12 + 0.08 * Math.sin(t * 16), 0.1], aim: [1, 0.4, 0], curl: 0.05 }, R: { to: [-0.4, 1.06 + 0.08 * Math.sin(t * 16 + 2), 0.1], aim: [-1, 0.4, 0], curl: 0.05 } }),
  power: () => ({ L: { to: [0.4, 1.1, 0.18], aim: [1, 0.5, 0.1], curl: 1 }, R: { to: [-0.36, 0.86, 0.1], aim: [-1, 0, 0], curl: 1 } }),
  ear: () => ({ L: { to: [0.19, 0.66, 0.05], aim: [-1, -0.2, 0], curl: 0.8 }, R: { to: [-0.2, 1.2, 0.09], aim: [0.15, 1, 0], curl: 0.8 } }),
  write: (t) => ({ L: { to: [0.08, 0.84, 0.28], aim: [-1, 0.3, 0], curl: 0.4 }, R: { to: [-0.03 + 0.02 * Math.sin(t * 11), 0.9 + 0.008 * Math.sin(t * 17), 0.32], aim: [0.6, 0.4, 0.4], curl: 0.75 } }),
  cuffs: (t) => ({ L: { to: [0.035, 0.7 + 0.006 * Math.sin(t * 9), 0.26], aim: [-0.4, -0.6, 0.4], curl: 0.9 }, R: { to: [-0.035, 0.7 + 0.006 * Math.sin(t * 9), 0.26], aim: [0.4, -0.6, 0.4], curl: 0.9 } }),
  grab: () => ({ L: { to: [0.36, 0.98, 0.2], aim: [1, 0.1, 0], curl: 0.7 }, R: { to: [-0.19, 0.66, 0.05], aim: [1, -0.2, 0], curl: 0.8 } }),
  grabR: () => ({ L: { to: [0.19, 0.66, 0.05], aim: [-1, -0.2, 0], curl: 0.8 }, R: { to: [-0.36, 0.98, 0.2], aim: [-1, 0.1, 0], curl: 0.7 } }),
  thumb: (t) => ({ L: { to: [0.27, 1.02 + 0.015 * Math.sin(t * 5), 0.25], aim: [0, 1, 0], curl: 0.9 }, R: { to: [-0.215, 0.53, 0.06], curl: 0.4 } }),
  wave: (t) => ({ L: { to: [0.215, 0.53, 0.06], curl: 0.4 }, R: { to: [-0.3 + 0.05 * Math.sin(t * 9), 1.2, 0.12], aim: [0.35 * Math.sin(t * 9), 1, 0], curl: 0.05 } }),
  clap: (t) => { const d = 0.035 + 0.05 * Math.abs(Math.sin(t * 11)); return { L: { to: [d, 0.96, 0.26], aim: [-0.2, 1, 0.1], curl: 0.1 }, R: { to: [-d, 0.96, 0.26], aim: [0.2, 1, 0.1], curl: 0.1 } }; },
  desk: () => ({ L: { to: [0.2, 0.86, 0.36], aim: [-0.8, -0.1, 0.6], curl: 0.35 }, R: { to: [-0.2, 0.86, 0.36], aim: [0.8, -0.1, 0.6], curl: 0.35 } }),
  chin: () => ({ L: { to: [0.18, 0.86, 0.34], aim: [-0.9, 0, 0.4], curl: 0.4 }, R: { to: [-0.07, 1.08, 0.24], aim: [0.2, 1, 0], curl: 0.75 } }),
  phone: () => ({ L: { to: [0.215, 0.6, 0.12], curl: 0.4 }, R: { to: [-0.215, 1.19, 0.09], aim: [0.15, 1, 0], curl: 0.8 } }),
  carry: (t) => ({ L: { to: [0.215, 0.53 + 0.006 * Math.sin(t * 2), 0.06], curl: 0.4 }, R: { to: [-0.27, 0.56 + 0.01 * Math.sin(t * 9), 0.08], aim: [0, -1, 0], curl: 0.9 } }),
  read: (t) => ({ L: { to: [0.1, 0.83 + 0.004 * Math.sin(t * 2), 0.3], aim: [-0.6, 0.8, 0], curl: 0.5 }, R: { to: [-0.1, 0.83 + 0.004 * Math.sin(t * 2), 0.3], aim: [0.6, 0.8, 0], curl: 0.5 } }),
  give: (t) => ({ L: { to: [0.215, 0.6, 0.1], curl: 0.4 }, R: { to: [-0.2, 0.92 + 0.01 * Math.sin(t * 3), 0.42], aim: [0, 0.6, 1], curl: 0.5 } }),
  tea: (t) => ({ L: { to: [0.2, 0.7, 0.24], curl: 0.4 }, R: { to: [-0.14, 0.95 + 0.012 * Math.sin(t * 1.6), 0.28], aim: [0.4, 0.8, 0.2], curl: 0.8 } }),
  shoulder: () => ({ L: { to: [0.215, 0.6, 0.08], curl: 0.4 }, R: { to: [-0.42, 1.0, 0.12], aim: [-1, 0.1, 0], curl: 0.2 } }),
  shoulderL: () => ({ L: { to: [0.42, 1.0, 0.12], aim: [1, 0.1, 0], curl: 0.2 }, R: { to: [-0.215, 0.6, 0.08], curl: 0.4 } }),
  nudge: (t) => ({ L: { to: [0.215, 0.6, 0.08], curl: 0.4 }, R: { to: [-0.36 - 0.05 * Math.abs(Math.sin(t * 8)), 0.86, 0.1], aim: [-1, 0, 0], curl: 0.9 } }),
  heart: () => ({ L: { to: [0.215, 0.6, 0.08], curl: 0.4 }, R: { to: [0.02, 0.93, 0.2], aim: [1, 0.35, 0], curl: 0.2 } }),
  order: (t) => ({ L: { to: [0.19, 0.66, 0.05], aim: [-1, -0.2, 0], curl: 0.8 }, R: { to: [-0.4, 1.12 + 0.03 * Math.sin(t * 8), 0.2], aim: [-1, 0.35, 0.2], curl: 0.45 } }),
  rub: (t) => ({ L: { to: [0.2, 0.72, 0.24], curl: 0.4 }, R: { to: [-0.08 + 0.015 * Math.sin(t * 9), 1.27, 0.2], aim: [0.3, 1, 0], curl: 0.85 } }),
  lap: () => ({ L: { to: [0.3, 0.8, 0.3], aim: [-0.6, 0, 0.6], curl: 0.4 }, R: { to: [-0.3, 0.8, 0.3], aim: [0.6, 0, 0.6], curl: 0.4 } }),
  scribble: (t) => ({ L: { to: [0.13, 0.79, 0.34], aim: [-1, 0, 0.2], curl: 0.4 }, R: { to: [-0.05 + 0.035 * Math.sin(t * 13), 0.8 + 0.006 * Math.sin(t * 29), 0.36], aim: [0.5, 0.2, 0.6], curl: 0.75 } }),
  head: (t) => ({ L: { to: [0.165, 1.3 + 0.006 * Math.sin(t * 9), 0.14], aim: [-0.3, 1, 0], curl: 0.1 }, R: { to: [-0.165, 1.3 + 0.006 * Math.sin(t * 9), 0.14], aim: [0.3, 1, 0], curl: 0.1 } }),
  exam: (t) => ({ L: { to: [0.12, 0.78, 0.3], aim: [-1, 0, 0.2], curl: 0.4 }, R: { to: [-0.08, 0.79, 0.32], aim: [0.5, 0, 0.6], curl: 0.75 } }),
};
// what every actor does, stage by stage, with the reel's own marks (yaml face / hands / gaze) on top
const cap1 = (s) => s[0].toUpperCase() + s.slice(1), trackOf = (key, id, field, dflt) => { const o = []; for (const [i, b] of BEATS.entries()) { if (i && MOVES[i].whip === undefined) continue; const at = i ? MOVES[i].at : 0, w = STAGES[b.stage].who[id]; if (w) o.push([at, w[field] || dflt, 1]); } for (const m of TR[key + cap1(id)] || []) o.push([m[0], m[1], 2]); o.sort((a, b) => a[0] - b[0] || a[2] - b[2]); return o; };
const TK = {}; for (const id of new Set(BEATS.flatMap((b) => Object.keys(STAGES[b.stage].who)))) TK[id] = { face: trackOf("face", id, "f", "calm"), hand: trackOf("hand", id, "h", "idle"), gaze: trackOf("gaze", id, "g", "no") };
const last = (K, f) => { let v = K[0]; for (const k of K) if (f >= k[0]) v = k; return v; };
const gazeK = (tr, f, name) => { let v = 0; for (const [a, n] of tr || []) { if (f < a) break; v = lerp(v, n === name ? 1 : 0, smooth(clamp((f - a) / 9))); } return v; };
const handsNow = (K, f) => { let o = null; for (const [a, n] of K) { if (o && f < a) break; if (!HN[n]) throw new Error("unknown hands " + n); const h = HN[n](f / 30); o = o ? mixH(o, h, smoother(clamp((f - a) / 9))) : h; } return o; };
const seedOf = (id) => [...id].reduce((s, c) => s + c.charCodeAt(0), 0) % 17 + 1;
const actor = (id, q, f, cam, X, start) => { const T = TK[id], t = f / 30, s = seedOf(id), p = faceOf(T.face, f), m = mouthAt(f, id), ma = mouthAt(f - 2, id).open, wk = q.from ? 1 - smooth(clamp((f - start) / q.walk)) : 0, at = q.from ? [lerp(q.at[0], q.from[0], wk), lerp(q.at[1], q.from[1], wk)] : q.at, ry = (q.ry || 0) / DEG;
  const sc = 1, hy = (id === "psych" || id === "aarav" || id === "kabir" || q.sit ? 1.28 : 1.5) * sc, dx = cam.pos[0] - X - at[0], dz = cam.pos[2] - at[1], yaw = wrap(Math.atan2(dx, dz) - ry) * DEG, pit = -Math.atan2(cam.pos[1] - hy, Math.hypot(dx, dz)) * DEG, lens = gazeK(T.gaze, f, "lens"), down = gazeK(T.gaze, f, "down"), away = gazeK(T.gaze, f, "away"), [sx, sy] = sacc(f, s);
  p.hy += lens * clamp(yaw, -60, 60) + 1.6 * wob(t, s) + away * 28; p.hp += lens * pit * 0.6 + down * 18 + 1.2 * wob(t * 1.13, s + 4) + ma * 2.4 - m.open * 2.0; p.hr += 1.4 * wob(t * 0.8, s + 9) + (m.open > 0.05 ? 2.2 * Math.sin(t * 3.1 + s) : 0);
  p.gx = p.gx * (1 - lens) + sx * 5 + away * 9; p.gy = p.gy * (1 - lens) - down * 12 + sy * 3; p.bi += m.open * 0.14; p.bo += ma * 0.16; p.ln += 0.8 * wob(t * 0.6, s + 2);
  const nerv = clamp(p.sw); if (nerv > 0.05) { p.hy += nerv * 0.5 * Math.sin(t * 23 + s); p.hr += nerv * 0.35 * Math.sin(t * 19 + s); }
  const laugh = last(T.face, f)[1] === "laugh" ? 1 : 0, fly = q.y ? 1 : 0;
  return { at, ry, rz: ((q.rz || 0) + fly * 3 * Math.sin(t * 7 + s)) / DEG, y: (q.y || 0) + laugh * 0.012 * Math.abs(Math.sin(t * 14 + s)) + fly * 0.025 * Math.sin(t * 5 + s), p: { ...p, t, bib: q.bib || 0, sit: q.sit || 0, pack: q.pack || 0, hold: q.hold || 0, holdL: q.holdL || 0, open: Math.max(m.open, laugh * 0.35 * Math.abs(Math.sin(t * 13 + s))), wide: m.wide, blink: blinkS(f, s, lerp(84, 40, nerv)) * (p.lu < 0.02 ? 0 : 1), arms: handsNow(T.hand, f), walk: wk > 0.02 ? 1 : 0, kick: q.kick || 0 } }; };

// ---------------- props: dial, app1 (SRT drill), app2 (PPDT drill), end (COMMENT PRO), write, stamp, sixty, thirty, count (the 30 second clock) ----------------
const appAt = (f) => { const k = (n, d = 0) => Math.round(clamp((f - cueAt(n) - d) / 11) * 22) / 22, d = cueAt("dial"), t = Math.round(f / 2) / 15; if (f >= d && f < cueAt("app1")) return { mode: "dial", k: clamp((f - d) / 26), t }; const e = clamp((f - cueAt("end")) / 14); if (e > 0) return { end: e * 1.4, t: Math.round(f) / 30 }; const s = Math.max(0, f - cueAt("app1")) / 30; return { end: 0, k1: k("app1"), k2: k("app2"), sec: Math.round(s * 5 * 10) / 10, sec2: Math.round((Math.max(0, f - cueAt("app2")) / 30) * 40) / 10, type: Math.round(clamp((s - 0.4) / 1.6) * 30) / 30, t }; };
const clockAt = (f) => { const c = cueAt("count"); if (f >= c) return { mode: "q", sec: Math.max(0, Math.round((30 - Math.pow(Math.max(0, f - c - 6) / 30, 1.25) * 9) * 4) / 4) }; const k = (n) => Math.round(clamp((f - cueAt(n)) / 8) * 16) / 16; return { mode: "all", sec: (BEATS.some((b) => b.stage === "hall") ? 1800 : 900) - Math.floor(Math.max(0, f - (BEATS.find((b) => b.stage === "hall")?.a ?? f)) / 2) * 3, k1: k("sixty"), k2: k("thirty") }; };
// duel cues: word (the word pops up), go (15 second ring starts), up (TIME UP), idea (thought bubble), strike (crossed out), left / right (answer sheet of Aarav / Kabir fills), scoreA scoreB
const duelAt = (f, st) => { if (!st.duel) return null; const pop = (n, d = 9) => back(clamp((f - cueAt(n)) / d)), rnd = (v, n) => Math.round(v * n) / n; if (st.copies) return { copies: true, a: { n: rnd(clamp((f - cueAt("left")) / 34) * 10, 6), b: rnd(clamp((f - cueAt("scoreA")) / 8), 8) }, b: { n: rnd(clamp((f - cueAt("right")) / 34) * 10, 6), b: rnd(clamp((f - cueAt("scoreB")) / 8), 8) } };
  const w = cueAt("word"), g = cueAt("go"), u = cueAt("up"), k = f >= g ? clamp((f - g) / Math.max(1, u - g)) : 0, scr = f >= u ? { mode: "up", fl: f - u < 36 ? Math.floor((f - u) / 5) % 2 === 0 : true } : f >= w ? { mode: "word", k: rnd(Math.max(0.05, pop("word")), 24), sec: rnd(15 * (1 - k), 8) } : { mode: "wait" };
  const i = cueAt("idea"), off = 1 - clamp((f - u) / 5); return { scr, ink: rnd(clamp((f - g) / Math.max(1, (u - g) * 0.8)), 24), bub: { k: f >= i ? Math.max(0, pop("idea")) * off : 0, n: rnd(clamp((f - i - 4) / 14), 10), x: rnd(clamp((f - cueAt("strike")) / 7), 7) } }; };
const studyAt = (f) => ({ sec: Math.floor(f / 5) * 1.0, n: Math.round(clamp((f - cueAt("days")) / 40) * 30) });
const crowdPose = (k) => ({ ...ZERO, ...FACES[["nervous", "stern", "doubtself", "neutral"][k]], hp: 12, t: 0, open: 0, blink: 0, arms: HN.exam(0) });

// collab props: a value [from, to, cue, frames] moves when the cue comes; paper = one sheet that is written line by line (cues key1 key2 ... keyS = stamp); items = things dropping into the bag (cues i1..i7)
const propsAt = (st, f) => { const o = {}; for (const k in st.props || {}) { const v = st.props[k]; o[k] = Array.isArray(v) && typeof v[2] === "string" ? lerp(v[0], v[1], smoother(clamp((f - cueAt(v[2])) / (v[3] || 20)))) : v; } return o; };
const paperAt = (st, f) => { const k = st.paper; if (!k) return null; const n = ((UST.papers || {})[k] || { lines: [] }).lines.length, has = cueAt(k + 1) < 1e8; let s = 0; for (let i = 0; i < n; i++) s += has ? clamp((f - cueAt(k + (i + 1))) / 20) : 1; return { key: k, n: Math.round(s * 24) / 24, st: Math.round(clamp((f - cueAt(k + "S")) / 6) * 12) / 12 }; };
const itemsAt = (st, f) => (st.set !== "bag" ? null : [1, 2, 3, 4, 5, 6, 7].map((i) => { const x = (f - cueAt("i" + i)) / 13; return x <= 0 ? 0 : x < 1 ? Math.max(0.002, x * x) : 1 + clamp((x - 1) * 1.6); }));
// ---------------- light ----------------
const IOPL = { ...base, fog: [40, 400], az: -103, el: 34, sun: [1.02, 0.86, 0.6], amb: [0.34, 0.335, 0.35], gnd: [0.22, 0.18, 0.15], top: "#8fb8ea", mid: "#cfe0f2", hor: "#f4ead8", sat: 1.16, gain: [1.05, 1.03, 1.0], card: [1, 1, 1], lift: [0.012, 0.012, 0.02], disc: 0 };
const LK = { train: { ...IOPL, sun: [0.75, 0.5, 0.32], amb: [0.42, 0.4, 0.42], gnd: [0.3, 0.24, 0.22], az: 8, el: 22, sat: 1.2 }, psych: { ...IOPL, sun: [0, 0, 0], amb: [0.36, 0.33, 0.44], gnd: [0.24, 0.18, 0.2], sat: 1.18 }, station: { ...IOPL, sun: [1.0, 0.72, 0.45], amb: [0.5, 0.46, 0.52], gnd: [0.34, 0.27, 0.24], az: 55, el: 30, sat: 1.2 }, study: { ...IOPL, sun: [0, 0, 0], amb: [0.48, 0.45, 0.44], gnd: [0.3, 0.25, 0.22], sat: 1.2 }, hall: { ...IOPL, sun: [0, 0, 0], amb: [0.5, 0.47, 0.45], gnd: [0.3, 0.25, 0.2], sat: 1.2 },
  in: { ...IOPL, sun: [0, 0, 0], amb: [0.5, 0.46, 0.44], gnd: [0.3, 0.25, 0.22], sat: 1.2 }, dim: { ...IOPL, sun: [0, 0, 0], amb: [0.2, 0.22, 0.42], gnd: [0.1, 0.1, 0.2], sat: 1.12 }, day: { ...IOPL, sun: [1.15, 0.98, 0.72], amb: [0.5, 0.52, 0.58], gnd: [0.32, 0.32, 0.24], az: 40, el: 48, sat: 1.18 }, dawn: { ...IOPL, sun: [1.1, 0.7, 0.45], amb: [0.5, 0.43, 0.52], gnd: [0.3, 0.24, 0.26], az: 42, el: 24, sat: 1.2 }, dusk: { ...IOPL, sun: [0.9, 0.5, 0.34], amb: [0.44, 0.38, 0.52], gnd: [0.28, 0.22, 0.28], az: -42, el: 22, sat: 1.2 }, night: { ...IOPL, sun: [0.12, 0.16, 0.34], amb: [0.3, 0.32, 0.52], gnd: [0.18, 0.18, 0.28], az: -40, el: 46, sat: 1.18 } };
const lightOf = (st) => { const L = LK[st.light || st.set] || LK.in; return st.grey ? { ...L, sat: 0.02, gain: [1.08, 1.08, 1.1] } : L; };
const SHOTS = [{ id: "story", a: 0, b: TOTAL, fn: (f) => { const f0 = Math.round(f), seg = segOf(f0), B = BEATS[seg], st = STAGES[B.stage], start = seg ? MOVES[seg].at : 0, X = B.X, cam = camAt(f, seg), sw = swing(f, seg), actors = {};
  for (const id in st.who) actors[id] = actor(id, st.who[id], f, cam, X, start); const wide = clamp((cam.r - 1.6) / 1.4), look = sub(cam.look, cam.pos), hitB = cueAt("hit");
  return { cam, L: lightOf(st), actors: [], fx: [], world: { iop: { t: f / 30, set: st.set, sky: st.sky, dark: st.dark, props: propsAt(st, f), paper: paperAt(st, f), items: itemsAt(st, f), rig: st.rig, actors, burst: st.burst ? 0.35 + 0.65 * back(clamp((f - start) / 9)) : 0, app: B.stage === "phone" || st.phone ? appAt(f) : null, duel: duelAt(f0, st), study: studyAt(f0), write: Math.round(clamp((f - cueAt("write")) / 22) * 20) / 20, stamp: Math.round(clamp((f - cueAt("stamp") + 4) / 5) * 10) / 10, clock: clockAt(f0), crowd: crowdPose }, glow: [], flakes: null },
    dof: { focus: cam.r, cInf: st.blur ?? (st.set === "hall" || B.stage === "arrest" || cam.r > 3.2 ? 5 : lerp(16, 7, wide)), cMax: 20 }, shadow: { c: [cam.look[0], 1, cam.look[2]], r: 3.6, tight: 9 }, blur: sw > 0.012 ? { n: Math.round(clamp(sw * 240, 6, 14)), span: 0.42 } : null,
    vign: st.grey ? 0.5 : 0.24, look: { ink: 0.12, depth: 0.25, shade: 0, halo: 0, film: 0.55, tint: [0, 0, 0] }, kicks: [] };
} }];
