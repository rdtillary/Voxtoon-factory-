// Our own flat 2D cartoon cast (riflemen, officer, townsfolk, kid, parent) + 2D effects, drawn on a canvas.
// Construction v2 (characters.md, our own cast): superellipse heads (pointed crown 1.75 / full jaw 2.3, chin taper,
// seeded side bulge + tilt), bean torsos, single-stroke limbs with ink-dot hands, a thick-thin plum outline weighted
// away from the light, soft painted crescents, deadpan lidded eyes, no blush, no catchlights.
// Design space 600 x 1000 units (soles at y = 975); the canvas transform scales it.
export const INK = "#241726";
export const SKIN = "#ffe2c2";
const WHITE = "#ffffff";
const MOUTH = "#5a1e28";
const TONGUE = "#e86e78";
                                   
const SH_SKIN     = [0.96, 0.86, 0.84]; // measured shadow/lit ratio on skin heads
const SH_CLOTH     = [0.64, 0.66, 0.74]; // torsos: lit side -> far side ~0.65
const SH_FELT     = [0.62, 0.62, 0.7];

                                              
                      
                                                                                                                             
                                                                                                                                
                
  
                           

const rad = (d        ) => (d * Math.PI) / 180;
const clamp = (x        , a        , b        ) => Math.max(a, Math.min(b, x));
export const mul = (c        , m    ) => {
  const n = parseInt(c.slice(1), 16);
  const ch = (v        , k        ) => Math.min(255, Math.round(v * k)).toString(16).padStart(2, "0");
  return `#${ch((n >> 16) & 255, m[0])}${ch((n >> 8) & 255, m[1])}${ch(n & 255, m[2])}`;
};
export const shade = (c        , k        ) => mul(c, [k, k, k]);
export const mix = (a        , b        , t        ) => {
  const A = parseInt(a.slice(1), 16), B = parseInt(b.slice(1), 16);
  const ch = (s        ) => Math.round(((A >> s) & 255) * (1 - t) + ((B >> s) & 255) * t).toString(16).padStart(2, "0");
  return `#${ch(16)}${ch(8)}${ch(0)}`;
};
/** deterministic per-character random in [0, 1) */
const rnd = (seed        , k        ) => { const x = Math.sin(seed * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const rotPts = (pts      , a        , cx        , cy        )       =>
  pts.map(([x, y]) => [cx + (x - cx) * Math.cos(a) - (y - cy) * Math.sin(a), cy + (x - cx) * Math.sin(a) + (y - cy) * Math.cos(a)]);
const rotAbout = (q    , a        , c    )     => rotPts([q], a, c[0], c[1])[0];
const lerp2 = (a    , b    , t        )     => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
/** smooth curve from a through (near) k to b, as a polyline */
const curve = (a    , k    , b    , n = 10)       => {
  const c     = [2 * k[0] - (a[0] + b[0]) / 2, 2 * k[1] - (a[1] + b[1]) / 2], out       = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, s = 1 - t;
    out.push([s * s * a[0] + 2 * s * t * c[0] + t * t * b[0], s * s * a[1] + 2 * s * t * c[1] + t * t * b[1]]);
  }
  return out;
};

export const RIFLEMAN         = { jacket: "#357650", pants: "#3d4440", boots: INK, hat: "shako", belt: "#f1efe6", buttons: "#d9dde0", rifle: true };
export const OFFICER         = { ...RIFLEMAN, hat: "shako_tall", buttons: "#e8c45a", sash: "#c0353a", sword: true, moustache: "#4a3020", rifle: false, belt: null, build: "stout" };
export const KID         = { jacket: "#f08a2c", pants: "#3b5b9a", boots: "#f4f1ea", hat: "cap", cap: "#e2453c", build: "kid" };
export const PARENT         = { jacket: "#7b5ac9", pants: "#3b3f52", boots: "#5a3b2a", hat: "hair", hair: "#5a3b2a" };
export const SKINS = [SKIN, "#f5c9a0", "#ecd0b6", "#c99067"];

export const soldier = (v = 0, extra                  = {})         => {
  const o         = { ...RIFLEMAN, skin: SKINS[v % 4] };
  if (v % 4 === 1) o.moustache = "#4a3426";
  if (v % 4 === 3) o.moustache = "#2a201a";
  return { ...o, ...extra };
};

export const townsfolk = (v = 0)         => {
  const coats = ["#3f6fb5", "#8c3b4a", "#5d7a3a", "#b5653f", "#2f5f6a", "#7b5ac9"];
  const o         = { jacket: coats[v % 6], pants: "#3b3f52", boots: "#4a3426", skin: SKINS[v % 4] };
  return v % 2 ? { ...o, hat: "bonnet", dress: ["#d9a441", "#c25a7a", "#5a8fc2"][v % 3] } : { ...o, hat: "tophat" };
};

export class Pen {
  g                          ;
  ol = 12;
  /** [angle, cx, cy] rotation about (cx, cy), optional post-translation [.., dx, dy] */
  rot                  = null;
  constructor(g                          ) { this.g = g; }
  P(x        , y        )     {
    if (!this.rot) return [x, y];
    const r = this.rot, a = r[0], cx = r[1], cy = r[2], dx = r.length > 3 ? r[3] : 0, dy = r.length > 4 ? r[4] : 0, c = Math.cos(a), s = Math.sin(a);
    return [cx + (x - cx) * c - (y - cy) * s + dx, cy + (x - cx) * s + (y - cy) * c + dy];
  }
  path(pts      , close         ) {
    const g = this.g;
    g.beginPath();
    pts.forEach((p, i) => { const [x, y] = this.P(p[0], p[1]); if (i) g.lineTo(x, y); else g.moveTo(x, y); });
    if (close) g.closePath();
  }
  /** filled shape with an ink outline; fill=null draws the outline only */
  poly(pts      , fill               , ol         ) {
    const g = this.g, w = ol ?? this.ol;
    this.path(pts, true);
    if (fill) { g.fillStyle = fill; g.fill(); }
    if (w) { g.lineWidth = w; g.strokeStyle = INK; g.lineJoin = "round"; g.stroke(); }
  }
  ell(cx        , cy        , rx        , ry        , fill               , ol         , a0 = 0, a1 = 360, rot = 0) {
    this.poly(ellPts(cx, cy, rx, ry, a0, a1, rot), fill, ol);
  }
  /** thick round-capped limb with an ink rim (effects, rope) */
  line(pts      , fill        , w        , ink = true) {
    const g = this.g;
    g.lineCap = "round"; g.lineJoin = "round";
    if (ink) { this.path(pts, false); g.strokeStyle = INK; g.lineWidth = w + 2 * this.ol * 0.9; g.stroke(); }
    this.path(pts, false); g.strokeStyle = fill; g.lineWidth = w; g.stroke();
  }
  stroke(pts      , w        , fill = INK) {
    const g = this.g;
    g.lineCap = "round"; g.lineJoin = "round";
    this.path(pts, false); g.strokeStyle = fill; g.lineWidth = w; g.stroke();
  }
  arc(cx        , cy        , rx        , ry        , a0        , a1        , w        , fill = INK) {
    const pts       = [];
    for (let i = 0; i <= 24; i++) pts.push([cx + rx * Math.cos(rad(a0 + ((a1 - a0) * i) / 24)), cy + ry * Math.sin(rad(a0 + ((a1 - a0) * i) / 24))]);
    this.stroke(pts, w, fill);
  }
  dot(cx        , cy        , r        , fill = INK) {
    const [x, y] = this.P(cx, cy);
    this.g.beginPath(); this.g.arc(x, y, r, 0, Math.PI * 2); this.g.fillStyle = fill; this.g.fill();
  }
  /** draw with a closed shape as clip */
  clip(pts      , fn            ) { const g = this.g; g.save(); this.path(pts, true); g.clip(); fn(); g.restore(); }
  /** flat fill + soft crescent on the side away from the light (light = canvas angle the light comes FROM).
   *  Radial ramp centred `shift` R toward the light: flat out to ~0.6 R on the far side, full shadow by ~0.8 R. */
  shadedFill(pts      , base        , shadow        , light        , R        , shift = 0.45, r0 = 1.05, r1 = 1.25) {
    const g = this.g, n = pts.length;
    let cx = 0, cy = 0;
    for (const [x, y] of pts) { cx += x / n; cy += y / n; }
    const [gx, gy] = this.P(cx + Math.cos(light) * shift * R, cy + Math.sin(light) * shift * R);
    const gr = g.createRadialGradient(gx, gy, 0, gx, gy, r1 * R);
    gr.addColorStop(0, base); gr.addColorStop(r0 / r1, base); gr.addColorStop(1, shadow);
    this.path(pts, true); g.fillStyle = gr; g.fill();
  }
  /** broad gradient across a shape along the light: lit edge = base, far edge = shadow (torsos, coats) */
  gradFill(pts      , base        , shadow        , light        , flat = 0.22) {
    const g = this.g, dx = Math.cos(light), dy = Math.sin(light), n = pts.length;
    let cx = 0, cy = 0, lo = Infinity, hi = -Infinity;
    for (const [x, y] of pts) { cx += x / n; cy += y / n; const d = x * dx + y * dy; lo = Math.min(lo, d); hi = Math.max(hi, d); }
    const dc = cx * dx + cy * dy;
    const [ax, ay] = this.P(cx + dx * (hi - dc), cy + dy * (hi - dc)), [bx, by] = this.P(cx + dx * (lo - dc), cy + dy * (lo - dc));
    const gr = g.createLinearGradient(ax, ay, bx, by);
    gr.addColorStop(0, base); gr.addColorStop(flat, base); gr.addColorStop(1, shadow);
    this.path(pts, true); g.fillStyle = gr; g.fill();
  }
  /** thick-thin ink ring: w(θ) = w0 (1 + k cos(θ − thick)), θ from the contour centroid (canvas angles) */
  inkRing(pts      , w0        , thick        , k = 0.45, col = INK) {
    const n = pts.length;
    let cx = 0, cy = 0;
    for (const [x, y] of pts) { cx += x / n; cy += y / n; }
    const out       = [], inn       = [];
    pts.forEach((q, i) => {
      const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n];
      let nx = b[1] - a[1], ny = a[0] - b[0]; // outward normal for clockwise-on-screen contours
      const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
      const h = 0.5 * w0 * (1 + k * Math.cos(Math.atan2(q[1] - cy, q[0] - cx) - thick));
      out.push([q[0] + nx * h, q[1] + ny * h]); inn.push([q[0] - nx * h, q[1] - ny * h]);
    });
    const g = this.g;
    const trace = (r      ) => { r.forEach(([x0, y0], i) => { const [x, y] = this.P(x0, y0); if (i) g.lineTo(x, y); else g.moveTo(x, y); }); g.closePath(); };
    g.beginPath(); trace(out); trace(inn.reverse());
    g.fillStyle = col; g.fill("evenodd");
  }
  /** flat strap with a thin ink rim (cross belts, sash, rifle, handles) */
  band(pts      , fill        , w        , rim        , cap                = "butt") {
    const g = this.g; g.lineCap = cap; g.lineJoin = "round";
    this.path(pts, false); g.strokeStyle = INK; g.lineWidth = w + 2 * rim; g.stroke();
    this.path(pts, false); g.strokeStyle = fill; g.lineWidth = w; g.stroke();
    g.lineCap = "round";
  }
}

const ellPts = (cx        , cy        , rx        , ry        , a0 = 0, a1 = 360, rot = 0, n = 48)       => {
  const r = rad(rot), pts       = [];
  for (let i = 0; i <= n; i++) {
    const a = rad(a0 + ((a1 - a0) * i) / n), x = rx * Math.cos(a), y = ry * Math.sin(a);
    pts.push([cx + x * Math.cos(r) - y * Math.sin(r), cy + x * Math.sin(r) + y * Math.cos(r)]);
  }
  return pts;
};

const rrect = (x0        , y0        , x1        , y1        , r        , n = 8)       => {
  const pts       = [];
  for (const [cx, cy, a] of [[x1 - r, y0 + r, -90], [x1 - r, y1 - r, 0], [x0 + r, y1 - r, 90], [x0 + r, y0 + r, 180]])
    for (let i = 0; i <= n; i++) pts.push([cx + r * Math.cos(rad(a + (90 * i) / n)), cy + r * Math.sin(rad(a + (90 * i) / n))]);
  return pts;
};

/** tapered stroke, thick end at a: brows, moustache halves */
const taper = (p     , a    , b    , wa        , wb        , col = INK) => {
  const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l;
  p.poly([[a[0] + nx * wa / 2, a[1] + ny * wa / 2], [b[0] + nx * wb / 2, b[1] + ny * wb / 2],
    [b[0] - nx * wb / 2, b[1] - ny * wb / 2], [a[0] - nx * wa / 2, a[1] - ny * wa / 2]], col, 0);
  p.dot(a[0], a[1], wa / 2, col); p.dot(b[0], b[1], wb / 2, col);
};

// ---------------- contours ----------------
                                                                                                                                             

/** superellipse "bean": separate crown / jaw exponents, egg taper (neg = narrower chin), one-side bulge, soft noise.
 *  Points run right -> down -> left -> up (clockwise on screen). */
export const blobPts = (cx        , cy        , B      , n = 72)       => {
  const ph = [rnd(B.seed, 11), rnd(B.seed, 12), rnd(B.seed, 13)].map((v) => v * Math.PI * 2);
  const pts       = [];
  for (let i = 0; i < n; i++) {
    const t = (i / n) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), e = 2 / (s < 0 ? B.nTop : B.nBot);
    let X = Math.sign(c) * Math.abs(c) ** e;
    const Y = Math.sign(s) * Math.abs(s) ** e;
    X *= (1 + B.egg * Y) * (1 + B.asym * Math.sign(X));
    const r = 1 + B.noise * (Math.cos(2 * t + ph[0]) + 0.7 * Math.cos(3 * t + ph[1]) + 0.5 * Math.cos(4 * t + ph[2]));
    const x = B.a * X * r, y = B.b * Y * r;
    pts.push([cx + x * Math.cos(B.rot) - y * Math.sin(B.rot), cy + x * Math.sin(B.rot) + y * Math.cos(B.rot)]);
  }
  return pts;
};

/** measured head: H/W 0.94, slightly pointed crown (1.75), fuller jaw (2.3), chin taper -0.12, 8 % bulge to the facing side */
export const headBlob = (seed        , a = 118, facing = 0)       => ({
  a, b: a * (0.94 + 0.08 * (rnd(seed, 1) - 0.5)),
  nTop: 1.75 + 0.3 * (rnd(seed, 2) - 0.5), nBot: 2.3 + 0.3 * (rnd(seed, 3) - 0.5),
  egg: -0.12 + 0.06 * (rnd(seed, 4) - 0.5),
  asym: (0.06 + 0.04 * rnd(seed, 5)) * (facing || (rnd(seed, 6) < 0.5 ? -1 : 1)),
  rot: rad(8 * (rnd(seed, 7) - 0.5)), noise: 0.008, seed,
});

/** thickest outline direction: away from the light, pulled toward the ground (64 deg measured for upper-left light) */
export const thickAngle = (light        ) => Math.atan2(-Math.sin(light) + 0.8, -Math.cos(light));
const DEF_LIGHT = rad(-120);

// ---------------- faces ----------------
                                                                                                                                
                                                 
                                                                                                               
                                                                                                                            
/** eyes [back, front], brows [inner, outer] offsets in u (+ = down), mouth kind */
const FACE                                                                             = {
  neutral: { eye: ["lid", "lid"], brow: [0, -1], mouth: "dash" },
  stern: { eye: ["lid", "lid"], brow: [3, -2], mouth: "frown" },
  grin: { eye: ["happy", "happy"], brow: [-3, -3], mouth: "grin" },
  laugh: { eye: ["squeeze", "squeeze"], brow: [-4, -4], mouth: "laugh" },
  whistle: { eye: ["dash", "dash"], brow: [-2, -4], mouth: "o" },
  nervous: { eye: ["small", "small"], brow: [-3, 2], mouth: "wave" },
  shock: { eye: ["shock", "shock"], brow: [-7, -6], mouth: "O" },
  relief: { eye: ["happy", "happy"], brow: [-2, 1], mouth: "smileWide" },
  relief_open: { eye: ["happy", "happy"], brow: [-2, 1], mouth: "grin" },
  dazed: { eye: ["spiral", "spiral"], brow: [-3, 2], mouth: "wave" },
  pained: { eye: ["squeeze", "lid"], brow: [-3, 2], mouth: "teeth" },
  smile: { eye: ["dot", "dot"], brow: [0, -1], mouth: "smirk" },
  smile_closed: { eye: ["happy", "happy"], brow: [0, -1], mouth: "smile" },
  lick: { eye: ["dot", "dot"], brow: [0, -1], mouth: "lick" },
};
const halfLid = (k      )       => (k === "dot" || k === "small" ? "lid" : k === "lid" ? "slit" : k === "shock" ? "shockHalf" : k);
const eyeKind = (k      , lid        )       =>
  lid >= 1 && k !== "happy" && k !== "squeeze" && k !== "spiral" ? "dash" : lid > 0 ? halfLid(k) : k;
const lidOf = (b                              ) => (b === true ? 1 : Number(b) || 0);

const eye = (p     , kind      , x        , ey        , u        , side        , look        , skin        ) => {
  const lx = x + look * 3 * u, lw = 3.8 * u;
  switch (kind) {
    case "dot": p.ell(lx, ey, 3.8 * u, 5.5 * u, INK, 0); break;
    case "small": p.ell(lx, ey, 3 * u, 4.4 * u, INK, 0); break;
    case "lid": p.ell(lx, ey - u, 7 * u, 6 * u, INK, 0, 0, 180); p.stroke([[x - 9 * u, ey - u], [x + 9 * u, ey - u]], lw); break;
    case "slit": p.ell(lx, ey, 7 * u, 2.6 * u, INK, 0, 0, 180); p.stroke([[x - 9 * u, ey], [x + 9 * u, ey]], lw); break;
    case "happy": p.arc(x, ey + 3 * u, 8 * u, 6 * u, 200, 340, lw); break;
    case "dash": p.stroke([[x - 8.5 * u, ey], [x + 8.5 * u, ey]], lw); break;
    case "up": p.ell(x + look * 2 * u, ey - 4.5 * u, 3.6 * u, 4.8 * u, INK, 0); p.arc(x, ey + 4 * u, 8 * u, 3 * u, 200, 340, 2 * u); break;
    case "side": p.ell(x + 5 * u, ey, 3.6 * u, 5.2 * u, INK, 0); p.stroke([[x - 9 * u, ey - 6 * u], [x + 9 * u, ey - 5 * u]], lw * 0.8); break;
    case "squeeze": p.stroke([[x + 6 * u * side, ey - 5 * u], [x - 6 * u * side, ey], [x + 6 * u * side, ey + 5 * u]], lw); break;
    case "shock": case "shockHalf":
      p.ell(x, ey, 11 * u, 11 * u, WHITE, 2.6 * u); p.dot(lx - side * 1.5 * u, ey + 1.5 * u, 3 * u);
      if (kind === "shockHalf") { p.ell(x, ey, 11 * u, 11 * u, skin, 0, 180, 360); p.stroke([[x - 11 * u, ey], [x + 11 * u, ey]], 2.6 * u); }
      break;
    default: {
      const s       = [];
      for (let t = 1; t < 15; t++) s.push([x + Math.cos(t * 0.9) * t * 0.55 * u, ey + Math.sin(t * 0.9) * t * 0.55 * u]);
      p.stroke(s, 2.4 * u);
    }
  }
};

/** open "D" mouth with a white teeth band (+ tongue) */
const dmouth = (p     , mx        , y        , rx        , ry        , u        , tongue = false) => {
  p.ell(mx, y, rx, ry, MOUTH, 0, 0, 180);
  p.clip([[mx - rx, y], [mx + rx, y], [mx + rx, y + 3 * u], [mx - rx, y + 3 * u]], () => p.ell(mx, y, rx, ry, WHITE, 0, 0, 180));
  if (tongue) p.ell(mx + 2 * u, y + 0.62 * ry, 0.4 * rx, 0.28 * ry, TONGUE, 0);
  p.ell(mx, y, rx, ry, null, 3 * u, 0, 180);
};

const mouth = (p     , kind        , mx        , my        , u        , k = 1) => {
  const mw = 4 * u;
  switch (kind) {
    case "dash": p.stroke([[mx - 5.5 * u * k, my], [mx + 5.5 * u * k, my - 0.8 * u]], mw); break;
    case "frown": p.arc(mx, my + 3 * u, 6.5 * u * k, 3.5 * u, 200, 340, mw); break;
    case "smirk": p.arc(mx + u, my - 3 * u, 7 * u * k, 4 * u, 10, 150, mw); break;
    case "smile": p.arc(mx, my - 3 * u, 8 * u * k, 4.5 * u, 20, 160, mw); break;
    case "smileWide": p.arc(mx, my - 4 * u, 11 * u * k, 6 * u, 15, 165, mw); break;
    case "grin": dmouth(p, mx, my - u, 12 * u * k, 8 * u, u); break;
    case "laugh": dmouth(p, mx, my, 16 * u * k, 11 * u, u, true); break;
    case "o": p.ell(mx + 4 * u, my, 3.5 * u, 4 * u, MOUTH, 2.8 * u); break;
    case "O": p.ell(mx, my + 2 * u, 9 * u * k, 11 * u, MOUTH, 3.2 * u); break;
    case "wave": { const s       = []; for (let i = 0; i <= 12; i++) s.push([mx - 9 * u * k + i * 1.5 * u * k, my + 1.5 * u * Math.sin(i * 1.3)]); p.stroke(s, 3 * u); break; }
    case "teeth":
      p.poly([[mx - 12 * u * k, my - 4 * u], [mx + 12 * u * k, my - 4 * u], [mx + 11 * u * k, my + 4 * u], [mx - 11 * u * k, my + 4 * u]], WHITE, 3 * u);
      for (const j of [-1, 0, 1]) p.stroke([[mx + j * 6 * u * k, my - 4 * u], [mx + j * 6 * u * k, my + 4 * u]], 1.5 * u);
      break;
    case "lick": p.arc(mx, my - 3 * u, 8 * u * k, 4.5 * u, 20, 160, mw); p.ell(mx + 6 * u * k, my + 3 * u, 3.6 * u, 4.6 * u, TONGUE, 2.4 * u); break;
  }
};

/** face v2 (front / 3-4). u = 1 % of the head path width W. Eyes 26u apart on the centre line, brows 20u up, mouth 20u
 *  down, everything slid toward the facing side. No blush, no catchlights. */
const faceFront = (p     , cx        , cy        , W        , expr      , facing        , look        , lid        , brim         ,
  skin        , moustache         , stout = false) => {
  const u = W / 100, F = FACE[expr], fx = cx + 7 * u * facing;
  const ex = (F.eye[0] === "shock" ? 12 : 13) * u, ey = cy;
  for (const side of [-1, 1]) {
    const x = fx + side * ex;
    const kind = eyeKind(F.eye[(facing ? side === facing : side > 0) ? 1 : 0], lid);
    eye(p, kind, x, ey, u, side, look, skin);
    const [dI, dO] = side > 0 && F.browR ? F.browR : F.brow, by = ey - (brim ? 17 : 20) * u;
    if (kind === "shock" || kind === "shockHalf") p.arc(x, by - 6 * u, 9 * u, 3 * u, 200, 340, 4 * u);
    else taper(p, [x - side * 8.5 * u, by + dI * u], [x + side * 8.5 * u, by + dO * u], 5 * u, 2.5 * u);
  }
  const mx = cx + 8 * u * facing, my = cy + 20 * u;
  mouth(p, F.mouth, mx, my, u);
  if (moustache) for (const s of [-1, 1])
    taper(p, [mx + s * 1.5 * u, cy + 12.5 * u], [mx + s * (stout ? 19 : 15) * u, cy + (stout ? 10.5 : 15) * u], stout ? 5.5 * u : 4.5 * u, 1.6 * u, moustache);
  if (expr === "nervous") p.ell(cx + 40 * u * (facing || 1), cy - 22 * u, 3 * u, 5 * u, "#9fd4ff", 2 * u);
};

/** profile face (facing screen-right): one eye, brow, nose tick, mouth near the front edge; no skin bump nose, no ear */
const faceSide = (p     , hx        , hy        , W        , expr      , lid        , brim         , skin        , moustache         , stout = false) => {
  const u = W / 100, F = FACE[expr], ex = hx + 27 * u, ey = hy;
  const kind = eyeKind(F.eye[1], lid);
  eye(p, kind, ex, ey, u, 1, 0.6, skin);
  const by = ey - (brim ? 17 : 20) * u, [dI, dO] = F.brow;
  if (kind === "shock" || kind === "shockHalf") p.arc(ex, by - 6 * u, 9 * u, 3 * u, 200, 340, 4 * u);
  else taper(p, [ex + 8 * u, by + dI * u], [ex - 7 * u, by - u + dO * u], 5 * u, 2.5 * u);
  p.stroke([[hx + 44 * u, hy + 4 * u], [hx + 47.5 * u, hy + 9 * u], [hx + 43 * u, hy + 10 * u]], 3 * u);
  mouth(p, F.mouth, hx + 33 * u, hy + 21 * u, u, 0.62);
  if (moustache) taper(p, [hx + 41 * u, hy + 13.5 * u], [hx + 25 * u, hy + (stout ? 11.5 : 16) * u], stout ? 5.5 * u : 4.5 * u, 1.6 * u, moustache);
  if (expr === "nervous") p.ell(hx - 30 * u, hy - 24 * u, 3 * u, 5 * u, "#9fd4ff", 2 * u);
};

// ---------------- hats ----------------
const BONNET = "#e9cf8f", BONNET_BRIM = "#d6b46a";
/** parts of a hat that sit behind the head (bonnet) */
const hatBehind = (p     , o        , H      , cx        , hc        , light        , thick        , ow        , side         ) => {
  if (o.hat !== "bonnet") return;
  const bb = blobPts(cx - (side ? 12 : 0) * (H.a / 50), hc - 0.07 * 2 * H.b, { ...H, a: H.a * 1.17, b: H.b * 1.13, asym: 0, egg: 0.04, seed: H.seed + 3 });
  p.shadedFill(bb, BONNET, mul(BONNET, SH_CLOTH), light, H.a * 1.17);
  p.inkRing(bb, ow * 0.85, thick);
};

const hatOn = (p     , o        , hp      , H      , cx        , hc        , light        , seed        , facing        , side         ) => {
  const W = 2 * H.a, HH = 2 * H.b, u = W / 100, crown = hc - H.b, ow = 0.85 * 5 * u;
  const a = H.rot + rad(4 * (rnd(seed, 20) - 0.5)); // tilt with the head, +-2 deg extra
  const R = (pts      ) => rotPts(pts, a, cx, hc);
  const sag = (yb        , wb        )       => {
    const base       = [];
    for (let i = 0; i <= 12; i++) { const t = i / 12; base.push([cx + wb * (2 * t - 1), yb + 3 * u * (1 - (2 * t - 1) ** 2)]); }
    return base;
  };
  if (o.hat === "shako" || o.hat === "shako_tall") {
    const tall = o.hat === "shako_tall", yb = crown + 0.25 * HH, ht = (tall ? 0.66 : 0.56) * HH, wb = 46 * u, wt = 52 * u;
    const body = R([...sag(yb, wb).reverse(), [cx - wt, yb - ht], [cx + wt, yb - ht]]);
    p.shadedFill(body, "#3a3d47", "#24262d", light, wt, 0.4);
    if (tall) p.clip(body, () => p.band(R([[cx - wt - 5 * u, yb - ht + 0.07 * HH], [cx + wt + 5 * u, yb - ht + 0.07 * HH]]), "#e8c45a", 0.06 * HH, 1.5 * u));
    p.poly(body, null, ow);
    const deg = (a * 180) / Math.PI;
    if (side) {
      p.poly(R([[cx + 36 * u, yb - 1 * u], [cx + 60 * u, yb + 8 * u], [cx + 34 * u, yb + 6 * u]]), "#16171b", 2.5 * u);
      const [tx, ty] = R([[cx + 24 * u, yb - ht - 6 * u]])[0];
      p.ell(tx, ty, 7 * u, 7 * u, "#2b7a4b", 2.5 * u);
    } else {
      const [px, py] = R([[cx + 3 * u * facing, yb + 3 * u]])[0];
      p.ell(px, py, 34 * u, 0.045 * HH, "#16171b", 2.5 * u, 0, 180, deg); // peak
      const [bx, by] = R([[cx, yb - 0.45 * ht]])[0];
      p.ell(bx, by, 7 * u, 6 * u, tall ? "#e8c45a" : "#c9ccd2", 2 * u, 0, 360, deg); // badge plate
      p.arc(bx, by, 3.5 * u, 2.8 * u, 200, 500, 1.6 * u);
      const [tx, ty] = R([[cx, yb - ht - 6 * u]])[0];
      p.ell(tx, ty, 7 * u, 7 * u, "#2b7a4b", 2.5 * u); // green tuft
    }
  } else if (o.hat === "cap" || o.hat === "hair") {
    const cut = crown + (o.hat === "cap" ? 0.3 : 0.42) * HH;
    const keep = (x        , y        ) => y < cut || (side && o.hat === "hair" && x < cx - 6 * u && y < hc + 0.42 * H.b);
    // start the arc at the first kept point after a dropped one, so the kept run is contiguous and the cut closes it
    const n = hp.length, startIdx = Math.max(0, hp.findIndex(([x, y], i) => keep(x, y) && !keep(hp[(i + n - 1) % n][0], hp[(i + n - 1) % n][1])));
    const arc = [...hp.slice(startIdx), ...hp.slice(0, startIdx)].filter(([x, y]) => keep(x, y))
      .map(([x, y]) => [cx + (x - cx) * 1.03, hc + (y - hc) * 1.03]      );
    if (arc.length < 3) return;
    if (o.hat === "hair") { // scalloped lower edge
      const [x0, y0] = arc[arc.length - 1], [x1, y1] = arc[0];
      for (let i = 1; i < 6; i++) arc.push([x0 + ((x1 - x0) * i) / 6, y0 + ((y1 - y0) * i) / 6 + (i % 2 ? 4 * u : 0)]);
    }
    const col = o.hat === "cap" ? o.cap  : o.hair ;
    p.shadedFill(arc, col, mul(col, SH_FELT), light, H.a, 0.35);
    p.poly(arc, null, ow);
    if (o.hat === "hair") {
      const s = side ? -1 : facing || 1;
      p.stroke([[cx + s * 10 * u, cut - 30 * u], [cx + s * 2 * u, cut - 12 * u]], 1.2 * u);
    }
    if (o.hat === "cap") {
      const deg = (a * 180) / Math.PI;
      if (side) p.poly(R([[cx + 40 * u, cut - 2 * u], [cx + 74 * u, cut + 4 * u], [cx + 40 * u, cut + 6 * u]]), shade(col, 0.8), ow);
      else {
        const s = facing || (rnd(seed, 21) < 0.5 ? -1 : 1), [px, py] = R([[cx + s * 4 * u, cut + 1.5 * u]])[0];
        p.ell(px, py, 32 * u, 0.06 * HH, shade(col, 0.8), ow, 0, 180, deg);
      }
    }
  } else if (o.hat === "tophat") {
    const yb = crown + 0.22 * HH, ht = 0.8 * HH, wb = 0.31 * W, wt = 0.33 * W, col = "#2e2a36";
    const body = R([...sag(yb, wb).reverse(), [cx - wt, yb - ht], [cx + wt, yb - ht]]);
    p.shadedFill(body, col, mul(col, SH_FELT), light, wt, 0.4);
    p.clip(body, () => p.band(R([[cx - wt - 4 * u, yb - 0.13 * HH], [cx + wt + 4 * u, yb - 0.13 * HH]]), shade(o.jacket, 0.9), 0.14 * HH, 0.8 * u));
    p.poly(body, null, ow);
    const [bx, by] = R([[cx, yb + 1 * u]])[0];
    p.ell(bx, by, 0.45 * W, 0.05 * HH, "#1d1b22", ow, 0, 360, (a * 180) / Math.PI);
  } else if (o.hat === "bonnet") {
    const [bx, by] = R([[cx + (side ? 6 * u : 0), crown + 0.16 * HH]])[0];
    p.arc(bx, by, 0.5 * W, 0.2 * HH, 200, 340, 7 * u, BONNET_BRIM);
    p.arc(bx, by, 0.5 * W + 3.5 * u, 0.2 * HH + 3.5 * u, 200, 340, 1.2 * u);
    const cy = hc + H.b * 0.98;
    p.stroke([[cx - 14 * u, cy - 4 * u], [cx, cy + 2 * u], [cx + 14 * u, cy - 4 * u]], 2 * u, BONNET_BRIM);
  }
};

// ---------------- bodies ----------------
                                
/** held prop; for the hammer the number is the strike 0 (raised) .. 1 (struck) */
                                                                    

const BUILD                                                                        = {
  adult: { a: 118, torso: 1.1, legs: 1.4, tw: 0.8 },
  stout: { a: 118, torso: 1.15, legs: 1.32, tw: 0.92 },
  kid: { a: 112, torso: 0.85, legs: 1.0, tw: 0.72 },
};

                         
                                                                                                                                            
                                                               
                                                                                      
                                                     
  

const footStroke = (p     , a    , b    , w        , col        ) => {
  if (col !== INK) p.stroke([a, b], w + 3, INK);
  p.stroke([a, b], w, col);
};

export const bodyFront = (p     , o        , opts           ) => {
  const { phase = 0, expr = "neutral", mode = "march", look = 0, blink = false, lift = 60, prop = null, tilt = 0, headTilt = 0, wave,
    light = DEF_LIGHT, facing = 0, seed = 1 } = opts;
  const Bd = BUILD[o.build ?? "adult"], skin = o.skin ?? SKIN, two = Math.PI * 2, lid = lidOf(blink);
  const H = headBlob(seed, Bd.a, facing), W = 2 * H.a, HH = 2 * H.b, u = W / 100;
  const tall = (1 + Bd.torso + Bd.legs) * HH, sole = 975;
  // body bob 5 % (march) / 3 % (stroll) of the height, lowest at contact (phase 0 and 0.5)
  const bob = mode === "march" ? 0.025 * tall * Math.cos(2 * two * phase) : mode === "stroll" ? 0.015 * tall * Math.cos(2 * two * phase) : 0;
  const torsoBot = mode === "sit" ? sole - 0.2 * HH : sole - Bd.legs * HH + bob;
  const chin = torsoBot - Bd.torso * HH, hc = chin - H.b, crown = hc - H.b, hipY = torsoBot - 0.12 * HH;
  const thick = thickAngle(light), ow = 5 * u;
  const legCol = mix(o.pants, INK, 0.55), armCol = mix(o.jacket, INK, 0.5), footCol = o.boots;
  const legW = 5.8 * u, footW = 7.5 * u;
  // ---- legs + feet (not rotated) ----
  p.rot = null;
  if (mode === "sit") {
    for (const side of [-1, 1]) {
      const h     = [300 + side * 15 * u, hipY], k     = [300 + side * 36 * u, hipY + 0.2 * HH], f     = [300 + side * 44 * u, sole - 8 * u];
      p.stroke(curve(h, k, f), legW, legCol);
      footStroke(p, [f[0] - side * 2 * u, f[1]], [f[0] + side * 12 * u, f[1] - 5 * u], footW, footCol);
    }
  } else if (mode === "fall") {
    const legs                 = [
      [[300 - 15 * u, hipY], [300 - 46 * u, hipY + 0.5 * HH], [300 - 70 * u, hipY + 0.72 * HH]],
      [[300 + 15 * u, hipY], [300 + 50 * u, hipY + 0.45 * HH], [300 + 76 * u, hipY + 0.22 * HH]],
    ];
    legs.forEach(([h, k, f], i) => {
      p.stroke(curve(h, k, f), legW, legCol);
      footStroke(p, f, [f[0] + (i ? 14 : -14) * u, f[1] + (i ? -6 : 4) * u], footW, footCol);
    });
  } else if (o.dress) {
    for (const side of [-1, 1]) {
      const fx = 300 + side * 12 * u, fy = sole - 4 * u;
      p.stroke([[fx, sole - 0.4 * HH], [fx + side * u, fy]], legW, legCol);
      footStroke(p, [fx - side * 3 * u, fy], [fx + side * 12 * u, fy + u], footW, footCol);
    }
  } else {
    const L = mode === "march" ? lift * 1.25 : mode === "stroll" ? lift * 0.55 : 0;
    for (const [side, ph] of [[-1, 0], [1, 0.5]]         ) {
      const up = Math.max(0, Math.sin(two * (phase + ph))) * L;
      const hx = 300 + side * 15 * u, fx = 300 + side * 22 * u, fy = sole - 4 * u - up;
      const k     = [(hx + fx) / 2 + side * (1.5 * u + up * 0.16), (hipY + fy) / 2 - up * 0.08];
      p.stroke(curve([hx, hipY], k, [fx, fy]), legW, legCol);
      footStroke(p, [fx - side * 3 * u, fy], [fx + side * 13 * u, fy + 0.5 * u], footW, footCol);
    }
  }
  // ---- upper body: rotates about the hips (tilt + a small weight-shift sway on every step) ----
  const sway = mode === "march" ? 1.6 * Math.sin(two * phase) : mode === "stroll" ? 1.0 * Math.sin(two * phase) : 0;
  const A = tilt + sway;
  p.rot = A ? [rad(A), 300, hipY] : null;
  const dress = !!o.dress && mode !== "sit" && mode !== "fall";
  const T       = { a: ((Bd.tw / 2) * W) / 1.06, b: 0.5 * (torsoBot - (chin - 0.25 * HH)), nTop: 2.2, nBot: 2.6, egg: o.build === "stout" ? 0.17 : 0.12,
    asym: 0.04 * facing, rot: 0, noise: 0.006, seed: seed + 7 };
  const tcx = 300 + 3 * u * facing, tcy = torsoBot - T.b, tp = blobPts(tcx, tcy, T);
  const sh = (side        )     => [tcx + side * 0.85 * T.a, chin + 0.12 * HH];
  const hang = (side        , fwd        )               => {
    const S = sh(side), ex = tcx + side * (1.12 * T.a + 4 * u);
    const hx = ex + side * 3 * u - side * 6 * u * Math.max(0, fwd) + side * 4 * u * Math.max(0, -fwd);
    return [S, [ex, S[1] + 0.48 * HH], [hx, chin + 1.04 * HH - Math.abs(fwd) * 9 * u]];
  };
  const sw = mode === "march" || mode === "stroll" ? Math.sin(two * phase) : 0;
  // rifle at the order: butt by the right hip, held by the hanging right hand, muzzle past the crown
  const R0     = [300 + 47 * u, torsoBot + 0.12 * HH], R1     = [300 + 64 * u, crown - 0.32 * HH];
  const rifle = !!o.rifle && (mode === "march" || mode === "stand" || mode === "stroll");
                                                   
  const arms        = [];
  if (mode === "sit") for (const side of [-1, 1]) arms.push({ pts: [sh(side), [tcx + side * (1.1 * T.a + 6 * u), sh(side)[1] + 0.4 * HH], [tcx + side * (1.2 * T.a + 10 * u), torsoBot + 0.04 * HH]], front: false });
  else if (mode === "fall") for (const side of [-1, 1]) arms.push({ pts: [sh(side), [tcx + side * (1.15 * T.a + 12 * u), sh(side)[1] - 0.25 * HH], [tcx + side * (1.3 * T.a + 24 * u), sh(side)[1] - 0.68 * HH]], front: false });
  else {
    arms.push({ pts: prop === "shako" ? hang(-1, 0) : hang(-1, -sw), front: false });
    if (rifle) {
      const G = lerp2(R0, R1, 0.1);
      arms.push({ pts: [sh(1), [tcx + 1.12 * T.a + 5 * u, sh(1)[1] + 0.45 * HH], G], front: false });
    } else if (wave !== undefined) {
      const S = sh(1);
      arms.push({ pts: [S, [tcx + 1.1 * T.a + 10 * u + 3 * u * wave, S[1] - 0.22 * HH], [tcx + 1.18 * T.a + 16 * u + 12 * u * wave, S[1] - 0.6 * HH]], front: false });
    } else if (prop === "icecream") {
      const S = sh(1);
      arms.push({ pts: [S, [tcx + 1.05 * T.a + 4 * u, S[1] + 0.45 * HH], [tcx + 0.5 * T.a, S[1] + 0.4 * HH]], front: true });
    } else if (Array.isArray(prop)) {
      const S = sh(1), k = clamp(prop[1], 0, 1);
      const E = lerp2([tcx + 1.1 * T.a + 10 * u, S[1] - 0.15 * HH], [tcx + 1.2 * T.a + 10 * u, S[1] + 0.3 * HH], k);
      const Hd = lerp2([tcx + 1.15 * T.a + 14 * u, S[1] - 0.55 * HH], [tcx + 1.45 * T.a + 22 * u, S[1] + 0.35 * HH], k);
      arms.push({ pts: [S, E, Hd], front: true });
    } else arms.push({ pts: hang(1, sw), front: false });
  }
  const drawArm = (a     ) => { p.stroke(curve(a.pts[0], a.pts[1], a.pts[2]), 5.2 * u, armCol); p.dot(a.pts[2][0], a.pts[2][1], 5.5 * u); };
  // behind the body: rifle, sword, arms
  if (rifle) {
    p.band([R0, R1], "#7a4b2a", 5 * u, 1.5 * u, "round");
    p.band([lerp2(R0, R1, 0.6), R1], "#8d949c", 2.4 * u, 1.2 * u, "round");
  }
  if (o.sword && mode !== "sit") {
    const s0     = [tcx - 0.75 * T.a, torsoBot - 0.2 * HH];
    p.band([s0, [s0[0] - Math.sin(rad(25)) * 0.8 * HH, s0[1] + Math.cos(rad(25)) * 0.8 * HH]], "#c9ccd2", 3 * u, 1.2 * u, "round");
  }
  for (const a of arms) if (!a.front) drawArm(a);
  // torso / dress: shaded fill -> clothing clipped to it -> thick-thin ink ring
  if (dress) {
    const D       = { a: 0.5 * W * 0.98, b: 0.5 * ((sole - 0.35 * HH) - (chin - 0.2 * HH)), nTop: 2.0, nBot: 3.0, egg: 0.35, asym: 0.03 * facing, rot: 0, noise: 0.006, seed: seed + 9 };
    const dp = blobPts(300, sole - 0.35 * HH - D.b, D);
    p.gradFill(dp, o.dress , mul(o.dress , SH_CLOTH), light);
    p.inkRing(dp, ow, thick);
    const Sw       = { a: 0.37 * W, b: 0.3 * HH, nTop: 2.2, nBot: 2.4, egg: 0.1, asym: 0, rot: 0, noise: 0.006, seed: seed + 8 };
    const sp = blobPts(300, chin + 0.12 * HH, Sw);
    p.gradFill(sp, o.jacket, mul(o.jacket, SH_CLOTH), light);
    p.inkRing(sp, ow * 0.9, thick);
  } else {
    p.gradFill(tp, o.jacket, mul(o.jacket, SH_CLOTH), light);
    p.clip(tp, () => {
      if (o.belt) {
        for (const s of [-1, 1]) p.band([[tcx - s * 0.75 * T.a, chin - 0.05 * HH], [tcx + s * 0.8 * T.a, torsoBot - 0.1 * HH]], o.belt , 5.5 * u, 1.8 * u);
        const xc = tcx + 0.025 * T.a, yc = chin - 0.05 * HH + (torsoBot - 0.1 * HH - (chin - 0.05 * HH)) * (0.75 / 1.55);
        p.poly([[xc - 3.5 * u, yc - 3.5 * u], [xc + 3.5 * u, yc - 3.5 * u], [xc + 3.5 * u, yc + 3.5 * u], [xc - 3.5 * u, yc + 3.5 * u]], "#d9dde0", 1.5 * u);
      }
      if (o.sash) p.band([[tcx - 1.3 * T.a, torsoBot - 0.32 * HH], [tcx + 1.3 * T.a, torsoBot - 0.32 * HH]], o.sash, 0.13 * HH, 1.8 * u);
      for (let i = 0; i < 4; i++) {
        const y = chin + 0.12 * HH + i * 0.2 * HH;
        if (o.sash && Math.abs(y - (torsoBot - 0.32 * HH)) < 0.08 * HH) continue;
        p.dot(tcx + 2 * u * facing, y, 2.2 * u + 0.8 * u, INK); p.dot(tcx + 2 * u * facing, y, 2.2 * u, o.buttons ?? shade(o.jacket, 0.7));
      }
    });
    if (o.sash) { const s = facing || 1; p.poly([[tcx + s * 0.55 * T.a, torsoBot - 0.3 * HH], [tcx + s * 0.75 * T.a, torsoBot + 0.05 * HH], [tcx + s * 0.45 * T.a, torsoBot + 0.02 * HH]], o.sash, 1.6 * u); }
    p.inkRing(tp, ow, thick);
  }
  // in front of the body: hands holding props
  for (const a of arms) if (a.front) {
    drawArm(a);
    const [hx, hy] = a.pts[2];
    if (prop === "icecream") {
      p.poly([[hx - 8 * u, hy - 12 * u], [hx + 8 * u, hy - 12 * u], [hx, hy + 7 * u]], "#e0a35a", 1.8 * u);
      p.ell(hx, hy - 19 * u, 11 * u, 10 * u, "#f7c6d9", 2.2 * u);
      p.dot(hx, hy, 5.5 * u);
    } else if (Array.isArray(prop)) {
      const ang = rad(-70 + 105 * clamp(prop[1], 0, 1));
      const Rh = (pts      ) => rotPts(pts, ang, hx, hy);
      p.band(Rh([[hx, hy + 12 * u], [hx, hy - 44 * u]]), "#8a5a34", 5 * u, 1.5 * u, "round");
      p.poly(Rh([[hx - 12 * u, hy - 58 * u], [hx + 20 * u, hy - 58 * u], [hx + 20 * u, hy - 42 * u], [hx - 12 * u, hy - 42 * u]]), "#7d848c", 2.2 * u);
      p.dot(hx, hy, 5.5 * u);
    }
  }
  if (prop === "shako") { // carried by the left hand
    const [hx, hy] = arms[0].pts[2];
    p.poly([[hx - 14 * u, hy + 3 * u], [hx + 14 * u, hy + 3 * u], [hx + 16 * u, hy + 30 * u], [hx - 16 * u, hy + 30 * u]], "#3a3d47", 2.2 * u);
    p.ell(hx, hy + 31 * u, 3.5 * u, 3.5 * u, "#2b7a4b", 1.5 * u);
    p.dot(hx, hy, 5.5 * u);
  }
  // ---- head: rotates with the body, plus its own tilt about the chin ----
  const Ah = A + headTilt, [cpx, cpy] = rotAbout([300, chin], rad(A), [300, hipY]);
  p.rot = Ah ? [rad(Ah), 300, chin, cpx - 300, cpy - chin] : null;
  hatBehind(p, o, H, 300, hc, light, thick, ow, false);
  const hp = blobPts(300, hc, H);
  p.shadedFill(hp, skin, mul(skin, SH_SKIN), light, H.a);
  p.inkRing(hp, ow, thick);
  hatOn(p, o, hp, H, 300, hc, light, seed, facing, false);
  const brim = !!o.hat && o.hat !== "hair" && o.hat !== "bonnet" && o.hat !== "cap";
  faceFront(p, 300, hc, W, expr, facing, look, lid, brim, skin, o.moustache, o.build === "stout");
  p.rot = null;
};

                        
                                                                                                                                    
                                                                                                                         
                                                 
                                                                                                     
                          
  

/** two-bone leg, knee bending forward (+x) */
const ik = (hip    , ank    , l1        , l2        )     => {
  const dx = ank[0] - hip[0], dy = ank[1] - hip[1], d = clamp(Math.hypot(dx, dy), 1, l1 + l2 - 0.01);
  const A = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), k = Math.atan2(dy, dx) - A;
  return [hip[0] + l1 * Math.cos(k), hip[1] + l1 * Math.sin(k)];
};

/** hip height of the seated kid in `swing` mode (design units); swingKid seats the torso bottom on the plank */
const SWING_HIP = 733;

/** side view facing screen-right; march footfalls land at phase 0 (near foot) and 0.5 (far foot), like the front view.
 *  The stance foot is planted: it slides back at exactly the walking speed while the hip rises and falls over it. */
export const bodySide = (p     , o        , opts          ) => {
  const { phase = 0, expr = "neutral", mode = "march", blink = false, stomp = 1, pose = 0, stride = 1, light = DEF_LIGHT, seed = 1 } = opts;
  const Bd = BUILD[o.build ?? "adult"], skin = o.skin ?? SKIN, two = Math.PI * 2, lid = lidOf(blink);
  const H       = { ...headBlob(seed, Bd.a, 1), asym: 0.12, rot: rad(3 + 3 * (rnd(seed, 7) - 0.5)) };
  const W = 2 * H.a, HH = 2 * H.b, u = W / 100, sole = 975, ankY = sole - 4 * u;
  const thick = thickAngle(light), ow = 5 * u;
  const legLen = (Bd.legs + 0.12) * HH - 4 * u, l1 = legLen / 2, l2 = legLen / 2;
  const nearCol = mix(o.pants, INK, 0.55), farCol = mix(o.pants, INK, 0.75), footCol = o.boots;
                                                        
  const legs         = [];
  let hipY = ankY - legLen * 0.995, lean = 0, nearFwd = 0;
  if (mode === "march") {
    const S = 370 * stride, liftH = Math.max(22, 40 + 70 * (stomp - 1));
    const st = (ph        ) => {
      const c = (((phase + ph) % 1) + 1) % 1;
      if (c < 0.5) { const s = c / 0.5; return { x: S / 2 - S * s, h: 0, stance: true, s }; }
      const s = (c - 0.5) / 0.5; // swing: cycloid in world space, so the foot leaves and lands at zero ground speed
      return { x: -S / 2 + S * s - (S / Math.PI) * Math.sin(2 * Math.PI * s), h: liftH * Math.sin(Math.PI * s), stance: false, s };
    };
    const nL = st(0), fL = st(0.5), stance = nL.stance ? nL : fL;
    const Leff = legLen * (1 - 0.035 * Math.sin(Math.PI * stance.s));
    hipY = ankY - Math.sqrt(Math.max(1, Leff * Leff - stance.x * stance.x));
    for (const [L, near] of [[fL, false], [nL, true]]         )
      legs.push({ ank: [300 + L.x, ankY - L.h], pitch: L.stance ? 0 : rad(35 * Math.sin(Math.PI * L.s) * (1 - 1.6 * L.s)), near });
    lean = 4 + 3 * Math.cos(2 * two * phase); // 7 deg at contact, 1 deg at passing
    nearFwd = nL.x / (S / 2);
  } else if (mode === "push") {
    hipY = ankY - 0.87 * legLen;
    legs.push({ ank: [300 - 0.5 * legLen, ankY], pitch: rad(-8), near: false }, { ank: [300 + 0.32 * legLen, ankY], pitch: 0, near: true });
    lean = 14 * pose;
  } else if (mode === "swing") {
    hipY = SWING_HIP;
    const a = rad(60 * pose);
    for (const [dx, near] of [[-6, false], [0, true]]         ) {
      const knee     = [300 + l1 * 0.98 + dx * u, hipY + 6 * u];
      legs.push({ ank: [knee[0] + l2 * Math.sin(a), knee[1] + l2 * Math.cos(a)], pitch: -a * 0.5, near });
    }
  } else {
    legs.push({ ank: [300 - 4 * u, ankY], pitch: 0, near: false }, { ank: [300 + 4 * u, ankY], pitch: 0, near: true });
  }
  const torsoBot = hipY + 0.12 * HH, chin = torsoBot - Bd.torso * HH, hc = chin - H.b, crown = hc - H.b, hip     = [300, hipY];
  p.rot = null;
  for (const L of legs) {
    const knee = mode === "swing" ? ([300 + l1 * 0.98 + (L.near ? 0 : -6 * u), hipY + 6 * u]      ) : ik(hip, L.ank, l1, l2);
    const hp0     = [300 + (L.near ? 0 : -5 * u), hipY];
    p.stroke([hp0, knee, L.ank], 5.8 * u, L.near ? nearCol : farCol);
    const c = Math.cos(L.pitch), s = Math.sin(L.pitch);
    footStroke(p, [L.ank[0] - 3 * u * c, L.ank[1] - 3 * u * s], [L.ank[0] + 13 * u * c, L.ank[1] + 13 * u * s + 0.5 * u],
      7.5 * u, L.near ? footCol : footCol === INK ? INK : shade(footCol, 0.82));
  }
  // ---- upper body leans about the hip ----
  p.rot = lean ? [rad(lean), 300, hipY] : null;
  const T       = { a: (o.build === "stout" ? 0.36 : 0.31) * W, b: 0.5 * (torsoBot - (chin - 0.25 * HH)), nTop: 2.2, nBot: 2.5, egg: 0.1, asym: 0.06,
    rot: 0, noise: 0.006, seed: seed + 7 };
  const tcx = 300 + 2 * u, tcy = torsoBot - T.b, tp = blobPts(tcx, tcy, T);
  const armCol = mix(o.jacket, INK, 0.5), farArm = mix(o.jacket, INK, 0.68);
  const S     = [tcx + 0.05 * T.a, chin + 0.14 * HH], aLen = 0.95 * HH;
  const swingArm = (ang        )               => {
    const e     = [S[0] + Math.sin(ang) * aLen * 0.5, S[1] + Math.cos(ang) * aLen * 0.5], a2 = ang + rad(16) * Math.sign(ang || 1);
    return [S, e, [e[0] + Math.sin(a2) * aLen * 0.5, e[1] + Math.cos(a2) * aLen * 0.5]];
  };
  const rifle = !!o.rifle && (mode === "march" || mode === "stand");
  const B0     = [tcx + 0.72 * T.a, chin + 0.58 * HH], B1     = [tcx - 0.95 * T.a - 22 * u, crown - 0.4 * HH];
  let near              , far                     ;
  if (mode === "swing") { near = [S, [S[0] + 12 * u, S[1] - 0.16 * HH], [300 + 6 * u, chin - 0.3 * HH]]; far = [S, [S[0] + 8 * u, S[1] - 0.18 * HH], [300 + 2 * u, chin - 0.36 * HH]]; }
  else if (mode === "push") {
    const reach = 0.55 * HH + 0.45 * HH * pose;
    let hN     = [S[0] + reach, S[1] + 0.06 * HH];
    if (opts.hand) {
      // target is in final canvas units; the arm is drawn inside the lean rotation, so undo it
      const th = -rad(lean), dx = opts.hand[0] - 300, dy = opts.hand[1] - hipY;
      const tg     = [300 + dx * Math.cos(th) - dy * Math.sin(th), hipY + dx * Math.sin(th) + dy * Math.cos(th)];
      hN = [hN[0] + (tg[0] - hN[0]) * pose, hN[1] + (tg[1] - hN[1]) * pose];
    }
    near = [S, [(S[0] + hN[0]) / 2, (S[1] + hN[1]) / 2 + 0.06 * HH], hN];
    far = [S, [(S[0] + hN[0]) / 2 - 4 * u, (S[1] + hN[1]) / 2 - 0.02 * HH], [hN[0] - 6 * u, hN[1] - 0.08 * HH]];
  } else if (rifle) { near = [S, [S[0] - 4 * u, S[1] + 0.42 * HH], B0]; far = mode === "march" ? swingArm(rad(30) * nearFwd) : swingArm(0); }
  else { near = swingArm(rad(-30) * nearFwd); far = mode === "march" ? swingArm(rad(30) * nearFwd) : null; }
  if (far) { p.stroke(curve(far[0], far[1], far[2]), 5.2 * u, farArm); p.dot(far[2][0], far[2][1], 5.5 * u); }
  p.gradFill(tp, o.jacket, mul(o.jacket, SH_CLOTH), light);
  p.clip(tp, () => {
    if (o.belt) p.band([[tcx - 0.65 * T.a, chin - 0.05 * HH], [tcx + 0.75 * T.a, torsoBot - 0.1 * HH]], o.belt , 5.5 * u, 1.8 * u);
    if (o.sash) p.band([[tcx - 1.3 * T.a, torsoBot - 0.32 * HH], [tcx + 1.3 * T.a, torsoBot - 0.32 * HH]], o.sash, 0.13 * HH, 1.8 * u);
    if (!o.dress) for (let i = 0; i < 3; i++) { const y = chin + 0.16 * HH + i * 0.24 * HH; p.dot(tcx + 0.8 * T.a, y, 3 * u, INK); p.dot(tcx + 0.8 * T.a, y, 2.2 * u, o.buttons ?? shade(o.jacket, 0.7)); }
  });
  p.inkRing(tp, ow, thick);
  if (rifle) {
    p.band([B0, B1], "#7a4b2a", 5 * u, 1.5 * u, "round");
    p.band([lerp2(B0, B1, 0.6), B1], "#8d949c", 2.4 * u, 1.2 * u, "round");
  }
  p.stroke(curve(near[0], near[1], near[2]), 5.2 * u, armCol); p.dot(near[2][0], near[2][1], 5.5 * u);
  // ---- head ----
  const hx = 300 + 4 * u;
  hatBehind(p, o, H, hx, hc, light, thick, ow, true);
  const hp = blobPts(hx, hc, H);
  p.shadedFill(hp, skin, mul(skin, SH_SKIN), light, H.a);
  p.inkRing(hp, ow, thick);
  hatOn(p, o, hp, H, hx, hc, light, seed, 1, true);
  const brim = !!o.hat && o.hat !== "hair" && o.hat !== "bonnet" && o.hat !== "cap";
  faceSide(p, hx, hc, W, expr, lid, brim, skin, o.moustache, o.build === "stout");
  p.rot = null;
};

/** rope + seat + seated kid on a 700 x 2300 canvas; the pivot is design (350, 20); kid drawn at 0.92 scale */
export const swingKid = (p     , o        , kick        , expr      , light = DEF_LIGHT, blink         = 0) => {
  const rope = 1830, k = 1.1, HH = 2 * headBlob(5, BUILD[o.build ?? "adult"].a, 1).b;
  // two ropes from the pivot to the ends of a wide plank, the kid framed between them: a single rope behind the kid
  // ended at the cap and read as a hanging. Far rope behind the kid, near rope drawn over (clear of the face).
  const seat = rope + 18, x0 = 150, x1 = 550;
  p.line([[350, 20], [x0 + 16, seat + 4]], "#a07a4c", 10);
  p.poly(rrect(x0, seat, x1, seat + 36, 10), "#b5653f", 9);
  const g = p.g;
  g.save();
  g.translate(350 - 300 * k, rope + 18 - (SWING_HIP + 0.12 * HH) * k);
  g.scale(k, k);
  bodySide(new Pen(g), o, { expr, mode: "swing", pose: kick, light, seed: 5, blink });
  g.restore();
  p.line([[350, 20], [x1 - 16, seat + 4]], "#a07a4c", 10);
};

// ---------------- effects ----------------
export const fxNote = (p     , kind        , col = "#1f2a44") => {
  p.ell(70, 200, 46, 34, col, 8, 0, 360, -20);
  p.stroke([[110, 190], [110, 40]], 14);
  if (kind === 0) p.poly([[110, 40], [170, 70], [170, 110], [110, 82]], col, 8);
  else {
    p.ell(150, 170, 40, 30, col, 8, 0, 360, -20);
    p.stroke([[186, 160], [186, 20]], 14);
    p.poly([[110, 40], [186, 20], [186, 50], [110, 70]], col, 8);
  }
};

/** spark / impact star on a 500 x 500 canvas; t in 0..1 */
export const fxBurst = (p     , t        , col = "#fff3b0", rays = 10, r0 = 40, r1 = 230) => {
  const c = 250, e = 1 - (1 - t) ** 3;
  for (let i = 0; i < rays; i++) {
    const a = rad((i * 360) / rays + 7 * (i % 2)), ra = r0 + (r1 - r0) * e * (0.75 + 0.25 * (i % 2));
    p.poly([[c + r0 * 0.5 * Math.cos(a + 0.18), c + r0 * 0.5 * Math.sin(a + 0.18)], [c + ra * Math.cos(a), c + ra * Math.sin(a)],
      [c + r0 * 0.5 * Math.cos(a - 0.18), c + r0 * 0.5 * Math.sin(a - 0.18)]], col, Math.max(3, 8 * (1 - t)));
  }
  if (t < 0.5) p.ell(c, c, r0 * (1.4 - t), r0 * (1.4 - t), WHITE, 8);
};

/** water splash crown on an 800 x 800 canvas; t in 0..1 */
export const fxSplash = (p     , t        ) => {
  const c = 400, size = 800, rise = Math.sin(Math.min(1, t * 1.3) * Math.PI);
  const blue = "#bfe8ff", deep = "#6cc0f0";
  if (rise > 0.02) {
    const pts       = [];
    for (let i = 0; i < 19; i++) {
      const h = (i % 2 ? 260 : 130) * rise * (0.7 + 0.3 * Math.sin(i * 1.7));
      pts.push([c - 330 + (660 * i) / 18, size - 120 - h]);
    }
    p.poly([...pts, [c + 330, size - 90], [c - 330, size - 90]], blue, 10);
    p.ell(c, size - 100, 360, 46, deep, 10);
  }
  for (let i = 0; i < 8; i++) {
    const a = rad(200 + i * 18), d = 120 + 380 * t, y = size - 160 + d * Math.sin(a) + 520 * t * t, r = 26 * (1 - t) + 6;
    if (t > 0.08 && y < size - 40) p.ell(c + d * Math.cos(a), y, r, r * 1.25, blue, 7);
  }
};

/** dust puff on a 300 x 300 canvas; t in 0..1 */
export const fxPuff = (p     , t        ) => {
  for (let i = 0; i < 5; i++) {
    const a = rad(160 + i * 55), d = 40 + 70 * t, r = (34 + 20 * (i % 2)) * (1 - 0.6 * t);
    p.ell(150 + d * Math.cos(a), 180 + d * 0.45 * Math.sin(a), r, r * 0.8, `rgba(238,225,205,${(1 - t).toFixed(3)})`, 0);
  }
};

/** circling stars on a 420 x 210 canvas */
export const fxStars = (p     , t        ) => {
  for (let i = 0; i < 4; i++) {
    const a = t * Math.PI * 2 + (i * Math.PI) / 2, x = 210 + 150 * Math.cos(a), y = 110 + 40 * Math.sin(a), pts       = [];
    for (let k = 0; k < 10; k++) { const r = k % 2 ? 14 : 34, b = rad(k * 36 - 90); pts.push([x + r * Math.cos(b), y + r * Math.sin(b)]); }
    p.poly(pts, "#ffd84a", 6);
  }
};

/** three jittering strain ticks on a 300 x 300 canvas */
export const fxCreak = (p     , t        ) => {
  const j = 6 * Math.sin(t * 40);
  for (const a of [-30, 0, 30]) {
    const b = rad(a - 90);
    p.stroke([[150 + 70 * Math.cos(b) + j, 230 + 70 * Math.sin(b)], [150 + 100 * Math.cos(b) + 10 + j, 230 + 100 * Math.sin(b)],
      [150 + 130 * Math.cos(b) + j, 230 + 130 * Math.sin(b)]], 10);
  }
};

/** flat water ring (drawn top-down) on a 600 x 600 canvas; t in 0..1 */
export const fxRing = (p     , t        ) => {
  // thin light water rings (white crest, pale blue trailing rings), thinning as they spread
  const g = p.g;
  for (let k = 0; k < 3; k++) {
    const u = t - k * 0.22;
    if (u <= 0 || u >= 1) continue;
    g.beginPath(); g.ellipse(300, 300, 60 + 230 * u, 60 + 230 * u, 0, 0, Math.PI * 2);
    g.strokeStyle = k === 0 ? "#f6fcff" : "#cfe8fa"; g.lineWidth = 9 * (1 - u) + 3; g.stroke();
  }
};

/** text-free sign on a 700 x 520 canvas: "no marching in step on the bridge". A bridge (deck + arch + piers), four
 *  identical pairs of marching legs in the same stride (in step), a bold red X over all of it. */
export const fxSign = (p     ) => {
  const g = p.g, RED = "#d42f2f";
  p.poly(rrect(14, 14, 686, 506, 40), "#f6ecd2", 0);
  p.poly(rrect(14, 14, 686, 506, 40), null, 14);
  // bridge: deck, stone arch underneath, two piers
  p.poly(rrect(70, 352, 630, 384, 8), "#8a5a3a", 9);
  g.beginPath(); g.moveTo(112, 470); g.quadraticCurveTo(350, 300, 588, 470);
  g.strokeStyle = INK; g.lineWidth = 16; g.lineCap = "round"; g.stroke();
  for (const x of [88, 612]) p.poly(rrect(x - 16, 384, x + 16, 470, 4), "#8a5a3a", 9);
  // four identical soldiers' legs mid-stride: same leg forward on every one = in step
  for (const x of [150, 278, 406, 534]) {
    p.poly(rrect(x - 30, 150, x + 30, 214, 14), "#357650", 9);                  // coat hem
    p.stroke([[x - 8, 210], [x + 34, 262], [x + 46, 338]], 15, INK);           // front leg
    p.stroke([[x + 6, 210], [x - 12, 274], [x - 36, 336]], 15, INK);           // back leg
    p.poly(rrect(x + 30, 330, x + 74, 350, 9), INK, 0);                          // boots point forward
    p.poly(rrect(x - 52, 328, x - 8, 348, 9), INK, 0);
  }
  // big red X
  for (const [a, b] of [[[96, 70], [604, 452]], [[604, 70], [96, 452]]]                                          ) {
    p.stroke([a, b], 58, "#ffffff");
    p.stroke([a, b], 42, RED);
  }
};

/** soft cartoon cloud on a 600 x 300 canvas */
export const fxCloud = (p     , seed        ) => {
  const blobs                             = [[150, 190, 80], [250, 150, 105], [360, 160, 95], [450, 195, 70], [300, 210, 90]];
  for (const [x, y, r] of blobs) p.ell(x + ((seed * 37) % 20) - 10, y, r, r * 0.8, "#ffffff", 0);
  p.ell(300, 235, 230, 40, "#ffffff", 0);
};

/** cast shadow on a 128 x 256 canvas: dark soft contact pool at the feet (y 205) and a softer tail that runs up the
 *  canvas = away from the sun, fading with distance; multiply colour (sRGB-encoded linear ratio), white = no change */
export const fxShadow = (p     , col        ) => {
  const g = p.g;
  g.fillStyle = WHITE; g.fillRect(0, 0, 128, 256);
  g.save(); g.filter = "blur(9px)";
  const lg = g.createLinearGradient(0, 205, 0, 22);
  lg.addColorStop(0, mix(col, WHITE, 0.08)); lg.addColorStop(0.55, mix(col, WHITE, 0.3)); lg.addColorStop(1, mix(col, WHITE, 0.85));
  g.fillStyle = lg;
  g.beginPath(); g.moveTo(40, 205); g.bezierCurveTo(36, 120, 46, 50, 64, 30); g.bezierCurveTo(82, 50, 92, 120, 88, 205); g.closePath(); g.fill();
  g.fillStyle = col; g.beginPath(); g.ellipse(64, 205, 30, 17, 0, 0, Math.PI * 2); g.fill();
  g.restore();
};

/** tight contact shadow right under the feet on a 128 x 128 canvas: dark core, short fall-off (multiply colour) */
export const fxContact = (p     , col        ) => {
  const g = p.g;
  g.fillStyle = WHITE; g.fillRect(0, 0, 128, 128);
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  for (const [r, k] of [[0, 0], [0.32, 0.02], [0.5, 0.22], [0.66, 0.58], [0.82, 0.88], [1, 1]]         ) gr.addColorStop(r, mix(col, WHITE, k));
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
};

/** floating wooden plank, side-on, on a 320 x 110 canvas */
export const fxPlank = (p     ) => {
  p.poly(rrect(14, 30, 306, 78, 10), "#a8744a", 9);
  p.line([[40, 46], [150, 44], [270, 50]], "#7d5234", 4);
  p.line([[60, 62], [200, 64], [284, 60]], "#7d5234", 4);
  p.dot(36, 54, 5, INK); p.dot(284, 54, 5, INK);
};

/** floating marching drum (no text) on a 260 x 240 canvas: white shell, red hoops, ink zig-zag cord */
export const fxDrum = (p     ) => {
  p.poly(rrect(40, 70, 220, 190, 16), "#f1ece0", 9);
  p.poly(rrect(32, 58, 228, 86, 12), "#c9373a", 8);
  p.poly(rrect(32, 176, 228, 204, 12), "#c9373a", 8);
  p.line([[52, 88], [82, 172], [112, 88], [142, 172], [172, 88], [202, 172]], INK, 6);
  p.ell(130, 58, 98, 18, "#f7f3ea", 8);
};

/** soft ground contact blob on a 128 x 128 canvas, multiply colour (sRGB-encoded linear ratio) in the centre */
export const fxBlob = (p     , col        ) => {
  const g = p.g;
  g.fillStyle = WHITE; g.fillRect(0, 0, 128, 128);
  // soft contact shadow: flat core, then a long smooth (roughly gaussian) fall-off to white = no change
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  for (const [r, k] of [[0, 0], [0.5, 0.04], [0.64, 0.18], [0.76, 0.42], [0.87, 0.72], [0.95, 0.92], [1, 1]]         ) gr.addColorStop(r, mix(col, WHITE, k));
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
};

// ===================== cast for "It's Not 1950" (appended to toonbase.js) =====================
// Modern street clothes on the same Pen / bean-head base. Design space 600 x 1000 per body, soles at y = 975.
// Arms take a pose name or { to: [x, y], k } so a hand can land on a real target (partner's arm, the wall, a pocket).

FACE.soft = { eye: ["happy", "happy"], brow: [-3, 3], mouth: "smile" };
FACE.calm = { eye: ["lid", "lid"], brow: [-1, 1], mouth: "smile" };
FACE.sad = { eye: ["lid", "lid"], brow: [-4, 4], mouth: "frown" };
FACE.worried = { eye: ["small", "small"], brow: [-4, 3], mouth: "wave" };
FACE.squint = { eye: ["slit", "slit"], brow: [4, -1], mouth: "dash" };
FACE.sayA = { eye: ["dot", "dot"], brow: [-2, -2], mouth: "grin" };
FACE.sayB = { eye: ["dot", "dot"], brow: [-3, -3], mouth: "O" };
FACE.sayC = { eye: ["dot", "dot"], brow: [-2, -2], mouth: "smile" };
FACE.tender = { eye: ["lid", "lid"], brow: [-3, 2], mouth: "smile" };
FACE.flat = { eye: ["lid", "lid"], brow: [1, 0], mouth: "dash" };
FACE.dot = { eye: ["dot", "dot"], brow: [-1, -1], mouth: "dash" };
FACE.dotsmile = { eye: ["dot", "dot"], brow: [-1, -1], mouth: "smile" };
FACE.wet = { eye: ["squeeze", "squeeze"], brow: [-4, 3], mouth: "wave" };

/** hand end points for an arm: name or {to,k} */
const armEnd = (a, S, side, tcx, T, chin, torsoBot, H, hc, HH, u) => {
  const X = (k) => tcx + side * k;
  const hang = () => { const ex = X(1.12 * T.a + 4 * u); return { pts: [S, [ex, S[1] + 0.48 * HH], [ex + side * 3 * u, chin + 1.04 * HH]], front: false }; };
  if (a && typeof a === "object") {
    const h0 = hang().pts[2], k = a.k ?? 1, hand = lerp2(h0, a.to, k);
    const m = lerp2(S, hand, 0.5), bend = a.bend ?? 1;
    return { pts: [S, [m[0] + side * 6 * u * bend, m[1] + 16 * u * bend], hand], front: a.front ?? true, grip: a.grip };
  }
  switch (a) {
    case "hip": return { pts: [S, [X(1.25 * T.a + 12 * u), S[1] + 0.34 * HH], [X(0.92 * T.a), torsoBot - 0.28 * HH]], front: true };
    case "behind": return { pts: [S, [X(1.15 * T.a + 6 * u), S[1] + 0.42 * HH], [X(0.35 * T.a), torsoBot - 0.18 * HH]], front: false }; // CHARM: hands behind the back
    case "shake": return { pts: [S, [X(1.2 * T.a + 8 * u), S[1] + 0.5 * HH], [X(1.75 * T.a + 34 * u), torsoBot - 0.42 * HH]], front: true }; // CHARM: handshake hand
    case "chest": return { pts: [S, [X(1.1 * T.a + 6 * u), S[1] + 0.4 * HH], [tcx + side * 0.1 * T.a, chin + 0.3 * HH]], front: true };
    case "rub": return { pts: [S, [X(1.2 * T.a + 8 * u), S[1] + 0.3 * HH], [300 + side * 0.34 * H.a, hc + 0.02 * HH]], front: true };
    case "up": return { pts: [S, [X(1.1 * T.a + 12 * u), S[1] - 0.3 * HH], [X(1.02 * T.a + 18 * u), S[1] - 0.76 * HH]], front: false };
    case "flail": return { pts: [S, [X(1.3 * T.a + 22 * u), S[1] - 0.08 * HH], [X(1.5 * T.a + 40 * u), S[1] - 0.34 * HH]], front: false };
    case "point": return { pts: [S, [X(1.15 * T.a + 24 * u), S[1] - 0.04 * HH], [X(1.15 * T.a + 56 * u), S[1] - 0.16 * HH]], front: false, finger: true };
    case "shrug": return { pts: [S, [X(1.2 * T.a + 8 * u), S[1] + 0.32 * HH], [X(1.3 * T.a + 34 * u), S[1] + 0.02 * HH]], front: false };
    case "mug": return { pts: [S, [X(1.1 * T.a + 6 * u), S[1] + 0.36 * HH], [tcx + side * 0.34 * T.a, chin + 0.42 * HH]], front: true };
    case "bag": { const ex = X(1.22 * T.a + 6 * u); return { pts: [S, [ex, S[1] + 0.46 * HH], [ex + side * 4 * u, chin + 0.92 * HH]], front: false }; }
    case "paper": return { pts: [S, [X(1.15 * T.a + 6 * u), S[1] + 0.34 * HH], [tcx + side * 0.86 * T.a, chin + 0.3 * HH]], front: true };
    default: return hang();
  }
};
const drawArm = (p, a, col, skin, u) => {
  const c = curve(a.pts[0], a.pts[1], a.pts[2]);
  p.stroke(c, 6.4 * u + 4, INK); p.stroke(c, 6.4 * u, col);
  const [hx, hy] = a.pts[2], r = a.grip ? 6.6 : 5.2;
  p.dot(hx, hy, r * u + 2, INK); p.dot(hx, hy, r * u, skin);
  if (a.grip) { for (const d of [-3.4, 0, 3.4]) p.stroke([[hx + d * u, hy - 4.5 * u], [hx + d * u, hy + 1.5 * u]], 1.1 * u, mix(skin, INK, 0.7)); for (const t of [-2.3, -1.57, -0.84, 2.3, 1.57, 0.84]) p.stroke([[hx + Math.cos(t) * 10 * u, hy + Math.sin(t) * 10 * u], [hx + Math.cos(t) * 15 * u, hy + Math.sin(t) * 15 * u]], 1.4 * u, INK); }
  if (a.finger) { const [ex, ey] = a.pts[1], d = Math.hypot(hx - ex, hy - ey) || 1; p.stroke([[hx, hy], [hx + ((hx - ex) / d) * 13 * u, hy + ((hy - ey) / d) * 13 * u]], 3 * u, INK); }
};
const hairBack = (p, o, H, cx, hc, light, thick, ow, HH) => {
  if (o.mullet) { const c = o.mullet === true ? o.hair : o.mullet, w = H.a * 0.82; // vo23: business in front, party in the back
    const pts = [[cx - w, hc + H.b * 0.3], [cx - w * 1.12, hc + H.b * 1.3], [cx - w * 0.75, hc + H.b * 1.75], [cx - w * 0.3, hc + H.b * 1.5], [cx + w * 0.3, hc + H.b * 1.5], [cx + w * 0.75, hc + H.b * 1.75], [cx + w * 1.12, hc + H.b * 1.3], [cx + w, hc + H.b * 0.3]];
    p.poly(pts, c, ow * 0.85); }
  if (o.hairStyle !== "bob") return;
  const bb = blobPts(cx, hc + 0.09 * HH, { ...H, a: H.a * 1.14, b: H.b * 1.14, asym: 0, egg: 0.1, seed: H.seed + 3 });
  p.shadedFill(bb, o.hair, shade(o.hair, 0.72), light, H.a * 1.1);
  p.inkRing(bb, ow * 0.85, thick);
};
const hairFront = (p, o, hp, H, cx, hc, HH, u, side) => {
  const crown = hc - H.b, dark = mix(o.hair, INK, 0.45);
  if (o.hairStyle === "bun") {
    p.clip(hp, () => { p.ell(cx - (side ? 8 * u : 0), crown + 0.1 * HH, H.a * 1.08, 0.3 * HH, o.hair, 0); });
    const bx = cx - (side ? 40 * u : 0), by = crown - (side ? 0 : 7 * u);
    p.ell(bx, by, 17 * u, 14 * u, o.hair, 3 * u);
    p.arc(bx, by, 8 * u, 5 * u, 200, 340, 1.4 * u, dark);
  } else if (o.hairStyle === "bob") {
    p.clip(hp, () => { p.ell(cx - (side ? 10 * u : 0), crown + 0.1 * HH, H.a * 1.12, 0.33 * HH, o.hair, 0); });
    p.arc(cx - (side ? 10 * u : 0), crown + 0.1 * HH, H.a, 0.33 * HH, 20, 160, 2 * u, dark);
  } else if (o.hairStyle === "bald") { // vo23: shiny top, hair only at the sides
    p.clip(hp, () => { for (const s_ of [-1, 1]) p.ell(cx + s_ * H.a * 0.98, hc - 0.02 * HH, H.a * 0.22, 0.17 * HH, o.hair, 0); });
    if (!side) p.ell(cx - 18 * u, crown + 0.07 * HH, 9 * u, 4 * u, "rgba(255,255,255,0.55)", 0);
  } else if (o.hairStyle === "fade") { // vo23: short top, faded sides
    p.clip(hp, () => { p.ell(cx - (side ? 10 * u : 0), crown + 0.04 * HH, H.a * 1.04, 0.19 * HH, o.hair, 0); for (const s_ of [-1, 1]) p.ell(cx + s_ * H.a * 0.97, hc - 0.06 * HH, H.a * 0.2, 0.13 * HH, mix(o.hair, "#c8b8a8", 0.55), 0); });
  } else if (o.hairStyle === "slick") { // vo23: slicked-back pompadour
    p.clip(hp, () => { p.ell(cx - (side ? 12 * u : 0), crown + 0.08 * HH, H.a * 1.12, 0.28 * HH, o.hair, 0); });
    p.ell(cx - (side ? 4 * u : 8 * u), crown + 0.02 * HH, H.a * 0.62, 0.11 * HH, o.hair, 2.6 * u, 180, 360);
    if (!side) for (const d of [-14, 0, 14]) p.arc(cx + d * u, crown + 0.08 * HH, 10 * u, 4 * u, 200, 330, 1.4 * u, dark);
  } else {
    p.clip(hp, () => { p.ell(cx - (side ? 12 * u : 2 * u), crown + 0.06 * HH, H.a * 1.1, 0.25 * HH, o.hair, 0); });
    if (!side) p.stroke([[cx - 26 * u, crown + 0.03 * HH], [cx - 16 * u, crown + 0.29 * HH]], 1.8 * u, dark);
  }
};
const fedora = (p, o, cx, hc, H, u, side) => {
  const y = hc - H.b * 0.62, col = o.hat;
  p.poly([[cx - 37 * u, y], [cx - 32 * u, y - 36 * u], [cx, y - 28 * u], [cx + 32 * u, y - 36 * u], [cx + 37 * u, y]], col, 3.4 * u);
  p.band([[cx - 36 * u, y - 7 * u], [cx + 36 * u, y - 7 * u]], "#201813", 6 * u, 0.6 * u);
  p.ell(cx + (side ? 6 * u : 0), y + u, 60 * u, 8 * u, shade(col, 0.88), 3.2 * u);
};
const specs = (p, cx, hc, u, side) => {
  if (side) { p.ell(cx + 27 * u, hc, 13 * u, 12 * u, "rgba(255,255,255,0.22)", 2.6 * u); p.stroke([[cx + 14 * u, hc - 2 * u], [cx - 20 * u, hc - 5 * u]], 2.4 * u); return; }
  for (const s of [-1, 1]) p.ell(cx + s * 13 * u, hc, 12 * u, 11 * u, "rgba(255,255,255,0.22)", 2.6 * u);
  p.stroke([[cx - 1.5 * u, hc - 2 * u], [cx + 1.5 * u, hc - 2 * u]], 2.4 * u);
};
/** eye-roll: white eyes, pupils up, half lids */
const rollEyes = (p, cx, hc, u, skin, up) => {
  for (const s of [-1, 1]) {
    const x = cx + s * 13 * u;
    p.ell(x, hc, 11 * u, 11 * u, WHITE, 2.6 * u);
    p.dot(x, hc + 4 * u - 12 * u * up, 3.6 * u);
    p.ell(x, hc, 11 * u, 11 * u, skin, 0, 200, 340);
    p.arc(x, hc - 18 * u, 9 * u, 3 * u, 200, 340, 3.6 * u);
  }
};

/** paper grocery bag hanging from a hand */
const groceryBag = (p, x, y, u) => {
  p.poly([[x - 24 * u, y + 4 * u], [x + 24 * u, y + 4 * u], [x + 28 * u, y + 66 * u], [x - 28 * u, y + 66 * u]], "#c79a62", 3 * u);
  p.stroke([[x - 24 * u, y + 13 * u], [x + 24 * u, y + 13 * u]], 1.6 * u, "#8c6a3e");
  p.ell(x - 10 * u, y + 1 * u, 9 * u, 8 * u, "#e0622f", 2.2 * u); // orange
  p.poly([[x + 6 * u, y + 4 * u], [x + 18 * u, y + 4 * u], [x + 15 * u, y - 26 * u], [x + 9 * u, y - 26 * u]], "#6fa84a", 2.2 * u); // leek
};
const bouquet = (p, x, y, u) => {
  p.poly([[x - 6 * u, y + 10 * u], [x + 6 * u, y + 10 * u], [x + 18 * u, y - 30 * u], [x - 18 * u, y - 30 * u]], "#f2ecd8", 2.6 * u);
  for (const [dx, dy, c] of [[-12, -40, "#ef5a78"], [10, -42, "#f6c23e"], [-1, -52, "#e8485f"], [15, -30, "#ef5a78"], [-16, -28, "#f6c23e"]]) p.ell(x + dx * u, y + dy * u, 9 * u, 9 * u, c, 2.4 * u);
};
const newspaper = (p, cx, y, w, h, u) => {
  p.poly([[cx - w, y - h], [cx + w, y - h], [cx + w, y + h], [cx - w, y + h]], "#f2eedf", 3 * u);
  p.stroke([[cx, y - h], [cx, y + h]], 1.6 * u, "#b8b09a");
  for (let i = 0; i < 4; i++) p.stroke([[cx - w + 6 * u, y - h + (9 + i * 8) * u], [cx - 5 * u, y - h + (9 + i * 8) * u]], 2 * u, "#8f8878");
  const g = 7 * u, x0 = cx + 6 * u, y0 = y - h + 7 * u;
  p.poly([[x0, y0], [x0 + 4 * g, y0], [x0 + 4 * g, y0 + 4 * g], [x0, y0 + 4 * g]], "#fff", 1.6 * u);
  for (const [i, j] of [[0, 1], [2, 0], [3, 2], [1, 3], [2, 2]]) p.poly([[x0 + i * g, y0 + j * g], [x0 + (i + 1) * g, y0 + j * g], [x0 + (i + 1) * g, y0 + (j + 1) * g], [x0 + i * g, y0 + (j + 1) * g]], INK, 0);
  for (let i = 1; i < 4; i++) { p.stroke([[x0 + i * g, y0], [x0 + i * g, y0 + 4 * g]], 1 * u, "#555"); p.stroke([[x0, y0 + i * g], [x0 + 4 * g, y0 + i * g]], 1 * u, "#555"); }
};
const foldedLetter = (p, x, y, u, s = 1) => {
  p.poly([[x - 17 * u * s, y - 24 * u * s], [x + 17 * u * s, y - 24 * u * s], [x + 17 * u * s, y + 8 * u * s], [x - 17 * u * s, y + 8 * u * s]], "#fbf7ea", 2.4 * u);
  p.stroke([[x - 17 * u * s, y - 8 * u * s], [x + 17 * u * s, y - 8 * u * s]], 1.2 * u, "#b9b29c");
  for (const d of [-18, -13]) p.stroke([[x - 11 * u * s, y + d * u * s], [x + 11 * u * s, y + d * u * s]], 1.2 * u, "#7c8aa8");
};
const keyRing = (p, x, y, u) => {
  p.arc(x, y + 7 * u, 5 * u, 5 * u, 0, 360, 1.8 * u, "#d9dbe2");
  p.poly([[x - 2 * u, y + 11 * u], [x + 2 * u, y + 11 * u], [x + 2 * u, y + 26 * u], [x - 2 * u, y + 26 * u]], "#e8c45a", 1.6 * u);
  p.poly([[x + 3 * u, y + 10 * u], [x + 7 * u, y + 10 * u], [x + 12 * u, y + 23 * u], [x + 8 * u, y + 25 * u]], "#c9ccd6", 1.6 * u);
};

/** depth: cool lavender form shade like the reference (heads and clothes) */
const skinSh = (c) => mix(c, "#a99ad8", 0.42);
const clothSh = (c) => mix(mul(c, [0.72, 0.7, 0.8]), "#3f3478", 0.14);
// ---------------- front view ----------------
export const personFront = (p, o, opts) => {
  if (opts.mouth && FACE[opts.expr] && FACE[opts.expr].mouth !== opts.mouth) { const k = opts.expr + "~" + opts.mouth; if (!FACE[k]) FACE[k] = { ...FACE[opts.expr], mouth: opts.mouth }; opts = { ...opts, expr: k }; } // LIP SYNC: mouth over any expression
  const { expr = "neutral", look = 0, blink = 0, light = DEF_LIGHT, facing = 0, seed = 1, tilt = 0, headTilt = 0, armL = "hang", armR = "hang",
    walk = -1, sit = false, bob = 0, bags = false, flowers = false, umbrella = 0, paper = -1, keysL = false, keysR = false, letter = null, roll = -1, drip = false, shrugK = 0, drop = 0, amp = 1 } = opts;
  const Bd = BUILD[o.build ?? "adult"], skin = o.skin, lid = lidOf(blink);
  const H = headBlob(seed, Bd.a, facing), W = 2 * H.a, HH = 2 * H.b, u = W / 100, sole = 975, ow = 5 * u, thick = thickAngle(light);
  const s = walk >= 0 ? Math.sin(walk * Math.PI * 2) * amp : 0, c = walk >= 0 ? Math.cos(walk * Math.PI * 2) * amp : 0;
  const stepBob = walk >= 0 ? -Math.abs(c) * 7 * u : 0;
  const torsoBot = sit ? sole - 208 : sole - Bd.legs * HH + bob + stepBob;
  const chin = torsoBot - Bd.torso * HH, hc = chin - H.b, hipY = torsoBot - 0.12 * HH;
  p.rot = null;
  const legCol = o.pants || mix(skin, INK, 0.1), shoe = o.shoe || INK;
  // legs
  if (sit) {
    for (const d of [-1, 1]) {
      p.stroke([[300 + d * 25 * u, sole - 74 * u], [300 + d * 24 * u, sole - 6 * u]], (o.pants ? 11 : 6) * u + 4, INK); p.stroke([[300 + d * 25 * u, sole - 74 * u], [300 + d * 24 * u, sole - 6 * u]], (o.pants ? 11 : 6) * u, o.pants || skin);
      p.ell(300 + d * 25 * u, sole - 3 * u, 12 * u, 5.4 * u, shoe, 2.4 * u);
    }
    const lap = o.pants || o.skirt;
    if (o.skirt) p.ell(300, hipY + 20 * u, 47 * u, 25 * u, mix(lap, "#ffffff", 0.06), 3.4 * u); else for (const d of [-1, 1]) p.ell(300 + d * 21 * u, hipY + 24 * u, 25 * u, 21 * u, mix(lap, "#ffffff", 0.06), 3.4 * u);
  } else {
    const ankY = (d) => sole - 4 * u - (walk >= 0 ? Math.max(0, d * s) * 15 * u : 0);
    const footK = (d) => (walk >= 0 ? 1 + 0.18 * d * c : 1);
    const spread = drop ? 26 * u : 15 * u;
    for (const d of [-1, 1]) {
      const fx = 300 + d * spread, fy = ankY(d);
      if (o.pants) { p.stroke([[300 + d * 13 * u, hipY], [fx, fy - 4 * u]], 13.5 * u + 4, INK); p.stroke([[300 + d * 13 * u, hipY], [fx, fy - 4 * u]], 13.5 * u, legCol); }
      else { p.stroke([[300 + d * 13 * u, hipY + 30 * u], [fx, fy]], 6 * u + 4, INK); p.stroke([[300 + d * 13 * u, hipY + 30 * u], [fx, fy]], 6 * u, mix(skin, INK, 0.08)); }
      p.ell(fx, fy + 1 * u, 12.5 * u * footK(d), 5.8 * u * footK(d), shoe, 2.6 * u); if (o.oldShoes) worn(p, fx, fy + 1 * u, u, footK(d), o.oldShoes);
    }
    if (o.skirt) {
      const hem = hipY + 0.62 * (sole - hipY), sw = s * 5 * u;
      const pts = [[300 - 32 * u, hipY - 0.1 * HH], [300 + 32 * u, hipY - 0.1 * HH], [300 + 47 * u + sw, hem], [300 + 16 * u + sw, hem + 5 * u], [300 - 16 * u + sw, hem + 5 * u], [300 - 47 * u + sw, hem]];
      p.gradFill(pts, o.skirt, clothSh(o.skirt), light);
      p.poly(pts, null, ow * 0.85);
      for (const d of [-14, 10]) p.stroke([[300 + d * u * 0.6, hipY + 0.1 * HH], [300 + d * u + sw, hem - 3 * u]], 1.6 * u, mul(o.skirt, [0.74, 0.74, 0.8]));
    }
  }
  // torso
  const tl = tilt + (walk >= 0 ? s * 1.1 : 0);
  p.rot = tl ? [rad(tl), 300, hipY] : null;
  const T = { a: ((Bd.tw / 2) * W) / 1.06, b: 0.5 * (torsoBot - (chin - 0.25 * HH)), nTop: 2.2, nBot: 2.6, egg: 0.12, asym: 0.04 * facing, rot: 0, noise: 0.006, seed: seed + 7 };
  const tcx = 300 + 3 * u * facing, tcy = torsoBot - T.b, tp = blobPts(tcx, tcy, T);
  const S = (side) => [tcx + side * 0.85 * T.a, chin + (0.12 - 0.13 * shrugK) * HH];
  const paperY = paper >= 0 ? chin - 6 * u + (68 * u) * paper : 0;
  // WALK: arms swing opposite to the legs (forward swing = hand toward camera, rises and crosses in a little, drawn in front)
  const swingArm = (side) => { const sw = -s * side, ex = tcx + side * (1.12 * T.a + 4 * u), hy0 = chin + 1.04 * HH;
    return { to: [ex + side * 3 * u - side * (sw > 0 ? 26 : -10) * Math.abs(sw) * u, hy0 - Math.abs(sw) * (sw > 0 ? 0.34 : 0.12) * HH], k: 1, front: sw > -0.15, bend: 0.6 + 1.1 * Math.abs(sw) }; };
  const swingOn = walk >= 0 && !opts.noSwing;
  // EAT / DRINK / SMOKE (2026-11-15): arm "mouth" puts the prop's business end at the lips; drawn over the face below
  const MOUTH_OFF = { whiskey: [10, 20], icedTea: [10, 20], shot: [6, 12], beer: [9, 28], sherbet: [9, 18], tinCup: [10, 16], mug: [10, 18], glass: [9, 16], chai: [9, 15], kulhad: [10, 15], coffee: [10, 27], bigcup: [11, 28], cigarette: [8, 1], roti: [20, 15], cone: [4, 27], pop: [2, 33], cookie: [6, 18], potato: [8, 8], thali: [16, 20], ladle: [6, 10], milk: [12, 30] };
  const toMouth = (side, prop) => { const [dx, dy] = MOUTH_OFF[prop] ?? [10, 14], mx = 300 + 7 * u * facing, my = hc + 20 * u; return { to: [mx + side * dx * u, my + dy * u], k: 1, front: true, bend: 1.3, mouth: true }; };
  const armLm = armL === "mouth" ? toMouth(-1, opts.propL) : armL, armRm = armR === "mouth" ? toMouth(1, opts.propR) : armR;
  const armL2 = paper >= 0 ? { to: [tcx - 58 * u, paperY + 8 * u], k: 1, front: true } : (swingOn && armL === "hang" ? swingArm(-1) : armLm), armR2 = paper >= 0 && !opts.rubOff ? { to: [tcx + 58 * u, paperY + 8 * u], k: 1, front: true } : (swingOn && armR === "hang" ? swingArm(1) : armRm);
  const aL = armEnd(armL2, S(-1), -1, tcx, T, chin, torsoBot, H, hc, HH, u), aR = armEnd(armR2, S(1), 1, tcx, T, chin, torsoBot, H, hc, HH, u);
  const armCol = mix(o.top, INK, 0.2);
  for (const a of [aL, aR]) if (!a.front && !(opts.noArmR && a === aR)) drawArm(p, a, armCol, skin, u);
  if (bags) groceryBag(p, aR.pts[2][0], aR.pts[2][1], u);
  p.gradFill(tp, o.top, clothSh(o.top), light);
  p.clip(tp, () => {
    if (o.collar) p.poly([[tcx - 13 * u, chin - 3 * u], [tcx + 13 * u, chin - 3 * u], [tcx, chin + 20 * u]], o.collar, 1.6 * u);
    if (o.tie) p.poly([[tcx - 3.4 * u, chin + 2 * u], [tcx + 3.4 * u, chin + 2 * u], [tcx + 5 * u, chin + 38 * u], [tcx, chin + 46 * u], [tcx - 5 * u, chin + 38 * u]], o.tie, 1.4 * u);
    p.stroke([[tcx, chin + 22 * u], [tcx + 1 * u, torsoBot]], 1.5 * u, mul(o.top, [0.68, 0.68, 0.74]));
    if (o.apron) p.poly([[tcx - 34 * u, chin + 30 * u], [tcx + 34 * u, chin + 30 * u], [tcx + 44 * u, torsoBot + 2 * u], [tcx - 44 * u, torsoBot + 2 * u]], o.apron, 1.6 * u);
    xTorso(p, o, tcx, chin, torsoBot, u, T, false); xTorso2(p, o, tcx, chin, torsoBot, u, T, false);
    if (o.veil) { p.band([[tcx + 1.1 * T.a, torsoBot - 0.1 * HH], [tcx - 0.9 * T.a, chin - 0.02 * HH]], o.veil, 0.34 * HH, 1.4 * u); p.band([[tcx + 1.1 * T.a + 0.14 * HH, torsoBot - 0.1 * HH + 0.15 * HH], [tcx - 0.9 * T.a + 0.14 * HH, chin - 0.02 * HH + 0.15 * HH]], o.border, 0.04 * HH, 0.8 * u); }
  });
  if (o.jewel) { const n = []; for (let i = 0; i <= 12; i++) { const a = (i / 12) * Math.PI; n.push([tcx + Math.cos(a) * 26 * u, chin + 3 * u + Math.sin(a) * 26 * u]); } p.stroke(n, 5 * u, "#b8862a"); p.stroke(n, 3 * u, "#f6d25a"); p.ell(tcx, chin + 31 * u, 7 * u, 8 * u, "#f6d25a", 2 * u); }
  p.inkRing(tp, ow, thick);
  for (const a of [aL, aR]) if (a.front && !(paper >= 0 && opts.rubOff && a === aR)) drawArm(p, a, armCol, skin, u);
  if (flowers) bouquet(p, aR.pts[2][0], aR.pts[2][1], u);
  if (keysL) keyRing(p, aL.pts[2][0], aL.pts[2][1], u);
  if (keysR) keyRing(p, aR.pts[2][0], aR.pts[2][1], u);
  if (opts.propR) drawProp(p, opts.propR, aR.pts[2][0], aR.pts[2][1], u);
  if (opts.propL) drawProp(p, opts.propL, aL.pts[2][0], aL.pts[2][1], u);
  if (opts.propR || opts.propL) for (const a of [aL, aR]) { p.dot(a.pts[2][0], a.pts[2][1], 5.2 * u + 2, INK); p.dot(a.pts[2][0], a.pts[2][1], 5.2 * u, skin); }
  if (o.cape) { const w0 = 16 * u, w1 = T.a * 1.55 + 34 * u, yb = Math.max(torsoBot + 46 * u, (opts.sit ? hipY + 30 * u : torsoBot + 46 * u)); // vo23 barber cape
    p.poly([[tcx - w0, chin - 2 * u], [tcx + w0, chin - 2 * u], [tcx + w1 * 0.8, chin + 40 * u], [tcx + w1, yb], [tcx - w1, yb], [tcx - w1 * 0.8, chin + 40 * u]], o.cape, ow);
    for (const d of [-0.5, 0, 0.5]) p.stroke([[tcx + d * w1 * 0.6, chin + 50 * u], [tcx + d * w1 * 0.9, yb - 6 * u]], 1.6 * u, shade(o.cape, 0.82));
    p.band([[tcx - w0 - 2 * u, chin + 1 * u], [tcx + w0 + 2 * u, chin + 1 * u]], "#f4f2ee", 5 * u, 1 * u); }
  // head
  const Ah = tl + headTilt, [cpx, cpy] = rotAbout([300, chin], rad(tl), [300, hipY]);
  p.rot = Ah ? [rad(Ah), 300, chin, cpx - 300, cpy - chin] : null;
  hairBack(p, o, H, 300, hc, light, thick, ow, HH);
  const hp = blobPts(300, hc, H);
  p.shadedFill(hp, skin, skinSh(skin), light, H.a, 0.5, 0.8, 1.16);
  p.inkRing(hp, ow, thick);
  if (o.hair) hairFront(p, o, hp, H, 300, hc, HH, u, false);
  if (o.veil) veilOn(p, o, H, 300, hc, HH, u);
  if (o.safa) safaOn(p, o, H, 300, hc, HH, u);
  if (o.headset) { p.arc(300, hc - 2 * u, H.a * 1.03, H.b * 1.03, 180, 360, 5 * u, "#15161c"); for (const s of [-1, 1]) p.ell(300 + s * H.a * 1.0, hc + 4 * u, 8 * u, 15 * u, "#30323c", 2.4 * u); p.stroke([[300 - H.a, hc + 16 * u], [300 - 32 * u, hc + 27 * u]], 2.4 * u, "#15161c"); p.dot(300 - 30 * u, hc + 27 * u, 3.6 * u, "#c9273f"); }
  if (o.cap) { const cr = hc - H.b; p.ell(300 - 6 * u, cr + 0.06 * HH, H.a * 1.14, 0.17 * HH, o.cap, 3.4 * u); p.dot(300 + 22 * u, cr + 0.07 * HH, 6 * u, "#e8c45a"); }
  if (o.bindi) p.dot(300, hc - 0.2 * HH, 3.2 * u, "#d0302c");
  if (opts.blush) for (const d of [-1, 1]) p.ell(300 + d * 27 * u, hc + 12 * u, 11 * u, 6 * u, "rgba(232,70,90,0.5)", 0);
  if (opts.tears) for (const d of [-1, 1]) { const y = hc + 8 * u + opts.tears * 26 * u; p.stroke([[300 + d * 15 * u, hc + 7 * u], [300 + d * 16 * u, y]], 2.2 * u, "#8fd0ff"); p.ell(300 + d * 16 * u, y, 2.8 * u, 4 * u, "#8fd0ff", 0); }
  xFace(p, o, 300, hc, H, HH, u, false);
  if (roll >= 0) { rollEyes(p, 300, hc, u, skin, roll); mouth(p, FACE[expr].mouth, 300, hc + 20 * u, u); }
  else faceFront(p, 300, hc, W, expr, facing, look, lid, false, skin, o.moustache, false);
  if (o.glasses) specs(p, 300 + 7 * u * facing, hc, u, false);
  if (o.hat) fedora(p, o, 300, hc, H, u, false);
  xHead(p, o, 300, hc, H, HH, u, false); xHead2(p, o, 300, hc, H, HH, u, false); xHead3(p, o, 300, hc, H, HH, u, false);
  if (opts.capDown) { const c = opts.capDown === true ? (o.ballCap || o.peakCap || o.flatCap || o.beanie || o.hat || o.bowler || "#2a4a8a") : opts.capDown; // VO24 GAG: cap pulled down over the eyes
    p.poly([[300 - 50 * u, hc - 36 * u], [300 + 50 * u, hc - 36 * u], [300 + 55 * u, hc + 8 * u], [300 - 55 * u, hc + 8 * u]], c, 3 * u);
    p.ell(300, hc + 8 * u, 60 * u, 7 * u, shade(c, 0.8), 3 * u);
    if (opts.peek) { const sx = 300 + (opts.peek === "L" ? -16 : 16) * u; p.ell(sx, hc + 6 * u, 10 * u, 9 * u, skin, 0, 0, 180); p.ell(sx, hc + 9 * u, 6 * u, 6.5 * u, WHITE, 2.4 * u); p.dot(sx + 1.5 * u, hc + 10 * u, 3 * u); } }
  if (opts.dirty) for (let i = 0; i < 28; i++) { const a = i * 2.4, r = (0.25 + ((i * 37) % 10) / 13) * H.a * 0.85; p.dot(300 + Math.cos(a) * r, hc + Math.sin(a) * r, (1.6 + (i % 3)) * u, i % 4 ? "#8a6a44" : "#6a4a2a"); }
  { const nearFace = (a) => a.front !== false && a.pts[2][1] < chin + 14 * u && Math.abs(a.pts[2][0] - 300) < 1.7 * H.a;
    const OH = opts.overHead === "both" ? ["L", "R"] : opts.overHead ? [opts.overHead] : opts.noAutoOver ? [] : [nearFace(aL) ? "L" : null, nearFace(aR) ? "R" : null].filter(Boolean);
    for (const side of OH) { p.rot = tl ? [rad(tl), 300, hipY] : null; const a = side === "L" ? aL : aR; drawArm(p, a, armCol, skin, u); const pk = side === "L" ? opts.propL : opts.propR; if (pk) { drawProp(p, pk, a.pts[2][0], a.pts[2][1], u); } p.dot(a.pts[2][0], a.pts[2][1], 5.2 * u + 2, INK); p.dot(a.pts[2][0], a.pts[2][1], 5.2 * u, skin); } }
  if (drip) for (const [dx, dy] of [[-44, -16], [46, 4], [-36, 34]]) p.ell(300 + dx * u, hc + dy * u, 3.6 * u, 5.6 * u, "#8fc8ff", 1.8 * u);
  // props in front of the body
  p.rot = tl ? [rad(tl), 300, hipY] : null;
  if (paper >= 0) {
    newspaper(p, tcx, paperY, 62 * u, 40 * u, u);
    for (const d of opts.rubOff ? [-1] : [-1, 1]) { const h = [tcx + d * 58 * u, paperY + 8 * u]; p.dot(h[0], h[1], 5.2 * u + 2, INK); p.dot(h[0], h[1], 5.2 * u, skin); }
    if (opts.rubOff) drawArm(p, aR, armCol, skin, u);
  }
  if (letter) { foldedLetter(p, letter[0], letter[1], u, letter[2] ?? 1); p.dot(letter[0], letter[1], 5.2 * u + 2, INK); p.dot(letter[0], letter[1], 5.2 * u, skin); }
  if (umbrella) {
    const h = aR.pts[2], top = [h[0] + umbrella * 0, hc - 1.15 * HH];
    p.rot = null;
    p.stroke([h, top], 3.2 * u, "#2a2230");
    const r = 120 * u, ry = 58 * u, cy = top[1] + 6 * u, n = 6, pts = [];
    for (let i = 0; i <= 24; i++) { const a = Math.PI + (i / 24) * Math.PI; pts.push([top[0] + r * Math.cos(a), cy + ry * Math.sin(a)]); }
    for (let i = n; i > 0; i--) { const x0 = top[0] + r - ((n - i) * 2 * r) / n; const x1 = x0 - (2 * r) / n; for (let j = 1; j <= 6; j++) { const t = j / 6, xx = x0 + (x1 - x0) * t; pts.push([xx, cy - 12 * u * Math.sin(t * Math.PI)]); } }
    p.poly(pts, "#f0b53a", 3.6 * u);
    for (const d of [-0.6, -0.2, 0.2, 0.6]) p.stroke([[top[0], cy - ry], [top[0] + r * d, cy - 8 * u]], 1.8 * u, "#b57f1d");
    p.dot(h[0], h[1], 5.2 * u + 2, INK); p.dot(h[0], h[1], 5.2 * u, skin);
  }
  p.rot = null;
};

// ---------------- side view (facing screen-right) ----------------
export const personSide = (p, o, opts) => {
  const { phase = 0, expr = "neutral", mode = "walk", blink = 0, stride = 1, light = DEF_LIGHT, seed = 1, lean0 = 0, armN = null, armF = null, keys = false } = opts;
  const Bd = BUILD[o.build ?? "adult"], skin = o.skin, lid = lidOf(blink);
  const H = { ...headBlob(seed, Bd.a, 1), asym: 0.12, rot: rad(3 + 3 * (rnd(seed, 7) - 0.5)) };
  const W = 2 * H.a, HH = 2 * H.b, u = W / 100, sole = 975, ankY = sole - 4 * u, thick = thickAngle(light), ow = 5 * u;
  const legLen = (Bd.legs + 0.12) * HH - 4 * u, l1 = legLen / 2, l2 = legLen / 2;
  const legs = [];
  let hipY = ankY - legLen * 0.995, lean = lean0, nearFwd = 0;
  if (mode === "walk") {
    const SS = 300 * stride * 0.85, liftH = 24;
    const st = (ph) => {
      const c = (((phase + ph) % 1) + 1) % 1;
      if (c < 0.5) { const s = c / 0.5; return { x: SS / 2 - SS * s, h: 0, stance: true, s }; }
      const s = (c - 0.5) / 0.5;
      return { x: -SS / 2 + SS * s - (SS / Math.PI) * Math.sin(2 * Math.PI * s), h: liftH * Math.sin(Math.PI * s), stance: false, s };
    };
    const nL = st(0), fL = st(0.5), stance = nL.stance ? nL : fL;
    const Leff = legLen * (1 - 0.03 * Math.sin(Math.PI * stance.s));
    hipY = ankY - Math.sqrt(Math.max(1, Leff * Leff - stance.x * stance.x));
    for (const [L, near] of [[fL, false], [nL, true]]) legs.push({ ank: [300 + L.x, ankY - L.h], pitch: L.stance ? 0 : rad(30 * Math.sin(Math.PI * L.s) * (1 - 1.6 * L.s)), near });
    lean += 3 + 2 * Math.cos(4 * Math.PI * phase);
    nearFwd = nL.x / (SS / 2);
  } else { const kn = opts.kneel || 0; hipY = lerp2([0, hipY], [0, sole - 215], kn)[1]; legs.push({ ank: [300 - 6 * u - 62 * u * kn, ankY], pitch: 0, near: false }, { ank: [300 + 6 * u - 42 * u * kn, ankY], pitch: 0, near: true }); }
  const torsoBot = hipY + 0.12 * HH, chin = torsoBot - Bd.torso * HH, hc = chin - H.b, hip = [300, hipY];
  p.rot = null;
  const shoe = o.shoe || INK;
  const knees = legs.map((L) => ik(hip, L.ank, l1, l2));
  const footS = (L, near) => {
    const c = Math.cos(L.pitch), s = Math.sin(L.pitch), a = [L.ank[0] - 3 * u * c, L.ank[1] - 3 * u * s], b = [L.ank[0] + 13 * u * c, L.ank[1] + 13 * u * s + 0.5 * u];
    p.stroke([a, b], 7.5 * u + 3, INK); p.stroke([a, b], 7.5 * u, near ? shoe : mix(shoe, INK, 0.3)); if (near && o.oldShoes) worn(p, b[0] - 4 * u, b[1], u, 0.8, o.oldShoes);
  };
  legs.forEach((L, i) => {
    const kn = knees[i], col = L.near ? (o.pants || mix(skin, INK, 0.08)) : mix(o.pants || skin, INK, 0.28), w = o.pants ? 12 * u : 6 * u;
    p.stroke([hip, kn, L.ank], w + 4, INK); p.stroke([hip, kn, L.ank], w, col);
    footS(L, L.near);
  });
  if (o.skirt) {
    const hem = hipY + 0.62 * (sole - hipY), sw = nearFwd * 8 * u;
    const pts = [[300 - 26 * u, hipY - 0.1 * HH], [300 + 26 * u, hipY - 0.1 * HH], [300 + 38 * u + sw, hem], [300 - 38 * u - sw, hem]];
    p.gradFill(pts, o.skirt, clothSh(o.skirt), light);
    p.poly(pts, null, ow * 0.85);
  }
  p.rot = lean ? [rad(lean), 300, hipY] : null;
  const T = { a: 0.31 * W, b: 0.5 * (torsoBot - (chin - 0.25 * HH)), nTop: 2.2, nBot: 2.5, egg: 0.1, asym: 0.06, rot: 0, noise: 0.006, seed: seed + 7 };
  const tcx = 300 + 2 * u, tcy = torsoBot - T.b, tp = blobPts(tcx, tcy, T);
  const armCol = mix(o.top, INK, 0.2), farCol = mix(o.top, INK, 0.45), Sh = [tcx + 0.05 * T.a, chin + 0.14 * HH], aLen = 0.95 * HH;
  const swing = (ang) => { const e = [Sh[0] + Math.sin(ang) * aLen * 0.5, Sh[1] + Math.cos(ang) * aLen * 0.5], a2 = ang + rad(16) * Math.sign(ang || 1); return [Sh, e, [e[0] + Math.sin(a2) * aLen * 0.5, e[1] + Math.cos(a2) * aLen * 0.5]]; };
  const tgt = (t0) => { const t = lean ? rotAbout(t0, rad(-lean), hip) : t0, m = lerp2(Sh, t, 0.5); return [Sh, [m[0] - 6 * u, m[1] + 18 * u], t]; };
  const far = armF ? tgt(armF) : swing(rad(24) * nearFwd), near = armN ? tgt(armN) : swing(rad(-24) * nearFwd);
  const armLine = (a, col, sk) => { const c = curve(a[0], a[1], a[2]); p.stroke(c, 6.2 * u + 4, INK); p.stroke(c, 6.2 * u, col); p.dot(a[2][0], a[2][1], 5.2 * u + 2, INK); p.dot(a[2][0], a[2][1], 5.2 * u, sk); };
  armLine(far, farCol, mix(skin, INK, 0.2));
  p.gradFill(tp, o.top, clothSh(o.top), light);
  p.clip(tp, () => { xTorso(p, o, tcx, chin, torsoBot, u, T, true); xTorso2(p, o, tcx, chin, torsoBot, u, T, true); });
  p.inkRing(tp, ow, thick);
  armLine(near, armCol, skin);
  if (keys) keyRing(p, near[2][0], near[2][1], u);
  if (opts.propN) { drawProp(p, opts.propN, near[2][0], near[2][1], u); p.dot(near[2][0], near[2][1], 5.2 * u + 2, INK); p.dot(near[2][0], near[2][1], 5.2 * u, skin); }
  const hx = 300 + 4 * u;
  hairBack(p, o, H, hx - 10 * u, hc, light, thick, ow, HH);
  const hp = blobPts(hx, hc, H);
  p.shadedFill(hp, skin, skinSh(skin), light, H.a, 0.5, 0.8, 1.16);
  p.inkRing(hp, ow, thick);
  if (o.hair) hairFront(p, o, hp, H, hx, hc, HH, u, true);
  if (o.veil) veilOn(p, o, H, hx - 6 * u, hc, HH, u);
  if (o.safa) safaOn(p, o, H, hx, hc, HH, u);
  if (o.cap) { const cr = hc - H.b; p.ell(hx - 4 * u, cr + 0.06 * HH, H.a * 1.14, 0.17 * HH, o.cap, 3.4 * u); }
  if (o.bindi) p.dot(hx + 33 * u, hc - 0.2 * HH, 2.6 * u, "#d0302c");
  xFace(p, o, hx, hc, H, HH, u, true);
  faceSide(p, hx, hc, W, expr, lid, false, skin, o.moustache, false);
  if (o.glasses) specs(p, hx, hc, u, true);
  if (o.hat) fedora(p, o, hx, hc, H, u, true);
  xHead(p, o, hx, hc, H, HH, u, true); xHead2(p, o, hx, hc, H, HH, u, true); xHead3(p, o, hx, hc, H, HH, u, true);
  p.rot = null;
};

// ---------------- props drawn as cards ----------------
/** dog sitting, facing the viewer's left a little: 600 x 1000 design, soles at 975 */
export const dogFront = (p, o = {}) => {
  const { tilt = 0, tail = 0, blink = 0, ears = 0 } = o, u = 2.36, col = "#d79a55", dark = "#a76d35", cx = 300, y0 = 975;
  // tail
  const tx = cx + 58 * u, ty = y0 - 14 * u, ta = -1.1 + tail * 0.5;
  p.line([[tx - 18 * u, ty], [tx, ty - 4 * u], [tx + Math.cos(ta) * 22 * u, ty - 4 * u + Math.sin(ta) * 22 * u]], dark, 7 * u, false);
  const body = blobPts(cx, y0 - 44 * u, { a: 40 * u, b: 44 * u, nTop: 2.1, nBot: 2.8, egg: 0.28, asym: 0, rot: 0, noise: 0.005, seed: 4 });
  p.gradFill(body, col, shade(col, 0.72), rad(-120)); p.inkRing(body, 5 * u * 0.8, thickAngle(rad(-120)));
  for (const d of [-1, 1]) { p.stroke([[cx + d * 18 * u, y0 - 30 * u], [cx + d * 18 * u, y0 - 4 * u]], 12 * u + 4, INK); p.stroke([[cx + d * 18 * u, y0 - 30 * u], [cx + d * 18 * u, y0 - 4 * u]], 12 * u, shade(col, 1.07)); p.ell(cx + d * 19 * u, y0 - 3 * u, 11 * u, 6 * u, "#f2e4cf", 2.2 * u); }
  // head with tilt
  const hc = y0 - 112 * u, hy = hc + 34 * u;
  p.rot = tilt ? [rad(tilt), cx, hy] : null;
  for (const d of [-1, 1]) { const ax = cx + d * 34 * u, r = rad(d * (18 + ears)); p.ell(ax + d * 10 * u, hc + 4 * u, 13 * u, 28 * u, dark, 2.8 * u, 0, 360, r); }
  const head = blobPts(cx, hc, { a: 42 * u, b: 38 * u, nTop: 2.1, nBot: 2.3, egg: -0.05, asym: 0, rot: 0, noise: 0.005, seed: 7 });
  p.shadedFill(head, shade(col, 1.08), col, rad(-120), 42 * u); p.inkRing(head, 4 * u, thickAngle(rad(-120)));
  p.ell(cx, hc + 16 * u, 22 * u, 18 * u, "#f6e7d0", 0);
  p.ell(cx, hc + 7 * u, 8 * u, 6 * u, INK, 0);
  p.arc(cx, hc + 19 * u, 9 * u, 6 * u, 20, 160, 2.6 * u);
  for (const d of [-1, 1]) { if (blink > 0.5) p.stroke([[cx + d * 23 * u, hc - 8 * u], [cx + d * 11 * u, hc - 8 * u]], 3 * u); else p.ell(cx + d * 17 * u, hc - 8 * u, 5 * u, 6.5 * u, INK, 0); p.arc(cx + d * 17 * u, hc - 22 * u, 7 * u, 3 * u, 200, 340, 2.6 * u); }
  p.rot = null;
  // collar + big tag
  p.band([[cx - 29 * u, hy + 12 * u], [cx, hy + 18 * u], [cx + 29 * u, hy + 12 * u]], "#d0363f", 7 * u, 1.2 * u);
  p.ell(cx, hy + 39 * u, 25 * u, 18 * u, "#f0c64e", 2.6 * u);
  const g = p.g; g.save(); g.font = `800 ${13 * u}px Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = INK; g.fillText("DAISY", cx, hy + 40 * u); g.restore();
};
/** coat on a peg: the pocket is at design (250, 640) */
export const coatProp = (p, o = {}) => {
  const { letter = true, swing = 0 } = o, u = 2.36, col = "#6d5a48";
  p.rot = swing ? [rad(swing), 300, 300] : null;
  const pts = [[300 - 50 * u, 345], [300 - 14 * u, 300], [300 + 14 * u, 300], [300 + 50 * u, 345], [300 + 66 * u, 780], [300 - 66 * u, 780]];
  p.gradFill(pts, col, shade(col, 0.68), rad(-120)); p.poly(pts, null, 4.4 * u);
  for (const d of [-1, 1]) { const s = [[300 + d * 50 * u, 345], [300 + d * 76 * u, 480], [300 + d * 73 * u, 660], [300 + d * 58 * u, 660], [300 + d * 54 * u, 500]]; p.poly(s, shade(col, 0.82), 3.6 * u); }
  p.poly([[300 - 14 * u, 300], [300 + 14 * u, 300], [300 + 3 * u, 430], [300 - 3 * u, 430]], "#efe6d2", 2 * u);
  p.stroke([[300, 430], [300, 780]], 2 * u, shade(col, 0.6));
  if (letter) foldedLetter(p, 250, 628, u, 1);
  p.poly([[250 - 30 * u, 630], [250 + 30 * u, 630], [250 + 28 * u, 690], [250 - 28 * u, 690]], shade(col, 0.88), 2.8 * u);
  p.rot = null;
};

// ---------------- fx ----------------
export const fxGlow = (p) => {
  const g = p.g, gr = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  gr.addColorStop(0, "rgba(255,240,190,1)"); gr.addColorStop(0.12, "rgba(255,216,140,0.55)"); gr.addColorStop(0.42, "rgba(255,180,90,0.12)"); gr.addColorStop(1, "rgba(255,160,60,0)");
  g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
};
export const fxSmoke = (p, t) => {
  for (let i = 0; i < 5; i++) {
    const s = ((t + i / 5) % 1), y = 560 - s * 520, x = 150 + Math.sin(s * 5 + i) * 30 * s, r = 16 + 40 * s;
    p.ell(x, y, r, r * 0.85, `rgba(232,228,236,${(0.75 * (1 - s)).toFixed(3)})`, 0);
  }
};
export const fxRain = (p, t, seed = 1) => {
  const g = p.g; g.strokeStyle = "rgba(190,215,255,0.62)"; g.lineCap = "round";
  for (let i = 0; i < 90; i++) {
    const x = rnd(seed, i) * 512, sp = 0.6 + 0.8 * rnd(seed, i + 100), y = ((rnd(seed, i + 200) + t * sp) % 1) * 1024, l = 34 + 40 * rnd(seed, i + 300);
    g.lineWidth = 1.6 + 2 * rnd(seed, i + 400);
    g.beginPath(); g.moveTo(x, y); g.lineTo(x - l * 0.12, y + l); g.stroke();
  }
};
export const fxFlame = (p, k = 1, t = 0) => {
  const cx = 64 + 6 * Math.sin(t * 9) * k, top = 240 - 210 * k;
  const pts = [[64 - 30 * k, 210], [cx - 22 * k, 150], [cx, top], [cx + 22 * k, 150], [64 + 30 * k, 210], [64, 244]];
  p.poly(pts, "#ffb534", 4);
  p.poly([[64 - 13 * k, 214], [cx - 8 * k, 180], [cx, 240 - 130 * k], [cx + 8 * k, 180], [64 + 13 * k, 214], [64, 238]], "#fff0b0", 0);
};
export const fxBubble = (p, text) => {
  const g = p.g, W = 720, H = 420;
  const pts = [];
  for (let i = 0; i < 64; i++) { const a = (i / 64) * Math.PI * 2; pts.push([W / 2 + 320 * Math.cos(a), 170 + 145 * Math.sin(a)]); }
  p.poly([[250, 280], [360, 300], [190, 405]], "#fffdf6", 8);
  p.poly(pts, "#fffdf6", 8);
  g.fillStyle = "#fffdf6"; g.beginPath(); g.moveTo(255, 278); g.lineTo(350, 296); g.lineTo(215, 372); g.closePath(); g.fill();
  g.font = `800 ${text.length > 11 ? 58 : 92}px "Kohinoor Devanagari", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = INK; g.fillText(text, W / 2, 172);
};
/** the doctor's letter, readable. 1000 x 1300 canvas. */
export const fxLetter = (p, hl = 1) => {
  const g = p.g;
  p.poly([[20, 20], [980, 20], [980, 1280], [20, 1280]], "#fdf9ec", 8);
  p.stroke([[20, 440], [980, 440]], 3, "#d9d2bb"); p.stroke([[20, 860], [980, 860]], 3, "#d9d2bb");
  g.textBaseline = "alphabetic"; g.textAlign = "left"; g.fillStyle = "#1f3f72"; g.font = "800 62px Georgia, serif"; g.fillText("Eastside Eye Clinic", 70, 112);
  p.stroke([[70, 140], [930, 140]], 6, "#1f3f72");
  g.fillStyle = "#2a2730"; g.font = "46px Georgia, serif";
  const lines = [[230, "Dear Mr. Marlowe,"], [320, "Your exam confirms what we feared."], [400, "We are sorry to tell you:"]];
  for (const [y, t] of lines) g.fillText(t, 70, y);
  const hi = [[520, "Progressive vision loss."], [650, "Do not drive at night."], [780, "Reading will get harder."]];
  g.font = "800 66px Georgia, serif";
  hi.forEach(([y, t], i) => {
    const k = Math.max(0, Math.min(1, hl * 3 - i)), w = g.measureText(t).width;
    g.fillStyle = `rgba(255,214,70,${(0.85 * k).toFixed(3)})`; g.fillRect(58, y - 60, (w + 24) * k, 80);
    g.fillStyle = "#b5202f"; g.fillText(t, 70, y);
  });
  g.fillStyle = "#2a2730"; g.font = "44px Georgia, serif";
  g.fillText("Please bring someone with you", 70, 950); g.fillText("to your next appointment.", 70, 1012);
  g.fillText("Dr. A. Okafor", 70, 1180);
};
export const fxSign2 = (p) => {
  p.poly([[20, 20], [780, 20], [780, 280], [20, 280]], "#7a2230", 10);
  p.poly([[42, 42], [758, 42], [758, 258], [42, 258]], null, 5);
  const g = p.g; g.fillStyle = "#ffe9b0"; g.font = "800 112px Georgia, serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("ROSA'S", 400, 150);
};
export const fxPuff2 = (p, t) => {
  for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2, r = 30 + 90 * t, s = 34 * (1 - t) + 10; p.ell(150 + Math.cos(a) * r, 150 + Math.sin(a) * r * 0.7, s, s, "rgba(236,240,248,0.82)", 0); }
};
export const fxSpray = (p, t, seed = 3) => {
  for (let i = 0; i < 26; i++) {
    const a = rad(-175 + 170 * rnd(seed, i)), v = 150 + 300 * rnd(seed, i + 20), x = 250 + Math.cos(a) * v * t, y = 340 + Math.sin(a) * v * t + 330 * t * t, s = 8 + 11 * rnd(seed, i + 40);
    p.ell(x, y, s * 0.8, s, "#9ccdf7", 3);
  }
};
export const fxHeart = (p, k = 1) => {
  const pts = []; for (let i = 0; i < 40; i++) { const a = (i / 40) * Math.PI * 2, x = 16 * Math.sin(a) ** 3, y = -(13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a)); pts.push([128 + x * 6.4 * k, 128 + y * 6.4 * k]); }
  p.poly(pts, "#ef4e6f", 7);
};


// ---------------- wedding + money props ----------------
const worn = (p, x, y, u, k, level) => {
  p.stroke([[x - 7 * u * k, y - 2 * u], [x + 7 * u * k, y + 1 * u]], 1.4 * u, "#8c8478");
  p.poly([[x + 2 * u * k, y - 3 * u], [x + 8 * u * k, y - 2.4 * u], [x + 7.5 * u * k, y + 2.4 * u], [x + 2 * u * k, y + 2 * u]], "#6d5a48", 1 * u);
  if (level > 1) { for (const d of [-5, -2, 1]) p.stroke([[x + d * u * k, y - 3.5 * u], [x + d * u * k, y + 1.5 * u]], 0.9 * u, "#c9c0ac"); p.stroke([[x - 11 * u * k, y + 4 * u], [x + 11 * u * k, y + 4.6 * u]], 1.2 * u, "#8c8478"); }
};
const veilOn = (p, o, H, cx, hc, HH, u) => {
  const a = [], crown = hc - H.b;
  for (let i = 0; i <= 20; i++) { const t = Math.PI + (i / 20) * Math.PI; a.push([cx + Math.cos(t) * H.a * 1.14, crown + 0.2 * HH + Math.sin(t) * 0.25 * HH]); }
  a.push([cx + H.a * 1.14, hc + 0.05 * HH], [cx + H.a * 0.92, crown + 0.2 * HH], [cx - H.a * 0.92, crown + 0.2 * HH], [cx - H.a * 1.14, hc + 0.05 * HH]);
  p.poly(a, o.veil, 3.6 * u);
  p.arc(cx, crown + 0.2 * HH, H.a * 0.94, 2 * u, 180, 360, 4.4 * u, o.border);
};
const safaOn = (p, o, H, cx, hc, HH, u) => {
  const y = hc - H.b * 0.42;
  p.poly([[cx - 56 * u, y], [cx - 50 * u, y - 44 * u], [cx, y - 56 * u], [cx + 50 * u, y - 44 * u], [cx + 56 * u, y]], o.safa, 3.4 * u);
  for (const d of [-13, -28]) p.arc(cx, y + d * u + 12 * u, 50 * u, 12 * u, 195, 345, 2.4 * u, "#f1c94a");
  p.poly([[cx + 10 * u, y - 50 * u], [cx + 24 * u, y - 86 * u], [cx + 34 * u, y - 46 * u]], "#f1c94a", 2.6 * u);
};
const drawEnv = (p, x, y, s, u, col = "#e9dcb4") => {
  const w = 32 * s * u, h = 21 * s * u;
  p.poly([[x - w, y - h], [x + w, y - h], [x + w, y + h], [x - w, y + h]], col, 2.8 * u);
  p.stroke([[x - w, y - h], [x, y + 1 * s * u], [x + w, y - h]], 1.8 * u, shade(col, 0.68));
  p.stroke([[x - w, y + h], [x - 3 * s * u, y - 3 * s * u]], 1 * u, shade(col, 0.8)); p.stroke([[x + w, y + h], [x + 3 * s * u, y - 3 * s * u]], 1 * u, shade(col, 0.8));
};
const drawGBox = (p, x, y, s, u) => {
  p.poly([[x - 22 * s * u, y - 14 * s * u], [x + 22 * s * u, y - 14 * s * u], [x + 22 * s * u, y + 14 * s * u], [x - 22 * s * u, y + 14 * s * u]], "#b4202f", 2.8 * u);
  p.poly([[x - 24 * s * u, y - 22 * s * u], [x + 24 * s * u, y - 22 * s * u], [x + 24 * s * u, y - 10 * s * u], [x - 24 * s * u, y - 10 * s * u]], "#f1c94a", 2.8 * u);
};
const drawNeck = (p, x, y, s, u) => {
  const n = [];
  for (let i = 0; i <= 18; i++) { const a = (i / 18) * Math.PI; n.push([x + Math.cos(a) * 34 * s * u, y + 4 * s * u + Math.sin(a) * 40 * s * u]); }
  p.stroke(n, 8 * s * u + 3, "#8a6420"); p.stroke(n, 8 * s * u, "#f6d25a");
  for (let i = 0; i <= 18; i += 3) p.ell(n[i][0], n[i][1], 6.5 * s * u, 6.5 * s * u, i % 2 ? "#f6d25a" : "#e8485f", 1.4 * u);
  p.poly([[x - 11 * s * u, y + 40 * s * u], [x + 11 * s * u, y + 40 * s * u], [x, y + 64 * s * u]], "#f6d25a", 2 * u);
};
const drawCash = (p, x, y, s, u) => {
  for (let i = -3; i <= 3; i++) { const a = rad(i * 11), L = 62 * s * u, W2 = 12 * s * u, c0 = Math.cos(a), s0 = Math.sin(a), T = (dx, dy) => [x + dx * c0 + dy * s0, y + dy * c0 - dx * s0];
    p.poly([T(-W2, 0), T(W2, 0), T(W2, -L), T(-W2, -L)], i % 2 ? "#b7a0d8" : "#a48cc9", 1.8 * u); const m = T(0, -L * 0.62); p.ell(m[0], m[1], 5 * s * u, 5 * s * u, "#ece4f6", 1 * u); }
};
const drawBaby = (p, x, y, u) => {
  p.ell(x, y, 40 * u, 24 * u, "#fbf0dc", 3 * u);
  p.ell(x + 22 * u, y - 5 * u, 16 * u, 15 * u, "#d8a57c", 2.6 * u);
  p.arc(x + 17 * u, y - 7 * u, 3 * u, 2 * u, 20, 160, 1.5 * u); p.arc(x + 28 * u, y - 7 * u, 3 * u, 2 * u, 20, 160, 1.5 * u); p.arc(x + 23 * u, y, 3 * u, 2 * u, 20, 160, 1.3 * u);
  for (const d of [-22, -8]) p.stroke([[x + d * u, y - 18 * u], [x + (d - 6) * u, y + 18 * u]], 1.2 * u, "#c9b89a");
};
const drawBoxC = (p, x, y, u) => {
  p.poly([[x + 4 * u, y - 44 * u], [x + 20 * u, y - 76 * u], [x + 30 * u, y - 44 * u]], "#3f8f5a", 2.2 * u);
  p.poly([[x - 26 * u, y - 44 * u], [x - 8 * u, y - 44 * u], [x - 8 * u, y - 70 * u], [x - 26 * u, y - 70 * u]], "#efe6d2", 2.2 * u);
  p.poly([[x - 48 * u, y - 44 * u], [x + 48 * u, y - 44 * u], [x + 44 * u, y + 8 * u], [x - 44 * u, y + 8 * u]], "#c79a62", 3 * u);
  p.stroke([[x - 48 * u, y - 32 * u], [x + 48 * u, y - 32 * u]], 1.5 * u, "#8c6a3e");
};
const drawProp = (p, k, x, y, u) => {
  if (typeof ZPROP !== "undefined" && ZPROP[k]) return ZPROP[k](p, x, y, u);
  if (XPROP[k]) return XPROP[k](p, x, y, u);
  if (k === "env") drawEnv(p, x, y, 1, u); else if (k === "envBig") drawEnv(p, x, y, 1.5, u); else if (k === "gbox") drawGBox(p, x, y - 18 * u, 0.9, u); else if (k === "neck") drawNeck(p, x, y, 1.45, u);
  else if (k === "sponge") { p.poly([[x - 16 * u, y - 10 * u], [x + 16 * u, y - 12 * u], [x + 17 * u, y + 9 * u], [x - 15 * u, y + 11 * u]], "#f6d23a", 2.4 * u); for (const [dx, dy] of [[-8, -3], [4, 2], [9, -5], [-3, 6]]) p.ell(x + dx * u, y + dy * u, 2 * u, 2 * u, "#d8a82a", 0); } else if (k === "hose") { p.poly([[x - 6 * u, y - 4 * u], [x + 22 * u, y - 7 * u], [x + 23 * u, y + 2 * u], [x - 6 * u, y + 5 * u]], "#3f8f5a", 2.2 * u); p.poly([[x + 22 * u, y - 6 * u], [x + 30 * u, y - 7 * u], [x + 30 * u, y + 1 * u], [x + 22 * u, y + 1 * u]], "#9aa4b0", 2 * u); p.line([[x - 4 * u, y + 4 * u], [x - 14 * u, y + 30 * u], [x - 8 * u, y + 60 * u]], "#3f8f5a", 5 * u); } else if (k === "cash") drawCash(p, x, y, 1, u); else if (k === "notes") drawCash(p, x, y, 0.55, u); else if (k === "baby") drawBaby(p, x, y, u); else if (k === "cbox") drawBoxC(p, x, y, u); else if (k === "phone") drawPhone(p, x, y, u); else if (k === "chai") drawChai(p, x, y, u); else if (k === "paratha") drawParatha(p, x, y, u); else if (k === "diary") drawDiary(p, x, y, u); else if (k === "diaryOpen") drawDiaryOpen(p, x, y, u); else if (k === "toffee") drawToffee(p, x, y, u); else if (k === "coin") drawCoin(p, x, y, u); else if (k === "calc") drawCalc(p, x, y, u); else if (k === "cash") drawCash(p, x, y, 1, u); else if (k === "stick") drawStick(p, x, y, u); else if (k === "bucket") drawBucket(p, x, y, u); else if (k === "crate") drawCrate(p, x, y, u); else if (k === "basket") drawBasket(p, x, y, u); else if (k === "spray") drawSpray(p, x, y, u); else if (k === "note") drawNote(p, x, y, u); else if (k === "phoneMouth") drawPhone(p, x, y - 6 * u, u, true); else if (k === "key") drawKey(p, x, y, u); else if (k === "sweets") drawSweets(p, x, y, u); else if (k === "kalash") drawKalash(p, x, y, u); else if (k === "case") drawCase(p, x, y, u); else if (k === "slip") drawSlip(p, x, y, u); else if (k === "jar") drawJarS(p, x, y, u);
};
const HFONT = '"Kohinoor Devanagari", "Devanagari Sangam MN", "Devanagari MT", sans-serif';
export const fxEnv = (p, s = 1) => drawEnv(p, 256, 180, 3.4, 2.36, "#e6d6a6");
/** envelope opening on 1000 x 1000. k 0 sealed .. 1 flap up, paper out */
export const fxEnvOpen = (p, k = 0) => {
  const x = 500, y = 650, w = 330, h = 215, col = "#e6d6a6", fl = Math.min(1, k * 2.2), pa = Math.max(0, k * 1.8 - 0.8);
  p.poly([[x - w, y - h], [x + w, y - h], [x + w, y + h], [x - w, y + h]], shade(col, 0.82), 8);
  const py = y - 40 - 400 * pa;
  if (pa > 0) { p.poly([[x - 280, py - 150], [x + 280, py - 150], [x + 280, py + 240], [x - 280, py + 240]], "#fbf7ea", 7); for (let i = 0; i < 4; i++) p.stroke([[x - 220, py - 90 + i * 44], [x + (i % 2 ? 150 : 220), py - 90 + i * 44]], 7, "#7c8aa8"); }
  p.poly([[x - w, y - h + 2], [x, y + 50], [x + w, y - h + 2], [x + w, y + h], [x - w, y + h]], col, 8);
  p.stroke([[x - w, y + h], [x - 40, y + 10]], 4, shade(col, 0.76)); p.stroke([[x + w, y + h], [x + 40, y + 10]], 4, shade(col, 0.76));
  p.poly([[x - w, y - h], [x + w, y - h], [x, y - h + (1 - 2 * fl) * 265]], shade(col, fl > 0.5 ? 0.9 : 1.04), 8);
  for (const d of [-1, 1]) { p.ell(x + d * w, y + 90, 42, 58, "#d39c70", 7); }
};
export const fxSpark = (p, t = 0.5) => {
  const r = 128 * Math.sin(t * Math.PI), g = p.g;
  g.fillStyle = "rgba(255,246,190,1)"; g.beginPath(); for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2, R0 = i % 2 ? r * 0.14 : r; const X = 128 + Math.cos(a) * R0, Y = 128 + Math.sin(a) * R0; i ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.closePath(); g.fill();
};
export const fxNeck = (p) => { drawNeck(p, 400, 160, 3.6, 2.36); };
export const fxTextSign = (p, text, s = 0) => {
  const bgs = ["#7a2230", "#1f4f7a", "#2f6a4a"], g = p.g;
  p.poly([[14, 14], [786, 14], [786, 286], [14, 286]], bgs[s] || bgs[0], 10);
  p.poly([[34, 34], [766, 34], [766, 266], [34, 266]], null, 4);
  g.fillStyle = "#ffe9b0"; g.font = `800 ${text.length > 8 ? 92 : 124}px ${HFONT}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, 400, 150);
};
/** shop window with new shoes */
export const fxShoeWin = (p) => {
  p.poly([[10, 10], [790, 10], [790, 590], [10, 590]], "#eaf4f8", 10);
  for (const y of [240, 470]) { p.poly([[10, y], [790, y], [790, y + 22], [10, y + 22]], "#a8784a", 5); for (let i = 0; i < 4; i++) { const x = 110 + i * 195, c = ["#7a3a1f", "#1f1a18", "#a0522d", "#3a2a20"][(i + (y > 300 ? 2 : 0)) % 4]; p.poly([[x - 60, y], [x - 60, y - 44], [x - 24, y - 44], [x + 10, y - 22], [x + 62, y - 14], [x + 62, y]], c, 5); p.stroke([[x - 44, y - 30], [x - 8, y - 18]], 4, "#fff6e0"); p.poly([[x + 16, y - 74], [x + 62, y - 74], [x + 62, y - 44], [x + 16, y - 44]], "#fff", 3); const g = p.g; g.fillStyle = "#b5202f"; g.font = "800 22px Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹399", x + 39, y - 58); } }
  p.g.fillStyle = "rgba(255,255,255,0.3)"; p.g.beginPath(); p.g.moveTo(90, 20); p.g.lineTo(230, 20); p.g.lineTo(60, 580); p.g.lineTo(20, 580); p.g.closePath(); p.g.fill();
};
const MONTHS = ["जनवरी", "फरवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"];
/** wall calendar, month index + red ring k on the 5th. 800 x 1000 */
export const fxCalendar = (p, m = 0, k = 0) => {
  const g = p.g;
  p.poly([[20, 40], [780, 40], [780, 980], [20, 980]], "#fbf8ee", 8);
  p.poly([[20, 40], [780, 40], [780, 230], [20, 230]], "#c9273f", 8);
  g.fillStyle = "#fff"; g.font = `800 96px ${HFONT}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(MONTHS[m % 12], 400, 138);
  g.font = "700 62px Arial"; let n = 1;
  for (let j = 0; j < 5; j++) for (let i = 0; i < 7; i++) { if (n > 31) break; const x = 90 + i * 104, y = 310 + j * 142; g.fillStyle = i === 0 ? "#c9273f" : "#2a2730"; g.fillText(String(n), x, y); n++; }
  if (k > 0) { const pts = [], x = 90 + 4 * 104, y = 310; for (let i = 0; i <= 40 * k; i++) { const a = -2 + (i / 40) * 6.6; pts.push([x + Math.cos(a) * (58 + i * 0.1), y + Math.sin(a) * (54 + i * 0.1)]); } p.stroke(pts, 13, "#d0202c"); }
};
/** the paper inside. 1000 x 1300. hl lights the lines one by one */
export const fxPaper = (p, hl = 1) => {
  const g = p.g;
  p.poly([[20, 20], [980, 20], [980, 1280], [20, 1280]], "#fbf6e2", 8);
  for (const y of [440, 860]) p.stroke([[20, y], [980, y]], 3, "#d9d0b0");
  g.textAlign = "left"; g.textBaseline = "middle"; g.fillStyle = "#1f3f72"; g.font = `800 74px ${HFONT}`; g.fillText("आवर्ती जमा खाता", 70, 110);
  p.stroke([[70, 170], [930, 170]], 6, "#1f3f72");
  g.fillStyle = "#2a2730"; g.font = `600 54px ${HFONT}`; g.fillText("नाम: हमारी बिटिया", 70, 260); g.fillText("खाता खुला: जन्म के दिन", 70, 350);
  const rows = [[520, "हर महीने: ₹500", "#2a2730", 70], [640, "पूरे 25 साल", "#2a2730", 70], [800, "", "#000", 0]];
  rows.slice(0, 2).forEach(([y, t, c, s], i) => { g.font = `800 ${s}px ${HFONT}`; const K = Math.max(0, Math.min(1, hl * 3 - i)), w = g.measureText(t).width; g.fillStyle = `rgba(255,214,70,${(0.8 * K).toFixed(3)})`; g.fillRect(58, y - 50, (w + 24) * K, 100); g.fillStyle = c; g.fillText(t, 70, y); });
  g.fillStyle = "#2a2730"; g.font = `600 56px ${HFONT}`; g.fillText("आज का मूल्य:", 70, 950);
  const K = Math.max(0, Math.min(1, hl * 3 - 2));
  g.font = "800 128px Arial"; const v = "₹9,48,000", w = g.measureText(v).width; g.fillStyle = `rgba(255,214,70,${(0.85 * K).toFixed(3)})`; g.fillRect(58, 1010, (w + 28) * K, 160); g.fillStyle = "#1f7a3f"; g.fillText(v, 70, 1094);
};
/** passbook page with stamps n on 800 x 500 */
export const fxBook = (p, n = 0) => {
  p.poly([[14, 14], [786, 14], [786, 486], [14, 486]], "#f3ecd6", 8); p.stroke([[400, 14], [400, 486]], 5, "#b8ae92");
  for (let i = 0; i < Math.min(n, 12); i++) { const x = 100 + (i % 4) * 190 + (i % 4 > 1 ? 16 : 0), y = 100 + ((i / 4) | 0) * 150; p.ell(x, y, 62, 62, null, 6); p.ell(x, y, 62, 62, "rgba(46,84,170,0.18)", 0); const g = p.g; g.fillStyle = "#2e54aa"; g.font = "800 40px Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹500", x, y); }
};

export const fxGiftBox = (p) => drawGBox(p, 128, 150, 2.2, 2.36);

/** one arm on its own card, so a hand can rest on someone standing in front of the body */
export const armCard = (p, o, opts) => {
  const H = headBlob(3, 118, 0), u = (2 * H.a) / 100, HH = 2 * H.b, chin = 975 - 1.4 * HH - 1.1 * HH, S = [376, chin + 0.12 * HH], h = opts.to, m = lerp2(S, h, 0.5);
  drawArm(p, { pts: [S, [m[0] + 34 * u, m[1] + 10 * u], h] }, mix(o.top, INK, 0.2), o.skin, u);
  p.dot(h[0], h[1], 6.2 * u + 2, INK); p.dot(h[0], h[1], 6.2 * u, o.skin);
};

const drawKey = (p, x, y, u) => { p.arc(x, y - 38 * u, 17 * u, 17 * u, 0, 360, 9 * u, INK); p.arc(x, y - 38 * u, 17 * u, 17 * u, 0, 360, 6 * u, "#f1c94a"); p.band([[x, y - 21 * u], [x, y + 34 * u]], "#f1c94a", 6.5 * u, 1.2 * u); for (const d of [18, 30]) p.band([[x, y + d * u], [x + 15 * u, y + d * u]], "#f1c94a", 5 * u, 1 * u); };
const drawSweets = (p, x, y, u) => { p.poly([[x - 30 * u, y - 24 * u], [x + 30 * u, y - 24 * u], [x + 30 * u, y + 6 * u], [x - 30 * u, y + 6 * u]], "#e8566e", 2.8 * u); p.band([[x, y - 24 * u], [x, y + 6 * u]], "#f1c94a", 4 * u, 0.6 * u); };
const drawKalash = (p, x, y, u) => { p.ell(x, y - 26 * u, 22 * u, 22 * u, "#d8a33c", 2.8 * u); p.ell(x, y - 50 * u, 12 * u, 5 * u, "#b8862a", 2 * u); for (const d of [-9, 0, 9]) p.ell(x + d * u, y - 58 * u, 6 * u, 10 * u, "#4f9a4a", 1.6 * u); p.ell(x, y - 67 * u, 9 * u, 9 * u, "#a8733a", 2 * u); };
const drawCase = (p, x, y, u) => { p.arc(x, y + 6 * u, 9 * u, 8 * u, 180, 360, 3 * u, "#3a2a20"); p.poly([[x - 32 * u, y + 7 * u], [x + 32 * u, y + 7 * u], [x + 32 * u, y + 52 * u], [x - 32 * u, y + 52 * u]], "#8c5a34", 3 * u); for (const d of [-20, 20]) p.stroke([[x + d * u, y + 7 * u], [x + d * u, y + 52 * u]], 2.4 * u, "#5e3a20"); };
const drawSlip = (p, x, y, u) => { p.poly([[x - 16 * u, y - 24 * u], [x + 16 * u, y - 24 * u], [x + 16 * u, y + 8 * u], [x - 16 * u, y + 8 * u]], "#f4b8c4", 2.4 * u); for (const d of [-16, -9, -2]) p.stroke([[x - 10 * u, y + d * u], [x + 10 * u, y + d * u]], 1.2 * u, "#a0303f"); };
const jarShape = (p, x, y, w, h, u, k) => {
  const g = p.g, b = y + h / 2, t = y - h / 2;
  if (k > 0) { const top = b - (h - 12 * u) * k; for (let j = 0, r = b - 4 * u; r > top; r -= 8 * u, j++) for (let i = -3; i <= 3; i++) p.ell(x + i * (w / 3.8) + (j % 2 ? 3 * u : 0), r, 8 * u, 4.4 * u, j % 2 ? "#f1c94a" : "#d8a33c", 1.2 * u); }
  g.fillStyle = "rgba(190,225,240,0.28)"; g.fillRect(x - w, t, 2 * w, h);
  p.poly([[x - w, t], [x + w, t], [x + w, b], [x - w, b]], null, 3 * u);
  p.poly([[x - w * 0.8, t - 11 * u], [x + w * 0.8, t - 11 * u], [x + w * 0.8, t], [x - w * 0.8, t]], "#8c6a44", 2.4 * u);
};
const drawJarS = (p, x, y, u) => jarShape(p, x, y - 22 * u, 26 * u, 56 * u, u, 0.9);
/** coin jar: 400 x 500, k = how full */
export const fxJar = (p, k = 0) => jarShape(p, 200, 270, 150, 400, 2.36, k);
/** stack of notes: 400 x 800, k = height 0..1, bottom-centred */
export const fxStack = (p, k = 1, col = "#b7a0d8") => {
  const b = 780, h = 700 * k, n = Math.max(1, Math.round(h / 42));
  for (let i = 0; i < n; i++) { const y = b - i * 42 - 42, dx = ((i * 37) % 13) - 6; p.poly([[50 + dx, y], [350 + dx, y], [350 + dx, y + 42], [50 + dx, y + 42]], i % 2 ? col : shade(col, 0.88), 4); p.ell(200 + dx, y + 21, 24, 13, "#ece4f6", 3); }
  if (n > 0) { const y = b - n * 42, g = p.g; g.fillStyle = "#f1c94a"; g.fillRect(150, y, 100, n * 42); g.strokeStyle = "#241726"; g.lineWidth = 3; g.strokeRect(150, y, 100, n * 42); }
};
export const fxBill = (p) => {
  const g = p.g; p.poly([[10, 10], [246, 10], [246, 310], [10, 310]], "#fbf6e2", 6);
  p.poly([[10, 10], [246, 10], [246, 84], [10, 84]], "#c9273f", 6); g.fillStyle = "#fff"; g.font = "800 58px Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("EMI", 128, 50);
  for (const y of [120, 152, 184]) p.stroke([[38, y], [218, y]], 7, "#b8ae92");
  g.fillStyle = "#c9273f"; g.font = "800 46px Arial"; g.fillText("₹₹₹", 128, 252);
};
/** long loan scroll, unrolling. 300 x 1000, k 0..1 */
export const fxScroll = (p, k = 1) => {
  const g = p.g, L = 120 + 840 * k;
  p.poly([[30, 20], [270, 20], [270, L], [30, L]], "#fbf6e2", 6);
  g.fillStyle = "#1f3f72"; g.font = `800 42px "Kohinoor Devanagari", sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("लोन: 20 साल", 150, 62);
  for (let y = 110; y < L - 20; y += 34) p.stroke([[58, y], [y % 3 ? 240 : 190, y]], 6, "#a8a18c");
  p.ell(150, L + 2, 124, 20, "#efe8d2", 5);
};
/** a huge house jammed into a shirt pocket. 800 x 1000 */
export const fxPocket = (p) => {
  const g = p.g, col = "#1f3f7a";
  g.fillStyle = col; g.fillRect(0, 0, 800, 1000);
  for (let x = 0; x < 800; x += 26) { g.fillStyle = "rgba(0,0,0,0.05)"; g.fillRect(x, 0, 7, 1000); }
  // house
  p.poly([[110, 620], [110, 300], [690, 300], [690, 620]], "#f6f1e4", 7);
  p.poly([[66, 310], [400, 110], [734, 310]], "#c9502f", 7);
  for (const [x, y] of [[190, 370], [400, 370], [610, 370]]) { p.poly([[x - 50, y - 44], [x + 50, y - 44], [x + 50, y + 44], [x - 50, y + 44]], "#8fc3e0", 6); p.stroke([[x, y - 44], [x, y + 44]], 4); }
  p.poly([[340, 620], [460, 620], [460, 470], [340, 470]], "#7a2f2f", 6);
  // pocket straining around it
  p.poly([[70, 560], [730, 560], [690, 960], [400, 995], [110, 960]], "#4a80d8", 9);
  p.stroke([[70, 590], [730, 590]], 5, "#d8d2c4");
  for (let i = 0; i < 8; i++) { p.stroke([[100 + i * 3, 610 + i * 44], [120 + i * 3, 616 + i * 44]], 6, "#efe6d2"); p.stroke([[700 - i * 3, 610 + i * 44], [680 - i * 3, 616 + i * 44]], 6, "#efe6d2"); }
  for (const [x, y, a] of [[730, 560, 0.5], [70, 560, 2.6], [742, 610, 0.1], [58, 610, 3]]) { const X = x + Math.cos(a) * 36, Y = y + Math.sin(a) * 36; p.stroke([[x, y], [X, Y]], 7, "#efe6d2"); }
  for (const [x, y] of [[752, 520], [48, 520]]) { p.stroke([[x - 14, y], [x + 14, y + 6]], 7, "#241726"); p.stroke([[x, y - 14], [x + 6, y + 14]], 7, "#241726"); }
};
export const fxQMark = (p) => {
  const g = p.g; g.font = "900 420px Georgia, serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 26; g.strokeStyle = "#241726"; g.lineJoin = "round"; g.strokeText("?", 200, 220); g.fillStyle = "#f6c23e"; g.fillText("?", 200, 220);
};

const drawPhone = (p, x, y, u, flat = false) => { const w = 12 * u, h = 23 * u; p.poly([[x - w, y - h], [x + w, y - h], [x + w, y + h], [x - w, y + h]], "#23262f", 2.4 * u); p.poly([[x - w + 2 * u, y - h + 3 * u], [x + w - 2 * u, y - h + 3 * u], [x + w - 2 * u, y + h - 3 * u], [x - w + 2 * u, y + h - 3 * u]], flat ? "#6fd08a" : "#8fd0ff", 0); };
const drawNote = (p, x, y, u) => { p.poly([[x - 34 * u, y - 24 * u], [x + 34 * u, y - 24 * u], [x + 34 * u, y + 24 * u], [x - 34 * u, y + 24 * u]], "#d8342f", 2.8 * u); p.poly([[x - 28 * u, y - 19 * u], [x + 28 * u, y - 19 * u], [x + 28 * u, y + 19 * u], [x - 28 * u, y + 19 * u]], "#fbf6e2", 1.4 * u); for (const d of [-10, -2, 6, 14]) p.stroke([[x - 22 * u, y + d * u], [x + 22 * u, y + d * u]], 1.2 * u, "#7c8aa8"); };
const HF = '"Kohinoor Devanagari", "Devanagari Sangam MN", sans-serif';
const rr = (g, x, y, w, h, r, col, ln, lw = 0) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (col) { g.fillStyle = col; g.fill(); } if (ln) { g.strokeStyle = ln; g.lineWidth = lw; g.stroke(); } };
const txt = (g, t, x, y, sz, col, al = "center", wt = 700) => { g.font = `${wt} ${sz}px ${HF}`; g.fillStyle = col; g.textAlign = al; g.textBaseline = "middle"; g.fillText(t, x, y); };
/** phone screen, 600 x 1200. mode 0 call, 1 link, 2 ended, 3 group chat, 4 voice note */
export const fxPhoneScr = (p, mode = 0, t = 0, k = 0) => {
  const g = p.g, W = 600, H = 1200, X = 26, Y = 26, SW = W - 52, SH = H - 52;
  rr(g, 6, 6, W - 12, H - 12, 66, "#17181f", "#241726", 10);
  g.save(); g.beginPath(); g.roundRect(X, Y, SW, SH, 46); g.clip();
  if (mode === 0 || mode === 2) {
    g.fillStyle = mode === 2 ? "#3a1f28" : "#16324a"; g.fillRect(X, Y, SW, SH);
    g.beginPath(); g.arc(300, 300, 96, 0, 7); g.fillStyle = "#8c9aa8"; g.fill(); g.beginPath(); g.arc(300, 276, 36, 0, 7); g.fillStyle = "#e6ebf0"; g.fill(); g.beginPath(); g.ellipse(300, 352, 58, 40, 0, Math.PI, 0); g.fill();
    txt(g, mode === 2 ? "कॉल समाप्त" : "अनजान नंबर", 300, 470, 58, "#fff");
    const s = Math.round(t), mm = String(Math.floor(s / 60)).padStart(2, "0"), ss = String(s % 60).padStart(2, "0");
    g.font = "800 100px Arial"; g.fillStyle = mode === 2 ? "#ff8a8a" : "#7fe89a"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(`${mm}:${ss}`, 300, 610);
    if (mode === 0) { g.beginPath(); g.arc(300, 980, 84, 0, 7); g.fillStyle = "#e0343f"; g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 22; g.lineCap = "round"; g.beginPath(); g.arc(300, 1010, 58, Math.PI * 1.15, Math.PI * 1.85); g.stroke(); }
  } else if (mode === 1) {
    g.fillStyle = "#16324a"; g.fillRect(X, Y, SW, SH);
    txt(g, "अनजान नंबर", 300, 130, 46, "#fff");
    rr(g, 58, 230, 490, 360, 34, "#f6f4ec", "#241726", 4);
    txt(g, "आंटी, बस इस", 300, 300, 50, "#241726"); txt(g, "लिंक पे क्लिक", 300, 372, 50, "#241726"); txt(g, "कर दो", 300, 444, 50, "#241726");
    g.font = "700 34px Arial"; g.fillStyle = "#1f62d0"; g.fillText("free-inaam.xyz/otp", 300, 530); g.fillRect(138, 552, 324, 4);
    g.beginPath(); g.arc(300, 980, 84, 0, 7); g.fillStyle = "#e0343f"; g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 22; g.lineCap = "round"; g.beginPath(); g.arc(300, 1010, 58, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
  } else {
    g.fillStyle = "#e9e2d6"; g.fillRect(X, Y, SW, SH);
    g.fillStyle = "#1f8a62"; g.fillRect(X, Y, SW, 190);
    g.beginPath(); g.arc(106, 118, 48, 0, 7); g.fillStyle = "#fff1c8"; g.fill(); txt(g, "स", 106, 118, 54, "#1f8a62", "center", 800);
    txt(g, "सीनियर सिटिजन संघ", 170, 92, 44, "#fff", "left", 800);
    g.font = "700 38px Arial"; g.fillStyle = "#d9f4e8"; g.textAlign = "left"; g.fillText(`${Math.round(k)} `, 170, 150); const nw = g.measureText(`${Math.round(k)} `).width; txt(g, "मेंबर्स", 170 + nw, 150, 36, "#d9f4e8", "left", 600);
    const bub = [["शर्मा जी: कल KYC वाला आया!", 0], ["गुप्ता जी: बच गया, आंटी का शुक्रिया", 0], ["रीना: नया स्कैम कोई?", 0]];
    bub.forEach(([m], i) => { const y = 250 + i * 150, a = Math.min(1, Math.max(0, t * 3 - i)); if (a <= 0) return; g.globalAlpha = a; rr(g, 50, y, 500, 118, 26, "#fff", "#241726", 3); txt(g, m.split(": ")[0], 74, y + 36, 32, "#1f8a62", "left", 800); txt(g, m.split(": ")[1], 74, y + 82, 32, "#241726", "left", 600); g.globalAlpha = 1; });
    if (mode === 4) {
      rr(g, 76, 760, 474, 160, 34, "#c9f0c0", "#241726", 4);
      g.beginPath(); g.moveTo(112, 804); g.lineTo(112, 876); g.lineTo(170, 840); g.closePath(); g.fillStyle = "#1f8a62"; g.fill();
      for (let i = 0; i < 22; i++) { const h = 16 + 58 * Math.abs(Math.sin(i * 1.7 + t * 18)); g.fillStyle = i / 22 < t ? "#1f8a62" : "#89b58c"; g.fillRect(196 + i * 14.5, 840 - h / 2, 8, h); }
      g.beginPath(); g.arc(300, 1050, 74, 0, 7); g.fillStyle = "#1f8a62"; g.fill(); rr(g, 279, 1000, 42, 70, 21, "#fff"); g.strokeStyle = "#fff"; g.lineWidth = 8; g.beginPath(); g.arc(300, 1050, 36, 0.2, Math.PI - 0.2); g.stroke();
    }
  }
  g.restore();
};
/** finger coming up from below on 300 x 700 */
export const fxFinger = (p) => {
  p.poly([[80, 700], [80, 250], [96, 150], [150, 118], [204, 150], [220, 250], [220, 700]], "#d3a074", 9);
  p.poly([[110, 182], [150, 142], [190, 182], [186, 244], [114, 244]], "#f6d8c0", 5);
  for (const y of [340, 440]) p.stroke([[100, y], [200, y]], 5, "#a8744c");
};
/** Aunty's notebook on 1000 x 1300 */
export const fxNotebook = (p, t = 1) => {
  const g = p.g;
  p.poly([[20, 20], [980, 20], [980, 1280], [20, 1280]], "#fbf6e2", 8);
  for (let y = 300; y < 1250; y += 110) p.stroke([[60, y], [950, y]], 3, "#a9c0dc");
  p.stroke([[120, 20], [120, 1280]], 4, "#e08a8a");
  for (let y = 80; y < 1260; y += 110) { p.ell(30, y, 24, 24, "#efe8d2", 5); }
  txt(g, "आज का स्कैम", 540, 150, 92, "#c9273f", "center", 800);
  p.stroke([[200, 215], [880, 215]], 7, "#c9273f");
  const L = ["1. लॉटरी लगी है", "2. KYC अपडेट करो", "3. बिजली कट जाएगी", "4. OTP बताओ", "5. लिंक पे क्लिक करो"];
  L.forEach((s, i) => { const a = Math.min(1, Math.max(0, t * L.length - i)); if (a <= 0) return; g.save(); g.beginPath(); g.rect(130, 280 + i * 165, 830 * a, 165); g.clip(); txt(g, s, 150, 362 + i * 165, 72, "#1f3f72", "left", 700); g.restore(); });
};
/** a pen on 200 x 600, tip at bottom-centre */
export const fxPen = (p) => { p.poly([[80, 40], [120, 40], [120, 470], [100, 590], [80, 470]], "#1f62d0", 6); p.poly([[80, 40], [120, 40], [120, 110], [80, 110]], "#17181f", 4); };
/** 214 faces, lit up to t. 1000 x 1500 */
export const fxFaces = (p, t = 1) => {
  const g = p.g, cols = 14, n = 214, cw = 68, ox = 500 - ((cols - 1) * cw) / 2, oy = 90, rows = Math.ceil(n / cols), ch = 88;
  const hairs = ["#d8d8de", "#e6e4de", "#c9c6c0", "#9a9690", "#f2f0ea"], tops = ["#d6417a", "#3f8f5a", "#d8a33c", "#2f6fa8", "#c2562a", "#6d3a9c", "#f0ead9"];
  g.fillStyle = "#16324a"; g.fillRect(0, 0, 1000, 1500);
  for (let i = 0; i < n; i++) {
    const c = i % cols, r = (i / cols) | 0, x = ox + c * cw, y = oy + r * ch, s = rnd(7, i), on = s < t;
    const skin = on ? ["#d3a074", "#c58c5e", "#b97d52"][i % 3] : "#4a5a6c";
    if (on) { g.fillStyle = tops[i % tops.length]; g.beginPath(); g.ellipse(x, y + 42, 26, 20, 0, Math.PI, 0); g.fill(); }
    g.beginPath(); g.arc(x, y + 10, 25, 0, 7); g.fillStyle = skin; g.fill(); g.strokeStyle = "#241726"; g.lineWidth = 3.4; g.stroke();
    if (on) { g.fillStyle = hairs[i % 5]; g.beginPath(); g.arc(x, y + 10, 24, Math.PI, 0); g.fill(); g.strokeStyle = "#241726"; g.lineWidth = 2.6; for (const d of [-10, 10]) { g.beginPath(); g.arc(x + d, y + 14, 7.5, 0, 7); g.stroke(); } g.beginPath(); g.arc(x, y + 21, 6, 0.3, 2.8); g.stroke(); }
  }
};
export const fxShield = (p) => {
  p.poly([[128, 8], [236, 44], [228, 142], [128, 246], [28, 142], [20, 44]], "#2fb36a", 9);
  p.stroke([[78, 124], [116, 164], [186, 78]], 24, "#fff");
};

const drawStick = (p, x, y, u) => p.band([[x, y + 20 * u], [x + 8 * u, y - 96 * u]], "#8a5a34", 5 * u, 1.4 * u, "round");
const drawBucket = (p, x, y, u) => { p.arc(x, y + 6 * u, 18 * u, 18 * u, 180, 360, 2.4 * u, "#3a3a44"); p.poly([[x - 20 * u, y + 6 * u], [x + 20 * u, y + 6 * u], [x + 15 * u, y + 44 * u], [x - 15 * u, y + 44 * u]], "#8c9aa8", 3 * u); p.ell(x, y + 7 * u, 19 * u, 4 * u, "#e8c45a", 1.6 * u); };
const drawCrate = (p, x, y, u) => { p.poly([[x - 56 * u, y - 44 * u], [x + 56 * u, y - 44 * u], [x + 52 * u, y + 12 * u], [x - 52 * u, y + 12 * u]], "#c79a62", 3 * u); for (const d of [-28, 0, 28]) p.stroke([[x + d * u, y - 44 * u], [x + d * u, y + 12 * u]], 2 * u, "#8c6a3e"); for (let i = 0; i < 5; i++) { const X = x + (-40 + i * 20) * u; p.ell(X, y - 48 * u, 8 * u, 7 * u, "#f6d23a", 1.6 * u); p.dot(X + 3 * u, y - 50 * u, 1 * u); } };
const drawBasket = (p, x, y, u) => { p.arc(x, y + 8 * u, 24 * u, 24 * u, 180, 360, 3 * u, "#8a5a34"); p.poly([[x - 30 * u, y + 8 * u], [x + 30 * u, y + 8 * u], [x + 24 * u, y + 40 * u], [x - 24 * u, y + 40 * u]], "#a8733a", 3 * u); for (const d of [-16, 0, 16]) { p.ell(x + d * u, y + 3 * u, 9 * u, 6 * u, "#f4efe2", 1.4 * u); } };
const drawSpray = (p, x, y, u) => { p.poly([[x - 11 * u, y - 16 * u], [x + 11 * u, y - 16 * u], [x + 11 * u, y + 24 * u], [x - 11 * u, y + 24 * u]], "#6fb0d8", 2.6 * u); p.poly([[x - 5 * u, y - 28 * u], [x + 22 * u, y - 28 * u], [x + 22 * u, y - 20 * u], [x - 5 * u, y - 16 * u]], "#d8342f", 2 * u); };
/** alarm clock on 500 x 500 */
export const fxClock = (p, t = 0) => { const g = p.g; for (const s of [-1, 1]) p.ell(250 + s * 110, 88, 58, 42, "#c9273f", 8); p.ell(250, 270, 192, 192, "#c9273f", 10); p.ell(250, 270, 158, 158, "#fbf6e2", 6); { const am = -Math.PI / 2 + t * Math.PI * 2, ah = -Math.PI / 2 + 1.1 + t * 0.55; p.stroke([[250, 270], [250 + Math.cos(am) * 122, 270 + Math.sin(am) * 122]], 14); p.stroke([[250, 270], [250 + Math.cos(ah) * 84, 270 + Math.sin(ah) * 84]], 18); } p.dot(250, 270, 16); g.font = "800 44px Arial"; g.fillStyle = "#241726"; g.textAlign = "center"; g.textBaseline = "middle"; for (const [t, x, y] of [["12", 250, 142], ["3", 380, 270], ["6", 250, 398], ["9", 120, 270]]) g.fillText(t, x, y); };
/** chick carpet: 1000 x 500, n chicks shown */
export const fxChicks = (p, n = 30, ph = 0, big = 0) => {
  for (let i = 0; i < n; i++) { const x = 40 + rnd(3, i) * 920, y = 28 + (i / n) * 190 + (rnd(5, i) - 0.5) * 12, s = (0.5 + (y / 250) * 0.8) * 20, bob = Math.sin(ph * 6 + i) * 3;
    if (big) { p.ell(x, y + bob, s * 1.5, s * 1.25, "#f6f1e4", 3); p.ell(x + s * 1.05, y - s * 1.0 + bob, s * 0.7, s * 0.7, "#f6f1e4", 2.6); p.poly([[x + s * 0.9, y - s * 1.75 + bob], [x + s * 1.3, y - s * 2.05 + bob], [x + s * 1.4, y - s * 1.55 + bob]], "#d8342f", 1.8); p.dot(x + s * 1.3, y - s * 1.1 + bob, 3); p.poly([[x + s * 1.7, y - s * 1 + bob], [x + s * 2.2, y - s * 0.8 + bob], [x + s * 1.7, y - s * 0.6 + bob]], "#f09a2e", 1.8); }
    else { p.ell(x, y + bob, s, s * 0.85, "#f6d23a", 3); p.ell(x + s * 0.65, y - s * 0.75 + bob, s * 0.6, s * 0.6, "#f6d23a", 2.6); p.dot(x + s * 0.85, y - s * 0.85 + bob, 2.6); p.poly([[x + s * 1.2, y - s * 0.8 + bob], [x + s * 1.6, y - s * 0.65 + bob], [x + s * 1.2, y - s * 0.5 + bob]], "#f09a2e", 1.6); } }
};
/** a sack / straw / seeds / mushroom heap items on 400 x 400 */
export const fxItem = (p, kind = 0, rot = 0) => {
  if (kind === 0) { p.poly([[120, 110], [280, 110], [330, 370], [70, 370]], "#c9a66a", 8); p.stroke([[150, 110], [250, 110]], 18, "#8a6a3a"); p.stroke([[110, 240], [290, 240]], 4, "#8a6a3a"); }
  else if (kind === 1) { p.ell(200, 270, 170, 110, "#e8c45a", 8); for (let i = 0; i < 34; i++) { const a = rnd(2, i) * 6.3, r = rnd(4, i) * 120; const x = 200 + Math.cos(a) * r, y = 270 + Math.sin(a) * r * 0.6; p.stroke([[x, y], [x + 34 * Math.cos(i), y + 16 * Math.sin(i)]], 4, i % 2 ? "#b58f30" : "#f6dc80"); } }
  else if (kind === 2) { for (const d of [-90, 90]) p.ell(200 + d, 330, 50, 34, "#d39c70", 7); p.ell(200, 320, 140, 56, "#d39c70", 8); for (let i = 0; i < 11; i++) p.ell(120 + rnd(6, i) * 160, 300 + rnd(8, i) * 36, 13, 9, "#fbf6e2", 3); }
  else { const c = rot > 0.5 ? "#6d5338" : "#f4efe2"; for (let i = 0; i < 16; i++) { const x = 60 + rnd(9, i) * 280, y = 150 + rnd(11, i) * 200, s = 26 + rnd(13, i) * 22; p.poly([[x - s * 0.34, y], [x + s * 0.34, y], [x + s * 0.4, y + s * 1.05], [x - s * 0.4, y + s * 1.05]], shade(c, 0.9), 3.4); p.ell(x, y, s, s * 0.7, c, 3.4, 180, 360); p.stroke([[x - s, y], [x + s, y]], 3.4); } }
};
export const fxFly = (p) => { p.ell(48, 56, 15, 10, "#2c2030", 0); for (const s of [-1, 1]) p.ell(48 + s * 15, 38, 15, 10, "rgba(230,240,250,0.8)", 2); };
/** order sheet with three ticks, 1000 x 1300 */
export const fxOrder = (p, n = 3) => {
  const g = p.g;
  p.poly([[20, 20], [980, 20], [980, 1280], [20, 1280]], "#fbf6e2", 8);
  txt(g, "ऑर्डर बुक", 500, 130, 100, "#c9273f", "center", 800); p.stroke([[120, 208], [880, 208]], 7, "#c9273f");
  ["ढाबा नंबर 1", "ढाबा नंबर 2", "ढाबा नंबर 3"].forEach((s, i) => { const y = 370 + i * 230; txt(g, s, 90, y, 70, "#1f3f72", "left", 700); g.font = "700 40px " + HF; g.fillStyle = "#6a6a6a"; p.poly([[720, y - 62], [890, y - 62], [890, y + 62], [720, y + 62]], null, 6); if (i < n) { p.stroke([[742, y], [790, y + 48], [876, y - 56]], 26, "#1f9a4f"); } });
  txt(g, "मुर्गी: पहले से बिकी", 500, 1120, 72, "#1f7a3f", "center", 800);
};
/** a plate: 0 empty, 1 chicken, 2 both. 800 x 800 */
export const fxPlate = (p, k = 2) => {
  p.ell(400, 400, 370, 370, "#e9eef2", 9); p.ell(400, 400, 290, 290, "#fbfdff", 5);
  if (k >= 1) { for (const [x, y, r] of [[300, 360, 0.4], [370, 480, 2.4], [250, 480, 1.4]]) { p.ell(x, y, 92, 66, "#b5602a", 7, 0, 360, r * 57); p.ell(x - 18, y - 20, 34, 18, "#d8843e", 0); p.band([[x + Math.cos(r) * 78, y + Math.sin(r) * 58], [x + Math.cos(r) * 126, y + Math.sin(r) * 90]], "#f4efe2", 16, 4, "round"); } }
  if (k >= 2) for (const [x, y, s] of [[510, 320, 66], [590, 400, 58], [500, 440, 60], [590, 510, 52], [470, 560, 48]]) { p.poly([[x - s * 0.34, y], [x + s * 0.34, y], [x + s * 0.4, y + s], [x - s * 0.4, y + s]], "#efe2c8", 4); p.ell(x, y, s, s * 0.74, "#d8c09a", 4, 180, 360); p.stroke([[x - s, y], [x + s, y]], 4); }
};
export const fxSteam = (p, t) => { for (let i = 0; i < 4; i++) { const s = (t + i / 4) % 1, x = 150 + Math.sin(s * 7 + i) * 30, y = 560 - s * 520, r = 18 + 30 * s; p.ell(x, y, r, r * 0.85, `rgba(245,245,250,${(0.55 * (1 - s)).toFixed(3)})`, 0); } };
/** end card piggy bank, 1000 x 1000 */
export const fxPiggy = (p, k = 1) => {
  const g = p.g, col = "#f08ab0";
  for (const d of [-150, 120]) p.poly([[400 + d, 660], [400 + d + 66, 660], [400 + d + 60, 790], [400 + d + 8, 790]], shade(col, 0.88), 9);
  for (const d of [-90, 200]) p.poly([[400 + d, 660], [400 + d + 66, 660], [400 + d + 60, 790], [400 + d + 8, 790]], col, 9);
  p.ell(470, 510, 330, 240, col, 11);
  p.poly([[310, 330], [350, 230], [430, 300]], shade(col, 0.88), 9); p.poly([[560, 300], [620, 215], [660, 325]], shade(col, 0.88), 9);
  p.ell(790, 520, 92, 76, shade(col, 1.06), 9); for (const d of [-26, 26]) p.ell(790 + d, 520, 13, 20, "#8a3a5a", 0);
  p.dot(670, 420, 20, "#241726"); p.arc(650, 590, 66, 34, 20, 150, 10);
  p.poly([[370, 276], [570, 276], [570, 296], [370, 296]], "#5a2a3e", 0);
  p.arc(146, 480, 44, 44, 60, 330, 16, shade(col, 0.82));
  const y0 = 110 + (1 - k) * 170; if (k > 0) { p.ell(470, y0, 76, 76, "#f6d25a", 8); txt(g, "₹", 470, y0 + 2, 90, "#a8791f", "center", 800); }
  txt(g, "गुल्लक", 470, 505, 118, "#7a1f3f", "center", 800);
};
export const fxSubscribe = (p) => { const g = p.g; p.poly([[20, 20], [780, 20], [780, 200], [20, 200]], "#d8263a", 8); txt(g, "सब्सक्राइब", 400, 112, 104, "#fff", "center", 800); };
export const fxComment = (p) => { const g = p.g; const pts = []; for (let i = 0; i < 64; i++) { const a = (i / 64) * Math.PI * 2; pts.push([400 + 370 * Math.cos(a), 170 + 145 * Math.sin(a)]); } p.poly([[240, 280], [360, 300], [180, 395]], "#fffdf6", 8); p.poly(pts, "#fffdf6", 8); g.fillStyle = "#fffdf6"; g.beginPath(); g.moveTo(246, 278); g.lineTo(350, 296); g.lineTo(205, 368); g.closePath(); g.fill(); txt(g, "अंधेरा कमरा या मुर्गी?", 400, 172, 70, "#241726", "center", 800); };

const drawDiary = (p, x, y, u) => { p.poly([[x - 22 * u, y - 30 * u], [x + 22 * u, y - 30 * u], [x + 22 * u, y + 26 * u], [x - 22 * u, y + 26 * u]], "#17151c", 2.6 * u); p.band([[x + 14 * u, y - 30 * u], [x + 14 * u, y + 26 * u]], "#3a3644", 2.6 * u, 0.2 * u); };
const drawDiaryOpen = (p, x, y, u) => { p.poly([[x - 40 * u, y - 26 * u], [x + 40 * u, y - 26 * u], [x + 40 * u, y + 26 * u], [x - 40 * u, y + 26 * u]], "#17151c", 2.6 * u); p.poly([[x - 36 * u, y - 22 * u], [x + 36 * u, y - 22 * u], [x + 36 * u, y + 22 * u], [x - 36 * u, y + 22 * u]], "#fbf6e2", 1.2 * u); p.stroke([[x, y - 22 * u], [x, y + 22 * u]], 1.4 * u, "#a9a08a"); for (const d of [-13, -5, 3, 11]) { p.stroke([[x - 30 * u, y + d * u], [x - 6 * u, y + d * u]], 1.1 * u, "#1f3f72"); p.stroke([[x + 6 * u, y + d * u], [x + 30 * u, y + d * u]], 1.1 * u, "#1f3f72"); } };
const drawToffee = (p, x, y, u) => { for (const s of [-1, 1]) p.poly([[x + s * 11 * u, y - 7 * u], [x + s * 22 * u, y - 12 * u], [x + s * 22 * u, y + 12 * u], [x + s * 11 * u, y + 7 * u]], "#f4c23e", 1.8 * u); p.ell(x, y, 13 * u, 9 * u, "#e8485f", 2 * u); };
const drawCoin = (p, x, y, u) => { p.ell(x, y - 8 * u, 13 * u, 13 * u, "#d8d8de", 2.6 * u); txtRupee(p, x, y - 8 * u, 16 * u); };
const txtRupee = (p, x, y, s) => { const g = p.g; g.font = `800 ${s}px Arial`; g.fillStyle = "#6a6a74"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹1", x, y); };
const drawCalc = (p, x, y, u) => { p.poly([[x - 22 * u, y - 30 * u], [x + 22 * u, y - 30 * u], [x + 22 * u, y + 26 * u], [x - 22 * u, y + 26 * u]], "#3a3f4a", 2.6 * u); p.poly([[x - 17 * u, y - 25 * u], [x + 17 * u, y - 25 * u], [x + 17 * u, y - 12 * u], [x - 17 * u, y - 12 * u]], "#bfe0b0", 1 * u); for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++) p.ell(x + (i - 1) * 11 * u, y - 2 * u + j * 9 * u, 3.4 * u, 3 * u, "#d8d8de", 0); };
/** everyday things on 400 x 400 */
export const fxThing = (p, k = 0) => {
  const g = p.g;
  if (k === 0) { p.poly([[110, 120], [290, 120], [270, 340], [130, 340]], "#efe2c8", 8); p.poly([[122, 150], [278, 150], [272, 210], [128, 210]], "#b5602a", 0); p.ell(200, 120, 90, 18, "#b5602a", 7); for (const d of [-30, 30]) p.arc(200 + d, 70, 16, 40, 200, 340, 8, "rgba(240,240,245,0.85)"); }
  else if (k === 1) { p.poly([[200, 60], [350, 330], [50, 330]], "#d8a33c", 9); for (const [x, y] of [[170, 210], [230, 250], [160, 290], [240, 300], [200, 170]]) p.ell(x, y, 8, 6, "#a8733a", 0); p.stroke([[200, 62], [150, 150]], 6, "#a8733a"); }
  else if (k === 2) { p.poly([[30, 120], [370, 120], [370, 290], [30, 290]], "#d68a60", 8); p.ell(200, 205, 56, 56, "#efc8a8", 5); txtRupee2(g, "₹10", 200, 205, 50); }
  else if (k === 3) { p.poly([[150, 90], [250, 90], [270, 340], [130, 340]], "#c9273f", 8); p.poly([[150, 90], [250, 90], [240, 50], [160, 50]], "#c6ccd4", 6); p.stroke([[220, 50], [260, 10]], 12, "#f4efe2"); p.stroke([[142, 200], [258, 200]], 18, "#fff"); }
  else if (k === 4) { p.poly([[110, 70], [290, 70], [290, 330], [110, 330]], "#4f8a4a", 8); p.ell(200, 200, 58, 58, "#f1cf6a", 6); p.stroke([[110, 110], [290, 110]], 4, "#2f5a2c"); p.stroke([[110, 290], [290, 290]], 4, "#2f5a2c"); }
  else if (k === 5) { p.poly([[70, 150], [330, 150], [330, 340], [70, 340]], "#c79a62", 8); p.poly([[70, 150], [130, 90], [390, 90], [330, 150]], "#d8ae76", 8); p.band([[200, 150], [200, 340]], "#8c6a3e", 24, 2); p.poly([[230, 190], [310, 190], [310, 250], [230, 250]], "#fbf6e2", 5); }
  else if (k === 6) { drawToffee(p, 200, 200, 7); }
  else { p.ell(200, 200, 150, 150, "#d8d8de", 10); p.ell(200, 200, 118, 118, null, 6); txtRupee2(g, "₹1", 200, 205, 150); }
};
const txtRupee2 = (g, s, x, y, sz) => { g.font = `800 ${sz}px Arial`; g.fillStyle = "#5a5a64"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(s, x, y); };
/** diary page, 1000 x 1300. n rows lit, tot shows the total */
export const fxDiaryPage = (p, n = 0, tot = 0) => {
  const g = p.g;
  p.poly([[8, 8], [992, 8], [992, 1292], [8, 1292]], "#17151c", 10);
  p.poly([[44, 34], [960, 34], [960, 1266], [44, 1266]], "#fbf6e2", 4);
  for (let y = 250; y < 1240; y += 92) p.stroke([[90, y], [920, y]], 3, "#b9c6d8");
  txt(g, "पिछले साल के", 500, 96, 72, "#1f3f72", "center", 800); txt(g, "छोटे खर्चे", 500, 178, 72, "#c9273f", "center", 800);
  const R = ["चाय", "कोल्ड ड्रिंक", "गुटखा", "ऑनलाइन सामान"];
  R.forEach((s, i) => { const y = 310 + i * 136, on = i < n; if (on) { g.fillStyle = "rgba(255,214,70,0.75)"; g.fillRect(84, y - 54, 830, 108); } txt(g, s, 110, y, 72, on ? "#241726" : "#a8a69a", "left", 700); });
  if (tot > 0) { g.fillStyle = `rgba(232,70,70,${(0.16 * tot).toFixed(3)})`; g.fillRect(84, 900, 830, 300); txt(g, "कुल", 500, 960, 64, "#241726", "center", 800); g.globalAlpha = Math.min(1, tot); g.font = "800 150px Arial"; g.fillStyle = "#c9273f"; g.textAlign = "center"; g.fillText("₹31,400", 500, 1092); g.globalAlpha = 1; }
};
/** school fee receipt, 1000 x 1300 */
export const fxReceipt = (p, k = 2) => {
  const g = p.g;
  p.poly([[20, 20], [980, 20], [980, 1280], [20, 1280]], "#fbf6e2", 8);
  p.poly([[20, 20], [980, 20], [980, 200], [20, 200]], "#2f4f8a", 8);
  txt(g, "स्कूल एडमिशन", 500, 112, 88, "#fff", "center", 800);
  g.font = "800 150px Arial"; g.fillStyle = "#1f7a3f"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹30,000", 500, 400);
  txt(g, "कैश में जमा", 500, 545, 76, "#241726", "center", 700);
  [["बिना लोन", 730], ["बिना उधार", 930]].forEach(([s, y], i) => { const on = i < k; txt(g, s, 130, y, 88, on ? "#241726" : "#c9c5b4", "left", 800); p.poly([[720, y - 72], [864, y - 72], [864, y + 72], [720, y + 72]], null, 7); if (on) p.stroke([[738, y], [786, y + 48], [850, y - 56]], 26, "#1f9a4f"); });
};
/** Vinod's sum, 1000 x 1300 */
export const fxSum = (p, k = 1) => {
  const g = p.g;
  p.poly([[20, 20], [980, 20], [980, 1280], [20, 1280]], "#fbf6e2", 8);
  for (let y = 120; y < 1240; y += 92) p.stroke([[60, y], [940, y]], 3, "#b9c6d8");
  const L = ["चाय  ₹9,100", "सिगरेट  ₹11,300", "ऑनलाइन  ₹13,800", "बाकी  ₹7,800"];
  L.forEach((s, i) => { const a = Math.min(1, Math.max(0, k * 6 - i)); if (a <= 0) return; g.globalAlpha = a; txt(g, s, 110, 190 + i * 184, 76, "#1f3f72", "left", 700); g.globalAlpha = 1; });
  if (k > 0.72) { p.stroke([[90, 930], [910, 930]], 12, "#241726"); g.globalAlpha = Math.min(1, (k - 0.72) * 6); g.font = "800 170px Arial"; g.fillStyle = "#c9273f"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹42,000", 500, 1090); g.globalAlpha = 1; }
};
/** trouser pocket with a hole, 800 x 800 */
export const fxLeak = (p) => {
  const g = p.g; g.fillStyle = "#3a4250"; g.fillRect(0, 0, 800, 1422); for (let x = 0; x < 800; x += 24) { g.fillStyle = "rgba(0,0,0,0.08)"; g.fillRect(x, 0, 6, 1422); } g.translate(0, 311);
  p.poly([[150, 170], [650, 170], [610, 610], [440, 650], [370, 650], [190, 610]], "#4f5a70", 8);
  p.stroke([[150, 200], [650, 200]], 6, "#d8d2c4");
  for (let i = 0; i < 9; i++) { p.stroke([[176 + i * 2, 230 + i * 42], [194 + i * 2, 236 + i * 42]], 5, "#d8d2c4"); p.stroke([[624 - i * 2, 230 + i * 42], [606 - i * 2, 236 + i * 42]], 5, "#d8d2c4"); }
  p.poly([[360, 590], [440, 590], [460, 660], [400, 690], [340, 660]], "#17151c", 7);
};
export const fxCoinFall = (p) => { p.ell(48, 48, 40, 40, "#d8d8de", 5); p.ell(48, 48, 28, 28, null, 3); txtRupee2(p.g, "₹", 48, 50, 42); };
export const fxTag = (p, text) => { const g = p.g; p.poly([[100, 20], [760, 20], [780, 300], [100, 300], [20, 160]], "#f1cf6a", 10); p.ell(98, 160, 24, 24, "#fff", 6); txt(g, text, 430, 165, 150, "#c9273f", "center", 800); };
export const fxLip = (p, text, wide = 0) => { const g = p.g, pts = []; for (let i = 0; i < 64; i++) { const a = (i / 64) * Math.PI * 2; pts.push([400 + 370 * Math.cos(a), 170 + 145 * Math.sin(a)]); } p.poly([[240, 280], [360, 300], [180, 395]], "#fffdf6", 8); p.poly(pts, "#fffdf6", 8); g.fillStyle = "#fffdf6"; g.beginPath(); g.moveTo(246, 278); g.lineTo(350, 296); g.lineTo(205, 368); g.closePath(); g.fill(); txt(g, text, 400, 172, text.length > 16 ? 62 : text.length > 11 ? 74 : 92, "#241726", "center", 800); };

const drawChai = (p, x, y, u) => { p.poly([[x - 9 * u, y - 24 * u], [x + 9 * u, y - 24 * u], [x + 7 * u, y + 4 * u], [x - 7 * u, y + 4 * u]], "rgba(240,246,255,0.95)", 2.2 * u); p.poly([[x - 8 * u, y - 15 * u], [x + 8 * u, y - 15 * u], [x + 7 * u, y + 3 * u], [x - 7 * u, y + 3 * u]], "#c98a4a", 0); };
const drawParatha = (p, x, y, u) => { p.ell(x, y, 32 * u, 10 * u, "#e9eef2", 2.4 * u); p.ell(x, y - 6 * u, 26 * u, 9 * u, "#e0a85a", 2.2 * u); p.arc(x - 4 * u, y - 7 * u, 13 * u, 4 * u, 200, 340, 1.4 * u, "#b5762a"); };
export const fxRGlow = (p) => { const g = p.g, gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, "rgba(255,120,100,1)"); gr.addColorStop(0.1, "rgba(255,40,30,0.85)"); gr.addColorStop(0.4, "rgba(220,20,20,0.22)"); gr.addColorStop(1, "rgba(200,0,0,0)"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); };
export const fxBGlow = (p) => { const g = p.g, gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, "rgba(160,200,255,1)"); gr.addColorStop(0.12, "rgba(60,110,255,0.8)"); gr.addColorStop(1, "rgba(0,40,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); };
export const fxZzz = (p, t = 0) => { const g = p.g; [[0, 60, 330], [0.33, 44, 250], [0.66, 32, 180]].forEach(([o, s, y0], i) => { const k = (t + o) % 1, y = y0 - k * 90, a = Math.sin(k * Math.PI); g.globalAlpha = a; g.font = `900 ${s * 2}px Arial`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 10; g.strokeStyle = "#241726"; g.strokeText("Z", 80 + i * 70 + k * 20, y); g.fillStyle = "#fff"; g.fillText("Z", 80 + i * 70 + k * 20, y); }); g.globalAlpha = 1; };
/** clay chulha with a tawa and flames, 400 x 400 */
export const fxChulha = (p, t = 0, k = 1) => {
  if (k > 0) for (let i = 0; i < 5; i++) { const x = 140 + i * 30, h = (70 + 40 * Math.sin(t * 9 + i * 1.7)) * k; p.poly([[x - 18, 250], [x - 6, 250 - h * 0.6], [x, 250 - h], [x + 6, 250 - h * 0.6], [x + 18, 250]], i % 2 ? "#ffb534" : "#ff7a2a", 3); }
  p.poly([[70, 230], [330, 230], [310, 380], [90, 380]], "#b5602a", 8); p.poly([[150, 280], [250, 280], [250, 380], [150, 380]], "#3a1a10", 5);
  if (k > 0) p.ell(200, 330, 40, 26, "#ffb534", 0);
  p.ell(200, 214, 150, 22, "#2c2a30", 7); p.ell(200, 206, 70, 12, "#e0a85a", 3);
};

/** goat, side view facing right. 500 x 400. v: 0 white, 1 brown, 2 baby, 3 ring-bearer. t: walk phase */
export const fxGoat = (p, v = 0, t = 0) => {
  const col = v === 1 ? "#a8733a" : v === 2 ? "#f4efe2" : "#f6f3ec", dk = shade(col, 0.72), sw = Math.sin(t * Math.PI * 2) * 14;
  for (const [x, d] of [[175, -1], [205, 1], [300, -1], [330, 1]]) { const dx = d * sw; p.line([[x, 255], [x + dx * 0.5, 320], [x + dx, 372]], x % 2 ? dk : col, 15); p.ell(x + dx, 374, 11, 6, "#3a2a20", 3); }
  p.poly([[110, 190], [96, 150], [118, 172]], dk, 5);
  p.ell(250, 225, 140, 72, col, 8);
  p.ell(225, 205, 70, 26, shade(col, 1.06), 0);
  p.line([[350, 200], [385, 150]], col, 50);
  p.ell(408, 132, 46, 36, col, 7, 0, 360, -20);
  p.ell(452, 150, 22, 18, shade(col, 0.92), 5);
  p.dot(462, 146, 4, "#3a2a20");
  p.poly([[380, 110], [350, 120], [372, 130]], dk, 5);
  for (const d of [-8, 8]) p.stroke([[402 + d, 102], [392 + d * 1.5, 68], [380 + d, 62]], 9, "#b8a888");
  p.dot(424, 124, 9, "#241726"); p.dot(427, 121, 3, "#fff");
  p.poly([[438, 168], [452, 168], [446, 200]], v === 1 ? "#6a4a2a" : "#d8d2c4", 4);
  if (v === 3) { p.poly([[180, 158], [320, 158], [330, 186], [170, 186]], "#fbf8f2", 6); p.band([[180, 172], [320, 172]], "#e8b8c8", 6, 1); p.ell(250, 150, 16, 16, null, 5); p.arc(250, 150, 16, 16, 0, 360, 5, "#e8c45a"); p.arc(268, 152, 12, 12, 0, 360, 4, "#d8dce4"); }
};
const HAND = '"Bradley Hand", "Marker Felt", "Noteworthy", "Comic Sans MS", cursive';
/** cocktail napkin, 1000 x 1000 */
export const fxNapkin = (p, k = 1) => {
  const g = p.g;
  p.poly([[40, 40], [960, 40], [960, 960], [40, 960]], "#fbfaf4", 8);
  for (let i = 0; i < 40; i++) { const x = 40 + i * 23; p.stroke([[x, 44], [x, 64]], 3, "#e6e0d0"); p.stroke([[x, 936], [x, 956]], 3, "#e6e0d0"); }
  p.stroke([[40, 500], [960, 500]], 3, "#ece6d6"); p.stroke([[500, 40], [500, 960]], 3, "#ece6d6");
  const lines = [["Tuesday", 300, 150], ["7 a.m.", 450, 150], ["Sunny Acres Farm", 640, 86], ["14 Mill Road", 760, 86]];
  lines.forEach(([t, y, s], i) => { const a = Math.min(1, Math.max(0, k * 4 - i)); if (a <= 0) return; g.globalAlpha = a; g.font = `700 ${s}px ${HAND}`; g.fillStyle = "#1f3f8a"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(t, 500, y); g.globalAlpha = 1; });
};
/** phone booking screen, 600 x 1200 */
export const fxBooking = (p, k = 1) => {
  const g = p.g, rr2 = (x, y, w, h, r, c, l, lw) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (c) { g.fillStyle = c; g.fill(); } if (l) { g.strokeStyle = l; g.lineWidth = lw; g.stroke(); } };
  rr2(6, 6, 588, 1188, 66, "#17181f", "#241726", 10);
  g.save(); g.beginPath(); g.roundRect(26, 26, 548, 1148, 46); g.clip();
  g.fillStyle = "#f4fbef"; g.fillRect(26, 26, 548, 1148); g.fillStyle = "#4f9a4a"; g.fillRect(26, 26, 548, 210);
  g.font = "800 64px Arial"; g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("Goat Yoga", 300, 120); g.font = "600 34px Arial"; g.fillText("Sunny Acres Farm", 300, 186);
  g.save(); g.translate(150, 300); g.scale(0.62, 0.62); fxGoat(p, 2, 0.2); g.restore();
  g.font = "700 46px Arial"; g.fillStyle = "#241726"; g.fillText("Beginners class", 300, 610); g.font = "600 44px Arial"; g.fillText("Tuesday  7:00 a.m.", 300, 690);
  g.font = "500 30px Arial"; g.fillStyle = "#6a6a74"; g.fillText("No experience needed", 300, 760);
  const on = k > 0.5; rr2(90, 860, 420, 130, 65, on ? "#1f9a4f" : "#4f9a4a"); g.font = "800 58px Arial"; g.fillStyle = "#fff"; g.fillText(on ? "Booked ✓" : "Book now", 300, 926);
  g.font = "500 30px Arial"; g.fillStyle = "#6a6a74"; g.fillText("Sat  11:48 p.m.", 300, 1080);
  g.restore();
};

const HFN = '"Kohinoor Devanagari", "Devanagari Sangam MN", sans-serif';
const tx = (g, t, x, y, sz, col, al = "center", wt = 700, font = HFN) => { g.font = `${wt} ${sz}px ${font}`; g.fillStyle = col; g.textAlign = al; g.textBaseline = "middle"; g.fillText(t, x, y); };
/** month page where every Friday gets a red cross, 800 x 1000 */
export const fxFriCal = (p, m = 0) => {
  const g = p.g, MON = ["जनवरी", "फरवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"], D = ["सो", "मं", "बु", "गु", "शु", "श", "र"];
  p.poly([[20, 40], [780, 40], [780, 980], [20, 980]], "#fbf8ee", 8); p.poly([[20, 40], [780, 40], [780, 220], [20, 220]], "#2f6fa8", 8);
  tx(g, MON[m % 12], 400, 132, 92, "#fff", "center", 800);
  D.forEach((d, i) => tx(g, d, 90 + i * 104, 280, 44, i === 4 ? "#c9273f" : "#2a2730", "center", 800));
  let n = 1 + ((m * 3) % 7); const off = (m * 2) % 7;
  for (let j = 0; j < 5; j++) for (let i = 0; i < 7; i++) { const k = j * 7 + i - off + 1; if (k < 1 || k > 30) continue; const x = 90 + i * 104, y = 380 + j * 120; tx(g, String(k), x, y, 52, "#2a2730", "center", 700, "Arial"); if (i === 4) { p.stroke([[x - 36, y - 36], [x + 36, y + 36]], 12, "#c9273f"); p.stroke([[x + 36, y - 36], [x - 36, y + 36]], 12, "#c9273f"); } }
  void n;
};
/** Goa daydream in a thought cloud, 900 x 800 */
export const fxGoa = (p) => {
  const g = p.g, pts = []; for (let i = 0; i < 90; i++) { const a = (i / 90) * Math.PI * 2, r = 330 + 22 * Math.sin(a * 9); pts.push([450 + r * Math.cos(a) * 1.18, 360 + r * Math.sin(a) * 0.95]); }
  p.poly(pts, "#fffdf6", 9);
  g.save(); g.beginPath(); g.ellipse(450, 360, 340, 270, 0, 0, Math.PI * 2); g.clip();
  g.fillStyle = "#7fd0f0"; g.fillRect(0, 0, 900, 800); g.fillStyle = "#2f8ad0"; g.fillRect(0, 420, 900, 120); g.fillStyle = "#f6d890"; g.fillRect(0, 520, 900, 300);
  p.ell(700, 200, 70, 70, "#ffd23a", 0);
  p.stroke([[250, 560], [230, 330]], 22, "#8a5a34"); for (const a of [-2.6, -2.0, -1.2, -0.6]) p.stroke([[230, 330], [230 + Math.cos(a) * 130, 330 + Math.sin(a) * 60]], 22, "#4f9a4a");
  p.ell(520, 470, 44, 44, "#c98f62", 5); p.poly([[470, 455], [570, 455], [566, 478], [474, 478]], "#17151c", 3);
  p.ell(520, 540, 52, 40, "#5aa0d8", 5); p.ell(620, 560, 50, 22, "#e8485f", 4);
  g.restore();
  for (const [x, y, r] of [[170, 680, 34], [110, 740, 20], [70, 780, 12]]) p.ell(x, y, r, r, "#fffdf6", 7);
};
/** payslip, 1000 x 1300 */
export const fxPayslip = (p, k = 1) => {
  const g = p.g;
  p.poly([[20, 20], [980, 20], [980, 1280], [20, 1280]], "#fbf8ee", 8); p.poly([[20, 20], [980, 20], [980, 190], [20, 190]], "#3a4250", 8);
  tx(g, "वेतन पर्ची", 500, 108, 84, "#fff", "center", 800);
  [["नाम: अमन", 300], ["मूल वेतन", 470], ["छुट्टी: 4 दिन", 640]].forEach(([s, y]) => tx(g, s, 90, y, 66, "#2a2730", "left", 700));
  tx(g, "₹40,000", 910, 470, 66, "#2a2730", "right", 700, "Arial");
  if (k > 0) { g.globalAlpha = Math.min(1, k); tx(g, "−₹5,300", 910, 640, 74, "#c9273f", "right", 800, "Arial"); g.save(); g.translate(500, 1000); g.rotate(-0.18); g.strokeStyle = "#c9273f"; g.lineWidth = 14; g.strokeRect(-300, -100, 600, 200); tx(g, "कटौती", 0, 6, 120, "#c9273f", "center", 800); g.restore(); g.globalAlpha = 1; }
};
/** laptop with the one website, 1000 x 760 */
export const fxCourse = (p, k = 1) => {
  const g = p.g;
  p.poly([[60, 20], [940, 20], [940, 600], [60, 600]], "#23262f", 10); p.poly([[90, 50], [910, 50], [910, 570], [90, 570]], "#f4f8fc", 0);
  p.poly([[10, 600], [990, 600], [940, 700], [60, 700]], "#9aa4b0", 8);
  g.fillStyle = "#2f6fa8"; g.fillRect(90, 50, 820, 110); tx(g, "स्किलशाला", 500, 106, 64, "#fff", "center", 800);
  tx(g, "डेटा एनालिटिक्स", 500, 230, 60, "#241726", "center", 800); tx(g, "हर शुक्रवार: लाइव क्लास", 500, 315, 46, "#2a2730", "center", 600);
  g.fillStyle = "#d8dce4"; g.fillRect(170, 400, 660, 46); g.fillStyle = "#1f9a4f"; g.fillRect(170, 400, 660 * k, 46); tx(g, `${Math.round(k * 100)}%`, 500, 500, 48, "#1f7a3f", "center", 800, "Arial");
};
/** resignation envelope, 700 x 460 */
export const fxResign = (p) => { const g = p.g; p.poly([[20, 20], [680, 20], [680, 440], [20, 440]], "#fbf8ee", 8); p.stroke([[20, 20], [350, 230], [680, 20]], 6, "#c9c0ac"); tx(g, "इस्तीफ़ा", 350, 330, 96, "#c9273f", "center", 800); };
/** certificate, 600 x 440 */
export const fxCert = (p, v = 0) => { const g = p.g, c = ["#2f6fa8", "#1f7a3f", "#8a2f4a", "#d8a33c"][v % 4]; p.poly([[20, 20], [580, 20], [580, 420], [20, 420]], "#fbf6e2", 8); p.poly([[44, 44], [556, 44], [556, 396], [44, 396]], null, 6); tx(g, "प्रमाणपत्र", 300, 120, 62, c, "center", 800); for (const y of [210, 260]) p.stroke([[120, y], [480, y]], 8, "#c9c0ac"); p.ell(300, 330, 46, 46, c, 5); p.stroke([[270, 360], [255, 410]], 12, c); p.stroke([[330, 360], [345, 410]], 12, c); };
/** market chart: kind 0 shares zigzag, 1 gold bobbing, 2 skill staircase. 900 x 700, t reveal */
export const fxChart = (p, kind = 0, t = 1) => {
  const g = p.g;
  p.poly([[20, 20], [880, 20], [880, 680], [20, 680]], "#fbf8ee", 8); p.stroke([[90, 600], [840, 600]], 6, "#6a6a74"); p.stroke([[90, 600], [90, 90]], 6, "#6a6a74");
  tx(g, ["शेयर्स", "सोना", "स्किल"][kind], 470, 70, 64, ["#2f6fa8", "#b8862a", "#1f7a3f"][kind], "center", 800);
  const n = 12, pts = []; for (let i = 0; i <= n * t; i++) { const x = 100 + (i / n) * 720; let y; if (kind === 0) y = 360 + 150 * Math.sin(i * 1.9) + (i % 3 - 1) * 40; else if (kind === 1) y = 340 + 110 * Math.sin(i * 1.1 + 1); else y = 560 - Math.floor(i) * 36; pts.push([x, y]); }
  if (pts.length > 1) { if (kind === 2) { const st = []; pts.forEach(([x, y], i) => { if (i) st.push([x, pts[i - 1][1]]); st.push([x, y]); }); p.stroke(st, 14, "#1f9a4f"); } else p.stroke(pts, 12, kind === 0 ? "#2f6fa8" : "#d8a33c"); const [lx, ly] = pts[pts.length - 1]; p.ell(lx, ly, 16, 16, kind === 2 ? "#1f9a4f" : kind === 0 ? "#2f6fa8" : "#d8a33c", 4); }
  if (kind === 2 && t > 0.95) { p.poly([[800, 130], [850, 200], [750, 200]], "#1f9a4f", 5); }
};

// ---------------- MBA kachra story ----------------
/** MBA degree scroll + mortarboard, 800 x 520 */
export const fxMBA = (p) => {
  const g = p.g;
  p.poly([[90, 150], [710, 150], [710, 470], [90, 470]], "#fbf6e2", 8);
  for (const x of [90, 710]) p.ell(x, 310, 36, 168, "#efe4c4", 7);
  tx(g, "MBA", 400, 290, 170, "#1f4f7a", "center", 900, "Georgia, serif");
  p.stroke([[230, 400], [570, 400]], 8, "#c9c0ac"); p.ell(560, 420, 34, 34, "#c9273f", 5);
  p.poly([[250, 70], [400, 10], [550, 70], [400, 130]], "#23262f", 8); p.poly([[330, 100], [470, 100], [470, 150], [330, 150]], "#23262f", 6);
  p.stroke([[400, 70], [530, 110], [535, 170]], 6, "#f1c94a"); p.ell(535, 178, 12, 16, "#f1c94a", 3);
};
/** a framed photo, 600 x 480: 0 shiny cafe with sparkles, 1 the boy's trash cart with flies */
export const fxPhoto = (p, k = 0) => {
  const g = p.g;
  p.poly([[16, 16], [584, 16], [584, 464], [16, 464]], k ? "#8a6a4a" : "#d8a33c", 10); p.poly([[52, 52], [548, 52], [548, 428], [52, 428]], k ? "#cfe0c8" : "#cfe6f6", 6);
  if (!k) {
    p.poly([[120, 200], [480, 200], [480, 400], [120, 400]], "#f3d9b8", 6); p.poly([[100, 150], [500, 150], [480, 205], [120, 205]], "#c9273f", 6);
    for (let i = 0; i < 6; i++) p.poly([[120 + i * 60, 150], [150 + i * 60, 150], [150 + i * 60, 205], [120 + i * 60, 205]], "#fbf6e2", 0);
    p.poly([[160, 250], [280, 250], [280, 400], [160, 400]], "#9fd0e8", 5); p.poly([[320, 250], [440, 250], [440, 340], [320, 340]], "#9fd0e8", 5);
    tx(g, "कैफ़े", 300, 112, 64, "#c9273f", "center", 800);
    for (const [x, y, s] of [[90, 90, 30], [510, 100, 24], [500, 380, 20]]) p.poly([[x, y - s], [x + s * 0.3, y - s * 0.3], [x + s, y], [x + s * 0.3, y + s * 0.3], [x, y + s], [x - s * 0.3, y + s * 0.3], [x - s, y], [x - s * 0.3, y - s * 0.3]], "#f6c23e", 3);
  } else {
    p.poly([[140, 300], [440, 300], [440, 340], [140, 340]], "#a8733a", 6); for (const x of [190, 390]) p.ell(x, 370, 38, 38, "#3a2a20", 6);
    p.stroke([[440, 315], [520, 270]], 12, "#8a5a34");
    for (const [x, y, c] of [[180, 270, "#4f7ab0"], [240, 255, "#9aa4b0"], [300, 268, "#6a9e5a"], [360, 250, "#c9a66a"], [400, 275, "#d8342f"], [270, 225, "#e0702e"]]) p.ell(x, y, 42, 30, c, 5);
    for (const [x, y] of [[200, 160], [310, 130], [420, 175]]) { p.ell(x, y, 10, 8, "#23262f", 0); p.ell(x - 9, y - 9, 9, 6, "#dfe9f4", 2); p.ell(x + 9, y - 9, 9, 6, "#dfe9f4", 2); }
  }
};
/** a photo feed on a phone (no app branding), 600 x 1000; t counts likes up */
export const fxFeed = (p, t = 1) => {
  const g = p.g;
  p.poly([[20, 20], [580, 20], [580, 980], [20, 980]], "#23262f", 10); p.poly([[48, 70], [552, 70], [552, 930], [48, 930]], "#fbfbfd", 4);
  p.ell(100, 130, 30, 30, "#e0702e", 4); tx(g, "कैफ़े ओपनिंग", 150, 132, 40, "#23262f", "left", 800);
  p.poly([[60, 180], [540, 180], [540, 640], [60, 640]], "#f3d9b8", 0);
  p.poly([[60, 180], [540, 180], [540, 260], [60, 260]], "#c9273f", 0); tx(g, "कैफ़े", 300, 222, 54, "#fbf6e2", "center", 800);
  for (let i = 0; i < 6; i++) { const x = 110 + i * 78, c = ["#6b4fb0", "#2f8a8a", "#c9506a", "#5a8a4a", "#e0702e", "#4f7ab0"][i]; p.ell(x, 470, 30, 30, "#c98f62", 3); p.poly([[x - 34, 505], [x + 34, 505], [x + 40, 640], [x - 40, 640]], c, 3); }
  for (let i = 0; i < 9; i++) { const x = 90 + i * 52; p.ell(x, 300 + (i % 2) * 22, 14, 18, ["#f1c94a", "#ef4e6f", "#4fa8d8"][i % 3], 2); }
  const hp = []; for (let i = 0; i < 40; i++) { const a = (i / 40) * Math.PI * 2, x = 16 * Math.sin(a) ** 3, y = -(13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a)); hp.push([110 + x * 2.6, 712 + y * 2.6]); }
  p.poly(hp, "#ef4e6f", 4); tx(g, `${Math.round(120 + t * 4880).toLocaleString("en-IN")}`, 170, 714, 46, "#23262f", "left", 800, "Arial");
  for (const [y, w] of [[790, 380], [840, 300], [890, 340]]) { p.ell(90, y, 18, 18, "#cfd8e6", 0); p.poly([[124, y - 12], [124 + w, y - 12], [124 + w, y + 12], [124, y + 12]], "#e6eaf0", 0); }
  for (const [x, y] of [[480, 820], [430, 880]]) tx(g, "🔥", x, y, 40, "#e0702e", "center", 700, "Arial");
};
/** top-down compost pit, 900 x 640: t wriggle phase, k 0 fresh peels -> 1 black compost */
export const fxPit = (p, t = 0, k = 0, n = 9) => {
  const g = p.g, mix = (a, b) => { const A = parseInt(a.slice(1), 16), B = parseInt(b.slice(1), 16), c = (s) => Math.round(((A >> s) & 255) * (1 - k) + ((B >> s) & 255) * k); return `rgb(${c(16)},${c(8)},${c(0)})`; };
  p.poly([[10, 10], [890, 10], [890, 630], [10, 630]], "#a8503a", 10); p.poly([[60, 60], [840, 60], [840, 580], [60, 580]], mix("#7a5636", "#2a1d18"), 6);
  for (let i = 0; i < 26; i++) { const x = 70 + ((i * 197) % 760) + 20, y = 80 + ((i * 131) % 470) + 10; g.fillStyle = mix("#5e4028", "#1a1210"); g.beginPath(); g.ellipse(x, y, 34, 18, i, 0, 7); g.fill(); }
  if (k < 0.98) { g.globalAlpha = 1 - k; for (let i = 0; i < 22; i++) { const x = 100 + ((i * 263) % 700), y = 100 + ((i * 157) % 420), c = ["#f09a2e", "#6fb04a", "#f1c94a", "#9a4fa0", "#d8342f"][i % 5]; p.ell(x, y, 38, 16, c, 4); } g.globalAlpha = 1; }
  for (let i = 0; i < n; i++) { const x0 = 140 + ((i * 251) % 620), y0 = 130 + ((i * 173) % 380), pts = []; for (let j = 0; j < 14; j++) { const s = j / 13; pts.push([x0 + s * 120 * Math.cos(i), y0 + s * 120 * Math.sin(i) + 14 * Math.sin(s * 9 + t * 6.28 * 2 + i)]); } p.line(pts, "#e88a9a", 16); p.ell(pts[13][0], pts[13][1], 9, 9, "#d86a7a", 3); }
  if (k > 0.5) { g.globalAlpha = (k - 0.5) * 2; for (let i = 0; i < 7; i++) { const x = 150 + i * 100, y = 140 + (i % 3) * 140; p.poly([[x, y - 26], [x + 8, y - 8], [x + 26, y], [x + 8, y + 8], [x, y + 26], [x - 8, y + 8], [x - 26, y], [x - 8, y - 8]], "#fff6c8", 2); } g.globalAlpha = 1; }
};
/** pleasant smell swirls, 300 x 500, t phase */
export const fxSmell = (p, t = 0) => { for (let i = 0; i < 3; i++) { const s = (t + i / 3) % 1, pts = []; for (let j = 0; j < 20; j++) { const u = j / 19; pts.push([80 + i * 70 + 26 * Math.sin(u * 8 + s * 6), 460 - u * 360 - s * 40]); } p.g.globalAlpha = Math.sin(s * Math.PI); p.line(pts, "#9fe0a8", 12); p.ell(pts[19][0], pts[19][1], 14, 10, "#f6a8c8", 3); } p.g.globalAlpha = 1; };
/** a stack of n gold coins with a rupee, 300 x 420 */
export const fxCoins = (p, n = 6) => { for (let i = 0; i < n; i++) { const y = 380 - i * 34; p.ell(150, y + 12, 110, 34, "#b8862a", 5); p.poly([[40, y], [260, y], [260, y + 12], [40, y + 12]], "#b8862a", 0); p.ell(150, y, 110, 34, "#f1c94a", 5); } const y = 380 - (n - 1) * 34; p.ell(150, y, 70, 20, null, 3); tx(p.g, "₹", 150, y + 2, 40, "#8a5a1a", "center", 900, "Arial"); };
/** the shop board, 1000 x 440 */
export const fxBoard = (p, a = "कचरा सेठ", b = "ऑर्गेनिक खाद") => {
  const g = p.g; p.poly([[14, 14], [986, 14], [986, 426], [14, 426]], "#1f6a3f", 12); p.poly([[40, 40], [960, 40], [960, 400], [40, 400]], null, 5);
  tx(g, a, 500, 165, 150, "#ffe9b0", "center", 900); tx(g, b, 500, 320, 96, "#fbf6e2", "center", 800);
  for (const x of [110, 890]) { p.ell(x, 300, 36, 22, "#6fb04a", 4); p.stroke([[x, 300], [x, 350]], 8, "#3a6a2a"); }
};
/** choice card, 560 x 640: v 0 cafe cup, 1 trash cart */
export const fxChoice = (p, v = 0) => {
  const g = p.g; p.poly([[20, 20], [540, 20], [540, 620], [20, 620]], v ? "#2f6a4a" : "#7a2230", 10);
  if (!v) { p.poly([[170, 200], [390, 200], [370, 420], [190, 420]], "#fbf6e2", 8); p.arc(395, 290, 50, 60, -80, 80, 16, "#fbf6e2"); p.ell(280, 205, 110, 22, "#7a4a2a", 6); for (const x of [230, 280, 330]) p.line([[x, 170], [x + 14, 140], [x, 110], [x + 14, 80]], "#fbf6e2", 8); }
  else { p.poly([[110, 300], [450, 300], [450, 360], [110, 360]], "#a8733a", 7); for (const x of [170, 390]) p.ell(x, 400, 46, 46, "#23262f", 7); p.stroke([[450, 320], [510, 270]], 14, "#c9a66a"); for (const [x, y, c] of [[160, 265, "#4f7ab0"], [230, 250, "#9aa4b0"], [300, 262, "#6fb04a"], [370, 245, "#c9a66a"], [420, 270, "#f09a2e"]]) p.ell(x, y, 46, 34, c, 5); }
  tx(g, v ? "कचरा" : "कैफ़े", 280, 530, 110, "#ffe9b0", "center", 900);
};


// ---------------- car wash story ----------------
/** a lit window with a face, 500 x 560: who 0 mom yelling, 1 kid watching, 2 kid sad night; night = warm interior */
export const fxWindow = (p, who = 0, night = 0, talk = 0) => {
  const g = p.g;
  p.poly([[20, 20], [480, 20], [480, 540], [20, 540]], "#f4efe2", 10);
  p.poly([[50, 50], [450, 50], [450, 510], [50, 510]], night ? "#f2c878" : "#bcd8ec", 6);
  g.save(); g.beginPath(); g.rect(52, 52, 396, 456); g.clip();
  const skin = "#e0b088", hx = 250, hy = who ? 330 : 270, R = who ? 92 : 108, hair = who ? "#5a3a24" : "#6a3a24";
  p.poly([[hx - 150, 520], [hx - 130, hy + R + 10], [hx + 130, hy + R + 10], [hx + 150, 520]], who ? "#f0c23e" : "#5f9a6a", 8);
  if (!who) p.ell(hx, hy - 10, R * 1.12, R * 1.1, hair, 8);
  p.ell(hx, hy, R, R * 1.06, skin, 8);
  if (who) { p.poly([[hx - R, hy - 30], [hx - R + 10, hy - R - 6], [hx + R - 10, hy - R - 6], [hx + R, hy - 30], [hx + 40, hy - R + 30], [hx - 50, hy - R + 34]], hair, 6); }
  else p.poly([[hx - R - 6, hy + 10], [hx - R, hy - R + 10], [hx + R, hy - R + 10], [hx + R + 6, hy + 10], [hx + 60, hy - R + 40], [hx - 70, hy - R + 40]], hair, 6);
  const ey = hy - 4; for (const s of [-1, 1]) { p.ell(hx + s * 34, ey, 9, 12, "#241726", 0); if (!who) p.stroke([[hx + s * 18, ey - 30], [hx + s * 52, ey - 22 - (s > 0 ? 0 : 0)]], 7, "#241726"); else p.stroke([[hx + s * 20, ey - 22], [hx + s * 48, ey - 30]], 6, "#241726"); }
  if (!who) { if (talk) p.ell(hx, hy + 50, 26, 22 + 10 * talk, "#8a2a30", 6); else p.stroke([[hx - 20, hy + 50], [hx + 20, hy + 50]], 7, "#241726"); }
  else if (who === 1) p.arc(hx, hy + 52, 16, 8, 200, 340, 6, "#241726"); else p.stroke([[hx - 16, hy + 50], [hx + 16, hy + 50]], 6, "#241726");
  g.restore();
  p.poly([[244, 50], [256, 50], [256, 510], [244, 510]], "#f4efe2", 0); p.poly([[50, 274], [450, 274], [450, 286], [50, 286]], "#f4efe2", 0);
  g.globalAlpha = 0.25; g.fillStyle = "#ffffff"; g.beginPath(); g.moveTo(70, 70); g.lineTo(170, 70); g.lineTo(70, 200); g.fill(); g.globalAlpha = 1;
};
/** a hose stream: nozzle at left, arcs down to a splash at right, 640 x 420; t phase */
export const fxHose = (p, t = 0) => {
  const g = p.g, pts = []; for (let i = 0; i <= 24; i++) { const s = i / 24; pts.push([20 + s * 520, 70 + s * s * 300 + 6 * Math.sin(s * 14 + t * 30)]); }
  g.globalAlpha = 0.75; p.line(pts, "#cfe8fb", 16); g.globalAlpha = 0.95; p.line(pts, "#9ccdf7", 6);
  for (let i = 0; i < 14; i++) { const k = ((t * 3 + i / 14) % 1), a = -0.2 - (i % 7) * 0.4, x = 540 + Math.cos(a) * 90 * k * (i % 2 ? 1 : -0.6), y = 370 + Math.sin(a) * 120 * k + 160 * k * k; g.globalAlpha = 1 - k; p.ell(x, y, 7, 9, "#9ccdf7", 2); }
  g.globalAlpha = 1;
};
/** drops running down a face, 300 x 300; t phase */
export const fxDrops = (p, t = 0, n = 7) => { for (let i = 0; i < n; i++) { const x = 40 + ((i * 97) % 220), y = ((i * 61 + t * 300 * (0.6 + (i % 3) * 0.2)) % 260) + 20, s = 9 + (i % 3) * 3; p.poly([[x, y - s * 1.8], [x + s, y], [x, y + s], [x - s, y]], "#a8d6fa", 2.5); p.ell(x - s * 0.3, y - s * 0.2, s * 0.25, s * 0.35, "#ffffff", 0); } };
/** soap foam bubbles, 400 x 300; t phase */
export const fxFoam = (p, t = 0) => { for (let i = 0; i < 16; i++) { const x = 30 + ((i * 131) % 340), y = 240 - ((i * 47 + t * 160) % 220), r = 12 + (i % 4) * 7; p.g.globalAlpha = 0.9; p.ell(x, y, r, r, "rgba(240,248,255,0.85)", 3); p.ell(x - r * 0.35, y - r * 0.35, r * 0.25, r * 0.2, "#ffffff", 0); } p.g.globalAlpha = 1; };

// ---------------- the Greek "thank you" story ----------------
const GF = '"Kohinoor Devanagari", "Helvetica Neue", Arial, sans-serif';
/** whispered words: a soft glow with glowing text, 800 x 300 */
export const fxWhisper = (p, text = "σ' αγαπώ", k = 1) => {
  const g = p.g, gr = g.createRadialGradient(400, 150, 0, 400, 150, 380); gr.addColorStop(0, `rgba(255,214,150,${0.55 * k})`); gr.addColorStop(1, "rgba(255,180,120,0)"); g.fillStyle = gr; g.fillRect(0, 0, 800, 300);
  g.font = `italic 700 104px Georgia, "Times New Roman", serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 14; g.strokeStyle = "rgba(60,30,60,0.85)"; g.globalAlpha = k; g.strokeText(text, 400, 150); g.fillStyle = "#fff4d8"; g.fillText(text, 400, 150); g.globalAlpha = 1;
};
/** translator app on a phone (no branding), 600 x 1100; k reveals the result */
export const fxTranslate = (p, typed = 1, k = 0) => {
  const g = p.g; p.poly([[20, 20], [580, 20], [580, 1080], [20, 1080]], "#1d1b24", 10); p.poly([[46, 80], [554, 80], [554, 1020], [46, 1020]], "#f6f7fb", 4);
  p.poly([[46, 80], [554, 80], [554, 190], [46, 190]], "#3a6ea5", 0); tx(g, "Translate", 300, 136, 50, "#ffffff", "center", 800, GF);
  p.poly([[70, 220], [530, 220], [530, 300], [70, 300]], "#e6eaf2", 3); tx(g, "Greek  →  English", 300, 262, 40, "#3a4250", "center", 700, GF);
  p.poly([[70, 330], [530, 330], [530, 560], [70, 560]], "#ffffff", 4); const s = "σ' αγαπώ".slice(0, Math.round(8 * typed)); g.font = "italic 700 76px Georgia, serif"; g.textAlign = "center"; g.fillStyle = "#23262f"; g.fillText(s, 300, 450);
  if (typed < 1) p.stroke([[300 + g.measureText(s).width / 2 + 8, 410], [300 + g.measureText(s).width / 2 + 8, 490]], 5, "#3a6ea5");
  p.poly([[70, 600], [530, 600], [530, 860], [70, 860]], k > 0 ? "#fff1f4" : "#ffffff", 4);
  if (k > 0) { g.globalAlpha = Math.min(1, k); tx(g, "I love you", 300, 715, 82, "#d8263a", "center", 900, GF); const hp = []; for (let i = 0; i < 40; i++) { const a = (i / 40) * Math.PI * 2, x = 16 * Math.sin(a) ** 3, y = -(13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a)); hp.push([300 + x * 2.2, 805 + y * 2.2]); } p.poly(hp, "#ef4e6f", 3); g.globalAlpha = 1; }
};
/** calendar page, 600 x 700 */
export const fxCalPage = (p, label = "WEEK 1", top = "#d8263a") => { const g = p.g; p.poly([[20, 40], [580, 40], [580, 680], [20, 680]], "#fbf8f2", 8); p.poly([[20, 40], [580, 40], [580, 210], [20, 210]], top, 8); for (const x of [150, 450]) { p.ell(x, 40, 22, 22, "#9aa4b0", 5); } tx(g, label.split(" ")[0], 300, 128, 70, "#ffffff", "center", 900, GF); tx(g, label.split(" ")[1] || "", 300, 440, 260, "#23262f", "center", 900, GF); };
/** thought cloud with a word, 900 x 600 */
export const fxThought = (p, text = "a prayer?") => { const g = p.g, pts = []; for (let i = 0; i < 90; i++) { const a = (i / 90) * Math.PI * 2, r = 250 + 20 * Math.sin(a * 9); pts.push([450 + r * Math.cos(a) * 1.5, 260 + r * Math.sin(a) * 0.82]); } p.poly(pts, "#fffdf6", 9); for (const [x, y, r] of [[200, 520, 34], [140, 575, 20]]) p.ell(x, y, r, r, "#fffdf6", 7); p.ell(330, 250, 30, 80, "#f7d8b8", 6); p.ell(370, 250, 30, 80, "#f7d8b8", 6); p.stroke([[350, 180], [350, 320]], 5, "#241726"); tx(g, text, 560, 262, 84, "#3a2a4a", "center", 800, GF); };

// ---------------- bees and goats story ----------------
/** a swarm: n bees orbiting, 600 x 600, t phase */
export const fxBees = (p, t = 0, n = 14, seed = 1) => {
  const g = p.g;
  for (let i = 0; i < n; i++) {
    const a = rnd(seed, i) * 6.28 + t * 6.28 * (0.6 + rnd(seed, i + 9) * 0.8) * (i % 2 ? 1 : -1), r = 60 + rnd(seed, i + 20) * 220, x = 300 + Math.cos(a) * r, y = 300 + Math.sin(a * 1.3) * r * 0.7, s = 14 + rnd(seed, i + 30) * 8, dir = Math.cos(a) > 0 ? 1 : -1, fl = Math.sin(t * 200 + i) > 0;
    g.globalAlpha = 0.55; p.ell(x - 4 * dir, y - s * 0.9, s * 0.8, fl ? s * 0.45 : s * 0.25, "#eef6ff", 2); p.ell(x + 6 * dir, y - s * 0.85, s * 0.7, fl ? s * 0.25 : s * 0.4, "#eef6ff", 2); g.globalAlpha = 1;
    p.ell(x, y, s * 1.1, s * 0.75, "#f6c21a", 3.5); for (const k of [-0.35, 0.15]) p.stroke([[x + k * s, y - s * 0.7], [x + k * s, y + s * 0.7]], s * 0.28, "#241726"); p.ell(x + dir * s * 1.0, y - s * 0.1, s * 0.42, s * 0.42, "#241726", 0);
  }
};
/** honey jar, 400 x 520 */
export const fxHoney = (p) => { const g = p.g; p.poly([[110, 60], [290, 60], [290, 110], [110, 110]], "#c9502f", 6); p.poly([[80, 120], [320, 120], [340, 180], [340, 460], [320, 500], [80, 500], [60, 460], [60, 180]], "#f6a31a", 7); p.poly([[80, 140], [320, 140], [330, 190], [70, 190]], "rgba(255,255,255,0.35)", 0); p.poly([[90, 260], [310, 260], [310, 380], [90, 380]], "#fbf6e2", 5); tx(g, "शहद", 200, 322, 70, "#8a4a1a", "center", 900); p.ell(110, 230, 14, 40, "rgba(255,255,255,0.55)", 0); };
/** a hand with n sting bumps, 500 x 640 */
export const fxHand = (p, n = 10) => {
  const g = p.g, sk = "#f7f2ec";
  p.poly([[140, 640], [140, 380], [120, 300], [150, 290], [180, 360], [180, 170], [215, 160], [235, 330], [240, 120], [280, 115], [290, 330], [300, 140], [340, 145], [338, 340], [355, 190], [392, 200], [380, 420], [360, 520], [340, 640]], sk, 9);
  const P2 = [[210, 470], [280, 430], [320, 500], [250, 540], [200, 230], [260, 200], [320, 230], [370, 270], [160, 400], [300, 590]];
  for (let i = 0; i < Math.min(n, 10); i++) { const [x, y] = P2[i]; p.ell(x, y, 22, 20, "#f06a6a", 4); p.ell(x - 5, y - 5, 7, 6, "#ffb0b0", 0); p.dot(x, y, 4, "#8a1a2a"); }
  if (n > 0) { tx(g, String(Math.min(n, 10)), 420, 90, 110, "#d8263a", "center", 900, "Arial"); }
};
/** a bee flying flower to flower with a dotted trail, 1000 x 520, t 0..1 */
export const fxPollen = (p, t = 0) => {
  const g = p.g, fl = (x, y) => { for (let i = 0; i < 4; i++) { const a = i * 1.57 + 0.4; p.ell(x + Math.cos(a) * 34, y + Math.sin(a) * 34, 30, 30, "#ffd21a", 5); } p.ell(x, y, 22, 22, "#e0702e", 5); p.stroke([[x, y + 40], [x, y + 200]], 10, "#3f8f3a"); };
  fl(140, 300); fl(860, 300);
  const pt = (u) => [140 + 720 * u, 280 - Math.sin(u * Math.PI) * 220];
  for (let i = 0; i <= 30 * t; i++) { const [x, y] = pt(i / 30); p.ell(x, y, 6, 6, "#f6e8a8", 0); }
  for (let i = 0; i < 8; i++) { const u = (i / 8) * t, [x, y] = pt(u); p.ell(x + Math.sin(i * 3) * 18, y + 26 + Math.cos(i * 5) * 10, 6, 6, "#ffcc1a", 0); }
  const [bx, by] = pt(t); p.ell(bx - 6, by - 26, 18, 12, "#eef6ff", 3); p.ell(bx + 8, by - 24, 16, 8, "#eef6ff", 3); p.ell(bx, by, 30, 21, "#f6c21a", 4); for (const k of [-9, 5]) p.stroke([[bx + k, by - 19], [bx + k, by + 19]], 8, "#241726"); p.ell(bx + 28, by - 3, 12, 12, "#241726", 0);
};
/** confetti / petals falling, 600 x 1000, t phase */
export const fxConfetti = (p, t = 0, seed = 2, petals = 0) => { const g = p.g, C = petals ? ["#ffd21a", "#f6c21a", "#ffe46a", "#f09a2e"] : ["#ef4e6f", "#ffd21a", "#4fa8d8", "#5fc08a", "#b06fd8", "#ffffff"]; for (let i = 0; i < 70; i++) { const x = rnd(seed, i) * 600 + Math.sin(t * 6 + i) * 20, y = ((rnd(seed, i + 70) + t * (0.5 + rnd(seed, i + 140) * 0.6)) % 1) * 1000, a = t * 9 + i; g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = C[i % C.length]; if (petals) { g.beginPath(); g.ellipse(0, 0, 10, 6, 0, 0, 7); g.fill(); } else g.fillRect(-9, -5 * Math.abs(Math.cos(a)), 18, 10 * Math.abs(Math.cos(a)) + 1); g.restore(); } };
/** goat with an Eid marigold garland, 520 x 420 */
export const fxGoatG = (p, v = 0, t = 0, gar = 0) => { fxGoat(p, v, t); if (gar) { for (let i = 0; i < 9; i++) { const a = 0.2 + (i / 8) * 2.6, x = 372 + Math.cos(a) * 34, y = 190 + Math.sin(a) * 30; p.ell(x, y, 11, 11, i % 2 ? "#f09a2e" : "#ffd21a", 3); } } };

// ===================== "Doosra Batua" props + inserts =====================
const walletS = (p, x, y, u, col, s = 1) => { const w = 17 * u * s, h = 12 * u * s; p.poly([[x - w, y - h], [x + w, y - h], [x + w, y + h], [x - w, y + h]], col, 2.4 * u); p.poly([[x - w + 3 * u, y - h + 3 * u], [x + w - 3 * u, y - h + 3 * u], [x + w - 3 * u, y + h - 3 * u], [x - w + 3 * u, y + h - 3 * u]], null, 0.9 * u); p.stroke([[x, y - h], [x, y + h]], 1.2 * u, mix(col, INK, 0.4)); };
const XPROP = {
  wallet: (p, x, y, u) => walletS(p, x, y - 6 * u, u, "#8a5a34"),
  walletOpen: (p, x, y, u) => { walletS(p, x - 15 * u, y - 6 * u, u, "#8a5a34", 0.9); walletS(p, x + 15 * u, y - 6 * u, u, "#7a4a2a", 0.9); for (let i = 0; i < 3; i++) p.poly([[x - 26 * u + i * 4 * u, y - 24 * u], [x - 10 * u + i * 4 * u, y - 24 * u], [x - 10 * u + i * 4 * u, y - 10 * u], [x - 26 * u + i * 4 * u, y - 10 * u]], "#b7a0d8", 1.2 * u); },
  wallet2: (p, x, y, u) => walletS(p, x, y - 6 * u, u, "#7a3e36", 0.85),
  atm: (p, x, y, u) => { p.poly([[x - 19 * u, y - 26 * u], [x + 19 * u, y - 26 * u], [x + 19 * u, y - 2 * u], [x - 19 * u, y - 2 * u]], "#2f5f8a", 2.2 * u); p.poly([[x - 13 * u, y - 20 * u], [x - 5 * u, y - 20 * u], [x - 5 * u, y - 14 * u], [x - 13 * u, y - 14 * u]], "#e2c25a", 1 * u); },
  pants: (p, x, y, u) => { const c = "#4a4a55"; p.poly([[x - 26 * u, y - 4 * u], [x + 26 * u, y - 4 * u], [x + 30 * u, y + 70 * u], [x + 6 * u, y + 72 * u], [x, y + 18 * u], [x - 6 * u, y + 72 * u], [x - 30 * u, y + 70 * u]], c, 2.6 * u); p.stroke([[x - 26 * u, y + 4 * u], [x + 26 * u, y + 4 * u]], 1.4 * u, mix(c, INK, 0.5)); p.stroke([[x + 10 * u, y + 10 * u], [x + 20 * u, y + 26 * u]], 1.4 * u, mix(c, INK, 0.5)); },
  ladle: (p, x, y, u) => { p.stroke([[x, y], [x + 4 * u, y - 46 * u]], 2.6 * u, "#9aa4b0"); p.ell(x + 5 * u, y - 50 * u, 9 * u, 6 * u, "#c8d0da", 2 * u); },
  tiffin: (p, x, y, u) => { for (let i = 0; i < 3; i++) p.poly([[x - 16 * u, y - 10 * u - i * 12 * u], [x + 16 * u, y - 10 * u - i * 12 * u], [x + 16 * u, y + 1 * u - i * 12 * u], [x - 16 * u, y + 1 * u - i * 12 * u]], "#c8d0da", 1.8 * u); p.stroke([[x - 10 * u, y - 46 * u], [x, y - 52 * u], [x + 10 * u, y - 46 * u]], 2 * u, "#8a96a4"); },
  envS: (p, x, y, u) => { p.poly([[x - 15 * u, y - 18 * u], [x + 15 * u, y - 18 * u], [x + 15 * u, y + 2 * u], [x - 15 * u, y + 2 * u]], "#efe2c2", 2 * u); p.stroke([[x - 15 * u, y - 18 * u], [x, y - 8 * u], [x + 15 * u, y - 18 * u]], 1.2 * u, "#a8946a"); },
  receipt: (p, x, y, u) => { p.poly([[x - 13 * u, y - 34 * u], [x + 13 * u, y - 34 * u], [x + 13 * u, y + 2 * u], [x - 13 * u, y + 2 * u]], "#fbf8ee", 2 * u); for (const d of [-28, -22, -16, -10]) p.stroke([[x - 8 * u, y + d * u], [x + 8 * u, y + d * u]], 1 * u, "#8f8878"); },
};
const HD = '"Kohinoor Devanagari", "Devanagari Sangam MN", sans-serif';
const wtx = (g, t, x, y, sz, col, al = "center", wt = 700, f = HD) => { g.font = `${wt} ${sz}px ${f}`; g.fillStyle = col; g.textAlign = al; g.textBaseline = "middle"; g.fillText(t, x, y); };
/** big wallet insert, 1000 x 760. k: 0 closed .. 1 open; c: ATM card out; cash: notes in the first wallet; dark: second wallet colours */
export const fxWallet = (p, k = 0, c = 0, dark = 0, cash = 0) => {
  const g = p.g, A = dark ? "#7a3e36" : "#8a5a34", B = dark ? "#5a2c28" : "#6a4226", cx = 500, cy = 470, h = 230, w = 300;
  const st = (pts) => { g.setLineDash([14, 12]); p.poly(pts, null, 3.5); g.setLineDash([]); };
  if (k < 0.02) { p.poly([[cx - w, cy - h], [cx + w, cy - h], [cx + w, cy + h], [cx - w, cy + h]], A, 9); st([[cx - w + 22, cy - h + 22], [cx + w - 22, cy - h + 22], [cx + w - 22, cy + h - 22], [cx - w + 22, cy + h - 22]]); p.stroke([[cx - w + 10, cy - h + 40], [cx - w + 10, cy + h - 40]], 6, mix(A, "#ffffff", 0.2)); return; }
  const rw = w * (2 * k - 1);
  // left panel (fixed), right panel swings open
  const L = [[cx - w, cy - h], [cx, cy - h], [cx, cy + h], [cx - w, cy + h]];
  if (cash) for (let i = 0; i < 4; i++) p.poly([[cx - w + 34 + i * 10, cy - h - 60 + i * 6], [cx - 30 + i * 10, cy - h - 60 + i * 6], [cx - 30 + i * 10, cy + 40], [cx - w + 34 + i * 10, cy + 40]], i % 2 ? "#b7a0d8" : "#a48cc9", 4);
  if (c > 0) { const y0 = cy - 60 - 330 * c, x0 = cx - w + 50; p.g.save(); p.poly([[x0, y0], [x0 + 420, y0], [x0 + 420, y0 + 260], [x0, y0 + 260]], "#2f5f8a", 7); p.poly([[x0 + 40, y0 + 70], [x0 + 110, y0 + 70], [x0 + 110, y0 + 125], [x0 + 40, y0 + 125]], "#e2c25a", 4); wtx(g, "•••• 4821", x0 + 400, y0 + 200, 40, "#e6ebf0", "right", 700, "Arial"); p.g.restore(); }
  p.poly(L, B, 9); p.poly([[cx - w + 30, cy - 40], [cx - 30, cy - 40], [cx - 30, cy + h - 30], [cx - w + 30, cy + h - 30]], A, 6);
  st([[cx - w + 46, cy - 20], [cx - 46, cy - 20], [cx - 46, cy + h - 46], [cx - w + 46, cy + h - 46]]);
  if (rw > 0) { const R = [[cx, cy - h], [cx + rw, cy - h + 10 * (1 - k)], [cx + rw, cy + h - 10 * (1 - k)], [cx, cy + h]]; p.poly(R, A, 9); st([[cx + 22, cy - h + 22], [cx + rw - 22, cy - h + 22], [cx + rw - 22, cy + h - 22], [cx + 22, cy + h - 22]]); }
  else { const R = [[cx, cy - h], [cx + rw, cy - h + 20], [cx + rw, cy + h - 20], [cx, cy + h]]; p.poly(R, mix(A, INK, 0.15), 9); }
};
/** ATM card close-up with handwriting appearing, 1000 x 640. w 0..1 */
export const fxAtm = (p, w = 0) => {
  const g = p.g; g.save(); g.beginPath(); g.roundRect(30, 30, 940, 580, 46); g.fillStyle = "#2f5f8a"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke(); g.clip();
  g.fillStyle = "rgba(255,255,255,0.08)"; g.beginPath(); g.ellipse(820, 120, 360, 200, -0.4, 0, 7); g.fill();
  p.poly([[110, 150], [250, 150], [250, 260], [110, 260]], "#e2c25a", 5); for (const y of [187, 223]) p.stroke([[110, y], [250, y]], 3, "#a8892a"); p.stroke([[180, 150], [180, 260]], 3, "#a8892a");
  wtx(g, "4821  ••••  ••••  0937", 110, 340, 54, "#e6ebf0", "left", 700, "Menlo, monospace");
  // the pen line on a white strip
  p.poly([[90, 420], [910, 420], [910, 560], [90, 560]], "#f6f1e4", 4);
  g.save(); g.beginPath(); g.rect(90, 400, 820 * w, 180); g.clip(); wtx(g, "सिर्फ़ मुसीबत के लिए", 500, 494, 86, "#1f3f9a", "center", 600, '"Kohinoor Devanagari", "Devanagari MT", sans-serif'); g.restore();
  g.restore();
  if (w > 0 && w < 1) { const x = 120 + 780 * w; p.poly([[x, 500], [x + 22, 470], [x + 160, 300], [x + 190, 330], [x + 50, 500], [x, 520]], "#c9273f", 5); p.poly([[x, 500], [x + 22, 470], [x + 40, 490], [x, 520]], "#e6ebf0", 4); }
};
/** phone call screen, 600 x 1200. mode 0: calling, switched off; 1: friend on call */
export const fxCall = (p, mode = 0, name = "भैया", t = 0) => {
  const g = p.g, X = 26, Y = 26, SW = 548, SH = 1148;
  g.beginPath(); g.roundRect(6, 6, 588, 1188, 66); g.fillStyle = "#17181f"; g.fill(); g.lineWidth = 10; g.strokeStyle = "#241726"; g.stroke();
  g.save(); g.beginPath(); g.roundRect(X, Y, SW, SH, 46); g.clip(); g.fillStyle = mode === 0 ? "#2a1e2a" : "#16324a"; g.fillRect(X, Y, SW, SH);
  g.beginPath(); g.arc(300, 300, 96, 0, 7); g.fillStyle = "#8c9aa8"; g.fill(); g.beginPath(); g.arc(300, 276, 36, 0, 7); g.fillStyle = "#e6ebf0"; g.fill(); g.beginPath(); g.ellipse(300, 352, 58, 40, 0, Math.PI, 0); g.fill();
  wtx(g, name, 300, 470, 70, "#fff", "center", 800);
  if (mode === 2) { wtx(g, "इनकमिंग कॉल…", 300, 560, 44, "#c8ccd6"); const r = 1 + 0.08 * Math.sin(t * 9); g.beginPath(); g.arc(300, 1000, 84 * r, 0, 7); g.fillStyle = "#2f9a5a"; g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 22; g.lineCap = "round"; g.beginPath(); g.arc(300, 1010, 50, Math.PI * 1.15, Math.PI * 1.85); g.stroke(); g.restore(); return; }
  if (mode === 0) { wtx(g, "कॉल हो रही है…", 300, 560, 44, "#c8ccd6"); if (t > 0.5) { g.beginPath(); g.roundRect(70, 640, 460, 120, 30); g.fillStyle = "#c9273f"; g.fill(); wtx(g, "स्विच ऑफ़", 300, 702, 64, "#fff", "center", 800); } }
  else { const s = Math.round(t), ss = String(s % 60).padStart(2, "0"); g.font = "800 90px Arial"; g.fillStyle = "#7fe89a"; g.textAlign = "center"; g.fillText(`00:${ss}`, 300, 600); }
  g.beginPath(); g.arc(300, 1000, 84, 0, 7); g.fillStyle = "#e0343f"; g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 22; g.lineCap = "round"; g.beginPath(); g.arc(300, 1030, 58, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
  g.restore();
};
/** salary message on a phone, 600 x 1200 */
export const fxSms = (p, k = 1) => {
  const g = p.g; g.beginPath(); g.roundRect(6, 6, 588, 1188, 66); g.fillStyle = "#17181f"; g.fill(); g.lineWidth = 10; g.strokeStyle = "#241726"; g.stroke();
  g.save(); g.beginPath(); g.roundRect(26, 26, 548, 1148, 46); g.clip(); g.fillStyle = "#e9edf2"; g.fillRect(26, 26, 548, 1148);
  g.fillStyle = "#2f5f8a"; g.fillRect(26, 26, 548, 170); wtx(g, "बैंक", 300, 128, 60, "#fff", "center", 800);
  if (k > 0) { g.globalAlpha = Math.min(1, k * 2); g.beginPath(); g.roundRect(56, 260, 488, 300, 34); g.fillStyle = "#ffffff"; g.fill(); wtx(g, "सैलरी जमा हुई", 300, 350, 58, "#23262f", "center", 800); g.font = "800 92px Arial"; g.fillStyle = "#1f8a4a"; g.textAlign = "center"; g.fillText("✓", 300, 470); g.globalAlpha = 1; }
  g.restore();
};
/** clay diya with a flickering flame, 300 x 300 */
export const fxDiya = (p, t = 0) => { const g = p.g, f = 1 + 0.12 * Math.sin(t * 40); const gr = g.createRadialGradient(150, 120, 0, 150, 120, 140); gr.addColorStop(0, "rgba(255,200,90,0.75)"); gr.addColorStop(1, "rgba(255,160,40,0)"); g.fillStyle = gr; g.fillRect(0, 0, 300, 300); p.poly([[40, 190], [260, 190], [220, 260], [80, 260]], "#b8602f", 6); p.ell(150, 190, 110, 26, "#d8803f", 6); p.ell(150, 190, 70, 14, "#5a2a1a", 0); g.beginPath(); g.moveTo(150, 186); g.quadraticCurveTo(118, 150, 150, 186 - 90 * f); g.quadraticCurveTo(182, 150, 150, 186); g.fillStyle = "#ffcf4a"; g.fill(); g.beginPath(); g.moveTo(150, 184); g.quadraticCurveTo(136, 160, 150, 184 - 48 * f); g.quadraticCurveTo(164, 160, 150, 184); g.fillStyle = "#fff4c8"; g.fill(); };
/** "haan / nahin" comment card, 900 x 520 */
export const fxYesNo = (p, k = 0) => { const g = p.g, pts = []; for (let i = 0; i < 64; i++) { const a = (i / 64) * Math.PI * 2; pts.push([450 + 410 * Math.cos(a), 230 + 190 * Math.sin(a)]); } p.poly([[250, 380], [380, 400], [200, 500]], "#fffdf6", 8); p.poly(pts, "#fffdf6", 8); g.fillStyle = "#fffdf6"; g.beginPath(); g.moveTo(256, 378); g.lineTo(370, 396); g.lineTo(225, 468); g.closePath(); g.fill();
  const btn = (x, t, c, on) => { g.beginPath(); g.roundRect(x - 150, 160, 300, 140, 40); g.fillStyle = on ? c : "#efe8dc"; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); wtx(g, t, x, 234, 86, on ? "#fff" : "#3a2a4a", "center", 800); };
  btn(260, "हाँ", "#2f8a5a", k > 0.5); btn(640, "नहीं", "#b8343f", false); };
/** card machine, 600 x 820. k: 0 waiting .. 1 paid */
export const fxPos = (p, k = 0) => { const g = p.g; g.beginPath(); g.roundRect(60, 40, 480, 760, 60); g.fillStyle = "#2c303a"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.roundRect(110, 100, 380, 260, 20); g.fillStyle = k > 0.5 ? "#c8f0d0" : "#cfe2f2"; g.fill();
  if (k > 0.5) { g.font = "800 120px Arial"; g.fillStyle = "#1f8a4a"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("✓", 300, 190); wtx(g, "भुगतान सफल", 300, 300, 50, "#1f5a3a", "center", 800); } else { g.font = "800 64px Arial"; g.fillStyle = "#23262f"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹50,000", 300, 230); }
  for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { g.beginPath(); g.roundRect(120 + c * 125, 410 + r * 92, 105, 72, 16); g.fillStyle = r === 3 && c === 2 ? "#3f9a5a" : r === 3 && c === 0 ? "#c9273f" : "#4a505c"; g.fill(); } };
/** inner pocket cutaway: the second wallet slid in deep, 700 x 900. k: hand pushes it in */
export const fxInner = (p, k = 1) => { const g = p.g; g.fillStyle = "#4a4a55"; g.fillRect(0, 0, 700, 900); for (let x = 0; x < 700; x += 24) { g.fillStyle = "rgba(0,0,0,0.06)"; g.fillRect(x, 0, 6, 900); }
  p.poly([[110, 200], [590, 200], [570, 860], [130, 860]], "#d8d0bc", 8); g.setLineDash([16, 12]); p.poly([[130, 220], [570, 220], [552, 840], [148, 840]], null, 4); g.setLineDash([]);
  const y = 260 + 300 * k; p.poly([[200, y], [500, y], [500, y + 220], [200, y + 220]], "#7a3e36", 8); g.setLineDash([12, 10]); p.poly([[220, y + 20], [480, y + 20], [480, y + 200], [220, y + 200]], null, 3); g.setLineDash([]);
  p.poly([[90, 170], [610, 170], [610, 250], [90, 250]], "#4a4a55", 8); p.stroke([[110, 210], [590, 210]], 4, "#2c2c34");
  if (k < 0.98) { p.ell(350, y - 30, 70, 54, "#f7f2ec", 8); for (const d of [-40, -14, 12, 38]) p.ell(350 + d, y + 10, 14, 30, "#f7f2ec", 6); } };

// ===================== "मुफ़्त का फ़ोन" inserts =====================
const phoneBody = (p, scr = "#e9edf2") => { const g = p.g; g.beginPath(); g.roundRect(6, 6, 588, 1188, 66); g.fillStyle = "#17181f"; g.fill(); g.lineWidth = 10; g.strokeStyle = INK; g.stroke(); g.save(); g.beginPath(); g.roundRect(26, 26, 548, 1148, 46); g.clip(); g.fillStyle = scr; g.fillRect(26, 26, 548, 1148); };
/** price: ₹30,000 gets struck through, ₹499 stamps on. 900 x 560, k 0..1 */
export const fxPrice = (p, k = 0) => { const g = p.g;
  g.beginPath(); g.roundRect(40, 30, 820, 230, 40); g.fillStyle = "#fbf6e2"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  g.font = "800 150px Arial"; g.fillStyle = "#5a5a64"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹30,000", 450, 150);
  const s = Math.min(1, Math.max(0, (k - 0.2) / 0.25)); if (s > 0) p.stroke([[110, 175], [110 + 680 * s, 120]], 18, "#c9273f");
  const t = Math.min(1, Math.max(0, (k - 0.55) / 0.2)); if (t > 0) { g.save(); g.translate(560, 410); g.rotate(-0.08); g.scale(0.6 + 0.4 * t + 0.15 * Math.sin(t * Math.PI), 0.6 + 0.4 * t + 0.15 * Math.sin(t * Math.PI)); g.globalAlpha = t; g.beginPath(); g.roundRect(-250, -100, 500, 200, 40); g.fillStyle = "#c9273f"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke(); g.font = "900 150px Arial"; g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹499", 0, 8); g.restore(); } };
/** thought cloud: an opened parcel with a brick inside, 900 x 640 */
export const fxBrick = (p) => { const g = p.g, pts = []; for (let i = 0; i < 90; i++) { const a = (i / 90) * Math.PI * 2, r = 250 + 20 * Math.sin(a * 9); pts.push([450 + r * Math.cos(a) * 1.5, 270 + r * Math.sin(a) * 0.86]); } p.poly(pts, "#fffdf6", 9); for (const [x, y, r] of [[230, 560, 34], [170, 612, 20]]) p.ell(x, y, r, r, "#fffdf6", 7);
  p.poly([[290, 230], [610, 230], [580, 430], [320, 430]], "#c8955a", 8); p.poly([[290, 230], [220, 150], [420, 150], [450, 230]], "#d8a86a", 7); p.poly([[610, 230], [680, 150], [480, 150], [450, 230]], "#b8854a", 7);
  p.poly([[350, 190], [550, 190], [560, 260], [340, 260]], "#b8463a", 7); for (const x of [400, 450, 500]) p.ell(x, 225, 14, 10, "#8a2f2a", 0); p.poly([[320, 250], [580, 250], [580, 300], [320, 300]], "#c8955a", 0); p.stroke([[300, 250], [600, 250]], 8, INK);
  g.font = "900 120px Arial"; g.fillStyle = "#c9273f"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("?", 730, 250); };
/** parcel unboxing, 1000 x 900. k flaps open, ph phone rises, seal shows when ph > 0.6 */
export const fxParcel = (p, k = 0, ph = 0) => { const g = p.g, cx = 500, top = 470;
  p.poly([[230, top], [770, top], [740, 850], [260, 850]], "#c8955a", 9);
  if (ph > 0) { const y = top + 120 - 330 * ph; g.save(); g.beginPath(); g.rect(0, 0, 1000, top + 10); g.rect(240, top, 520, 400); g.clip(); g.translate(cx, y); g.beginPath(); g.roundRect(-110, -200, 220, 400, 30); g.fillStyle = "#1d1f2a"; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.roundRect(-96, -186, 192, 372, 22); const gr = g.createLinearGradient(-96, -186, 96, 186); gr.addColorStop(0, "#4a6ab8"); gr.addColorStop(0.5, "#7a5ab8"); gr.addColorStop(1, "#c86a8a"); g.fillStyle = gr; g.fill(); g.fillStyle = "rgba(255,255,255,0.25)"; g.beginPath(); g.moveTo(-96, -186); g.lineTo(10, -186); g.lineTo(-96, 20); g.fill(); g.restore(); }
  p.poly([[230, top], [770, top], [770, top + 70], [230, top + 70]], "#b8854a", 8);
  const fl = (s) => { const a = k * 2.3, L = 250, x0 = cx + s * 270, ex = x0 - s * Math.cos(a) * L * 0.6, ey = top - Math.sin(a) * L; p.poly([[x0, top], [cx, top], [cx + (ex - x0) * 0.2, ey], [ex, ey]], s < 0 ? "#d8a86a" : "#b8854a", 8); };
  if (k < 0.05) { p.poly([[230, top - 4], [770, top - 4], [770, top + 30], [230, top + 30]], "#d8a86a", 8); p.poly([[460, top - 4], [540, top - 4], [540, top + 30], [460, top + 30]], "#e8d6a8", 4); } else { fl(-1); fl(1); }
  wtx(g, "↑ ↑", 360, 700, 60, "#6a4426", "center", 800, "Arial"); p.poly([[560, 640], [720, 640], [720, 760], [560, 760]], "#fbf6e2", 5); for (const y of [670, 700, 730]) p.stroke([[580, y], [700, y]], 4, "#9a8a6a");
  if (ph > 0.6) { const s = Math.min(1, (ph - 0.6) / 0.25); g.save(); g.translate(cx + 150, top - 330 * ph - 60); g.rotate(-0.15); g.scale(s, s); g.beginPath(); g.roundRect(-130, -48, 260, 96, 22); g.fillStyle = "#2f8a5a"; g.fill(); g.lineWidth = 7; g.strokeStyle = INK; g.stroke(); wtx(g, "सील पैक ✓", 0, 4, 52, "#fff", "center", 800); g.restore(); } };
/** the new phone's home screen, 600 x 1200. sim: tray slides in (screen off until 1); n: apps shown (0..5);
 *  hl: highlight on the System Update icon; eye: that icon turns into an eye; t: message bubbles fly into it */
export const fxHome = (p, n = 5, sim = 1, hl = 0, eye = 0, t = -1) => { const g = p.g;
  phoneBody(p, sim < 1 ? "#101218" : "#2a3a6a");
  if (sim >= 1) { const gr = g.createLinearGradient(0, 0, 600, 1200); gr.addColorStop(0, "#3a4f8a"); gr.addColorStop(1, "#7a5a9a"); g.fillStyle = gr; g.fillRect(26, 26, 548, 1148); g.font = "700 110px Arial"; g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("10:24", 300, 210); }
  const ic = (i, col, lab, draw) => { const x = 135 + (i % 3) * 165, y = 430 + Math.floor(i / 3) * 230; g.beginPath(); g.roundRect(x - 62, y - 62, 124, 124, 30); g.fillStyle = col; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); draw(x, y); wtx(g, lab, x, y + 98, 36, "#fff", "center", 700); return [x, y]; };
  if (sim >= 1) {
    const apps = [["#2f6fa8", "बैंक", (x, y) => { g.font = "900 70px Arial"; g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹", x, y + 4); }],
      ["#3f9a5a", "चैट", (x, y) => { p.ell(x, y - 4, 38, 30, "#fff", 0); p.poly([[x - 26, y + 14], [x - 34, y + 36], [x - 6, y + 22]], "#fff", 0); }],
      ["#d8843a", "फ़ोटो", (x, y) => { p.ell(x - 14, y - 14, 12, 12, "#fff3b0", 0); p.poly([[x - 40, y + 30], [x - 6, y - 8], [x + 14, y + 14], [x + 26, y], [x + 42, y + 30]], "#fff", 0); }],
      ["#8a5ab8", "कैमरा", (x, y) => { p.poly([[x - 40, y - 22], [x + 40, y - 22], [x + 40, y + 30], [x - 40, y + 30]], "#fff", 0); p.ell(x, y + 4, 18, 18, "#8a5ab8", 0); }],
      ["#c9473f", "पेमेंट", (x, y) => { p.poly([[x - 40, y - 24], [x + 40, y - 24], [x + 40, y + 26], [x - 40, y + 26]], "#fff", 0); p.poly([[x - 40, y - 12], [x + 40, y - 12], [x + 40, y], [x - 40, y]], "#c9473f", 0); }]];
    for (let i = 0; i < 5; i++) { const s = Math.max(0, Math.min(1, n - i)); if (s <= 0) continue; g.save(); const x = 135 + (i % 3) * 165, y = 430 + Math.floor(i / 3) * 230, sc = s < 1 ? 0.3 + 0.7 * s + 0.2 * Math.sin(s * Math.PI) : 1; g.translate(x, y); g.scale(sc, sc); g.translate(-x, -y); ic(i, ...apps[i]); g.restore(); }
    // the pre-installed one: grey gear, always there
    const [x, y] = [135 + 2 * 165, 430 + 230];
    if (hl > 0) { g.save(); g.globalAlpha = hl; g.beginPath(); g.arc(x, y, 96, 0, 7); g.fillStyle = "rgba(255,210,90,0.45)"; g.fill(); g.lineWidth = 8; g.strokeStyle = "#ffd25a"; g.stroke(); g.restore(); }
    ic(5, eye > 0.5 ? "#2a1e2a" : "#7a8290", "सिस्टम अपडेट", (cx, cy) => {
      if (eye <= 0.5) { for (let a = 0; a < 8; a++) { const r = a * Math.PI / 4; p.poly([[cx + Math.cos(r - 0.2) * 30, cy + Math.sin(r - 0.2) * 30], [cx + Math.cos(r - 0.14) * 46, cy + Math.sin(r - 0.14) * 46], [cx + Math.cos(r + 0.14) * 46, cy + Math.sin(r + 0.14) * 46], [cx + Math.cos(r + 0.2) * 30, cy + Math.sin(r + 0.2) * 30]], "#e6ebf0", 0); } p.ell(cx, cy, 32, 32, "#e6ebf0", 0); p.ell(cx, cy, 13, 13, "#7a8290", 0); }
      else { const o = Math.min(1, (eye - 0.5) * 3); p.ell(cx, cy, 48, 30 * o + 2, "#fbf6e2", 5); p.ell(cx + 6, cy, 18 * o, 18 * o, "#c9273f", 0); p.ell(cx + 6, cy, 8 * o, 8 * o, "#17110e", 0); }
    });
    if (t >= 0) for (let i = 0; i < 4; i++) { const s = (t * 1.3 + i * 0.25) % 1, bx = lerpN(80 + (i % 2) * 300, x, s * s), by = lerpN(260 - i * 30, y, s * s); g.save(); g.globalAlpha = Math.sin(Math.min(1, s * 1.1) * Math.PI) * 0.95 + 0.05; g.translate(bx, by); g.scale(1 - 0.6 * s, 1 - 0.6 * s); g.beginPath(); g.roundRect(-110, -40, 220, 80, 22); g.fillStyle = "#ffffff"; g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); wtx(g, ["OTP 4821", "OTP 7390", "OTP 1156", "OTP 6042"][i], 0, 4, 40, "#23262f", "center", 800, "Arial"); g.restore(); }
  } else { // SIM tray
    const tx2 = 600 - 260 * sim; g.fillStyle = "#c8ccd6"; g.beginPath(); g.roundRect(tx2 - 60, 520, 330, 150, 20); g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.moveTo(tx2, 545); g.lineTo(tx2 + 120, 545); g.lineTo(tx2 + 150, 575); g.lineTo(tx2 + 150, 645); g.lineTo(tx2, 645); g.closePath(); g.fillStyle = "#e2c25a"; g.fill(); g.stroke(); for (const yy of [575, 610]) p.stroke([[tx2 + 20, yy], [tx2 + 130, yy]], 4, "#a8892a");
    wtx(g, "SIM", 300, 800, 60, "#6a7080", "center", 800, "Arial"); }
  g.restore(); };
const lerpN = (a, b, t) => a + (b - a) * t;
/** bank message on papa's phone, 600 x 1200 */
export const fxDebit = (p, k = 1, bal = 0) => { const g = p.g; phoneBody(p);
  g.fillStyle = "#2f5f8a"; g.fillRect(26, 26, 548, 170); wtx(g, "बैंक", 300, 128, 60, "#fff", "center", 800);
  if (k > 0) { g.globalAlpha = Math.min(1, k * 2); g.beginPath(); g.roundRect(50, 250, 500, 520, 34); g.fillStyle = "#ffffff"; g.fill(); g.lineWidth = 6; g.strokeStyle = "#c9273f"; g.stroke();
    wtx(g, "रवि का खाता", 300, 330, 50, "#5a5a64", "center", 700); wtx(g, "सारी रकम", 300, 420, 64, "#c9273f", "center", 800); wtx(g, "निकाल ली गई", 300, 500, 64, "#c9273f", "center", 800);
    p.stroke([[100, 570], [500, 570]], 4, "#d8d8de"); wtx(g, "शेष:", 190, 670, 56, "#23262f", "center", 700); g.font = "900 96px Arial"; g.fillStyle = "#c9273f"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("₹" + bal.toLocaleString("en-IN"), 390, 672); g.globalAlpha = 1; }
  g.restore(); };
/** "OTP ✗" style chip, 600 x 260 */
export const fxNo = (p, label = "OTP", k = 0) => { const g = p.g; g.beginPath(); g.roundRect(20, 30, 560, 200, 100); g.fillStyle = "#fbf6e2"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke(); wtx(g, label, 210, 136, 90, "#23262f", "center", 800); if (k > 0) { g.save(); g.translate(470, 130); g.scale(k, k); p.ell(0, 0, 70, 70, "#c9273f", 7); p.stroke([[-30, -30], [30, 30]], 16, "#fff"); p.stroke([[30, -30], [-30, 30]], 16, "#fff"); g.restore(); } };
/** the phone screen turns into a masked thief, 600 x 1200. k fades him in */
export const fxThief = (p, k = 1) => { const g = p.g; phoneBody(p, "#101218");
  g.globalAlpha = k; const gr = g.createRadialGradient(300, 560, 0, 300, 560, 520); gr.addColorStop(0, "#5a1a22"); gr.addColorStop(1, "#140a10"); g.fillStyle = gr; g.fillRect(26, 26, 548, 1148);
  p.ell(300, 560, 190, 210, "#2a2a34", 8); p.poly([[110, 480], [490, 480], [500, 600], [100, 600]], "#17110e", 6);
  for (const s of [-1, 1]) { p.ell(300 + s * 80, 540, 46, 30, "#fbf6e2", 5); p.ell(300 + s * 84, 542, 18, 18, "#c9273f", 0); p.ell(300 + s * 84, 542, 8, 8, "#17110e", 0); }
  g.beginPath(); g.moveTo(200, 660); g.quadraticCurveTo(300, 760, 400, 660); g.lineWidth = 12; g.strokeStyle = "#fbf6e2"; g.stroke(); for (const x of [250, 300, 350]) p.stroke([[x, 670 + (x === 300 ? 30 : 18)], [x, 690 + (x === 300 ? 30 : 10)]], 6, "#2a2a34");
  wtx(g, "चोर", 300, 950, 120, "#ff6a6a", "center", 900); g.globalAlpha = 1; g.restore(); };
/** a phone hung on a fishing hook as bait, 600 x 1000. t sways */
export const fxBait = (p, t = 0) => { const g = p.g, sw = Math.sin(t * Math.PI * 2) * 0.06; g.save(); g.translate(300, 0); g.rotate(sw); g.translate(-300, 0);
  p.stroke([[300, 0], [300, 420]], 5, "#e6ebf0"); g.beginPath(); g.moveTo(300, 420); g.lineTo(300, 520); g.arc(260, 520, 40, 0, Math.PI, false); g.lineTo(220, 490); g.lineWidth = 12; g.strokeStyle = "#9aa4b0"; g.stroke(); p.poly([[220, 490], [205, 515], [232, 505]], "#9aa4b0", 0);
  g.save(); g.translate(300, 720); g.rotate(-0.06); g.beginPath(); g.roundRect(-120, -190, 240, 380, 30); g.fillStyle = "#1d1f2a"; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.roundRect(-104, -174, 208, 348, 22); const gr = g.createLinearGradient(-100, -170, 100, 170); gr.addColorStop(0, "#4a6ab8"); gr.addColorStop(1, "#c86a8a"); g.fillStyle = gr; g.fill(); g.restore();
  p.stroke([[260, 540], [300, 560], [300, 540]], 0); p.stroke([[300, 520], [300, 540]], 6, "#e6ebf0");
  g.save(); g.translate(420, 580); g.rotate(0.2); p.poly([[0, 0], [170, 0], [170, 80], [0, 80], [-30, 40]], "#f1cf6a", 6); p.ell(-6, 40, 10, 10, "#fff", 4); wtx(g, "मुफ़्त", 90, 44, 54, "#c9273f", "center", 800); g.restore();
  g.restore(); };
/** helpline card, 900 x 760. k 0..1 reveals the website line */
export const fxHelp = (p, k = 0) => { const g = p.g; g.beginPath(); g.roundRect(30, 30, 840, 700, 60); g.fillStyle = "#fbf6e2"; g.fill(); g.lineWidth = 10; g.strokeStyle = INK; g.stroke();
  g.beginPath(); g.roundRect(30, 30, 840, 150, [60, 60, 0, 0]); g.fillStyle = "#2f5f8a"; g.fill(); wtx(g, "साइबर ठगी? तुरंत कॉल करें", 450, 108, 62, "#fff", "center", 800);
  p.ell(200, 330, 90, 90, "#2f8a5a", 8); g.save(); g.translate(200, 330); g.rotate(-0.5); g.beginPath(); g.roundRect(-20, -55, 40, 110, 16); g.fillStyle = "#fff"; g.fill(); g.restore();
  g.font = "900 190px Arial"; g.fillStyle = "#c9273f"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("1930", 560, 340);
  if (k > 0) { g.globalAlpha = Math.min(1, k); wtx(g, "या शिकायत करें:", 450, 520, 56, "#3a2a4a", "center", 700); g.beginPath(); g.roundRect(110, 570, 680, 110, 30); g.fillStyle = "#e6eef6"; g.fill(); g.lineWidth = 6; g.strokeStyle = "#2f5f8a"; g.stroke(); g.font = "800 66px Arial"; g.fillStyle = "#1f3f7a"; g.fillText("cybercrime.gov.in", 450, 628); g.globalAlpha = 1; } };
/** "share with family" pill, 800 x 240 */
export const fxShare = (p) => { const g = p.g; g.beginPath(); g.roundRect(20, 20, 760, 200, 100); g.fillStyle = "#2f8a5a"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  g.beginPath(); g.moveTo(120, 160); g.quadraticCurveTo(130, 90, 220, 90); g.lineTo(220, 60); g.lineTo(280, 110); g.lineTo(220, 160); g.lineTo(220, 130); g.quadraticCurveTo(160, 125, 120, 160); g.fillStyle = "#fff"; g.fill(); wtx(g, "घरवालों को भेजो", 500, 126, 70, "#fff", "center", 800); };
/** comment question card, 900 x 360 */
export const fxAsk = (p) => { const g = p.g, pts = []; for (let i = 0; i < 64; i++) { const a = (i / 64) * Math.PI * 2; pts.push([450 + 420 * Math.cos(a), 160 + 140 * Math.sin(a)]); } p.poly([[250, 270], [380, 290], [200, 350]], "#fffdf6", 8); p.poly(pts, "#fffdf6", 8); g.fillStyle = "#fffdf6"; g.beginPath(); g.moveTo(256, 268); g.lineTo(370, 286); g.lineTo(225, 330); g.closePath(); g.fill(); wtx(g, "कभी ऐसा इनाम वाला", 450, 120, 64, "#241726", "center", 800); wtx(g, "कॉल आया है?", 450, 200, 64, "#241726", "center", 800); };

// ---------------- "कार्ड काटा" story: effects + props ----------------
const ZF = '"Kohinoor Devanagari", "Devanagari Sangam MN", sans-serif';
const zt = (g, t, x, y, sz, col, al = "center", wt = 800, f = ZF) => { g.font = `${wt} ${sz}px ${f}`; g.fillStyle = col; g.textAlign = al; g.textBaseline = "middle"; g.fillText(t, x, y); };
const zcl = (v) => Math.max(0, Math.min(1, v));
const zone = (v) => (v < 550 ? "#c4483e" : v < 650 ? "#d9823a" : v < 750 ? "#d8b448" : "#4f9a62");
const paper = (p, x0, y0, x1, y1, col = "#fbf8ee") => { const g = p.g; g.save(); g.shadowColor = "rgba(30,20,40,0.25)"; g.shadowBlur = 24; g.shadowOffsetY = 10; g.beginPath(); g.roundRect(x0, y0, x1 - x0, y1 - y0, 18); g.fillStyle = col; g.fill(); g.restore(); g.beginPath(); g.roundRect(x0, y0, x1 - x0, y1 - y0, 18); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); };

/** credit card drawn at (cx, cy) with width w. sep splits it along a slanted cut; cut draws the cut line so far */
const drawCC = (p, cx, cy, w, sep = 0, cut = 0) => {
  const g = p.g, h = w * 0.63, r = w * 0.07, x0 = cx - w / 2, y0 = cy - h / 2;
  const face = () => {
    const gr = g.createLinearGradient(x0, y0, x0 + w, y0 + h); gr.addColorStop(0, "#3f6e7c"); gr.addColorStop(1, "#24485a");
    g.beginPath(); g.roundRect(x0, y0, w, h, r); g.fillStyle = gr; g.fill();
    g.fillStyle = "rgba(255,255,255,0.10)"; g.beginPath(); g.moveTo(x0 + w * 0.55, y0); g.lineTo(x0 + w, y0); g.lineTo(x0 + w, y0 + h * 0.7); g.closePath(); g.fill();
    g.beginPath(); g.roundRect(x0 + w * 0.09, y0 + h * 0.3, w * 0.16, h * 0.22, w * 0.02); g.fillStyle = "#e3c26a"; g.fill(); g.lineWidth = w * 0.006; g.strokeStyle = "#9a7a2a"; g.stroke();
    for (const d of [0.37, 0.45]) { g.beginPath(); g.moveTo(x0 + w * 0.09, y0 + h * d); g.lineTo(x0 + w * 0.25, y0 + h * d); g.stroke(); }
    zt(g, "क्रेडिट कार्ड", x0 + w * 0.09, y0 + h * 0.16, w * 0.075, "#f4f1e8", "left", 800);
    zt(g, "XXXX  XXXX  XXXX  4821", x0 + w * 0.09, y0 + h * 0.68, w * 0.058, "#e8eef0", "left", 700, "Menlo, monospace");
    zt(g, "VALID 08/28", x0 + w * 0.09, y0 + h * 0.84, w * 0.04, "#cfdde2", "left", 700, "Arial");
    g.beginPath(); g.arc(x0 + w * 0.82, y0 + h * 0.8, w * 0.06, 0, 7); g.fillStyle = "rgba(240,200,110,0.85)"; g.fill(); g.beginPath(); g.arc(x0 + w * 0.89, y0 + h * 0.8, w * 0.06, 0, 7); g.fillStyle = "rgba(230,120,90,0.75)"; g.fill();
    g.beginPath(); g.roundRect(x0, y0, w, h, r); g.lineWidth = w * 0.014; g.strokeStyle = INK; g.stroke();
  };
  const cutA = [cx + w * 0.05, y0 - 4], cutB = [cx - w * 0.05, y0 + h + 4];
  if (sep <= 0.001) { face(); }
  else for (const s of [-1, 1]) {
    g.save(); const px = cx + s * w * 0.18 * sep, py = cy + s * h * 0.12 * sep; g.translate(px, py); g.rotate(s * 0.22 * sep); g.translate(-cx, -cy);
    g.beginPath(); if (s < 0) { g.moveTo(x0 - 10, y0 - 10); g.lineTo(cutA[0], cutA[1] - 6); g.lineTo(cutB[0], cutB[1] + 6); g.lineTo(x0 - 10, y0 + h + 10); } else { g.moveTo(x0 + w + 10, y0 - 10); g.lineTo(cutA[0], cutA[1] - 6); g.lineTo(cutB[0], cutB[1] + 6); g.lineTo(x0 + w + 10, y0 + h + 10); } g.closePath(); g.clip();
    face(); g.beginPath(); g.moveTo(cutA[0], cutA[1]); g.lineTo(cutB[0], cutB[1]); g.lineWidth = w * 0.016; g.strokeStyle = INK; g.stroke(); g.restore();
  }
  if (cut > 0 && sep <= 0.001) { g.save(); g.setLineDash([w * 0.03, w * 0.02]); g.beginPath(); g.moveTo(cutA[0], cutA[1]); g.lineTo(lerpZ(cutA[0], cutB[0], cut), lerpZ(cutA[1], cutB[1], cut)); g.lineWidth = w * 0.012; g.strokeStyle = "#fbf6e2"; g.stroke(); g.restore(); }
  return { cutA, cutB };
};
const lerpZ = (a, b, t) => a + (b - a) * t;
const drawScissors = (p, x, y, s, ang, open) => {
  const g = p.g; g.save(); g.translate(x, y); g.rotate(ang); g.scale(s, s);
  for (const d of [-1, 1]) { g.save(); g.rotate(d * open * 0.35);
    p.poly([[0, -4], [150, -8 * d - 2], [168, 0], [150, 8 * d + 2], [0, 4]].map(([a, b]) => [a, b]), "#d4dae2", 5);
    p.stroke([[-6, 0], [-60, d * 26]], 14, "#c9273f"); p.ell(-82, d * 38, 30, 22, null, 0); g.beginPath(); g.ellipse(-82, d * 38, 30, 22, 0, 0, 7); g.lineWidth = 14; g.strokeStyle = "#c9273f"; g.stroke(); g.lineWidth = 4; g.strokeStyle = INK; g.beginPath(); g.ellipse(-82, d * 38, 37, 29, 0, 0, 7); g.stroke(); g.restore(); }
  p.ell(0, 0, 9, 9, "#8a929c", 4); g.restore();
};

/** CIBIL-style gauge, 900 x 760. a = [value, threshold 0..1, title 0/1/2, label pulse 0..1, redFlash 0..1, avatar 0..1] */
export const fxGauge = (p, v = 600, thr = 0, title = 0, lab = 0, red = 0, av = 0) => {
  const g = p.g, cx = 450, cy = 500, R = 320, A = (x) => Math.PI + ((x - 300) / 600) * Math.PI;
  paper(p, 20, 20, 880, 740, "#fbf6e2");
  const T = ["स्कोर", "सिबिल स्कोर", "पैसों का रिपोर्ट कार्ड"][title] || "स्कोर"; zt(g, T, 450, 92, title === 2 ? 62 : 72, "#2a2730");
  for (const [a, b, c] of [[300, 550, "#c4483e"], [550, 650, "#d9823a"], [650, 750, "#d8b448"], [750, 900, "#4f9a62"]]) { g.beginPath(); g.arc(cx, cy, R - 40, A(a), A(b)); g.lineWidth = 84; g.strokeStyle = c; g.stroke(); }
  g.lineWidth = 7; g.strokeStyle = INK; for (const rr2 of [R + 2, R - 82]) { g.beginPath(); g.arc(cx, cy, rr2, Math.PI, 2 * Math.PI); g.stroke(); }
  g.beginPath(); g.moveTo(cx - R - 2, cy); g.lineTo(cx - R + 82, cy); g.moveTo(cx + R + 2, cy); g.lineTo(cx + R - 82, cy); g.stroke();
  for (let x = 350; x < 900; x += 50) { const a = A(x); g.beginPath(); g.moveTo(cx + Math.cos(a) * (R - 82), cy + Math.sin(a) * (R - 82)); g.lineTo(cx + Math.cos(a) * (R - 100), cy + Math.sin(a) * (R - 100)); g.lineWidth = 4; g.stroke(); }
  const ls = 1 + 0.35 * lab; zt(g, "300", cx - R + 40, cy + 52, 52 * ls, lab > 0.05 ? "#c4483e" : "#2a2730", "center", 900, "Arial"); zt(g, "900", cx + R - 40, cy + 52, 52 * ls, lab > 0.05 ? "#3f8a52" : "#2a2730", "center", 900, "Arial");
  if (thr > 0.01) { const a = A(750); g.save(); g.globalAlpha = zcl(thr * 1.5); g.setLineDash([16, 10]); g.beginPath(); g.moveTo(cx + Math.cos(a) * 120, cy + Math.sin(a) * 120); g.lineTo(cx + Math.cos(a) * (R + 46), cy + Math.sin(a) * (R + 46)); g.lineWidth = 9; g.strokeStyle = "#1f6a3a"; g.stroke(); g.setLineDash([]);
    const lx = cx + Math.cos(a) * (R + 60) + 20, ly = cy + Math.sin(a) * (R + 60) - 4; g.beginPath(); g.roundRect(lx - 70, ly - 38, 140, 76, 22); g.fillStyle = "#4f9a62"; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); zt(g, "750", lx, ly + 3, 54, "#fff", "center", 900, "Arial"); g.restore(); }
  const a = A(Math.max(300, Math.min(900, v)));
  g.save(); g.translate(cx, cy); g.rotate(a); p.poly([[0, -16], [R - 70, -5], [R - 50, 0], [R - 70, 5], [0, 16]], "#2a2730", 0); g.restore(); p.ell(cx, cy, 34, 34, "#2a2730", 0); p.ell(cx, cy, 14, 14, "#fbf6e2", 0);
  if (av > 0.01) { const ax = cx + Math.cos(a) * (R + 40), ay = cy + Math.sin(a) * (R + 40); g.save(); g.globalAlpha = zcl(av * 2); p.ell(ax, ay, 40, 44, "#f7f2ec", 6); g.beginPath(); g.ellipse(ax, ay - 26, 40, 22, 0, Math.PI, 0); g.fillStyle = "#1a1210"; g.fill(); p.ell(ax - 12, ay + 2, 4, 6, INK, 0); p.ell(ax + 12, ay + 2, 4, 6, INK, 0); g.beginPath(); g.arc(ax, ay + 24, 10, Math.PI * 1.15, Math.PI * 1.85); g.lineWidth = 4; g.strokeStyle = INK; g.stroke(); g.restore(); }
  const col = red > 0 ? hexLerp(zone(v), "#c4483e", red) : zone(v), num = String(Math.round(v));
  g.save(); g.translate(cx, cy + 130); const ps = 1 + 0.12 * Math.sin(red * Math.PI); g.scale(ps, ps); g.font = "900 150px Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 12; g.strokeStyle = INK; g.strokeText(num, 0, 0); g.fillStyle = col; g.fillText(num, 0, 0); g.restore();
};
const hexLerp = (a, b, t) => { const A2 = parseInt(a.slice(1), 16), B2 = parseInt(b.slice(1), 16); const c = (s) => Math.round(((A2 >> s) & 255) * (1 - t) + ((B2 >> s) & 255) * t); return `rgb(${c(16)},${c(8)},${c(0)})`; };

/** bank monitor, 1000 x 760. mode 0: profile with the score (k reveals the red number, t loading bar). mode 1: card status (t joins the halves, k stamps "चालू") */
export const fxMon = (p, mode = 0, k = 0, t = 1, v = 580) => {
  const g = p.g;
  g.beginPath(); g.roundRect(14, 14, 972, 630, 34); g.fillStyle = "#23262f"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  p.poly([[440, 644], [560, 644], [590, 722], [410, 722]], "#2c303a", 7); p.poly([[330, 718], [670, 718], [670, 746], [330, 746]], "#2c303a", 7);
  g.save(); g.beginPath(); g.roundRect(46, 46, 908, 566, 14); g.clip(); g.fillStyle = "#e9eef3"; g.fillRect(46, 46, 908, 566);
  g.fillStyle = "#2f5f8a"; g.fillRect(46, 46, 908, 96);
  if (mode === 0) {
    zt(g, "ग्राहक प्रोफ़ाइल", 90, 96, 50, "#fff", "left");
    p.ell(170, 250, 70, 70, "#c9d4de", 5); p.ell(170, 230, 28, 28, "#8a98a8", 0); g.beginPath(); g.ellipse(170, 290, 46, 30, 0, Math.PI, 0); g.fillStyle = "#8a98a8"; g.fill();
    for (let i = 0; i < 4; i++) { g.fillStyle = "#b8c4d0"; g.beginPath(); g.roundRect(90, 360 + i * 56, i % 2 ? 260 : 330, 26, 13); g.fill(); }
    zt(g, "क्रेडिट स्कोर", 690, 210, 52, "#4a5664");
    if (k < 0.02) { g.fillStyle = "#c9d4de"; g.beginPath(); g.roundRect(500, 330, 380, 34, 17); g.fill(); g.fillStyle = "#2f5f8a"; g.beginPath(); g.roundRect(500, 330, 380 * zcl(t), 34, 17); g.fill(); zt(g, "जाँच हो रही है…", 690, 420, 40, "#6a7684"); }
    else { const s = 0.6 + 0.4 * zcl(k) + 0.12 * Math.sin(zcl(k) * Math.PI); const gl = g.createRadialGradient(690, 380, 10, 690, 380, 260); gl.addColorStop(0, `rgba(230,60,50,${0.35 * zcl(k)})`); gl.addColorStop(1, "rgba(230,60,50,0)"); g.fillStyle = gl; g.fillRect(430, 140, 520, 470); g.save(); g.translate(690, 390); g.scale(s, s); g.font = "900 230px Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#c4382f"; g.fillText(String(v), 0, 0); g.restore(); g.save(); g.globalAlpha = zcl(k * 2 - 1); zt(g, "▼ बहुत कम", 690, 545, 46, "#c4382f"); g.restore(); }
  } else {
    zt(g, "कार्ड की स्थिति", 90, 96, 50, "#fff", "left");
    drawCC(p, 470, 370, 440, 1 - zcl(t), 0);
    if (k > 0.01) { g.save(); g.translate(790, 470); g.rotate(-0.16); const s = 1.7 - 0.7 * zcl(k); g.scale(s, s); g.globalAlpha = zcl(k * 3); g.beginPath(); g.roundRect(-150, -62, 300, 124, 26); g.lineWidth = 14; g.strokeStyle = "#2f8a4a"; g.stroke(); g.fillStyle = "rgba(220,245,225,0.85)"; g.fill(); zt(g, "चालू", 0, 6, 92, "#2f8a4a", "center", 900); g.restore(); }
  }
  g.fillStyle = "rgba(255,255,255,0.06)"; g.beginPath(); g.moveTo(46, 46); g.lineTo(520, 46); g.lineTo(260, 612); g.lineTo(46, 612); g.fill();
  g.restore();
};

/** loan application with a red "खराब ग्राहक" stamp, 900 x 760. k = stamp progress */
export const fxStamp = (p, k = 0) => {
  const g = p.g; paper(p, 90, 30, 810, 730);
  zt(g, "लोन आवेदन", 450, 110, 72, "#2a2730"); p.stroke([[220, 160], [680, 160]], 6, "#2f5f8a");
  const rows = [["नाम", "________"], ["नौकरी", "पक्की ✓"], ["सैलरी", "अच्छी ✓"], ["उधार", "कभी नहीं ✓"]];
  rows.forEach(([a, b], i) => { zt(g, a + ":", 150, 240 + i * 92, 50, "#4a5664", "left", 700); zt(g, b, 420, 240 + i * 92, 50, b.includes("✓") ? "#2f7a4a" : "#9aa4b0", "left", 800); p.stroke([[150, 280 + i * 92], [760, 280 + i * 92]], 3, "#c9d4de"); });
  zt(g, "हस्ताक्षर", 640, 650, 38, "#9aa4b0", "center", 700); p.stroke([[540, 620], [740, 610]], 4, "#3a4a6a");
  if (k > 0.01) { const s = 1.9 - 0.9 * zcl(k); g.save(); g.translate(460, 430); g.rotate(-0.17); g.scale(s, s); g.globalAlpha = zcl(k * 2.5) * 0.92;
    g.beginPath(); g.roundRect(-300, -95, 600, 190, 30); g.lineWidth = 18; g.strokeStyle = "#c4382f"; g.stroke(); g.beginPath(); g.roundRect(-276, -72, 552, 144, 20); g.lineWidth = 5; g.stroke();
    zt(g, "खराब ग्राहक", 0, 8, 112, "#c4382f", "center", 900); g.restore(); }
};

/** green tick chip, 700 x 260 */
export const fxYes = (p, label = "", k = 0) => { const g = p.g; g.beginPath(); g.roundRect(20, 30, 660, 200, 100); g.fillStyle = "#fbf6e2"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke(); zt(g, label, 285, 136, label.length > 10 ? 62 : 80, "#23262f"); if (k > 0) { g.save(); g.translate(580, 130); g.scale(k, k); p.ell(0, 0, 70, 70, "#4f9a62", 7); p.stroke([[-32, 2], [-8, 28], [34, -26]], 16, "#fff"); g.restore(); } };

/** credit report, 900 x 1150. scan = magnifier position 0..1, k = own-name highlight */
export const fxReport = (p, scan = -1, k = 0) => {
  const g = p.g; paper(p, 40, 30, 860, 1120);
  g.save(); g.beginPath(); g.roundRect(40, 30, 820, 170, [18, 18, 0, 0]); g.fillStyle = "#2f5f8a"; g.fill(); g.restore(); zt(g, "क्रेडिट रिपोर्ट", 450, 118, 78, "#fff");
  const rows = [["नाम", "अमित शर्मा"], ["खाता", "क्रेडिट कार्ड"], ["बकाया", "₹ फ़ीस + ब्याज"], ["स्थिति", "डिफ़ॉल्ट"]];
  if (k > 0.01) { g.save(); g.globalAlpha = zcl(k * 2); g.fillStyle = "#f6e27a"; g.beginPath(); g.roundRect(70, 262, 760, 120, 20); g.fill(); g.restore(); }
  rows.forEach(([a, b], i) => { const y = 322 + i * 170; zt(g, a + ":", 100, y, 56, "#4a5664", "left", 700); zt(g, b, 330, y, 60, i === 3 ? "#c4382f" : "#23262f", "left", 800); p.stroke([[90, y + 70], [810, y + 70]], 3, "#c9d4de"); });
  { const x = 740, y = 322; g.beginPath(); g.roundRect(x - 62, y - 70, 124, 140, 12); g.fillStyle = "#dfe6ee"; g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); p.ell(x, y + 6, 36, 40, "#f7f2ec", 4); g.beginPath(); g.ellipse(x, y - 20, 37, 20, 0, Math.PI, 0); g.fillStyle = "#1a1210"; g.fill(); p.ell(x - 12, y + 6, 4, 6, INK, 0); p.ell(x + 12, y + 6, 4, 6, INK, 0); g.beginPath(); g.ellipse(x, y + 74, 48, 22, 0, Math.PI, 0); g.fillStyle = "#7f9cb8"; g.fill(); }
  if (k > 0.01) { g.save(); g.globalAlpha = zcl(k * 2); g.beginPath(); g.ellipse(470, 322, 300 * (0.9 + 0.1 * zcl(k)), 92, -0.03, 0, 7); g.lineWidth = 12; g.strokeStyle = "#c4382f"; g.stroke(); g.restore(); }
  if (scan >= 0) { const y = 322 + Math.min(3, scan * 3.6) * 170, x = 520 + 150 * Math.sin(scan * 9); g.save(); g.beginPath(); g.arc(x, y, 112, 0, 7); g.fillStyle = "rgba(220,240,255,0.25)"; g.fill(); g.lineWidth = 16; g.strokeStyle = "#2c303a"; g.stroke(); p.stroke([[x + 80, y + 80], [x + 170, y + 170]], 30, "#5a3a24"); g.restore(); }
};

/** credit card on a table, 900 x 700. cut = scissors progress along the cut, sep = halves apart, dust = cobweb/dust 0..1 */
export const fxCard = (p, cut = 0, sep = 0, dust = 0, sc = 1) => {
  const g = p.g; const { cutA, cutB } = drawCC(p, 450, 350, 640 * sc, sep, cut);
  if (dust > 0.01) { g.save(); g.globalAlpha = zcl(dust); for (let i = 0; i < 40; i++) { const x = 150 + rnd(7, i) * 600, y = 160 + rnd(9, i) * 380; p.ell(x, y, 3 + rnd(3, i) * 5, 3 + rnd(4, i) * 5, "rgba(200,190,170,0.8)", 0); } g.strokeStyle = "rgba(245,245,245,0.9)"; g.lineWidth = 3; const cx = 760, cy = 160; for (let i = 0; i < 7; i++) { const a = Math.PI * 0.5 + (i / 6) * Math.PI * 0.5; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(a) * 200, cy + Math.sin(a) * 200); g.stroke(); } for (let r = 40; r < 200; r += 40) { g.beginPath(); for (let i = 0; i <= 6; i++) { const a = Math.PI * 0.5 + (i / 6) * Math.PI * 0.5; const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r; i ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); } g.restore(); }
  if (cut > 0 && cut < 1 && sep <= 0.001) { const x = lerpZ(cutA[0], cutB[0], cut), y = lerpZ(cutA[1], cutB[1], cut); const ang = Math.atan2(cutB[1] - cutA[1], cutB[0] - cutA[0]); drawScissors(p, x - Math.cos(ang) * 40, y - Math.sin(ang) * 40, 1.6, ang, 0.5 + 0.5 * Math.sin(cut * 40)); }
};

/** yearly fee slips piling up, 800 x 1000. n = count (fractional: the newest drops in) */
export const fxBills = (p, n = 0) => {
  const g = p.g;
  for (let i = 0; i < 4; i++) { const k = zcl(n - i); if (k <= 0) continue; const e = 1 - Math.pow(1 - k, 3), x = 400 + (i % 2 ? 40 : -40) + i * 6, y = 280 + i * 150 - (1 - e) * 500, r = (i % 2 ? 0.07 : -0.06) * (2 - e);
    g.save(); g.globalAlpha = zcl(k * 3); g.translate(x, y); g.rotate(r); paper(p, -300, -150, 300, 150, "#fdf6e0"); zt(g, "सालाना फ़ीस", -40, -70, 60, "#2a2730"); zt(g, `साल ${i + 1}`, 190, -70, 40, "#6a7684"); g.font = "900 120px Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#c4382f"; g.fillText("₹500", -40, 50);
    g.beginPath(); g.roundRect(120, 10, 150, 80, 16); g.lineWidth = 7; g.strokeStyle = "#c4382f"; g.stroke(); zt(g, "बकाया", 195, 52, 40, "#c4382f"); g.restore(); }
};

/** fee -> penalty -> interest tower, 800 x 1200. n = blocks (fractional: the top one falls in) */
export const fxTower = (p, n = 0) => {
  const g = p.g, B = [["फ़ीस", "#d8b448", 220], ["पेनल्टी", "#d9823a", 330], ["ब्याज", "#c4483e", 440], ["पेनल्टी", "#d9823a", 550], ["ब्याज", "#b03a3a", 660], ["ब्याज", "#9a2f34", 740]];
  let base = 1150;
  for (let i = 0; i < B.length; i++) { const k = zcl(n - i); if (k <= 0) break; const [t, c, w] = B[i], h = 150, e = k < 1 ? 1 - Math.pow(1 - k, 2) : 1, sq = k > 0.8 && k < 1 ? 1 - 0.1 * Math.sin(((k - 0.8) / 0.2) * Math.PI) : 1; const y = base - h - (1 - e) * 700, wob = i > 2 ? Math.sin(i * 1.7) * 0.025 * Math.min(1, (n - i)) : 0;
    g.save(); g.translate(400, y + h); g.rotate(wob); g.scale(1, sq); g.beginPath(); g.roundRect(-w / 2, -h, w, h, 22); g.fillStyle = c; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); g.fillStyle = "rgba(255,255,255,0.18)"; g.fillRect(-w / 2 + 14, -h + 12, w - 28, 22); zt(g, t, 0, -h / 2 + 6, t.length > 4 ? 66 : 74, "#fff"); g.restore(); base -= h; }
};

/** money report card, 800 x 1000. k reveals the rows */
export const fxRCard = (p, k = 1) => {
  const g = p.g; paper(p, 40, 30, 760, 970, "#fbf6e2"); g.lineWidth = 5; g.strokeStyle = "#a33a3a"; g.beginPath(); g.roundRect(62, 52, 676, 896, 12); g.stroke();
  zt(g, "पैसों का", 400, 130, 60, "#a33a3a"); zt(g, "रिपोर्ट कार्ड", 400, 210, 78, "#a33a3a"); p.stroke([[150, 262], [650, 262]], 5, "#a33a3a");
  const rows = [["समय पर भुगतान", "F"], ["बकाया बिल", "F"], ["पुराना रिकॉर्ड", "D"]];
  rows.forEach(([a, b], i) => { const y = 350 + i * 140, kk = zcl(k * 4 - i); if (kk <= 0) return; g.save(); g.globalAlpha = kk; zt(g, a, 110, y, 52, "#2a2730", "left", 700); p.stroke([[100, y + 60], [700, y + 60]], 3, "#d8ccb0"); g.translate(620, y); const s = 1.5 - 0.5 * kk; g.scale(s, s); p.ell(0, 0, 52, 52, null, 0); g.beginPath(); g.arc(0, 0, 52, 0, 7); g.lineWidth = 7; g.strokeStyle = "#c4382f"; g.stroke(); zt(g, b, 0, 4, 76, "#c4382f", "center", 900, "Arial"); g.restore(); });
  const kk = zcl(k * 4 - 3); if (kk > 0) { g.save(); g.globalAlpha = kk; zt(g, "स्कोर:", 250, 810, 62, "#2a2730"); g.font = "900 120px Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#c4382f"; g.fillText("580", 520, 808); g.restore(); }
};

/** written application to close the card, 800 x 1000. w = writing progress, k = "बंद ✓" stamp */
export const fxClose = (p, w = 1, k = 0) => {
  const g = p.g; paper(p, 50, 30, 750, 970, "#fdfbf2"); for (let y = 160; y < 900; y += 76) p.stroke([[90, y], [710, y]], 2, "#b8c8dc"); p.stroke([[150, 40], [150, 960]], 3, "#e0a0a0");
  const L = [["सेवा में,", 0], ["शाखा प्रबंधक", 0], ["विषय: क्रेडिट कार्ड", 1], ["बंद करने हेतु", 1], ["कृपया मेरा कार्ड", 0], ["बंद कर दें।", 0]];
  L.forEach(([s, b], i) => { const a = zcl(w * L.length - i); if (a <= 0) return; g.save(); g.beginPath(); g.rect(160, 92 + i * 76 + 40, 560 * a, 76); g.clip(); zt(g, s, 170, 132 + i * 76 + 40, b ? 54 : 50, b ? "#1f3f72" : "#2a3a5a", "left", b ? 800 : 600); g.restore(); });
  if (w > 0.95) { g.save(); g.beginPath(); g.moveTo(450, 760); g.bezierCurveTo(480, 700, 520, 800, 560, 740); g.bezierCurveTo(590, 700, 610, 790, 660, 740); g.lineWidth = 6; g.strokeStyle = "#1f3f72"; g.stroke(); g.restore(); }
  if (k > 0.01) { const s = 1.8 - 0.8 * zcl(k); g.save(); g.translate(400, 640); g.rotate(-0.14); g.scale(s, s); g.globalAlpha = zcl(k * 2.5) * 0.92; g.beginPath(); g.roundRect(-250, -86, 500, 172, 28); g.lineWidth = 16; g.strokeStyle = "#2f8a4a"; g.stroke(); zt(g, "कार्ड बंद ✓", 0, 6, 92, "#2f8a4a", "center", 900); g.restore(); }
};

/** thought cloud with a motorbike, 900 x 640 */
export const fxBikeT = (p) => {
  const g = p.g, pts = []; for (let i = 0; i < 90; i++) { const a = (i / 90) * Math.PI * 2, r = 250 + 20 * Math.sin(a * 9); pts.push([450 + r * Math.cos(a) * 1.5, 270 + r * Math.sin(a) * 0.86]); } p.poly(pts, "#fffdf6", 9); for (const [x, y, r] of [[230, 560, 34], [170, 612, 20]]) p.ell(x, y, r, r, "#fffdf6", 7);
  for (const x of [300, 600]) { p.ell(x, 370, 74, 74, "#2c303a", 8); p.ell(x, 370, 32, 32, "#c8d0da", 5); }
  p.poly([[300, 370], [400, 270], [560, 270], [600, 370], [470, 360]], null, 0); p.stroke([[300, 370], [420, 290], [560, 300], [600, 370]], 14, "#2c303a");
  p.poly([[380, 230], [540, 220], [580, 300], [420, 320]], "#b8463a", 8); p.poly([[400, 210], [500, 200], [500, 225], [400, 236]], "#2c303a", 6); p.stroke([[560, 230], [600, 170], [640, 165]], 12, "#2c303a"); p.ell(620, 240, 22, 16, "#f4e08a", 5);
};

/** thought cloud with a masked thief holding an ID card, 900 x 640 */
export const fxFraudT = (p) => {
  const g = p.g, pts = []; for (let i = 0; i < 90; i++) { const a = (i / 90) * Math.PI * 2, r = 250 + 20 * Math.sin(a * 9); pts.push([450 + r * Math.cos(a) * 1.5, 270 + r * Math.sin(a) * 0.86]); } p.poly(pts, "#fffdf6", 9); for (const [x, y, r] of [[670, 560, 34], [730, 612, 20]]) p.ell(x, y, r, r, "#fffdf6", 7);
  p.ell(330, 250, 92, 100, "#3a3a48", 8); g.fillStyle = "#f7f2ec"; g.fillRect(250, 222, 160, 52); p.ell(298, 248, 10, 12, INK, 0); p.ell(362, 248, 10, 12, INK, 0); p.poly([[250, 210], [410, 210], [410, 222], [250, 222]], "#3a3a48", 0); g.lineWidth = 8; g.strokeStyle = INK; g.strokeRect(250, 222, 160, 52);
  p.ell(330, 410, 120, 70, "#3a3a48", 8);
  g.save(); g.translate(560, 300); g.rotate(0.08); g.beginPath(); g.roundRect(-130, -80, 260, 160, 18); g.fillStyle = "#fbf6e2"; g.fill(); g.lineWidth = 7; g.strokeStyle = INK; g.stroke(); p.ell(-70, -10, 34, 38, "#f7f2ec", 4); g.beginPath(); g.ellipse(-70, -34, 35, 18, 0, Math.PI, 0); g.fillStyle = "#1a1210"; g.fill(); zt(g, "मेरा नाम", 50, -30, 36, "#2a2730"); p.stroke([[0, 20], [100, 20]], 6, "#9aa4b0"); p.stroke([[0, 50], [80, 50]], 6, "#9aa4b0"); g.restore();
  zt(g, "₹", 600, 470, 90, "#c4382f", "center", 900, "Arial");
};

// ---- small hand props ----
const ZPROP = {
  // ---- vo24 "Eleven" props ----
  whiskey: (p, x, y, u) => { p.poly([[x - 10 * u, y - 22 * u], [x + 10 * u, y - 22 * u], [x + 9 * u, y + 2 * u], [x - 9 * u, y + 2 * u]], "rgba(235,245,250,0.95)", 2 * u); p.poly([[x - 9.4 * u, y - 10 * u], [x + 9.4 * u, y - 10 * u], [x + 8.6 * u, y + 1 * u], [x - 8.6 * u, y + 1 * u]], "#d88a2a", 0); p.poly([[x - 5 * u, y - 14 * u], [x + 1 * u, y - 14 * u], [x + 1 * u, y - 8 * u], [x - 5 * u, y - 8 * u]], "#e8f8ff", 1 * u); },
  icedTea: (p, x, y, u) => { p.poly([[x - 10 * u, y - 22 * u], [x + 10 * u, y - 22 * u], [x + 9 * u, y + 2 * u], [x - 9 * u, y + 2 * u]], "rgba(235,245,250,0.95)", 2 * u); p.poly([[x - 9.4 * u, y - 12 * u], [x + 9.4 * u, y - 12 * u], [x + 8.6 * u, y + 1 * u], [x - 8.6 * u, y + 1 * u]], "#b8742a", 0); p.ell(x + 8 * u, y - 22 * u, 6 * u, 6 * u, "#f2d23e", 1.6 * u); p.stroke([[x - 6 * u, y - 22 * u], [x - 12 * u, y - 4 * u]], 1 * u, "#f2ede0"); p.poly([[x - 15 * u, y - 4 * u], [x - 9 * u, y - 4 * u], [x - 9 * u, y + 3 * u], [x - 15 * u, y + 3 * u]], "#f2ede0", 1 * u); },
  shot: (p, x, y, u) => { p.poly([[x - 6 * u, y - 14 * u], [x + 6 * u, y - 14 * u], [x + 5 * u, y + 2 * u], [x - 5 * u, y + 2 * u]], "rgba(235,245,250,0.95)", 1.8 * u); p.poly([[x - 5.6 * u, y - 7 * u], [x + 5.6 * u, y - 7 * u], [x + 5 * u, y + 1 * u], [x - 5 * u, y + 1 * u]], "#d88a2a", 0); },
  bottleW: (p, x, y, u) => { p.poly([[x - 11 * u, y - 30 * u], [x + 11 * u, y - 30 * u], [x + 11 * u, y + 12 * u], [x - 11 * u, y + 12 * u]], "#a8682a", 2.4 * u); p.poly([[x - 4 * u, y - 48 * u], [x + 4 * u, y - 48 * u], [x + 4 * u, y - 30 * u], [x - 4 * u, y - 30 * u]], "#a8682a", 2 * u); p.poly([[x - 9 * u, y - 18 * u], [x + 9 * u, y - 18 * u], [x + 9 * u, y + 2 * u], [x - 9 * u, y + 2 * u]], "#f2e6c8", 1 * u); p.ell(x - 5 * u, y - 24 * u, 2 * u, 6 * u, "rgba(255,255,255,0.5)", 0); },
  jug: (p, x, y, u) => { p.poly([[x - 14 * u, y - 30 * u], [x + 12 * u, y - 30 * u], [x + 15 * u, y + 10 * u], [x - 15 * u, y + 10 * u]], "rgba(200,232,248,0.92)", 2.4 * u); p.poly([[x - 14.6 * u, y - 14 * u], [x + 14 * u, y - 14 * u], [x + 15 * u, y + 9 * u], [x - 15 * u, y + 9 * u]], "#8ac8ec", 0); p.arc(x + 17 * u, y - 12 * u, 7 * u, 12 * u, -90, 90, 2.4 * u, "#c8e8f8"); },
  beer: (p, x, y, u) => { p.poly([[x - 9 * u, y - 30 * u], [x + 9 * u, y - 30 * u], [x + 8 * u, y + 2 * u], [x - 8 * u, y + 2 * u]], "#e8a83a", 2 * u); p.ell(x, y - 30 * u, 10 * u, 4 * u, "#fbf6e8", 1.4 * u); },
  tissue: (p, x, y, u) => { p.poly([[x - 12 * u, y - 18 * u], [x + 10 * u, y - 22 * u], [x + 13 * u, y + 2 * u], [x - 10 * u, y + 4 * u]], "#fbfbf8", 1.8 * u); },
  wallet23: (p, x, y, u) => { p.poly([[x - 22 * u, y - 18 * u], [x + 22 * u, y - 18 * u], [x + 22 * u, y + 14 * u], [x - 22 * u, y + 14 * u]], "#5a3a24", 2.2 * u); p.poly([[x - 16 * u, y - 14 * u], [x + 2 * u, y - 14 * u], [x + 2 * u, y + 10 * u], [x - 16 * u, y + 10 * u]], "#e8d8c0", 1 * u); p.ell(x - 7 * u, y - 4 * u, 5 * u, 5 * u, "#efcfae", 1 * u); p.ell(x - 7 * u, y - 8 * u, 6 * u, 3 * u, "#7a4a2a", 0); },
  // ---- vo23 "Same Time Next Month" props ----
  capeCloth: (p, x, y, u) => { p.poly([[x - 46 * u, y - 30 * u], [x + 46 * u, y - 34 * u], [x + 56 * u, y + 60 * u], [x + 20 * u, y + 76 * u], [x - 22 * u, y + 72 * u], [x - 56 * u, y + 58 * u]], "#2a4a8a", 2.8 * u); for (const d of [-30, -10, 10, 30]) p.stroke([[x + d * u, y - 28 * u], [x + d * 1.2 * u, y + 66 * u]], 1.4 * u, "#5a7ac0"); },
  broom: (p, x, y, u) => { p.stroke([[x, y - 120 * u], [x + 4 * u, y + 90 * u]], 4 * u + 3, "#241726"); p.stroke([[x, y - 120 * u], [x + 4 * u, y + 90 * u]], 4 * u, "#a8784c"); p.poly([[x - 20 * u, y + 88 * u], [x + 28 * u, y + 88 * u], [x + 34 * u, y + 120 * u], [x - 26 * u, y + 120 * u]], "#d8b45a", 2.4 * u); },
  clippers: (p, x, y, u) => { p.poly([[x - 7 * u, y - 34 * u], [x + 7 * u, y - 34 * u], [x + 9 * u, y + 10 * u], [x - 9 * u, y + 10 * u]], "#2a2a32", 2.4 * u); p.poly([[x - 8 * u, y - 40 * u], [x + 8 * u, y - 40 * u], [x + 8 * u, y - 34 * u], [x - 8 * u, y - 34 * u]], "#c8ccd4", 1.6 * u); for (const d of [-5, -2, 1, 4]) p.stroke([[x + d * u, y - 44 * u], [x + d * u, y - 40 * u]], 1 * u, "#8a8e96"); p.ell(x, y - 14 * u, 3 * u, 3 * u, "#c9273f", 0.8 * u); },
  comb: (p, x, y, u) => { p.poly([[x - 3 * u, y - 36 * u], [x + 3 * u, y - 36 * u], [x + 3 * u, y + 4 * u], [x - 3 * u, y + 4 * u]], "#2a2a32", 1.4 * u); for (let i = 0; i < 9; i++) p.stroke([[x + 3 * u, y - 34 * u + i * 4 * u], [x + 9 * u, y - 34 * u + i * 4 * u]], 1.2 * u, "#2a2a32"); },
  duffel: (p, x, y, u) => { p.ell(x, y + 26 * u, 36 * u, 22 * u, "#5a6a3a", 2.6 * u); p.stroke([[x - 24 * u, y + 20 * u], [x + 24 * u, y + 20 * u]], 1.6 * u, "#3a4a2a"); p.stroke([[x - 14 * u, y + 8 * u], [x, y - 4 * u], [x + 14 * u, y + 8 * u]], 3 * u, "#3a4a2a"); },
  cashStack: (p, x, y, u) => { for (let i = 0; i < 4; i++) p.poly([[x - 24 * u, y - 6 * u - i * 5 * u], [x + 24 * u, y - 6 * u - i * 5 * u], [x + 24 * u, y - i * 5 * u], [x - 24 * u, y - i * 5 * u]], i % 2 ? "#8cc47a" : "#7ab46a", 1.6 * u); p.poly([[x - 5 * u, y - 26 * u], [x + 5 * u, y - 26 * u], [x + 5 * u, y + 1 * u], [x - 5 * u, y + 1 * u]], "#f2e6c8", 1 * u); },
  stone: (p, x, y, u) => { p.poly([[x - 26 * u, y - 4 * u], [x - 18 * u, y - 30 * u], [x + 6 * u, y - 38 * u], [x + 26 * u, y - 22 * u], [x + 24 * u, y + 6 * u], [x - 10 * u, y + 12 * u]], "#8a8a92", 2.8 * u); p.stroke([[x - 8 * u, y - 24 * u], [x + 8 * u, y - 28 * u]], 2 * u, "#b8b8c0"); },
  ice: (p, x, y, u) => { const a = 20 * u; p.poly([[x - a, y - 2.1 * a], [x + a, y - 2.1 * a], [x + a, y - 0.1 * a], [x - a, y - 0.1 * a]], "#bfe6f6", 2.6 * u); p.poly([[x - a, y - 2.1 * a], [x - 0.6 * a, y - 2.5 * a], [x + 1.4 * a, y - 2.5 * a], [x + a, y - 2.1 * a]], "#e6f8ff", 2.2 * u); p.poly([[x + a, y - 2.1 * a], [x + 1.4 * a, y - 2.5 * a], [x + 1.4 * a, y - 0.5 * a], [x + a, y - 0.1 * a]], "#8ccbe6", 2.2 * u); p.stroke([[x - 0.6 * a, y - 1.7 * a], [x - 0.2 * a, y - 1.2 * a]], 2 * u, "#ffffff"); },
  iceBig: (p, x, y, u) => { const a = 34 * u; p.poly([[x - a, y - 1.6 * a], [x + a, y - 1.6 * a], [x + a, y + 0.2 * a], [x - a, y + 0.2 * a]], "#bfe6f6", 3 * u); p.poly([[x - a, y - 1.6 * a], [x - 0.7 * a, y - 1.9 * a], [x + 1.3 * a, y - 1.9 * a], [x + a, y - 1.6 * a]], "#e6f8ff", 2.4 * u); p.poly([[x + a, y - 1.6 * a], [x + 1.3 * a, y - 1.9 * a], [x + 1.3 * a, y - 0.1 * a], [x + a, y + 0.2 * a]], "#8ccbe6", 2.4 * u); p.stroke([[x - 0.6 * a, y - 1.2 * a], [x - 0.2 * a, y - 0.7 * a]], 2.4 * u, "#ffffff"); p.stroke([[x + 0.3 * a, y - 1.3 * a], [x + 0.5 * a, y - 1.1 * a]], 2 * u, "#ffffff"); },
  tongs: (p, x, y, u) => { p.stroke([[x - 3 * u, y], [x - 16 * u, y + 30 * u], [x - 12 * u, y + 44 * u]], 3 * u + 3, INK); p.stroke([[x - 3 * u, y], [x - 16 * u, y + 30 * u], [x - 12 * u, y + 44 * u]], 3 * u, "#5a5e68"); p.stroke([[x + 3 * u, y], [x + 16 * u, y + 30 * u], [x + 12 * u, y + 44 * u]], 3 * u + 3, INK); p.stroke([[x + 3 * u, y], [x + 16 * u, y + 30 * u], [x + 12 * u, y + 44 * u]], 3 * u, "#5a5e68"); const a = 15 * u, b = y + 40 * u; p.poly([[x - a, b], [x + a, b], [x + a, b + 2 * a], [x - a, b + 2 * a]], "#bfe6f6", 2.4 * u); p.stroke([[x - 0.5 * a, b + 0.5 * a], [x - 0.1 * a, b + 1.0 * a]], 2 * u, "#ffffff"); },
  icePack: (p, x, y, u) => { p.ell(x, y - 6 * u, 22 * u, 13 * u, "#d8eef8", 2.4 * u); p.stroke([[x - 4 * u, y - 18 * u], [x + 2 * u, y - 24 * u]], 2 * u, "#8ab4d8"); for (const d of [-10, 0, 10]) p.ell(x + d * u, y - 6 * u, 4 * u, 4 * u, "#9fd4ef", 1 * u); },
  coinBag: (p, x, y, u) => { p.ell(x, y + 14 * u, 22 * u, 22 * u, "#c8a46a", 2.6 * u); p.poly([[x - 8 * u, y - 6 * u], [x + 8 * u, y - 6 * u], [x + 5 * u, y + 2 * u], [x - 5 * u, y + 2 * u]], "#a8844a", 2 * u); p.stroke([[x - 9 * u, y - 2 * u], [x + 9 * u, y - 2 * u]], 2 * u, "#6a4a2a"); p.ell(x, y + 16 * u, 7 * u, 7 * u, "#f2c23e", 1.6 * u); },
  sherbet: (p, x, y, u) => { p.poly([[x - 8 * u, y - 22 * u], [x + 8 * u, y - 22 * u], [x + 6 * u, y + 2 * u], [x - 6 * u, y + 2 * u]], "rgba(235,245,250,0.95)", 1.8 * u); p.poly([[x - 7.4 * u, y - 15 * u], [x + 7.4 * u, y - 15 * u], [x + 6 * u, y + 1 * u], [x - 6 * u, y + 1 * u]], "#f07aa0", 0); for (const [dx, dy] of [[-3, -13], [3, -9]]) p.poly([[x + (dx - 2.5) * u, y + (dy - 2.5) * u], [x + (dx + 2.5) * u, y + (dy - 2.5) * u], [x + (dx + 2.5) * u, y + (dy + 2.5) * u], [x + (dx - 2.5) * u, y + (dy + 2.5) * u]], "#e8f8ff", 1 * u); p.stroke([[x + 3 * u, y - 22 * u], [x + 8 * u, y - 34 * u]], 1.6 * u, "#2f8a4a"); },
  tinCup: (p, x, y, u) => { p.poly([[x - 9 * u, y - 16 * u], [x + 9 * u, y - 16 * u], [x + 8 * u, y + 4 * u], [x - 8 * u, y + 4 * u]], "#a8acb4", 2.4 * u); p.arc(x + 11 * u, y - 6 * u, 5 * u, 6 * u, -90, 90, 2.2 * u, "#a8acb4"); },
  bill: (p, x, y, u) => { p.poly([[x - 22 * u, y - 46 * u], [x + 22 * u, y - 46 * u], [x + 22 * u, y + 10 * u], [x - 22 * u, y + 10 * u]], "#f2e6c8", 2.4 * u); for (const d of [-36, -28, -20, -12]) p.stroke([[x - 14 * u, y + d * u], [x + 14 * u, y + d * u]], 1.4 * u, "#8a6a3a"); p.ell(x + 10 * u, y - 2 * u, 6 * u, 6 * u, "#c9273f", 1 * u); },
  ccard: (p, x, y, u) => { const g = p.g; g.save(); g.translate(x, y - 6 * u); g.rotate(-0.25); g.beginPath(); g.roundRect(-20 * u, -13 * u, 40 * u, 26 * u, 3 * u); g.fillStyle = "#355e70"; g.fill(); g.lineWidth = 2.4 * u; g.strokeStyle = INK; g.stroke(); g.fillStyle = "#e3c26a"; g.fillRect(-14 * u, -5 * u, 9 * u, 7 * u); g.restore(); },
  scissors: (p, x, y, u) => drawScissors(p, x + 4 * u, y - 4 * u, u * 0.28, -1.1, 0.4),
  file: (p, x, y, u) => { p.poly([[x - 26 * u, y - 34 * u], [x + 22 * u, y - 34 * u], [x + 26 * u, y + 30 * u], [x - 22 * u, y + 30 * u]], "#d8b878", 2.6 * u); for (const d of [-20, -10, 0, 10]) p.stroke([[x - 16 * u, y + d * u], [x + 14 * u, y + d * u]], 1.4 * u, "#8a6a3a"); },
  letter: (p, x, y, u) => { p.poly([[x - 20 * u, y - 30 * u], [x + 20 * u, y - 30 * u], [x + 20 * u, y + 24 * u], [x - 20 * u, y + 24 * u]], "#fdfbf2", 2.4 * u); for (const d of [-20, -12, -4, 4, 12]) p.stroke([[x - 14 * u, y + d * u], [x + 14 * u, y + d * u]], 1.2 * u, "#5a6a8a"); },
  pen: (p, x, y, u) => { p.stroke([[x - 2 * u, y + 4 * u], [x + 16 * u, y - 26 * u]], 4 * u, "#1f3f72"); },
  envC: (p, x, y, u) => { p.poly([[x - 26 * u, y - 18 * u], [x + 26 * u, y - 18 * u], [x + 26 * u, y + 16 * u], [x - 26 * u, y + 16 * u]], "#e9dcb4", 2.4 * u); p.stroke([[x - 26 * u, y - 18 * u], [x, y], [x + 26 * u, y - 18 * u]], 1.6 * u, "#a8946a"); },
};

// ---------------- "Shower Rehearsal": effects ----------------
const OF = '"Kohinoor Devanagari", "Avenir Next", "Helvetica Neue", Arial, sans-serif';
const ot = (g, t, x, y, sz, col, al = "center", wt = 800) => { g.font = `${wt} ${sz}px ${OF}`; g.fillStyle = col; g.textAlign = al; g.textBaseline = "middle"; g.fillText(t, x, y); };
const ocl = (v) => Math.max(0, Math.min(1, v));
const opaper = (p, x0, y0, x1, y1, col = "#fbf8ee", r = 18) => { const g = p.g; g.save(); g.shadowColor = "rgba(30,20,40,0.25)"; g.shadowBlur = 22; g.shadowOffsetY = 9; g.beginPath(); g.roundRect(x0, y0, x1 - x0, y1 - y0, r); g.fillStyle = col; g.fill(); g.restore(); g.beginPath(); g.roundRect(x0, y0, x1 - x0, y1 - y0, r); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); };
const wrapLines = (g, text, maxW) => { const words = text.split(" "), L = []; let cur = ""; for (const w of words) { const t = cur ? cur + " " + w : w; if (g.measureText(t).width > maxW && cur) { L.push(cur); cur = w; } else cur = t; } if (cur) L.push(cur); return L; };

/** speech bubble with wrapped text, 900 x 480. tail: -1 left, 1 right, 0 bottom-centre */
export const fxSay = (p, text = "", tail = -1, k = 1) => {
  const g = p.g, pts = []; for (let i = 0; i < 72; i++) { const a = (i / 72) * Math.PI * 2; pts.push([450 + 420 * Math.cos(a), 200 + 175 * Math.sin(a)]); }
  const tx = tail < 0 ? 250 : tail > 0 ? 650 : 450, tp = tail < 0 ? 150 : tail > 0 ? 750 : 450;
  p.poly([[tx - 50, 330], [tx + 60, 340], [tp, 470]], "#fffdf6", 8); p.poly(pts, "#fffdf6", 8); g.fillStyle = "#fffdf6"; g.beginPath(); g.moveTo(tx - 44, 326); g.lineTo(tx + 54, 334); g.lineTo(tp - (tail * 10), 455); g.closePath(); g.fill();
  let sz = 74; g.font = `800 ${sz}px ${OF}`; let L = wrapLines(g, text, 700); while ((L.length > 3 || L.some((l) => g.measureText(l).width > 720)) && sz > 40) { sz -= 4; g.font = `800 ${sz}px ${OF}`; L = wrapLines(g, text, 700); }
  const lh = sz * 1.12, y0 = 200 - ((L.length - 1) * lh) / 2; L.forEach((l, i) => ot(g, l, 450, y0 + i * lh + 4, sz, "#241726"));
};

/** shampoo bottle that turns into Greg, 420 x 800. k = face, talk = mouth open 0..1, brow = anger */
export const fxBottle = (p, k = 0, talk = 0, brow = 0) => {
  const g = p.g;
  p.poly([[175, 40], [245, 40], [245, 130], [175, 130]], "#f2f2ee", 7); p.poly([[150, 120], [270, 120], [270, 175], [150, 175]], "#f2f2ee", 7);
  g.beginPath(); g.moveTo(130, 190); g.quadraticCurveTo(110, 175, 140, 170); g.lineTo(280, 170); g.quadraticCurveTo(310, 175, 290, 190); g.lineTo(330, 300); g.lineTo(330, 730); g.quadraticCurveTo(330, 780, 280, 780); g.lineTo(140, 780); g.quadraticCurveTo(90, 780, 90, 730); g.lineTo(90, 300); g.closePath();
  const gr = g.createLinearGradient(90, 0, 330, 0); gr.addColorStop(0, "#2f8a8e"); gr.addColorStop(0.35, "#4fb0b0"); gr.addColorStop(1, "#28767a"); g.fillStyle = gr; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  g.fillStyle = "rgba(255,255,255,0.25)"; g.fillRect(120, 300, 18, 400);
  g.beginPath(); g.roundRect(110, 330, 200, 360, 26); g.fillStyle = "#f6f1e4"; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke();
  g.save(); g.globalAlpha = 1 - ocl(k * 1.6); ot(g, "SHAMPOO", 210, 400, 40, "#2f7a7e"); ot(g, "fresh mint", 210, 450, 28, "#6a8a8a", "center", 600); for (let i = 0; i < 3; i++) p.ell(170 + i * 40, 560, 14, 20, "#7fc8b8", 3); g.restore();
  if (k > 0.01) { g.save(); g.globalAlpha = ocl(k * 1.5);
    const cx = 210, ey = 455;
    g.fillStyle = "#8a8078"; g.beginPath(); g.ellipse(cx, 352, 86, 26, 0, Math.PI, 0); g.fill();
    for (const s of [-1, 1]) { g.beginPath(); g.arc(cx + s * 42, ey, 30, 0, 7); g.lineWidth = 7; g.strokeStyle = INK; g.stroke(); p.ell(cx + s * 42 + 2, ey + 2, 7, 9, INK, 0); p.stroke([[cx + s * 20, ey - 48 + s * brow * 10], [cx + s * 66, ey - 46 - s * brow * 6]], 9, INK); }
    p.stroke([[cx - 12, ey], [cx + 12, ey]], 6, INK);
    g.fillStyle = "#6a5a50"; g.beginPath(); g.ellipse(cx, ey + 72, 54, 18, 0, Math.PI, 0); g.fill();
    if (talk > 0.05) { p.ell(cx, ey + 96, 30, 8 + 26 * talk, "#5a1f2a", 6); } else p.stroke([[cx - 30, ey + 92], [cx + 30, ey + 92]], 7, INK);
    p.poly([[cx - 20, 640], [cx + 20, 640], [cx + 30, 690], [cx, 712], [cx - 30, 690]], "#3a5a8a", 5); p.poly([[cx - 22, 618], [cx + 22, 618], [cx + 14, 642], [cx - 14, 642]], "#2f4a74", 5);
    g.restore(); }
};

/** scoreboard ME vs GREG, 800 x 440 */
export const fxTally = (p, n = 0) => {
  const g = p.g; g.beginPath(); g.roundRect(20, 20, 760, 400, 34); g.fillStyle = "#23313a"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  for (const [x, t] of [[220, "ME"], [580, "GREG"]]) ot(g, t, x, 92, 60, "#cfe0e6");
  p.stroke([[400, 70], [400, 370]], 6, "#4a5a64");
  g.font = `900 170px ${OF}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#7fd09a"; g.fillText(String(Math.round(n)), 220, 260); g.fillStyle = "#e07a6a"; g.fillText("0", 580, 260);
};

/** project folder with a DUE FRIDAY stamp, 800 x 620. k = stamp */
export const fxFolder = (p, k = 0) => {
  const g = p.g; p.poly([[60, 90], [300, 90], [340, 140], [740, 140], [740, 580], [60, 580]], "#d8b878", 8); p.poly([[60, 170], [740, 170], [740, 580], [60, 580]], "#e6c88a", 8);
  ot(g, "NEW PROJECT", 400, 260, 76, "#5a3a1a"); for (let i = 0; i < 3; i++) p.stroke([[160, 340 + i * 44], [640 - i * 60, 340 + i * 44]], 6, "#b8945a");
  if (k > 0.01) { const s = 1.8 - 0.8 * ocl(k); g.save(); g.translate(430, 470); g.rotate(-0.12); g.scale(s, s); g.globalAlpha = ocl(k * 2.5) * 0.92; g.beginPath(); g.roundRect(-230, -62, 460, 124, 22); g.lineWidth = 13; g.strokeStyle = "#c4382f"; g.stroke(); ot(g, "DUE FRIDAY", 0, 4, 78, "#c4382f", "center", 900); g.restore(); }
};

/** tear-off day calendar, 600 x 720. n = day number, flip = top page lifting 0..1 */
export const fxCalDay = (p, n = 1, flip = 0) => {
  const g = p.g; opaper(p, 60, 60, 540, 680, "#fbf8ee"); g.beginPath(); g.roundRect(60, 60, 480, 150, [18, 18, 0, 0]); g.fillStyle = "#c4483e"; g.fill(); p.stroke([[60, 210], [540, 210]], 8, INK);
  for (const x of [190, 410]) { p.ell(x, 60, 22, 22, "#8a929c", 6); }
  ot(g, "DAY", 300, 140, 78, "#fff"); g.font = `900 260px ${OF}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#23262f"; g.fillText(String(n), 300, 450);
  if (flip > 0.01) { g.save(); g.translate(300, 210); g.scale(1, 1 - ocl(flip)); g.globalAlpha = 1 - ocl(flip) * 0.5; g.fillStyle = "#f2eee2"; g.fillRect(-240, 0, 480, 470); g.lineWidth = 8; g.strokeStyle = INK; g.strokeRect(-240, 0, 480, 470); g.font = `900 260px ${OF}`; g.fillStyle = "#23262f"; g.fillText(String(Math.max(1, n - 1)), 0, 240); g.restore(); }
};

/** PROMOTED badge, 800 x 440 */
export const fxBadge = (p, k = 1) => {
  const g = p.g; for (const s of [-1, 1]) p.poly([[400 + s * 120, 300], [400 + s * 220, 300], [400 + s * 190, 430], [400 + s * 150, 400], [400 + s * 110, 430]], "#c4483e", 6);
  g.beginPath(); g.roundRect(70, 70, 660, 230, 40); g.fillStyle = "#f2c94a"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.roundRect(92, 92, 616, 186, 30); g.lineWidth = 4; g.stroke();
  ot(g, "PROMOTED", 400, 190, 112, "#5a3a10", "center", 900);
  for (const [x, y, r] of [[60, 60, 26], [740, 70, 22], [720, 320, 18], [90, 330, 20]]) { g.save(); g.translate(x, y); g.rotate(ocl(k) * 0.8); const s = []; for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2, rr2 = i % 2 ? r * 0.45 : r; s.push([Math.cos(a) * rr2, Math.sin(a) * rr2]); } p.poly(s, "#fff3b0", 4); g.restore(); }
};

/** old line in a bubble that gets struck out, 900 x 360. k = strike progress */
export const fxStrike = (p, text = "", k = 0) => {
  const g = p.g; g.beginPath(); g.roundRect(30, 40, 840, 230, 110); g.fillStyle = "#fffdf6"; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); p.poly([[200, 262], [300, 262], [180, 340]], "#fffdf6", 8); g.fillStyle = "#fffdf6"; g.fillRect(196, 250, 110, 16);
  ot(g, text, 450, 160, text.length > 18 ? 66 : 80, "#4a4a54"); if (k > 0.01) p.stroke([[110, 190], [110 + 680 * ocl(k), 120]], 18, "#c4382f");
};

/** falling shower water, 600 x 1000, t phase */
export const fxShower = (p, t = 0) => {
  const g = p.g; g.lineCap = "round";
  for (let i = 0; i < 46; i++) { const x0 = 300 + (rnd(5, i) - 0.5) * 120, sp = (rnd(6, i) - 0.5) * 520, ph = (t * (1.6 + rnd(7, i)) + rnd(8, i)) % 1, y = 40 + ph * 960, x = x0 + sp * (y / 1000), L = 50 + 60 * rnd(9, i);
    g.strokeStyle = `rgba(215,238,250,${(0.5 + 0.4 * rnd(3, i)) * (1 - ph * 0.4)})`; g.lineWidth = 4 + 3 * rnd(4, i); g.beginPath(); g.moveTo(x, y); g.lineTo(x + sp * (L / 1000), y + L); g.stroke(); }
};

/** "?" or "!" over a head, 300 x 400 */
export const fxBang = (p, text = "!") => { const g = p.g; g.font = `900 300px ${OF}`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 16; g.strokeStyle = INK; g.strokeText(text, 150, 210); g.fillStyle = text === "!" ? "#f2c94a" : "#fffdf6"; g.fillText(text, 150, 210); };

// ---------------- "Chhath" story: effects ----------------
const CF = '"Kohinoor Devanagari", "Devanagari Sangam MN", sans-serif';
const ct = (g, t, x, y, sz, col, al = "center", wt = 800, f = CF) => { g.font = `${wt} ${sz}px ${f}`; g.fillStyle = col; g.textAlign = al; g.textBaseline = "middle"; g.fillText(t, x, y); };
const ccl = (v) => Math.max(0, Math.min(1, v));
const cpaper = (p, x0, y0, x1, y1, col = "#fbf8ee", r = 18) => { const g = p.g; g.save(); g.shadowColor = "rgba(30,20,40,0.25)"; g.shadowBlur = 22; g.shadowOffsetY = 9; g.beginPath(); g.roundRect(x0, y0, x1 - x0, y1 - y0, r); g.fillStyle = col; g.fill(); g.restore(); g.beginPath(); g.roundRect(x0, y0, x1 - x0, y1 - y0, r); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); };
const CMONTHS = ["जनवरी", "फरवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"];

/** month page, 600 x 700. m month index, hl = date to ring (0 none), k ring progress */
export const fxMonth = (p, m = 0, hl = 0, k = 1) => {
  const g = p.g; cpaper(p, 30, 50, 570, 670, "#fbf8ee"); g.beginPath(); g.roundRect(30, 50, 540, 140, [18, 18, 0, 0]); g.fillStyle = m === 10 ? "#c4483e" : "#2f6fa8"; g.fill(); p.stroke([[30, 190], [570, 190]], 8, INK);
  for (const x of [160, 440]) p.ell(x, 50, 20, 20, "#8a929c", 6);
  ct(g, CMONTHS[m % 12], 300, 126, 80, "#fff");
  const off = (m * 3) % 7;
  for (let d = 1; d <= 30; d++) { const i = (d - 1 + off) % 7, j = Math.floor((d - 1 + off) / 7), x = 85 + i * 72, y = 240 + j * 82; ct(g, String(d), x, y, 40, d === hl ? "#c4382f" : "#3a3a48", "center", d === hl ? 900 : 700, "Arial");
    if (d === hl && k > 0.01) { g.beginPath(); g.arc(x, y, 34, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * ccl(k)); g.lineWidth = 8; g.strokeStyle = "#c4382f"; g.stroke(); } }
};

/** the contractor's loan book, 800 x 1000. n rows written (fractional), k = interest stamps */
export const fxLedger = (p, n = 0, k = 0) => {
  const g = p.g; cpaper(p, 60, 30, 740, 970, "#f4ecd2"); p.stroke([[150, 30], [150, 970]], 4, "#d88a8a"); for (let y = 200; y < 960; y += 90) p.stroke([[70, y], [730, y]], 3, "#b8c4d8");
  ct(g, "उधार खाता", 400, 115, 76, "#7a2a1a"); p.stroke([[220, 165], [580, 165]], 6, "#7a2a1a");
  const R = [["टिकट", "₹3,000"], ["कपड़े", "₹2,000"], ["प्रसाद", "₹1,500"], ["टिकट", "₹3,000"], ["कपड़े", "₹2,500"], ["प्रसाद", "₹1,500"]];
  R.forEach(([a, b], i) => { const v = ccl(n - i); if (v <= 0) return; g.save(); g.beginPath(); g.rect(160, 200 + i * 110, 560 * v, 110); g.clip(); ct(g, a, 180, 258 + i * 110, 56, "#1f3f72", "left", 700); ct(g, b, 700, 258 + i * 110, 58, "#1f3f72", "right", 800, "Arial"); g.restore(); });
  if (k > 0.01) for (let i = 0; i < 3; i++) { const kk = ccl(k * 3 - i); if (kk <= 0) continue; g.save(); g.translate(560 - i * 40, 330 + i * 230); g.rotate(-0.15); const s = 1.6 - 0.6 * kk; g.scale(s, s); g.globalAlpha = kk * 0.92; g.beginPath(); g.roundRect(-130, -46, 260, 92, 18); g.lineWidth = 10; g.strokeStyle = "#c4382f"; g.stroke(); ct(g, "+ ब्याज", 0, 4, 58, "#c4382f", "center", 900); g.restore(); }
};

/** generic ID card, 800 x 500 */
export const fxIdCard = (p) => {
  const g = p.g; g.beginPath(); g.roundRect(30, 30, 740, 440, 30); g.fillStyle = "#fbf8ee"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  g.save(); g.beginPath(); g.roundRect(30, 30, 740, 110, [30, 30, 0, 0]); g.clip(); const gr = g.createLinearGradient(30, 0, 770, 0); gr.addColorStop(0, "#e8a24a"); gr.addColorStop(0.5, "#fbf8ee"); gr.addColorStop(1, "#4f9a62"); g.fillStyle = gr; g.fillRect(30, 30, 740, 110); g.restore();
  ct(g, "आधार कार्ड", 400, 88, 62, "#3a2a1a");
  g.beginPath(); g.roundRect(70, 170, 180, 220, 14); g.fillStyle = "#dfe6ee"; g.fill(); g.lineWidth = 5; g.stroke(); p.ell(160, 270, 52, 58, "#f7f2ec", 4); g.beginPath(); g.ellipse(160, 236, 54, 28, 0, Math.PI, 0); g.fillStyle = "#1a1210"; g.fill(); p.ell(142, 272, 5, 7, INK, 0); p.ell(178, 272, 5, 7, INK, 0); g.beginPath(); g.ellipse(160, 386, 70, 34, 0, Math.PI, 0); g.fillStyle = "#b8704a"; g.fill();
  for (let i = 0; i < 3; i++) { g.fillStyle = "#c9d4de"; g.beginPath(); g.roundRect(290, 190 + i * 56, i === 1 ? 260 : 360, 28, 14); g.fill(); }
  ct(g, "XXXX  XXXX  1234", 520, 410, 50, "#23262f", "center", 800, "Menlo, monospace");
};

/** RD passbook page, 800 x 1050. n months paid (0..12, fractional), tot = total row */
export const fxPass = (p, n = 0, tot = 0) => {
  const g = p.g; cpaper(p, 40, 30, 760, 1020, "#f2f6ee"); g.save(); g.beginPath(); g.roundRect(40, 30, 720, 150, [18, 18, 0, 0]); g.fillStyle = "#c4483e"; g.fill(); g.restore();
  ct(g, "आवर्ती जमा (RD)", 400, 92, 60, "#fff"); ct(g, "पासबुक", 400, 148, 38, "#fbe2d8", "center", 700);
  ct(g, "नाम: ___________", 80, 225, 44, "#3a3a48", "left", 700);
  for (let i = 0; i < 12; i++) { const col = i % 2, row = Math.floor(i / 2), x = 80 + col * 340, y = 300 + row * 92, v = ccl(n - i);
    ct(g, CMONTHS[i], x, y, 36, "#4a5664", "left", 700); if (v > 0) { g.save(); g.globalAlpha = v; ct(g, "₹500", x + 210, y, 40, "#1f6a3a", "left", 900, "Arial"); ct(g, "✓", x + 300, y, 40, "#1f6a3a", "left", 900, "Arial"); g.restore(); } }
  p.stroke([[70, 860], [730, 860]], 5, "#6a7684");
  if (tot > 0.01) { const s = 0.7 + 0.3 * ccl(tot) + 0.1 * Math.sin(ccl(tot) * Math.PI); g.save(); g.translate(400, 935); g.scale(s, s); g.globalAlpha = ccl(tot * 2); ct(g, "कुल: ₹6,000+", 0, 0, 84, "#1f6a3a", "center", 900); g.restore(); }
};

/** "RD = Recurring Deposit" card, 900 x 420 */
export const fxRD = (p, k = 1) => {
  const g = p.g; g.beginPath(); g.roundRect(30, 30, 840, 360, 40); g.fillStyle = "#fbf6e2"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  g.beginPath(); g.roundRect(70, 80, 220, 220, 30); g.fillStyle = "#c4483e"; g.fill(); g.lineWidth = 7; g.stroke(); ct(g, "RD", 180, 196, 120, "#fff", "center", 900, "Arial");
  ct(g, "Recurring", 580, 145, 84, "#23262f", "center", 900, "Arial"); ct(g, "Deposit", 580, 240, 84, "#23262f", "center", 900, "Arial"); g.save(); g.globalAlpha = ccl(k); ct(g, "हर महीने थोड़ा-थोड़ा", 580, 325, 44, "#6a5a4a", "center", 700); g.restore();
};

/** comment / share prompt card, 1000 x 380. icon 0 = comment pin, 1 = share arrow */
export const fxPrompt = (p, text = "", icon = 0) => {
  const g = p.g; g.beginPath(); g.roundRect(30, 40, 940, 280, 60); g.fillStyle = "#fffdf6"; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  p.ell(150, 180, 82, 82, icon ? "#4f9a62" : "#c4483e", 7);
  if (icon) { p.poly([[110, 205], [170, 150], [170, 175], [205, 175], [205, 215], [170, 215], [170, 240]], "#fff", 0); g.save(); g.translate(150, 180); g.restore(); }
  else { g.beginPath(); g.arc(150, 165, 32, Math.PI, 0); g.lineTo(150, 225); g.closePath(); g.fillStyle = "#fff"; g.fill(); p.ell(150, 162, 12, 12, "#c4483e", 0); }
  g.font = `800 64px ${CF}`; let sz = 64; while (g.measureText(text).width > 700 && sz > 40) { sz -= 3; g.font = `800 ${sz}px ${CF}`; }
  const words = text.split(" "); let L = [text]; if (g.measureText(text).width > 700) { const h = Math.ceil(words.length / 2); L = [words.slice(0, h).join(" "), words.slice(h).join(" ")]; }
  L.forEach((l, i) => ct(g, l, 590, 180 + (i - (L.length - 1) / 2) * sz * 1.15, sz, "#241726"));
};

/** soop: bamboo basket with fruits, 500 x 360 (hand prop drawn big) */
export const fxSoop = (p) => {
  const g = p.g; g.beginPath(); g.ellipse(250, 200, 220, 120, 0, 0, 7); g.fillStyle = "#d8b06a"; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); for (let i = -4; i <= 4; i++) { g.beginPath(); g.moveTo(250 + i * 44, 90); g.lineTo(250 + i * 44, 310); g.lineWidth = 3; g.strokeStyle = "rgba(120,80,30,0.5)"; g.stroke(); }
  for (const [x, y, r, c] of [[170, 180, 46, "#f2c94a"], [250, 160, 52, "#e86a3a"], [330, 185, 44, "#7aa84a"], [210, 235, 36, "#c94a3a"], [300, 240, 38, "#f0a83a"]]) p.ell(x, y, r, r * 0.9, c, 5);
  p.ell(250, 120, 18, 26, "#ffc860", 4);
};

// ===================== "Scrap Wood" wardrobe + props (vo9) =====================
BUILD.tall = { a: 112, torso: 1.18, legs: 1.55, tw: 0.74 };
BUILD.slim = { a: 114, torso: 1.1, legs: 1.45, tw: 0.7 };
BUILD.granny = { a: 116, torso: 1.02, legs: 1.18, tw: 0.86 };
BUILD.big = { a: 122, torso: 1.2, legs: 1.3, tw: 1.02 };
FACE.think = { eye: ["lid", "lid"], brow: [3, -3], mouth: "dash" };
FACE.gasp = { eye: ["shock", "shock"], brow: [-6, -6], mouth: "o" };
FACE.beam = { eye: ["happy", "happy"], brow: [-4, -4], mouth: "smileWide" };
FACE.smug = { eye: ["lid", "lid"], brow: [4, -3], mouth: "smirk" };
FACE.angry = { eye: ["dot", "dot"], brow: [6, 6], mouth: "frown" };
FACE.blank = { eye: ["dot", "dot"], brow: [0, 0], mouth: "dash" };

/** torso extras, drawn inside the torso clip */
function xTorso(p, o, tcx, chin, torsoBot, u, T, side) {
  const cx = tcx + (side ? 6 * u : 0), H = torsoBot - chin;
  if (o.plaid) {
    for (let x = -60; x <= 60; x += 15) p.poly([[cx + (x - 2.6) * u, chin - 10 * u], [cx + (x + 2.6) * u, chin - 10 * u], [cx + (x + 2.6) * u, torsoBot + 4 * u], [cx + (x - 2.6) * u, torsoBot + 4 * u]], o.plaid, 0);
    for (let y = 8; y < 120; y += 15) p.poly([[cx - 70 * u, chin + (y - 2.6) * u], [cx + 70 * u, chin + (y - 2.6) * u], [cx + 70 * u, chin + (y + 2.6) * u], [cx - 70 * u, chin + (y + 2.6) * u]], o.plaid, 0);
    for (let x = -60; x <= 60; x += 15) p.stroke([[cx + (x + 7) * u, chin - 10 * u], [cx + (x + 7) * u, torsoBot + 4 * u]], 0.9 * u, "rgba(255,255,255,0.35)");
  }
  if (o.stripes) for (let y = 14; y < 130; y += 13) p.poly([[cx - 70 * u, chin + (y - 3) * u], [cx + 70 * u, chin + (y - 3) * u], [cx + 70 * u, chin + (y + 3) * u], [cx - 70 * u, chin + (y + 3) * u]], o.stripes, 0);
  if (o.vneck) p.poly([[cx - 12 * u, chin - 4 * u], [cx + 12 * u, chin - 4 * u], [cx, chin + 22 * u]], o.vneck, 1.4 * u);
  if (o.suit) {
    const L = mul(o.top, [0.8, 0.8, 0.86]);
    if (!side) for (const s of [-1, 1]) p.poly([[cx + s * 13 * u, chin - 3 * u], [cx + s * 24 * u, chin + 12 * u], [cx + s * 15 * u, chin + 16 * u], [cx + s * 1 * u, chin + 36 * u]], L, 1.3 * u);
    for (const y of [44, 60]) p.dot(cx + (side ? 10 * u : 0), chin + y * u, 2.6 * u, mul(o.top, [0.55, 0.55, 0.6]));
    if (o.pocketSq && !side) p.poly([[cx - 30 * u, chin + 26 * u], [cx - 20 * u, chin + 26 * u], [cx - 23 * u, chin + 20 * u], [cx - 27 * u, chin + 21 * u]], o.pocketSq, 1 * u);
  }
  if (o.vest) {
    for (const s of side ? [1] : [-1, 1]) p.poly([[cx + s * 10 * u, chin - 6 * u], [cx + s * 70 * u, chin - 6 * u], [cx + s * 70 * u, torsoBot + 4 * u], [cx + s * 16 * u, torsoBot + 4 * u]], o.vest, 1.2 * u);
    for (const y of [46, 70]) p.poly([[cx - 70 * u, chin + (y - 3) * u], [cx - 12 * u, chin + (y - 3) * u], [cx - 12 * u, chin + (y + 3) * u], [cx - 70 * u, chin + (y + 3) * u]], "#e8eef2", 0), p.poly([[cx + 14 * u, chin + (y - 3) * u], [cx + 70 * u, chin + (y - 3) * u], [cx + 70 * u, chin + (y + 3) * u], [cx + 14 * u, chin + (y + 3) * u]], "#e8eef2", 0);
  }
  if (o.overalls) {
    const c = o.overalls, y0 = chin + 0.42 * H;
    p.poly([[cx - 24 * u, y0], [cx + 24 * u, y0], [cx + 30 * u, torsoBot + 4 * u], [cx - 30 * u, torsoBot + 4 * u]], c, 1.6 * u);
    p.poly([[cx - 10 * u, y0 + 8 * u], [cx + 10 * u, y0 + 8 * u], [cx + 10 * u, y0 + 22 * u], [cx - 10 * u, y0 + 22 * u]], mul(c, [0.85, 0.85, 0.9]), 1 * u);
    for (const s of side ? [1] : [-1, 1]) { p.band([[cx + s * 20 * u, y0 + 2 * u], [cx + s * 30 * u, chin - 8 * u]], c, 8 * u, 1 * u); p.dot(cx + s * 19 * u, y0 + 4 * u, 3 * u, "#e8c45a"); }
  }
  if (o.apron) {
    p.poly([[cx - 16 * u, chin + 58 * u], [cx + 16 * u, chin + 58 * u], [cx + 16 * u, chin + 76 * u], [cx - 16 * u, chin + 76 * u]], mul(o.apron, [0.86, 0.86, 0.9]), 1.2 * u);
    p.stroke([[cx - 8 * u, chin + 60 * u], [cx - 4 * u, chin + 44 * u]], 3 * u, "#f0c23e"); p.stroke([[cx + 5 * u, chin + 60 * u], [cx + 9 * u, chin + 40 * u]], 3.4 * u, "#d8d8dc");
    if (!side) for (const s of [-1, 1]) p.stroke([[cx + s * 34 * u, chin + 30 * u], [cx + s * 26 * u, chin - 6 * u]], 3 * u, o.apron);
  }
  if (o.lanyard && !side) { p.stroke([[cx - 15 * u, chin - 2 * u], [cx, chin + 42 * u], [cx + 15 * u, chin - 2 * u]], 2.2 * u, o.lanyard); p.poly([[cx - 9 * u, chin + 42 * u], [cx + 9 * u, chin + 42 * u], [cx + 9 * u, chin + 58 * u], [cx - 9 * u, chin + 58 * u]], "#f6f6f2", 1.2 * u); p.poly([[cx - 6 * u, chin + 45 * u], [cx - 1 * u, chin + 45 * u], [cx - 1 * u, chin + 51 * u], [cx - 6 * u, chin + 51 * u]], "#8fb0d8", 0); }
  if (o.bowtie) { const y = chin + 9 * u, x = cx + (side ? 16 * u : 0); p.poly([[x, y], [x - 14 * u, y - 8 * u], [x - 14 * u, y + 8 * u]], o.bowtie, 1.4 * u); p.poly([[x, y], [x + 14 * u, y - 8 * u], [x + 14 * u, y + 8 * u]], o.bowtie, 1.4 * u); p.dot(x, y, 4 * u, mul(o.bowtie, [0.7, 0.7, 0.7])); }
  if (o.scarf) { p.band([[cx - 40 * u, chin + 2 * u], [cx + 40 * u, chin + 2 * u]], o.scarf, 12 * u, 1.2 * u); if (!side) p.band([[cx + 12 * u, chin + 4 * u], [cx + 18 * u, chin + 42 * u]], o.scarf, 11 * u, 1.2 * u); }
  if (o.belt) p.poly([[cx - 70 * u, torsoBot - 9 * u], [cx + 70 * u, torsoBot - 9 * u], [cx + 70 * u, torsoBot - 2 * u], [cx - 70 * u, torsoBot - 2 * u]], o.belt, 0);
  // VOXTOON: SSB chest-number bib (o.bib = "7"; o.bibCol = bib colour, default white; o.bibInk = number colour)
  if (o.bib && !side) {
    const bw = 44 * u, y0 = chin + 22 * u, y1 = chin + 82 * u, bc = o.bibCol || "#fbfbf6";
    for (const s of [-1, 1]) p.stroke([[cx + s * 30 * u, y0 + 2 * u], [cx + s * 24 * u, chin - 2 * u]], 2.2 * u, "#e8e8e2");
    p.poly([[cx - bw, y0], [cx + bw, y0], [cx + bw, y1], [cx - bw, y1]], bc, 2.4 * u);
    const g = p.g; g.save(); g.fillStyle = o.bibInk || "#16161c"; g.textAlign = "center"; g.textBaseline = "middle";
    g.font = `900 ${String(o.bib).length > 1 ? 44 * u : 54 * u}px "Arial Black", Arial, sans-serif`; g.fillText(String(o.bib), cx, (y0 + y1) / 2 + 2 * u); g.restore();
  }
}
/** face extras under the features (beards, cheek marks) */
function xFace(p, o, cx, hc, H, HH, u, side) {
  if (o.beard) {
    if (side) { p.ell(cx + 8 * u, hc + 16 * u, 36 * u, 32 * u, o.beard, 0, -10, 190); p.arc(cx + 8 * u, hc + 16 * u, 36 * u, 32 * u, 10, 170, 2.6 * u, INK); p.ell(cx + 30 * u, hc + 24 * u, 9 * u, 6 * u, mix(o.beard, "#ffe8d0", 0.55), 0); }
    else { p.ell(cx, hc + 6 * u, 47 * u, 44 * u, o.beard, 0, 0, 180); p.arc(cx, hc + 6 * u, 47 * u, 44 * u, 10, 170, 2.6 * u, INK); p.ell(cx, hc + 24 * u, 15 * u, 7 * u, mix(o.beard, "#ffe8d0", 0.55), 0); }
  }
  if (o.freckles && !side) for (const [dx, dy] of [[-24, 12], [-30, 16], [-20, 18], [24, 12], [30, 16], [20, 18]]) p.dot(cx + dx * u, hc + dy * u, 1.4 * u, "#c98a64");
}
/** hats and head extras, drawn last */
function xHead(p, o, cx0, hc, H, HH, u, side) {
  const cx = cx0 - (side ? 6 * u : 0);
  if (o.topHat) {
    const by = hc - 34 * u, c = o.topHat;
    p.ell(cx, by, 70 * u, 12 * u, shade(c, 0.85), 3.2 * u, 180, 360);
    p.poly([[cx - 37 * u, by + 2 * u], [cx - 42 * u, by - 86 * u], [cx + 42 * u, by - 86 * u], [cx + 37 * u, by + 2 * u]], c, 3.4 * u);
    p.ell(cx, by - 86 * u, 42 * u, 8 * u, shade(c, 1.25), 3 * u);
    p.poly([[cx - 37.5 * u, by - 4 * u], [cx - 38.5 * u, by - 20 * u], [cx + 38.5 * u, by - 20 * u], [cx + 37.5 * u, by - 4 * u]], o.hatBand || "#b8282f", 1.4 * u);
    p.stroke([[cx + 24 * u, by - 78 * u], [cx + 22 * u, by - 26 * u]], 3 * u, "rgba(255,255,255,0.18)");
    p.ell(cx, by, 70 * u, 12 * u, shade(c, 0.85), 3.2 * u, 0, 180);
  }
  if (o.beanie) {
    const c = o.beanie;
    p.ell(cx, hc - 16 * u, 53 * u, 50 * u, c, 3.4 * u, 180, 360);
    p.poly([[cx - 55 * u, hc - 30 * u], [cx + 55 * u, hc - 30 * u], [cx + 54 * u, hc - 13 * u], [cx - 54 * u, hc - 13 * u]], shade(c, 0.86), 3 * u);
    for (let i = -4; i <= 4; i++) p.stroke([[cx + i * 11 * u, hc - 28 * u], [cx + i * 11 * u, hc - 15 * u]], 1.4 * u, shade(c, 0.66));
    p.ell(cx, hc - 68 * u, 13 * u, 12 * u, o.pom || shade(c, 1.2), 3 * u);
  }
  if (o.hardhat) {
    const c = o.hardhat;
    p.ell(cx, hc - 22 * u, 66 * u, 10 * u, shade(c, 0.85), 3 * u);
    p.ell(cx, hc - 24 * u, 52 * u, 46 * u, c, 3.4 * u, 180, 360);
    p.band([[cx, hc - 68 * u], [cx, hc - 25 * u]], shade(c, 1.12), 9 * u, 1.2 * u);
  }
  if (o.sunHat) {
    const c = o.sunHat;
    p.ell(cx, hc - 30 * u, 96 * u, 19 * u, c, 3.2 * u);
    p.ell(cx, hc - 34 * u, 42 * u, 36 * u, shade(c, 1.04), 3.2 * u, 180, 360);
    p.poly([[cx - 42 * u, hc - 34 * u], [cx - 41 * u, hc - 44 * u], [cx + 41 * u, hc - 44 * u], [cx + 42 * u, hc - 34 * u]], o.ribbon || "#d8485f", 1.2 * u);
    if (!side) p.ell(cx + 34 * u, hc - 46 * u, 9 * u, 9 * u, "#f6f2f0", 2 * u);
  }
  if (o.peakCap) {
    const c = o.peakCap;
    p.ell(cx, hc - 40 * u, 52 * u, 22 * u, c, 3.2 * u);
    p.poly([[cx - 48 * u, hc - 40 * u], [cx + 48 * u, hc - 40 * u], [cx + 46 * u, hc - 28 * u], [cx - 46 * u, hc - 28 * u]], shade(c, 0.8), 2.6 * u);
    p.ell(cx + (side ? 30 * u : 0), hc - 26 * u, side ? 26 * u : 40 * u, 8 * u, "#1b1c22", 2.4 * u, 0, 180);
    p.dot(cx, hc - 38 * u, 5 * u, "#e8c45a");
  }
  if (o.ballCap) {
    const c = o.ballCap;
    p.ell(cx, hc - 22 * u, 52 * u, 44 * u, c, 3.4 * u, 180, 360);
    p.ell(cx + (side ? 36 * u : 0), hc - 22 * u, side ? 34 * u : 46 * u, 11 * u, shade(c, 0.78), 3 * u, 0, 180);
    p.dot(cx, hc - 65 * u, 5 * u, shade(c, 0.7));
    if (!side) p.ell(cx, hc - 44 * u, 15 * u, 11 * u, o.capLogo || "#fbf6e2", 1.4 * u);
  }
  if (o.headband) { p.stroke([[cx - 46 * u, hc - 22 * u], [cx, hc - 27 * u], [cx + 46 * u, hc - 22 * u]], 11 * u, INK); p.stroke([[cx - 45 * u, hc - 22 * u], [cx, hc - 27 * u], [cx + 45 * u, hc - 22 * u]], 8 * u, o.headband); }
  if (o.shadesUp && !side) { for (const s of [-1, 1]) p.ell(cx + s * 15 * u, hc - 36 * u, 13 * u, 8 * u, "#1c1c26", 2 * u); p.stroke([[cx - 3 * u, hc - 37 * u], [cx + 3 * u, hc - 37 * u]], 2 * u); }
  if (o.pencil) { p.stroke([[cx + 40 * u, hc - 10 * u], [cx + 58 * u, hc - 34 * u]], 6 * u, INK); p.stroke([[cx + 40 * u, hc - 10 * u], [cx + 58 * u, hc - 34 * u]], 4 * u, "#f0c23e"); p.dot(cx + 58 * u, hc - 34 * u, 2.4 * u, "#e88a9a"); }
  if (o.monocle && !side) { p.arc(cx + 14 * u, hc, 12 * u, 12 * u, 0, 360, 2.6 * u, "#c9a03a"); p.stroke([[cx + 25 * u, hc + 5 * u], [cx + 34 * u, hc + 30 * u], [cx + 30 * u, hc + 56 * u]], 1.2 * u, "#c9a03a"); }
  if (o.glasses2) { if (side) { p.poly([[cx + 18 * u, hc - 8 * u], [cx + 40 * u, hc - 8 * u], [cx + 40 * u, hc + 8 * u], [cx + 18 * u, hc + 8 * u]], "rgba(255,255,255,0.15)", 3.4 * u); p.stroke([[cx + 18 * u, hc - 4 * u], [cx - 16 * u, hc - 6 * u]], 3 * u); } else { for (const s of [-1, 1]) p.poly([[cx + s * 4 * u, hc - 9 * u], [cx + s * 26 * u, hc - 9 * u], [cx + s * 26 * u, hc + 9 * u], [cx + s * 4 * u, hc + 9 * u]], "rgba(255,255,255,0.15)", 3.4 * u); p.stroke([[cx - 4 * u, hc - 4 * u], [cx + 4 * u, hc - 4 * u]], 3 * u); } }
  if (o.earring && !side) p.dot(cx - 49 * u, hc + 18 * u, 3.4 * u, "#e8c45a");
  // vo19: sunglasses over the eyes, gold chain on the chest
  if (o.shades && !side) { for (const s of [-1, 1]) p.ell(cx + s * 17 * u, hc + 1 * u, 16 * u, 11 * u, "#16161e", 2.6 * u); p.stroke([[cx - 3 * u, hc - 2 * u], [cx + 3 * u, hc - 2 * u]], 2.6 * u); for (const s of [-1, 1]) p.stroke([[cx + s * 10 * u, hc - 4 * u], [cx + s * 16 * u, hc - 7 * u]], 2.4 * u, "rgba(255,255,255,0.6)"); }
  if (o.ringChain && !side) { p.stroke([[cx - 30 * u, hc + 122 * u], [cx - 12 * u, hc + 158 * u], [cx, hc + 164 * u], [cx + 12 * u, hc + 158 * u], [cx + 30 * u, hc + 122 * u]], 3.4 * u, "#8a8e96"); p.arc(cx, hc + 174 * u, 7 * u, 7 * u, 0, 360, 3.6 * u, "#e8c45a"); }
  if (o.goldChain && !side) { p.stroke([[cx - 34 * u, hc + 120 * u], [cx - 14 * u, hc + 160 * u], [cx, hc + 166 * u], [cx + 14 * u, hc + 160 * u], [cx + 34 * u, hc + 120 * u]], 7 * u, "#7a5a10"); p.stroke([[cx - 34 * u, hc + 120 * u], [cx - 14 * u, hc + 160 * u], [cx, hc + 166 * u], [cx + 14 * u, hc + 160 * u], [cx + 34 * u, hc + 120 * u]], 4.4 * u, "#f2c23e"); }
}

const wood9 = (p, pts, u, col = "#c99258") => { p.poly(pts, col, 2.6 * u); };
Object.assign(ZPROP, {
  scrap: (p, x, y, u) => { wood9(p, [[x - 8 * u, y - 30 * u], [x + 8 * u, y - 32 * u], [x + 9 * u, y + 6 * u], [x - 7 * u, y + 8 * u]], u); for (const d of [-3, 2]) p.stroke([[x + d * u, y - 27 * u], [x + (d + 1) * u, y + 4 * u]], 1 * u, "#9a6a38"); },
  scrapEar: (p, x, y, u) => { wood9(p, [[x - 6 * u, y - 36 * u], [x + 8 * u, y - 34 * u], [x + 8 * u, y + 4 * u], [x - 6 * u, y + 6 * u]], u); for (const d of [-2, 3]) p.stroke([[x + d * u, y - 32 * u], [x + (d + 0.5) * u, y + 2 * u]], 1 * u, "#9a6a38"); },
  stand: (p, x, y, u) => { wood9(p, [[x - 18 * u, y + 4 * u], [x + 18 * u, y + 4 * u], [x + 18 * u, y - 6 * u], [x - 18 * u, y - 6 * u]], u, "#b98048"); wood9(p, [[x - 6 * u, y - 6 * u], [x + 4 * u, y - 6 * u], [x + 14 * u, y - 36 * u], [x + 6 * u, y - 38 * u]], u, "#c99258"); },
  coaster: (p, x, y, u) => { p.ell(x, y - 6 * u, 17 * u, 17 * u, "#c99258", 2.6 * u); p.arc(x, y - 6 * u, 11 * u, 11 * u, 0, 360, 1 * u, "#9a6a38"); p.arc(x, y - 6 * u, 5 * u, 5 * u, 0, 360, 1 * u, "#9a6a38"); },
  keychain: (p, x, y, u) => { p.arc(x, y + 4 * u, 6 * u, 6 * u, 0, 360, 2 * u, "#d0d4dc"); wood9(p, [[x - 9 * u, y + 10 * u], [x + 9 * u, y + 10 * u], [x + 9 * u, y + 32 * u], [x - 9 * u, y + 32 * u]], u, "#c99258"); p.dot(x, y + 16 * u, 2.4 * u, INK); },
  phone: (p, x, y, u) => { p.poly([[x - 11 * u, y - 34 * u], [x + 11 * u, y - 34 * u], [x + 11 * u, y + 6 * u], [x - 11 * u, y + 6 * u]], "#22242c", 2.6 * u); p.poly([[x - 8 * u, y - 30 * u], [x + 8 * u, y - 30 * u], [x + 8 * u, y + 2 * u], [x - 8 * u, y + 2 * u]], "#8fd0f0", 0); },
  cash: (p, x, y, u) => { for (const a of [-0.5, -0.17, 0.17, 0.5]) { const c = Math.cos(a), s = Math.sin(a), R = (dx, dy) => [x + dx * c - dy * s, y + dx * s + dy * c]; p.poly([R(-8 * u, 0), R(8 * u, 0), R(8 * u, -40 * u), R(-8 * u, -40 * u)], "#8cc47a", 2 * u); p.ell(...R(0, -20 * u), 4 * u, 6 * u, "#6aa858", 0); } },
  clipboard: (p, x, y, u) => { p.poly([[x - 22 * u, y - 44 * u], [x + 22 * u, y - 44 * u], [x + 22 * u, y + 12 * u], [x - 22 * u, y + 12 * u]], "#9a6a3a", 2.6 * u); p.poly([[x - 17 * u, y - 38 * u], [x + 17 * u, y - 38 * u], [x + 17 * u, y + 7 * u], [x - 17 * u, y + 7 * u]], "#fbf8ee", 0); for (let i = 0; i < 4; i++) p.stroke([[x - 12 * u, y - 28 * u + i * 9 * u], [x + 12 * u, y - 28 * u + i * 9 * u]], 1.4 * u, "#8a96b0"); p.poly([[x - 9 * u, y - 48 * u], [x + 9 * u, y - 48 * u], [x + 9 * u, y - 40 * u], [x - 9 * u, y - 40 * u]], "#c9ccd4", 1.6 * u); },
  cane: (p, x, y, u) => { p.stroke([[x, y], [x + 4 * u, y + 150 * u]], 6 * u, INK); p.stroke([[x, y], [x + 4 * u, y + 150 * u]], 3.6 * u, "#2a1a22"); p.dot(x, y - 3 * u, 7 * u, "#e8c45a"); },
  handbag: (p, x, y, u) => { p.arc(x, y + 12 * u, 12 * u, 12 * u, 180, 360, 2.6 * u, "#7a2a2a"); p.poly([[x - 22 * u, y + 10 * u], [x + 22 * u, y + 10 * u], [x + 26 * u, y + 44 * u], [x - 26 * u, y + 44 * u]], "#c9364a", 3 * u); p.dot(x, y + 18 * u, 3 * u, "#e8c45a"); },
  briefcase: (p, x, y, u) => { p.arc(x, y + 6 * u, 9 * u, 7 * u, 180, 360, 2.6 * u, "#3a2418"); p.poly([[x - 30 * u, y + 6 * u], [x + 30 * u, y + 6 * u], [x + 30 * u, y + 44 * u], [x - 30 * u, y + 44 * u]], "#6a3e22", 3 * u); p.stroke([[x - 30 * u, y + 18 * u], [x + 30 * u, y + 18 * u]], 1.4 * u, "#3a2418"); p.dot(x, y + 18 * u, 3 * u, "#e8c45a"); },
  coffee: (p, x, y, u) => { p.poly([[x - 9 * u, y - 26 * u], [x + 9 * u, y - 26 * u], [x + 7 * u, y + 4 * u], [x - 7 * u, y + 4 * u]], "#f6f2ea", 2.4 * u); p.poly([[x - 10 * u, y - 30 * u], [x + 10 * u, y - 30 * u], [x + 10 * u, y - 24 * u], [x - 10 * u, y - 24 * u]], "#3a2a24", 1.6 * u); p.poly([[x - 8 * u, y - 16 * u], [x + 8 * u, y - 16 * u], [x + 8 * u, y - 8 * u], [x - 8 * u, y - 8 * u]], "#9a6a3a", 0); },
  block: (p, x, y, u) => { wood9(p, [[x - 20 * u, y - 10 * u], [x + 20 * u, y - 10 * u], [x + 20 * u, y + 6 * u], [x - 20 * u, y + 6 * u]], u, "#7a5a3a"); p.poly([[x - 20 * u, y + 6 * u], [x + 20 * u, y + 6 * u], [x + 20 * u, y + 10 * u], [x - 20 * u, y + 10 * u]], "#e2c48a", 1.6 * u); },
  tray: (p, x, y, u) => { p.poly([[x - 38 * u, y - 6 * u], [x + 38 * u, y - 6 * u], [x + 34 * u, y + 6 * u], [x - 34 * u, y + 6 * u]], "#8a5a34", 2.6 * u); for (const dx of [-22, 0, 22]) p.ell(x + dx * u, y - 12 * u, 10 * u, 6 * u, "#c99258", 2 * u); },
  bagS: (p, x, y, u) => { p.poly([[x - 18 * u, y + 2 * u], [x + 18 * u, y + 2 * u], [x + 22 * u, y + 46 * u], [x - 22 * u, y + 46 * u]], "#e8d6b0", 2.6 * u); ZPROP.stand(p, x - 4 * u, y + 2 * u, u * 0.7); },
  mail: (p, x, y, u) => { p.poly([[x - 26 * u, y + 2 * u], [x + 26 * u, y + 2 * u], [x + 26 * u, y + 44 * u], [x - 26 * u, y + 44 * u]], "#3a5a8a", 3 * u); p.poly([[x - 26 * u, y + 2 * u], [x + 26 * u, y + 2 * u], [x + 26 * u, y + 16 * u], [x - 26 * u, y + 16 * u]], "#2f4a74", 2 * u); },
});

const HF2 = '"Avenir Next", "Helvetica Neue", Arial, sans-serif';
const T9 = (g, t, x, y, sz, col, wt = 800, al = "center") => { g.font = `${wt} ${sz}px ${HF2}`; g.fillStyle = col; g.textAlign = al; g.textBaseline = "middle"; g.fillText(t, x, y); };
const rr9 = (x, y, w, h, r) => { const pts = []; const c = [[x + w - r, y + r, -90], [x + w - r, y + h - r, 0], [x + r, y + h - r, 90], [x + r, y + r, 180]]; for (const [cx, cy, a0] of c) for (let i = 0; i <= 6; i++) { const a = ((a0 + i * 15) * Math.PI) / 180; pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } return pts; };
/** phone held up showing a bank balance (600 x 1100) */
export const fxBank = (p, k = 1) => {
  const g = p.g;
  p.poly(rr9(40, 30, 520, 1040, 70), "#1d1f27", 12);
  p.poly(rr9(70, 90, 460, 920, 30), "#f4f6fa", 0);
  p.poly([[70, 120], [530, 120], [530, 330], [70, 330]], "#2a5fb8", 0);
  p.ell(300, 200, 44, 44, "#ffffff", 0); p.poly([[284, 196], [316, 196], [316, 226], [284, 226]], "#2a5fb8", 0); p.poly([[278, 196], [300, 176], [322, 196]], "#2a5fb8", 0);
  p.poly(rr9(110, 380, 380, 260, 26), "#ffffff", 5);
  p.poly([[150, 430], [330, 430], [330, 452], [150, 452]], "#c4c9d6", 0);
  T9(g, "$640", 300, 540, 120, k > 0.5 ? "#d8263a" : "#1d1f27", 900);
  for (let i = 0; i < 4; i++) { p.poly(rr9(110, 680 + i * 78, 380, 62, 14), "#e8ebf2", 0); p.ell(150, 711 + i * 78, 18, 18, ["#e86a5a", "#f0b83a", "#6aa8d8", "#8ac47a"][i], 0); p.poly([[184, 704 + i * 78], [360, 704 + i * 78], [360, 718 + i * 78], [184, 718 + i * 78]], "#b8bdca", 0); }
  p.ell(300, 1040, 30, 8, "#3a3d48", 0);
};
/** hanging price tag (700 x 420) */
export const fxPTag = (p, text = "$2,000", k = 0) => {
  const g = p.g;
  p.stroke([[60, 30], [170, 150]], 6, "#8a7a5a");
  const pts = [[150, 120], [600, 120], [640, 210], [600, 300], [150, 300], [110, 210]];
  p.poly(pts, k ? "#f6d84a" : "#fbf6e6", 10);
  p.ell(160, 210, 18, 18, "#d8cfb8", 5);
  T9(g, text, 385, 214, text.length > 4 ? 112 : 136, "#241726", 900);
  if (k) { p.stroke([[150, 150], [600, 280]], 0.1, "rgba(0,0,0,0)"); }
};
/** wall calendar with a circled day (600 x 700) */
export const fxCal = (p, k = 1) => {
  const g = p.g;
  p.poly(rr9(40, 60, 520, 600, 18), "#fbf8f0", 10);
  p.poly([[40, 60], [560, 60], [560, 180], [40, 180]], "#c9364a", 0); p.poly(rr9(40, 60, 520, 600, 18), null, 10);
  for (const x of [170, 430]) { p.ell(x, 60, 16, 30, "#d8dce4", 6); }
  T9(g, "RENT", 300, 124, 74, "#ffffff", 900);
  for (let r = 0; r < 4; r++) for (let c = 0; c < 6; c++) p.poly([[78 + c * 76, 214 + r * 106], [138 + c * 76, 214 + r * 106], [138 + c * 76, 290 + r * 106], [78 + c * 76, 290 + r * 106]], (r * 6 + c) < 3 ? "#d8dce6" : "#eef0f4", 0);
  if (k > 0) { const a1 = 360 * Math.min(1, k); p.arc(108 + 3 * 76 + 0, 252 + 3 * 106, 56, 50, -90, -90 + a1, 9, "#d8263a"); }
};
/** coin (300 x 300) */
export const fxCoin = (p, t = 0) => { const sx = Math.abs(Math.cos(t * Math.PI * 2)) * 0.9 + 0.1; p.ell(150, 150, 120 * sx, 120, "#c9ccd4", 10); p.ell(150, 150, 92 * sx, 92, "#dfe2e8", 4); if (sx > 0.5) T9(p.g, "¢", 150, 152, 120, "#8a8f9a", 900); };
/** stack of cash that grows with k (800 x 1000) */
export const fxCashStack = (p, k = 1) => {
  const n = Math.round(4 + 22 * k);
  for (let i = 0; i < n; i++) { const y = 940 - i * 30, x = 400 + Math.sin(i * 2.3) * 22; p.poly([[x - 280, y - 30], [x + 280, y - 30], [x + 300, y], [x - 260, y]], i % 2 ? "#8cc47a" : "#7ab868", 6); p.poly([[x - 60, y - 26], [x + 60, y - 26], [x + 64, y - 4], [x - 56, y - 4]], "#e8f2d8", 0); }
  for (let i = 0; i < Math.round(3 * k); i++) { const x = 220 + i * 170; p.poly([[x - 26, 900 - n * 30], [x + 26, 900 - n * 30], [x + 26, 960 - n * 30 + 40], [x - 26, 960 - n * 30 + 40]], "#e8c45a", 0); }
};
/** cardboard sign (800 x 440) */
export const fxBoardSign = (p, text = "SOLD OUT") => { const g = p.g; p.poly([[40, 60], [760, 40], [770, 400], [30, 410]], "#cfa46a", 10); p.stroke([[60, 120], [740, 104]], 3, "#b8894e"); T9(g, text, 400, 232, 130, "#c9273f", 900); };
/** smartphone ringing (600 x 1100), no text */
export const fxRing9 = (p, t = 0) => {
  const sh = Math.sin(t * 40) * 10;
  p.g.save(); p.g.translate(sh, 0);
  p.poly(rr9(130, 120, 340, 700, 50), "#1d1f27", 10); p.poly(rr9(152, 170, 296, 600, 20), "#2fa86a", 0);
  p.ell(300, 380, 70, 70, "#ffffff", 0); p.ell(300, 360, 26, 26, "#2fa86a", 0); p.ell(300, 420, 44, 26, "#2fa86a", 0, 180, 360);
  p.ell(220, 680, 40, 40, "#e8463a", 0); p.ell(380, 680, 40, 40, "#ffffff", 0);
  p.g.restore();
  for (const s of [-1, 1]) for (const r of [1, 2]) p.arc(300, 470, 210 + r * 60, 260 + r * 70, s > 0 ? -40 : 140, s > 0 ? 40 : 220, 10, "#ffffff");
};

// ===================== dogs + golf wardrobe (vo10 "Paw Park") =====================
export const BREEDS = {
  golden: { col: "#e0a85a", s: 1.0, legK: 1.0, lenK: 1.0, snout: 1.0, ear: "flop", tail: "plume" },
  dachshund: { col: "#8a4a2a", s: 0.78, legK: 0.36, lenK: 1.55, snout: 1.15, ear: "long", tail: "thin" },
  dalmatian: { col: "#f6f3ee", spots: "#1c1a20", s: 1.0, legK: 1.08, lenK: 1.0, snout: 1.0, ear: "flop", tail: "thin" },
  corgi: { col: "#e8944a", belly: "#fbf3e6", s: 0.74, legK: 0.42, lenK: 1.2, snout: 0.9, ear: "up", tail: "stub" },
  pug: { col: "#e6cfa6", mask: "#2a2226", s: 0.62, legK: 0.62, lenK: 0.8, snout: 0.35, ear: "small", tail: "curl" },
  poodle: { col: "#f4ece4", s: 0.86, legK: 1.15, lenK: 0.85, snout: 1.0, ear: "curly", tail: "pom", fluffy: true },
  husky: { col: "#7f8a9a", belly: "#f4f4f6", face: "#f4f4f6", s: 1.04, legK: 1.0, lenK: 1.0, snout: 0.95, ear: "up", tail: "curl" },
  beagle: { col: "#f2ece0", saddle: "#2a2226", head: "#b8743a", s: 0.8, legK: 0.8, lenK: 1.0, snout: 0.95, ear: "long", tail: "thin" },
  bulldog: { col: "#d0a47a", belly: "#f6efe4", s: 0.78, legK: 0.5, lenK: 0.95, snout: 0.4, ear: "small", tail: "stub", wide: true },
  chihuahua: { col: "#e8c49a", s: 0.46, legK: 0.9, lenK: 0.8, snout: 0.6, ear: "huge", tail: "thin" },
};
/** side-view dog facing screen-right. opts: mode run|walk|stand|sit|jump|beg, phase 0..1, happy, blink, hat (party), wag, collar, prop (ball|bone|check|cash) */
export const dogSide = (p, br, opts = {}) => {
  const B = typeof br === "string" ? BREEDS[br] : br, s = B.s * 1.32, { mode = "stand", phase = 0, blink = 0, hat = null, wag = 0, prop = null } = opts; const happy = B.pig ? 0 : (opts.happy ?? 1), collar = B.pig ? null : (opts.collar ?? "#d0363f");
  const OL = 6.5, sole = 975, dark = shade(B.col, 0.72), far = shade(B.col, 0.6);
  const legL = 150 * s * B.legK, bL = 104 * s * B.lenK, bH = 58 * s * (B.wide ? 1.15 : 1);
  const T = phase * Math.PI * 2;
  let cy = sole - legL - bH * 0.55, pitch = 0, bob = 0;
  if (mode === "run") { bob = -Math.abs(Math.sin(T)) * 14 * s; pitch = 0.08 * Math.sin(T); }
  else if (mode === "walk") bob = -Math.abs(Math.sin(T * 2)) * 4 * s;
  else if (mode === "jump") { pitch = -0.32; bob = -10 * s; }
  else if (mode === "sit" || mode === "beg") { pitch = mode === "beg" ? -0.9 : -0.48; cy = sole - bH * 1.1 - legL * 0.35; }
  cy += bob;
  const cx = 300, R = (x, y) => { const dx = x - cx, dy = y - cy, c = Math.cos(pitch), sn = Math.sin(pitch); return [cx + dx * c - dy * sn, cy + dx * sn + dy * c]; };
  const hip = R(cx - bL * 0.62, cy + bH * 0.25), sho = R(cx + bL * 0.62, cy + bH * 0.25);
  const leg = (at, ang, bend, len, col, w) => {
    const k = [at[0] + Math.sin(ang) * len * 0.52, at[1] + Math.cos(ang) * len * 0.52], k2 = [k[0] + Math.sin(ang + bend) * len * 0.5, k[1] + Math.cos(ang + bend) * len * 0.5];
    const paw = [k2[0], Math.min(sole - 4 * s, k2[1])];
    p.stroke([at, k, paw], w + 6, INK); p.stroke([at, k, paw], w, col); p.ell(paw[0] + 5 * s, paw[1] + 1, 11 * s + 3, 7 * s + 2, col, 3);
  };
  const lw = 26 * s * (B.wide ? 1.3 : 1) * (B.fluffy ? 1.2 : 1);
  let angs;
  if (mode === "run") angs = { fF: 0.75 * Math.sin(T + 0.35), fN: 0.75 * Math.sin(T), rF: 0.7 * Math.sin(T + Math.PI + 0.35), rN: 0.7 * Math.sin(T + Math.PI) };
  else if (mode === "walk") angs = { fF: 0.32 * Math.sin(T + Math.PI), fN: 0.32 * Math.sin(T), rF: 0.3 * Math.sin(T), rN: 0.3 * Math.sin(T + Math.PI) };
  else if (mode === "jump") angs = { fF: 1.1, fN: 1.3, rF: -0.9, rN: -0.7 };
  else angs = { fF: 0.05, fN: -0.02, rF: 0.02, rN: -0.05 };
  const sitting = mode === "sit" || mode === "beg";
  // far legs
  if (sitting) { leg(R(cx - bL * 0.45, cy + bH * 0.4), 1.4, -1.4, legL * 0.7, far, lw); leg(sho, mode === "beg" ? 1.2 : -pitch * 0.9, mode === "beg" ? 1.4 : 0, legL * (mode === "beg" ? 0.8 : 1.05), far, lw); }
  else { leg(hip, angs.rF, 0.25, legL, far, lw); leg(sho, angs.fF, -0.15, legL, far, lw); }
  // tail
  const tb = R(cx - bL * 0.95, cy - bH * 0.3), wa = -0.9 + 0.35 * Math.sin(wag * Math.PI * 2);
  const tip = [tb[0] - Math.cos(wa) * 60 * s, tb[1] + Math.sin(wa) * 60 * s], mid = [tb[0] - 34 * s, tb[1] - 34 * s * Math.cos(wag * 6.28)];
  if (B.tail === "stub") p.ell(tb[0] - 6 * s, tb[1], 14 * s, 10 * s, B.col, OL);
  else if (B.tail === "curl") { p.arc(tb[0] + 4 * s, tb[1] - 22 * s, 20 * s, 18 * s, 90, 400, 16 * s + 6, INK); p.arc(tb[0] + 4 * s, tb[1] - 22 * s, 20 * s, 18 * s, 90, 400, 16 * s, B.col); }
  else { const w = B.tail === "plume" ? 24 * s : 11 * s; p.stroke([tb, mid, tip], w + 6, INK); p.stroke([tb, mid, tip], w, B.tail === "plume" ? shade(B.col, 1.05) : B.col); if (B.tail === "pom") p.ell(tip[0], tip[1], 20 * s, 18 * s, B.col, OL); }
  // body
  const bodyPts = []; for (let i = 0; i < 48; i++) { const a = (i / 48) * Math.PI * 2, e = 2.6; const x = Math.sign(Math.cos(a)) * Math.abs(Math.cos(a)) ** (2 / e) * bL, y = Math.sign(Math.sin(a)) * Math.abs(Math.sin(a)) ** (2 / e) * bH; bodyPts.push(R(cx + x, cy + y)); }
  p.gradFill(bodyPts, B.col, dark, rad(-120), 0.3);
  p.clip(bodyPts, () => {
    if (B.belly) p.ell(...R(cx, cy + bH * 0.9), bL * 0.9, bH * 0.6, B.belly, 0);
    if (B.saddle) p.ell(...R(cx - bL * 0.1, cy - bH * 0.75), bL * 0.75, bH * 0.6, B.saddle, 0);
    if (B.spots) for (const [dx, dy, r] of [[-0.6, -0.2, 9], [-0.2, 0.3, 7], [0.3, -0.4, 10], [0.6, 0.2, 6], [0.05, -0.1, 5], [-0.35, -0.6, 6], [0.45, 0.55, 7]]) p.ell(...R(cx + dx * bL, cy + dy * bH), r * s * 1.4, r * s * 1.4, B.spots, 0);
    if (B.fluffy) for (let i = 0; i < 9; i++) p.ell(...R(cx - bL + i * bL * 0.25, cy - bH * 0.85), 16 * s, 12 * s, shade(B.col, 1.04), 0);
  });
  p.poly(bodyPts, null, OL);
  // near legs
  if (sitting) { leg(R(cx - bL * 0.55, cy + bH * 0.5), 1.45, -1.45, legL * 0.7, B.col, lw); p.ell(...R(cx - bL * 0.55, cy + bH * 0.15), 30 * s, 34 * s, B.col, OL); leg(R(cx + bL * 0.55, cy + bH * 0.3), mode === "beg" ? 1.4 : -pitch * 1.0, mode === "beg" ? 1.3 : 0, legL * (mode === "beg" ? 0.8 : 1.05), B.col, lw); }
  else { leg(hip, angs.rN, 0.25, legL, B.col, lw); leg(sho, angs.fN, -0.15, legL, B.col, lw); }
  // neck + head
  const nk = R(cx + bL * 0.82, cy - bH * 0.55), hr = 52 * s * (B.wide ? 1.12 : 1), hx = nk[0] + 18 * s, hy = nk[1] - 46 * s - (mode === "run" ? -8 * s : 0);
  p.stroke([R(cx + bL * 0.6, cy - bH * 0.1), [hx - 6 * s, hy + 10 * s]], 46 * s + 6, INK); p.stroke([R(cx + bL * 0.6, cy - bH * 0.1), [hx - 6 * s, hy + 10 * s]], 46 * s, B.col);
  const headCol = B.head || B.face || B.col;
  // far ear for up-ears
  if (B.ear === "up" || B.ear === "huge") { const k = B.ear === "huge" ? 1.6 : 1; p.poly([[hx - 30 * s, hy - 20 * s], [hx - 22 * s * k, hy - 74 * s * k], [hx - 2 * s, hy - 34 * s]], shade(headCol, 0.7), OL); }
  p.ell(hx, hy, hr, hr * 0.92, B.head ? B.head : B.col, OL);
  if (B.face) p.ell(hx + 14 * s, hy + 12 * s, hr * 0.7, hr * 0.6, B.face, 0);
  const sn = 34 * s * B.snout, sx = hx + hr * 0.62 + sn * 0.45, sy = hy + 14 * s;
  p.ell(sx, sy, Math.max(14 * s, sn), 21 * s, B.mask || (B.face ? B.face : B.col), OL);
  if (B.pig) { p.ell(sx + 4 * s, sy, 13 * s, 18 * s, shade(B.col, 0.92), OL); for (const d of [-6, 6]) p.ell(sx + 4 * s, sy + d * s, 3 * s, 4 * s, "#8a3a4a", 0); } else p.ell(sx + Math.max(12 * s, sn) - 3 * s, sy - 7 * s, 9 * s, 7 * s, INK, 0);
  // mouth / tongue
  if (happy > 0.5) { p.arc(sx - 4 * s, sy + 8 * s, 14 * s, 9 * s, 10, 170, 3, INK); p.ell(sx - 2 * s, sy + 26 * s, 9 * s, 13 * s, "#f07090", 3); p.stroke([[sx - 2 * s, sy + 18 * s], [sx - 2 * s, sy + 32 * s]], 1.6, "#c84a6a"); }
  else p.stroke([[sx - 14 * s, sy + 10 * s], [sx + 6 * s, sy + 10 * s]], 3, INK);
  // eye
  const ex = hx + 14 * s, ey = hy - 10 * s;
  if (blink > 0.5) p.stroke([[ex - 7 * s, ey], [ex + 7 * s, ey]], 3.4); else { p.ell(ex, ey, 7 * s + 1, 8 * s + 1, INK, 0); p.dot(ex + 2 * s, ey - 3 * s, 2.2 * s + 0.6, "#ffffff"); }
  p.arc(ex - 2 * s, ey - 16 * s, 9 * s, 4 * s, 200, 340, 3, INK);
  // near ear
  const ec = shade(headCol, 0.74);
  if (B.ear === "flop") p.ell(hx - 18 * s, hy + 6 * s, 15 * s, 30 * s, B.head ? shade(B.head, 0.8) : ec, OL, 0, 360, 0.25);
  else if (B.ear === "long") p.ell(hx - 20 * s, hy + 18 * s, 16 * s, 42 * s, ec, OL, 0, 360, 0.18);
  else if (B.ear === "small") p.ell(hx - 22 * s, hy - 22 * s, 13 * s, 11 * s, B.mask || ec, OL, 0, 360, -0.5);
  else if (B.ear === "curly") p.ell(hx - 18 * s, hy + 14 * s, 20 * s, 34 * s, shade(B.col, 0.94), OL);
  else { const k = B.ear === "huge" ? 1.6 : 1; p.poly([[hx - 20 * s, hy - 30 * s], [hx - 8 * s * k, hy - 80 * s * k], [hx + 10 * s, hy - 36 * s]], headCol, OL); p.poly([[hx - 12 * s, hy - 36 * s], [hx - 7 * s * k, hy - 66 * s * k], [hx + 3 * s, hy - 40 * s]], "#f0b0b8", 0); }
  if (B.fluffy) p.ell(hx - 4 * s, hy - hr * 0.85, 26 * s, 18 * s, shade(B.col, 1.04), OL);
  // collar + tag
  if (collar) { const c0 = [hx - 26 * s, hy + 26 * s], c1 = [hx + 6 * s, hy + 44 * s]; p.stroke([c0, c1], 10 * s + 5, INK); p.stroke([c0, c1], 10 * s, collar); p.ell(c1[0] - 4 * s, c1[1] + 10 * s, 7 * s, 7 * s, "#f0c64e", 2.4); }
  // party hat
  if (hat) { const bx = hx - 4 * s, by = hy - hr * 0.8; p.poly([[bx - 24 * s, by + 6 * s], [bx + 24 * s, by - 2 * s], [bx + 6 * s, by - 70 * s]], hat, OL); for (const t of [0.35, 0.65]) p.stroke([[bx - 24 * s + 30 * s * t, by + 6 * s - 76 * s * t], [bx + 24 * s - 18 * s * t, by - 2 * s - 68 * s * t]], 5 * s, "#fbf6e2"); p.ell(bx + 6 * s, by - 72 * s, 9 * s, 9 * s, "#f0c64e", 3); }
  // mouth prop
  if (prop === "ball") p.ell(sx + 6 * s, sy + 16 * s, 14 * s, 14 * s, "#f6f6f2", OL * 0.7);
  else if (prop === "tennis") p.ell(sx + 6 * s, sy + 16 * s, 15 * s, 15 * s, "#d8e84a", OL * 0.7);
  else if (prop === "bone") { p.poly([[sx - 18 * s, sy + 12 * s], [sx + 30 * s, sy + 12 * s], [sx + 30 * s, sy + 22 * s], [sx - 18 * s, sy + 22 * s]], "#f6efe0", 3); for (const d of [-18, 30]) for (const e of [10, 24]) p.ell(sx + d * s, sy + e * s, 7 * s, 7 * s, "#f6efe0", 3); }
  else if (prop === "check") { p.poly([[sx - 20 * s, sy + 6 * s], [sx + 80 * s, sy - 4 * s], [sx + 84 * s, sy + 40 * s], [sx - 16 * s, sy + 50 * s]], "#eef6ea", 3); p.stroke([[sx + 4 * s, sy + 22 * s], [sx + 60 * s, sy + 16 * s]], 3 * s, "#4a8a5a"); }
  else if (prop === "cash") ZPROP.cash(p, sx + 4 * s, sy + 30 * s, 1.4 * s);
};

function xHead2(p, o, cx0, hc, H, HH, u, side) {
  const cx = cx0 - (side ? 6 * u : 0);
  if (o.flatCap) { const c = o.flatCap; p.ell(cx + (side ? 10 * u : 0), hc - 30 * u, 56 * u, 22 * u, c, 3.2 * u, 180, 360); p.poly([[cx - 54 * u, hc - 30 * u], [cx + 56 * u, hc - 32 * u], [cx + 50 * u, hc - 22 * u], [cx - 50 * u, hc - 22 * u]], shade(c, 0.85), 2.8 * u); p.ell(cx + (side ? 40 * u : 6 * u), hc - 22 * u, side ? 24 * u : 42 * u, 7 * u, shade(c, 0.7), 2.4 * u, 0, 180); p.dot(cx, hc - 50 * u, 3 * u, shade(c, 0.6)); }
  if (o.visor) { const c = o.visor; p.stroke([[cx - 47 * u, hc - 24 * u], [cx, hc - 30 * u], [cx + 47 * u, hc - 24 * u]], 9 * u, INK); p.stroke([[cx - 46 * u, hc - 24 * u], [cx, hc - 30 * u], [cx + 46 * u, hc - 24 * u]], 6 * u, c); p.ell(cx + (side ? 36 * u : 0), hc - 22 * u, side ? 30 * u : 44 * u, 11 * u, c, 2.6 * u, 0, 180); }
  if (o.bucketHat) { const c = o.bucketHat; p.ell(cx, hc - 30 * u, 72 * u, 14 * u, shade(c, 0.88), 3 * u); p.poly([[cx - 44 * u, hc - 30 * u], [cx - 38 * u, hc - 72 * u], [cx + 38 * u, hc - 72 * u], [cx + 44 * u, hc - 30 * u]], c, 3.2 * u); p.stroke([[cx - 43 * u, hc - 38 * u], [cx + 43 * u, hc - 38 * u]], 4 * u, shade(c, 0.7)); }
  if (o.partyHat) { const c = o.partyHat, by = hc - 44 * u; p.poly([[cx - 30 * u, by + 6 * u], [cx + 30 * u, by + 6 * u], [cx + 4 * u, by - 70 * u]], c, 3 * u); for (const t of [0.3, 0.6]) p.stroke([[cx - 30 * u + 34 * u * t, by + 6 * u - 76 * u * t], [cx + 30 * u - 26 * u * t, by + 6 * u - 76 * u * t]], 4 * u, "#fbf6e2"); p.ell(cx + 4 * u, by - 72 * u, 9 * u, 9 * u, "#f0c64e", 2.4 * u); }
  if (o.whistle && !side) { p.stroke([[cx - 14 * u, hc + 44 * u], [cx, hc + 86 * u], [cx + 14 * u, hc + 44 * u]], 1.6 * u, o.whistle); p.poly([[cx - 5 * u, hc + 84 * u], [cx + 9 * u, hc + 84 * u], [cx + 9 * u, hc + 94 * u], [cx - 5 * u, hc + 94 * u]], "#d0d4dc", 1.4 * u); }
}
function xTorso2(p, o, tcx, chin, torsoBot, u, T, side) {
  const cx = tcx + (side ? 6 * u : 0);
  if (o.argyle) { const [c1, c2] = o.argyle; for (let r = 0; r < 7; r++) for (let c = -4; c <= 4; c++) { const x = cx + c * 22 * u + (r % 2) * 11 * u, y = chin + 14 * u + r * 18 * u; p.poly([[x, y - 10 * u], [x + 10 * u, y], [x, y + 10 * u], [x - 10 * u, y]], (r + c) % 2 ? c1 : c2, 0); } for (let c = -6; c <= 6; c++) p.stroke([[cx + c * 22 * u - 40 * u, chin], [cx + c * 22 * u + 40 * u, torsoBot]], 0.9 * u, "rgba(255,255,255,0.45)"); }
  if (o.sash) { p.band([[cx - 40 * u, chin + 4 * u], [cx + 44 * u, torsoBot - 10 * u]], o.sash, 14 * u, 1.2 * u); p.stroke([[cx - 36 * u, chin + 2 * u], [cx + 48 * u, torsoBot - 14 * u]], 3 * u, "#f6f6f2"); }
  if (o.hoodie && !side) { p.ell(cx, chin + 2 * u, 34 * u, 12 * u, shade(o.top, 0.85), 1.6 * u); for (const s of [-1, 1]) p.stroke([[cx + s * 8 * u, chin + 6 * u], [cx + s * 9 * u, chin + 32 * u]], 1.8 * u, "#f6f6f2"); p.poly([[cx - 26 * u, chin + 62 * u], [cx + 26 * u, chin + 62 * u], [cx + 30 * u, chin + 86 * u], [cx - 30 * u, chin + 86 * u]], shade(o.top, 0.88), 1.2 * u); }
  if (o.suspenders && !side) { for (const s2 of [-1, 1]) p.stroke([[cx + s2 * 22 * u, chin + 2 * u], [cx + s2 * 26 * u, torsoBot]], 5 * u, o.suspenders); }
  if (o.watchChain && !side) { const pts = []; for (let i = 0; i <= 10; i++) { const t = i / 10; pts.push([cx + 6 * u + t * 34 * u, chin + 74 * u + Math.sin(t * Math.PI) * 12 * u]); } p.stroke(pts, 2.2 * u, "#e8c45a"); p.dot(cx + 40 * u, chin + 74 * u, 4 * u, "#e8c45a"); }
  if (o.kurta && !side) { p.stroke([[cx, chin + 2 * u], [cx, chin + 56 * u]], 2.4 * u, shade(o.top, 0.72)); for (let i = 0; i < 3; i++) p.dot(cx + 3 * u, chin + 14 * u + i * 14 * u, 2.4 * u, o.kurta === true ? "#e8c45a" : o.kurta); p.stroke([[cx - 14 * u, chin + 1 * u], [cx, chin + 5 * u], [cx + 14 * u, chin + 1 * u]], 3 * u, shade(o.top, 0.8)); }
  if (o.nehru) { for (const s2 of side ? [1] : [-1, 1]) p.poly([[cx + s2 * 6 * u, chin - 4 * u], [cx + s2 * 72 * u, chin - 4 * u], [cx + s2 * 72 * u, torsoBot + 4 * u], [cx + s2 * 8 * u, torsoBot + 4 * u]], o.nehru, 1.4 * u); if (!side) { p.stroke([[cx - 16 * u, chin - 1 * u], [cx + 16 * u, chin - 1 * u]], 5 * u, shade(o.nehru, 0.8)); for (let i = 0; i < 4; i++) p.dot(cx + 9 * u, chin + 16 * u + i * 17 * u, 2.6 * u, "#f2d27a"); p.poly([[cx - 52 * u, chin + 50 * u], [cx - 34 * u, chin + 50 * u], [cx - 34 * u, chin + 56 * u], [cx - 52 * u, chin + 56 * u]], o.pocketSq2 || "#f2d27a", 0); } }
  if (o.khaki && !side) { for (const s2 of [-1, 1]) { p.poly([[cx + s2 * 18 * u, chin + 22 * u], [cx + s2 * 44 * u, chin + 22 * u], [cx + s2 * 44 * u, chin + 44 * u], [cx + s2 * 18 * u, chin + 44 * u]], shade(o.top, 0.88), 1.4 * u); p.dot(cx + s2 * 31 * u, chin + 26 * u, 2 * u, "#c8a24a"); } p.poly([[cx + 22 * u, chin + 4 * u], [cx + 46 * u, chin + 4 * u], [cx + 46 * u, chin + 16 * u], [cx + 22 * u, chin + 16 * u]], "#2f4a74", 1.2 * u); }
  if (o.cardigan && !side) { p.stroke([[cx, chin + 4 * u], [cx, torsoBot]], 3 * u, shade(o.top, 0.7)); for (let i = 0; i < 4; i++) p.dot(cx + 4 * u, chin + 22 * u + i * 16 * u, 2.6 * u, "#e8dcc0"); }
}
/** a one-dollar bill (800 x 380) */
export const fxDollar = (p, k = 0) => { const g = p.g; p.poly(rr9(20, 20, 760, 340, 18), "#d8e6c8", 8); p.poly(rr9(48, 46, 704, 288, 10), null, 4); g.strokeStyle = "#4a7a5a"; g.lineWidth = 4; g.strokeRect(70, 66, 660, 248); T9(g, "1", 120, 120, 96, "#3f6a4a", 900); T9(g, "1", 680, 120, 96, "#3f6a4a", 900); T9(g, "1", 120, 270, 96, "#3f6a4a", 900); T9(g, "1", 680, 270, 96, "#3f6a4a", 900); p.ell(400, 190, 92, 110, "#c4d8b4", 5); p.ell(400, 168, 44, 48, "#8aa88a", 0); p.ell(400, 250, 64, 36, "#8aa88a", 0); T9(g, "ONE DOLLAR", 400, 330, 34, "#3f6a4a", 800); };
/** utility bill (600 x 800): title, amount, red stamp when k */
export const fxBillP = (p, title = "WATER", amt = "$9,400", k = 0, col = "#2f5fb0") => { const g = p.g; p.poly([[30, 20], [570, 20], [570, 780], [30, 780]], "#fbf8f0", 8); p.poly([[30, 20], [570, 20], [570, 150], [30, 150]], col, 0); p.poly([[30, 20], [570, 20], [570, 780], [30, 780]], null, 8); T9(g, title, 300, 88, 76, "#ffffff", 900); for (let i = 0; i < 6; i++) p.poly([[70, 200 + i * 54], [i % 2 ? 380 : 460, 200 + i * 54], [i % 2 ? 380 : 460, 222 + i * 54], [70, 222 + i * 54]], "#c8ccd6", 0); T9(g, "TOTAL DUE", 300, 560, 46, "#23262f", 800); T9(g, amt, 300, 650, 104, "#23262f", 900); if (k) { g.save(); g.translate(300, 420); g.rotate(-0.3); p.poly([[-210, -60], [210, -60], [210, 60], [-210, 60]], null, 10, ); T9(g, "OVERDUE", 0, 4, 84, "#d8263a", 900); g.restore(); p.g.strokeStyle = "#d8263a"; } };
/** big red monthly total on a torn adding-machine strip (700 x 900) */
export const fxTotal = (p, k = 1) => { const g = p.g; const pts = [[90, 20], [610, 20], [610, 860]]; for (let i = 0; i <= 12; i++) pts.push([610 - i * 43.3, 860 + (i % 2 ? 26 : 0)]); pts.push([90, 20]); p.poly(pts, "#fbf8ec", 8); for (let i = 0; i < 5; i++) T9(g, ["9,400", "11,200", "19,400", "  ...", ""][i], 520, 100 + i * 90, 64, "#5a5e6a", 700, "right"); p.stroke([[130, 540], [570, 540]], 6, "#23262f"); T9(g, "$40,000", 350, 650, 124, "#d8263a", 900); T9(g, "/ MONTH", 350, 770, 64, "#d8263a", 900); };
/** members counter board (900 x 520) */
export const fxBoard9 = (p, n = 1500) => { const g = p.g; p.poly(rr9(20, 20, 860, 480, 30), "#2f6a4a", 10); T9(g, "MEMBERS", 450, 120, 84, "#f6efe0", 900); p.poly(rr9(90, 200, 720, 240, 20), "#14161a", 6); T9(g, Math.round(n).toLocaleString("en-US"), 450, 326, 176, "#f0c23e", 900); };
/** giant novelty check (1200 x 560) */
export const fxCheck = (p, amt = "$8,000,000", who = "PAW PARK") => { const g = p.g; p.poly(rr9(20, 20, 1160, 520, 20), "#eef6ea", 10); p.poly([[20, 20], [1180, 20], [1180, 110], [20, 110]], "#2f6a4a", 0); p.poly(rr9(20, 20, 1160, 520, 20), null, 10); T9(g, "PAY TO THE ORDER OF", 330, 168, 40, "#5a6a5e", 800); T9(g, who, 760, 168, 58, "#23262f", 900); p.stroke([[80, 200], [1120, 200]], 3, "#9aa89e"); p.poly(rr9(150, 250, 900, 170, 16), "#ffffff", 6); T9(g, amt, 600, 338, 140, "#23262f", 900); p.stroke([[700, 490], [1100, 470]], 5, "#2f3a6a"); };

// ===================== vo11 "Pumpkin Smash": farm wardrobe, pig, elephant =====================
function xHead3(p, o, cx0, hc, H, HH, u, side) {
  const cx = cx0 - (side ? 6 * u : 0);
  if (o.cowboyHat) { const c = o.cowboyHat, dk = shade(c, 0.78); p.ell(cx, hc - 32 * u, 88 * u, 15 * u, dk, 3 * u); p.poly([[cx - 40 * u, hc - 32 * u], [cx - 36 * u, hc - 74 * u], [cx - 12 * u, hc - 82 * u], [cx, hc - 72 * u], [cx + 12 * u, hc - 82 * u], [cx + 36 * u, hc - 74 * u], [cx + 40 * u, hc - 32 * u]], c, 3.2 * u); p.stroke([[cx - 40 * u, hc - 40 * u], [cx + 40 * u, hc - 40 * u]], 6 * u, o.hatBand || "#6a3a24"); for (const s of [-1, 1]) p.arc(cx + s * 70 * u, hc - 40 * u, 22 * u, 12 * u, s < 0 ? 90 : -90, s < 0 ? 270 : 90, 3 * u, dk); }
  if (o.pith) { const c = o.pith; p.ell(cx, hc - 30 * u, 70 * u, 13 * u, shade(c, 0.85), 3 * u); p.ell(cx, hc - 32 * u, 48 * u, 42 * u, c, 3.2 * u, 180, 360); p.stroke([[cx - 47 * u, hc - 38 * u], [cx + 47 * u, hc - 38 * u]], 5 * u, "#6a4a2a"); }
  if (o.goggles === "eyes" && !side) { p.stroke([[cx - 50 * u, hc - 4 * u], [cx + 50 * u, hc - 4 * u]], 6 * u, "#2a2a30"); for (const s of [-1, 1]) p.ell(cx + s * 16 * u, hc - 2 * u, 15 * u, 12 * u, "rgba(180,230,255,0.35)", 3.4 * u); }
  if (o.goggles === "up" && !side) { p.stroke([[cx - 48 * u, hc - 34 * u], [cx + 48 * u, hc - 34 * u]], 6 * u, "#2a2a30"); for (const s of [-1, 1]) p.ell(cx + s * 16 * u, hc - 36 * u, 14 * u, 10 * u, "#9ad8f0", 3.2 * u); }
  { const ch = hc + H.b;
    if (o.poptart) { const mx = cx + (side ? 36 * u : 0), my = hc + 26 * u; p.poly([[mx - 13 * u, my - 8 * u], [mx + 13 * u, my - 8 * u], [mx + 13 * u, my + 22 * u], [mx - 13 * u, my + 22 * u]], "#dcae6c", 2.4 * u); p.poly([[mx - 8 * u, my - 3 * u], [mx + 8 * u, my - 3 * u], [mx + 8 * u, my + 17 * u], [mx - 8 * u, my + 17 * u]], "#f79ab8", 0); for (const [dx, dy, c] of [[-4, 2, "#3a80c4"], [3, 6, "#f0c23e"], [-2, 11, "#4aa56a"], [5, 13, "#3a80c4"]]) p.dot(mx + dx * u, my + dy * u, 1.3 * u, c); }
    if (o.steth && !side) { const pts = [[cx - 26 * u, ch + 4 * u], [cx - 22 * u, ch + 38 * u], [cx, ch + 56 * u], [cx + 22 * u, ch + 38 * u], [cx + 26 * u, ch + 4 * u]]; p.stroke(pts, 3.4 * u + 3, INK); p.stroke(pts, 3.4 * u, "#4a4e5a"); p.dot(cx, ch + 62 * u, 8 * u + 2, INK); p.dot(cx, ch + 62 * u, 8 * u, "#c8ccd4"); }
    if (o.backpack && !side) { for (const s of [-1, 1]) { p.stroke([[cx + s * 30 * u, ch + 6 * u], [cx + s * 36 * u, ch + 74 * u]], 7 * u + 3, INK); p.stroke([[cx + s * 30 * u, ch + 6 * u], [cx + s * 36 * u, ch + 74 * u]], 7 * u, o.backpack); } for (const [dx, r] of [[-54, -0.3], [58, 0.25]]) { p.poly([[cx + (dx - 9) * u, ch - 22 * u], [cx + (dx + 9) * u, ch - 24 * u + r * 8 * u], [cx + (dx + 10) * u, ch + 4 * u], [cx + (dx - 8) * u, ch + 4 * u]], "#fdfbf2", 1.8 * u); } }
    if (o.backpack && side) { p.poly([[cx - 84 * u, ch + 8 * u], [cx - 44 * u, ch + 4 * u], [cx - 42 * u, ch + 88 * u], [cx - 86 * u, ch + 84 * u]], o.backpack, 3 * u); p.poly([[cx - 84 * u, ch + 8 * u], [cx - 100 * u, ch - 24 * u], [cx - 66 * u, ch - 20 * u], [cx - 44 * u, ch + 4 * u]], shade(o.backpack, 0.75), 2.6 * u); p.poly([[cx - 76 * u, ch - 16 * u], [cx - 56 * u, ch - 20 * u], [cx - 52 * u, ch + 6 * u], [cx - 72 * u, ch + 8 * u]], "#fdfbf2", 1.8 * u); p.poly([[cx - 78 * u, ch + 44 * u], [cx - 52 * u, ch + 42 * u], [cx - 52 * u, ch + 70 * u], [cx - 78 * u, ch + 72 * u]], shade(o.backpack, 0.85), 1.6 * u); }
    if (o.laces && !side) for (const d of [-1, 1]) { const fx = 300 + d * 20 * u, pts = [[fx, 962], [fx + d * 12 * u, 972], [fx + d * 20 * u, 958], [fx + d * 28 * u, 972]]; p.stroke(pts, 2.6 * u + 3, INK); p.stroke(pts, 2.6 * u, "#ffffff"); }
  }
  if (o.bowler) { const c = o.bowler, y = hc - H.b * 0.6; p.ell(cx, y + 6 * u, 62 * u, 12 * u, shade(c, 0.85), 3 * u); p.ell(cx, y - 12 * u, 44 * u, 34 * u, c, 3.2 * u, 180, 360); p.stroke([[cx - 43 * u, y - 2 * u], [cx + 43 * u, y - 2 * u]], 5 * u, o.hatBand || "#1a1418"); }
  if (o.boater) { const c = o.boater, y = hc - H.b * 0.62; p.ell(cx, y + 2 * u, 70 * u, 11 * u, shade(c, 0.88), 3 * u); p.poly([[cx - 40 * u, y], [cx - 38 * u, y - 26 * u], [cx + 38 * u, y - 26 * u], [cx + 40 * u, y]], c, 3.2 * u); p.stroke([[cx - 39 * u, y - 8 * u], [cx + 39 * u, y - 8 * u]], 7 * u, o.hatBand || "#c9273f"); for (let i = -3; i <= 3; i++) p.stroke([[cx + i * 10 * u, y - 24 * u], [cx + i * 10 * u + 3 * u, y - 14 * u]], 1 * u, shade(c, 0.75)); } // vo25 straw boater
  // ICE CROWN (vo22 "Ice King"): sits on top of the hat (bowler / top hat) or the head; o.crown = 0..1 drop-in (1 = seated)
  if (o.crown) { const k = typeof o.crown === "number" ? o.crown : 1, base = hc - (o.bowler ? H.b * 0.6 + 40 * u : o.topHat ? 120 * u : H.b * 0.75) - (1 - k) * 160 * u, w = 40 * u;
    const pts = [[cx - w, base], [cx - w, base - 22 * u], [cx - 26 * u, base - 8 * u], [cx - 13 * u, base - 32 * u], [cx, base - 10 * u], [cx + 13 * u, base - 32 * u], [cx + 26 * u, base - 8 * u], [cx + w, base - 22 * u], [cx + w, base]];
    p.poly(pts, "#bfe8fa", 3.2 * u); p.poly([[cx - w + 4 * u, base - 4 * u], [cx - w + 4 * u, base - 12 * u], [cx + w - 4 * u, base - 12 * u], [cx + w - 4 * u, base - 4 * u]], "#e8f8ff", 0);
    for (const dx of [-26, 0, 26]) p.ell(cx + dx * u, base - 6 * u, 4 * u, 4 * u, "#7ac8f0", 1.4 * u); p.ell(cx - 18 * u, base - 18 * u, 2.5 * u, 6 * u, "#ffffff", 0); }
  if (o.curlers && !side) { for (const [dx, dy] of [[-40, -46], [-14, -60], [14, -60], [40, -46], [-52, -18], [52, -18]]) { p.poly([[cx + (dx - 9) * u, hc + (dy - 6) * u], [cx + (dx + 9) * u, hc + (dy - 6) * u], [cx + (dx + 9) * u, hc + (dy + 6) * u], [cx + (dx - 9) * u, hc + (dy + 6) * u]], o.curlers, 2 * u); } }
  if (o.topi) { const y = hc - H.b * 0.62; p.poly([[cx - 50 * u, y + 8 * u], [cx - 44 * u, y - 18 * u], [cx + 44 * u, y - 18 * u], [cx + 50 * u, y + 8 * u]], o.topi, 3 * u); p.stroke([[cx - 40 * u, y - 16 * u], [cx, y - 6 * u], [cx + 40 * u, y - 16 * u]], 2 * u, shade(o.topi, 0.8)); }
  if (o.chefHat) { const y = hc - H.b * 0.55; p.poly([[cx - 40 * u, y + 6 * u], [cx + 40 * u, y + 6 * u], [cx + 40 * u, y - 16 * u], [cx - 40 * u, y - 16 * u]], "#fbfbf6", 3 * u); for (const [dx, r] of [[-30, 24], [0, 30], [30, 24]]) p.ell(cx + dx * u, y - 30 * u, r * u, r * u, "#fbfbf6", 3 * u); p.poly([[cx - 38 * u, y + 4 * u], [cx + 38 * u, y + 4 * u], [cx + 38 * u, y - 14 * u], [cx - 38 * u, y - 14 * u]], "#fbfbf6", 0); }
  if (o.garland && !side) { const ch = hc + H.b; for (let i = 0; i <= 18; i++) { const a = (i / 18) * Math.PI, x = cx + Math.cos(a) * 34 * u, y = ch - 4 * u + Math.sin(a) * 62 * u; p.ell(x, y, 7.5 * u, 7.5 * u, i % 2 ? "#f08a1a" : "#f6c21a", 1.6 * u); } }
  if (o.paperHat) { const c = o.paperHat; p.poly([[cx - 47 * u, hc - 30 * u], [cx - 40 * u, hc - 70 * u], [cx + 40 * u, hc - 70 * u], [cx + 47 * u, hc - 30 * u]], c, 3.2 * u); p.stroke([[cx - 45 * u, hc - 40 * u], [cx + 45 * u, hc - 40 * u]], 7 * u, o.hatBand || "#f08aa8"); p.stroke([[cx - 40 * u, hc - 70 * u], [cx, hc - 62 * u], [cx + 40 * u, hc - 70 * u]], 2.4 * u, INK); }
  if (o.sweat) { for (const [dx, dy, r] of side ? [[20, -6, 5], [34, 14, 4]] : [[-52, -4, 5], [54, 8, 5], [-44, 22, 4], [30, -30, 4]]) { p.poly([[cx + dx * u, hc + (dy - 2.2 * r) * u], [cx + (dx + r) * u, hc + dy * u], [cx + dx * u, hc + (dy + r) * u], [cx + (dx - r) * u, hc + dy * u]], "#9adcff", 1.6 * u); } }
  if (o.robe && !side) { p.band([[cx - 30 * u, hc + 70 * u], [cx, hc + 108 * u], [cx + 30 * u, hc + 70 * u]], o.robe, 10 * u, 1 * u); }
}
BREEDS.pig = { col: "#f2a8b0", s: 0.95, legK: 0.42, lenK: 1.15, snout: 0.5, ear: "small", tail: "curl", wide: true, pig: true };
BREEDS.collie = { col: "#2a2226", belly: "#f4f2ee", face: "#f4f2ee", s: 0.95, legK: 1.0, lenK: 1.0, snout: 1.05, ear: "flop", tail: "plume" };
/** side-view elephant facing right (design 600x1000, feet at 975). trunk 0 down .. 1 curled up to mouth; prop: pumpkin in trunk */
export const elephantSide = (p, opts = {}) => {
  const { phase = 0, mode = "stand", trunk = 0, blink = 0, prop = null, ear = 0 } = opts, col = "#8e96a6", dk = shade(col, 0.72), far = shade(col, 0.6), OL = 7, sole = 975;
  const T = phase * Math.PI * 2, legL = 190, bL = 210, bH = 150, cx = 300, cy = sole - legL - bH * 0.55 + (mode === "walk" ? -Math.abs(Math.sin(T * 2)) * 5 : 0);
  const leg = (x, ang, c) => { const top = [x, cy + bH * 0.4], foot = [x + Math.sin(ang) * 40, sole - 14]; p.stroke([top, foot], 70 + 7, INK); p.stroke([top, foot], 70, c); p.ell(foot[0], foot[1] + 4, 38, 14, shade(c, 0.9), 4); };
  const sw = mode === "walk" ? 0.3 : 0;
  leg(cx - bL * 0.55, sw * Math.sin(T + Math.PI), far); leg(cx + bL * 0.5, sw * Math.sin(T), far);
  p.stroke([[cx - bL * 0.95, cy - 40], [cx - bL * 1.12, cy + 60]], 14, INK); p.stroke([[cx - bL * 0.95, cy - 40], [cx - bL * 1.12, cy + 60]], 8, col);
  p.ell(cx, cy, bL, bH, col, OL);
  p.ell(cx - 10, cy + bH * 0.55, bL * 0.8, bH * 0.3, dk, 0);
  p.ell(cx, cy, bL, bH, null, OL);
  leg(cx - bL * 0.45, sw * Math.sin(T), col); leg(cx + bL * 0.6, sw * Math.sin(T + Math.PI), col);
  const hx = cx + bL * 0.95, hy = cy - bH * 0.55;
  p.ell(hx - 30, hy + 20, 70 + ear * 8, 95 + ear * 6, shade(col, 0.85), OL);
  p.ell(hx + 30, hy, 95, 85, col, OL);
  // trunk: from face down (trunk 0) or curled up (1)
  const t0 = [hx + 100, hy + 20], m = [hx + 150, hy + 120 - 140 * trunk], e = [hx + 120 - 20 * trunk, hy + 230 - 300 * trunk];
  const tr = curve(t0, m, e); p.stroke(tr, 54, INK); p.stroke(tr, 46, col); for (let i = 2; i < tr.length - 1; i += 2) p.stroke([[tr[i][0] - 14, tr[i][1]], [tr[i][0] + 14, tr[i][1]]], 2.4, dk);
  p.stroke([[hx + 70, hy + 60], [hx + 110, hy + 80]], 16, "#f6efe0"); 
  if (blink > 0.5) p.stroke([[hx + 40, hy - 20], [hx + 60, hy - 20]], 5); else { p.ell(hx + 50, hy - 20, 9, 11, INK, 0); p.dot(hx + 53, hy - 24, 3, "#fff"); }
  p.arc(hx + 48, hy - 38, 14, 5, 200, 340, 4);
  if (prop === "pumpkin") { p.ell(e[0], e[1] - 20, 44, 36, "#f08a24", OL); for (const d of [-16, 0, 16]) p.arc(e[0] + d, e[1] - 20, 8, 34, 90, 270, 2.4, "#c8641a"); p.stroke([[e[0], e[1] - 56], [e[0] + 6, e[1] - 70]], 8, "#5a7a2a"); }
};
Object.assign(ZPROP, {
  bat: (p, x, y, u) => { p.stroke([[x, y + 6 * u], [x + 10 * u, y - 70 * u]], 7 * u + 4, INK); p.poly([[x - 2 * u, y + 6 * u], [x + 3 * u, y + 6 * u], [x + 17 * u, y - 72 * u], [x + 4 * u, y - 74 * u]], "#d8b47a", 2.4 * u); p.ell(x + 10 * u, y - 74 * u, 7 * u, 4 * u, "#c8a46a", 2 * u); },
  sledge: (p, x, y, u) => { p.stroke([[x, y + 8 * u], [x + 4 * u, y - 70 * u]], 6 * u + 4, INK); p.stroke([[x, y + 8 * u], [x + 4 * u, y - 70 * u]], 6 * u, "#c89a5a"); p.poly([[x - 18 * u, y - 86 * u], [x + 26 * u, y - 86 * u], [x + 26 * u, y - 66 * u], [x - 18 * u, y - 66 * u]], "#4a4e58", 3 * u); },
  slingshot: (p, x, y, u) => { p.stroke([[x, y + 4 * u], [x, y - 24 * u], [x - 14 * u, y - 46 * u]], 5 * u + 4, INK); p.stroke([[x, y + 4 * u], [x, y - 24 * u], [x - 14 * u, y - 46 * u]], 5 * u, "#8a5a2a"); p.stroke([[x, y - 24 * u], [x + 14 * u, y - 46 * u]], 5 * u + 4, INK); p.stroke([[x, y - 24 * u], [x + 14 * u, y - 46 * u]], 5 * u, "#8a5a2a"); p.stroke([[x - 14 * u, y - 46 * u], [x, y - 30 * u], [x + 14 * u, y - 46 * u]], 2 * u, "#c8402f"); },
  pumpkin: (p, x, y, u) => { p.ell(x, y - 6 * u, 26 * u, 21 * u, "#f08a24", 2.8 * u); for (const d of [-10, 0, 10]) p.arc(x + d * u, y - 6 * u, 6 * u, 20 * u, 90, 270, 1.6 * u, "#c8641a"); p.stroke([[x, y - 27 * u], [x + 4 * u, y - 36 * u]], 5 * u, "#5a7a2a"); },
  mug: (p, x, y, u) => { p.poly([[x - 9 * u, y - 18 * u], [x + 9 * u, y - 18 * u], [x + 9 * u, y + 4 * u], [x - 9 * u, y + 4 * u]], "#c9402f", 2.4 * u); p.arc(x + 12 * u, y - 7 * u, 6 * u, 7 * u, -90, 90, 2.4 * u, "#c9402f"); },
});
/** pumpkin splat burst (800 x 800), t 0..1 */
export const fxSplat = (p, t = 0.5, seed = 1) => { const R = (k) => { const x = Math.sin(seed * 91.3 + k * 17.7) * 43758.5; return x - Math.floor(x); }; const e = 1 - (1 - Math.min(1, t * 1.6)) ** 3, fade = t > 0.7 ? 1 - (t - 0.7) / 0.3 : 1; const g = p.g; g.save(); g.globalAlpha = Math.max(0, fade);
  for (let i = 0; i < 14; i++) { const a = R(i) * 6.28, d = (120 + R(i + 40) * 230) * e, r = (26 + R(i + 80) * 40) * (1 - 0.4 * t); p.ell(400 + Math.cos(a) * d, 430 + Math.sin(a) * d * 0.7 + 120 * t * t, r, r * 0.8, i % 3 ? "#f08a24" : "#f6b84a", 5, 0, 360, a); }
  for (let i = 0; i < 18; i++) { const a = R(i + 200) * 6.28, d = (80 + R(i + 300) * 300) * e; p.ell(400 + Math.cos(a) * d, 430 + Math.sin(a) * d * 0.7 + 160 * t * t, 9, 5, "#fbf2d0", 2, 0, 360, a); }
  p.ell(400, 440, 150 * (0.6 + 0.4 * e), 90 * (0.6 + 0.4 * e), "#e8781a", 6); for (let i = 0; i < 6; i++) { const a = R(i + 500) * 6.28; p.ell(400 + Math.cos(a) * 80 * e, 440 + Math.sin(a) * 40 * e, 30, 22, "#f6d07a", 0); }
  g.restore(); };
/** painted wooden road sign (1000 x 640): lines of text */
export const fxSign11 = (p, lines = ["PUMPKINS", "$5"], k = 0) => { const g = p.g; for (const x of [180, 820]) { p.poly([[x - 18, 300], [x + 18, 300], [x + 18, 640], [x - 18, 640]], "#7a5a3a", 6); } for (let i = 0; i < 3; i++) p.poly([[40, 40 + i * 120], [960, 40 + i * 120 + (i % 2 ? 6 : -4)], [960, 156 + i * 120], [40, 156 + i * 120]], ["#c99258", "#b98048", "#c99258"][i], 6); for (let i = 0; i < 3; i++) for (const x of [70, 930]) p.dot(x, 98 + i * 120, 7, "#3a2a1a");
  const n = lines.length; lines.forEach((t, i) => { const sz = n > 2 ? (i === 0 ? 108 : 78) : 120; g.font = `900 ${sz}px Avenir Next, Arial`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 10; g.strokeStyle = "#fbf2e0"; g.strokeText(t, 500, 70 + (n > 2 ? [32, 160, 268][i] : [60, 220][i])); g.fillStyle = i === 0 ? "#c8341f" : "#2a1a14"; g.fillText(t, 500, 70 + (n > 2 ? [32, 160, 268][i] : [60, 220][i])); });
  if (k) { g.save(); g.translate(500, 180); g.rotate(-0.12); g.strokeStyle = "#2a8a4a"; g.lineWidth = 12; g.strokeRect(-300, -60, 600, 120); g.restore(); } };
/** rubber stamp CANCELED on an order form (800 x 900); k = stamp in */
export const fxOrder11 = (p, k = 0) => { const g = p.g; p.poly([[60, 30], [740, 30], [740, 870], [60, 870]], "#fbf8f0", 8); p.poly([[60, 30], [740, 30], [740, 160], [60, 160]], "#2f8a4a", 0); p.poly([[60, 30], [740, 30], [740, 870], [60, 870]], null, 8); g.font = "900 64px Avenir Next, Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#fff"; g.fillText("PURCHASE ORDER", 400, 96); g.fillStyle = "#23262f"; g.font = "800 56px Avenir Next, Arial"; g.fillText("PUMPKINS", 400, 260); g.font = "900 120px Avenir Next, Arial"; g.fillText("10,000", 400, 400); for (let i = 0; i < 4; i++) p.poly([[120, 520 + i * 70], [i % 2 ? 520 : 680, 520 + i * 70], [i % 2 ? 520 : 680, 540 + i * 70], [120, 540 + i * 70]], "#c8ccd6", 0);
  if (k > 0) { g.save(); g.translate(400, 470); g.rotate(-0.28); const s = 1 + (1 - k) * 0.8; g.scale(s, s); g.globalAlpha = Math.min(1, k * 1.5); g.strokeStyle = "#d8263a"; g.lineWidth = 16; g.strokeRect(-330, -90, 660, 180); g.fillStyle = "#d8263a"; g.font = "900 128px Avenir Next, Arial"; g.fillText("CANCELED", 0, 8); g.restore(); } };

// ---- vo12 "Jam Cones" props ----
Object.assign(ZPROP, {
  cone: (p, x, y, u) => { p.poly([[x - 10 * u, y - 16 * u], [x + 10 * u, y - 16 * u], [x, y + 20 * u]], "#d8a45a", 2.4 * u); p.stroke([[x - 6 * u, y - 8 * u], [x + 3 * u, y + 6 * u]], 1.2 * u, "#a8742a"); p.stroke([[x + 6 * u, y - 8 * u], [x - 3 * u, y + 6 * u]], 1.2 * u, "#a8742a"); p.ell(x, y - 26 * u, 14 * u, 13 * u, "#f79ab8", 2.6 * u); p.ell(x, y - 43 * u, 11 * u, 10 * u, "#fdf6e4", 2.4 * u); p.dot(x + 2 * u, y - 55 * u, 4 * u + 2, INK); p.dot(x + 2 * u, y - 55 * u, 4 * u, "#d8263a"); },
  pop: (p, x, y, u) => { p.stroke([[x, y + 10 * u], [x, y - 14 * u]], 4 * u + 3, INK); p.stroke([[x, y + 10 * u], [x, y - 14 * u]], 4 * u, "#e8d2a0"); const g = p.g; g.beginPath(); g.roundRect(x - 11 * u, y - 52 * u, 22 * u, 40 * u, 9 * u); g.fillStyle = "#ff7a5a"; g.fill(); g.lineWidth = 2.6 * u; g.strokeStyle = INK; g.stroke(); p.stroke([[x - 4 * u, y - 44 * u], [x - 4 * u, y - 26 * u]], 2 * u, "#ffc2a8"); },
  cooler: (p, x, y, u) => { p.arc(x, y + 14 * u, 22 * u, 16 * u, 180, 360, 3 * u, "#e8ecf0"); p.poly([[x - 34 * u, y + 16 * u], [x + 34 * u, y + 16 * u], [x + 30 * u, y + 60 * u], [x - 30 * u, y + 60 * u]], "#2f8ad8", 2.8 * u); p.poly([[x - 37 * u, y + 8 * u], [x + 37 * u, y + 8 * u], [x + 37 * u, y + 20 * u], [x - 37 * u, y + 20 * u]], "#f4f6fa", 2.6 * u); p.poly([[x - 16 * u, y + 28 * u], [x + 16 * u, y + 28 * u], [x + 16 * u, y + 52 * u], [x - 16 * u, y + 52 * u]], "#fdf6e4", 1.6 * u); const g = p.g; g.font = `900 ${20 * u}px Avenir Next, Arial`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#c9273f"; g.fillText("$3", x, y + 41 * u); },
  coolerP: (p, x, y, u) => { p.arc(x, y + 14 * u, 22 * u, 16 * u, 180, 360, 3 * u, "#e8ecf0"); p.poly([[x - 34 * u, y + 16 * u], [x + 34 * u, y + 16 * u], [x + 30 * u, y + 60 * u], [x - 30 * u, y + 60 * u]], "#2f8ad8", 2.8 * u); p.poly([[x - 37 * u, y + 8 * u], [x + 37 * u, y + 8 * u], [x + 37 * u, y + 20 * u], [x - 37 * u, y + 20 * u]], "#f4f6fa", 2.6 * u); p.poly([[x - 16 * u, y + 28 * u], [x + 16 * u, y + 28 * u], [x + 16 * u, y + 52 * u], [x - 16 * u, y + 52 * u]], "#fdf6e4", 1.6 * u); },
  stop: (p, x, y, u) => { p.stroke([[x, y + 34 * u], [x, y - 50 * u]], 5 * u + 4, INK); p.stroke([[x, y + 34 * u], [x, y - 50 * u]], 5 * u, "#e8e4dc"); const pts = []; for (let i = 0; i < 8; i++) { const a = (i + 0.5) * Math.PI / 4; pts.push([x + Math.cos(a) * 30 * u, y - 72 * u + Math.sin(a) * 30 * u]); } p.poly(pts, "#d8263a", 3 * u); const g = p.g; g.font = `900 ${17 * u}px Avenir Next, Arial`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#ffffff"; g.fillText("STOP", x, y - 71 * u); },
  cocoa: (p, x, y, u) => { p.poly([[x - 10 * u, y - 22 * u], [x + 10 * u, y - 22 * u], [x + 8 * u, y + 6 * u], [x - 8 * u, y + 6 * u]], "#fdf6e4", 2.4 * u); p.poly([[x - 9.4 * u, y - 10 * u], [x + 9.4 * u, y - 10 * u], [x + 8.8 * u, y - 2 * u], [x - 8.8 * u, y - 2 * u]], "#f08aa8", 0); p.stroke([[x - 4 * u, y - 28 * u], [x - 1 * u, y - 36 * u], [x - 5 * u, y - 44 * u]], 2 * u, "#e8ecf2"); p.stroke([[x + 5 * u, y - 28 * u], [x + 8 * u, y - 36 * u], [x + 4 * u, y - 44 * u]], 2 * u, "#e8ecf2"); },
});

// ---- vo13 "Thirty Seconds" props ----
Object.assign(ZPROP, {
  watch: (p, x, y, u) => { const g = p.g; p.stroke([[x - 2 * u, y + 20 * u], [x + 2 * u, y - 6 * u]], 9 * u, "#23262f"); g.beginPath(); g.roundRect(x - 13 * u, y - 4 * u, 26 * u, 28 * u, 7 * u); g.fillStyle = "#15161c"; g.fill(); g.lineWidth = 2.4 * u; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.arc(x, y + 10 * u, 8 * u, -1.57, 3.4); g.lineWidth = 3 * u; g.strokeStyle = "#4af07a"; g.stroke(); },
  capH: (p, x, y, u) => { p.ell(x, y + 4 * u, 30 * u, 9 * u, "#1f2a44", 2.4 * u); p.ell(x, y - 4 * u, 26 * u, 18 * u, "#2a3a5a", 2.6 * u, 180, 360); },
});

// ---- vo14 "Shaadi Hall" props ----
Object.assign(ZPROP, {
  lathi: (p, x, y, u) => { p.stroke([[x - 4 * u, y + 150 * u], [x + 3 * u, y - 70 * u]], 6 * u + 4, INK); p.stroke([[x - 4 * u, y + 150 * u], [x + 3 * u, y - 70 * u]], 6 * u, "#a8743a"); for (const d of [-40, 0, 40, 80]) p.stroke([[x - 4 * u, y + d * u], [x + 4 * u, y + (d - 4) * u]], 1.6 * u, "#6a4a24"); },
  torch: (p, x, y, u) => { p.poly([[x - 7 * u, y - 4 * u], [x + 7 * u, y - 4 * u], [x + 7 * u, y + 30 * u], [x - 7 * u, y + 30 * u]], "#3a3e4a", 2.2 * u); p.poly([[x - 11 * u, y - 16 * u], [x + 11 * u, y - 16 * u], [x + 7 * u, y - 4 * u], [x - 7 * u, y - 4 * u]], "#c8ccd4", 2.2 * u); p.ell(x, y - 16 * u, 9 * u, 3 * u, "#fff6c8", 1.4 * u); },
  ladle: (p, x, y, u) => { p.stroke([[x, y + 10 * u], [x + 4 * u, y - 70 * u]], 4 * u + 4, INK); p.stroke([[x, y + 10 * u], [x + 4 * u, y - 70 * u]], 4 * u, "#c8ccd4"); p.ell(x + 5 * u, y - 82 * u, 16 * u, 12 * u, "#c8ccd4", 2.6 * u); },
  thali: (p, x, y, u) => { p.ell(x, y - 6 * u, 34 * u, 12 * u, "#d8dce4", 2.6 * u); p.ell(x, y - 8 * u, 26 * u, 8 * u, "#eef0f4", 1.2 * u); for (const [dx, c] of [[-14, "#f0c23e"], [0, "#c9502f"], [14, "#4aa56a"]]) p.ell(x + dx * u, y - 10 * u, 6 * u, 4 * u, c, 1.2 * u); p.ell(x + 2 * u, y - 16 * u, 10 * u, 6 * u, "#e8b46a", 1.6 * u); },
  ledger: (p, x, y, u) => { p.poly([[x - 26 * u, y - 30 * u], [x + 26 * u, y - 34 * u], [x + 28 * u, y + 20 * u], [x - 24 * u, y + 24 * u]], "#b8242a", 2.6 * u); p.stroke([[x - 20 * u, y - 24 * u], [x + 22 * u, y - 28 * u]], 2 * u, "#f2d27a"); p.stroke([[x - 18 * u, y + 16 * u], [x + 22 * u, y + 12 * u]], 2 * u, "#f2d27a"); },
  billS: (p, x, y, u) => { p.poly([[x - 16 * u, y - 40 * u], [x + 16 * u, y - 40 * u], [x + 16 * u, y + 6 * u], [x - 16 * u, y + 6 * u]], "#fdfbf2", 2.2 * u); for (let i = 0; i < 4; i++) p.stroke([[x - 10 * u, y - 30 * u + i * 9 * u], [x + 8 * u, y - 30 * u + i * 9 * u]], 1.6 * u, "#c8ccd6"); p.stroke([[x - 10 * u, y], [x + 10 * u, y]], 2.4 * u, "#c9273f"); },
  billL: (p, x, y, u) => { p.poly([[x - 16 * u, y - 40 * u], [x + 16 * u, y - 40 * u], [x + 16 * u, y + 140 * u], [x - 16 * u, y + 140 * u]], "#fdfbf2", 2.2 * u); for (let i = 0; i < 16; i++) p.stroke([[x - 10 * u, y - 30 * u + i * 10 * u], [x + (i % 3 ? 8 : 2) * u, y - 30 * u + i * 10 * u]], 1.6 * u, "#c8ccd6"); p.stroke([[x - 10 * u, y + 132 * u], [x + 10 * u, y + 132 * u]], 2.4 * u, "#c9273f"); },
  balloon: (p, x, y, u) => { p.stroke([[x, y], [x + 6 * u, y - 60 * u]], 1.4 * u, INK); p.ell(x + 6 * u, y - 82 * u, 18 * u, 22 * u, "#e8463a", 2.4 * u); p.ell(x + 12 * u, y - 90 * u, 4 * u, 6 * u, "#ffb0a8", 0); },
});

// ---- vo15 "Milk at the Back" props ----
const milkJug = (p, x, y, u, sc = 1) => { const w = 15 * u * sc, h = 30 * u * sc; p.poly([[x - w, y - h * 0.62], [x + w, y - h * 0.62], [x + w, y + h * 0.38], [x - w, y + h * 0.38]], "#fbfbf6", 2.4 * u); p.poly([[x - w * 0.6, y - h * 0.62], [x - w * 0.2, y - h * 0.95], [x + w * 0.35, y - h * 0.95], [x + w * 0.6, y - h * 0.62]], "#fbfbf6", 2.2 * u); p.ell(x + w * 0.05, y - h, w * 0.32, h * 0.1, "#d8263a", 1.6 * u); p.poly([[x - w * 0.8, y - h * 0.25], [x + w * 0.8, y - h * 0.25], [x + w * 0.8, y + h * 0.1], [x - w * 0.8, y + h * 0.1]], "#2f6ab8", 0); };
Object.assign(ZPROP, {
  milk: (p, x, y, u) => milkJug(p, x, y + 6 * u, u),
  milkCrate: (p, x, y, u) => { p.poly([[x - 40 * u, y - 10 * u], [x + 40 * u, y - 10 * u], [x + 36 * u, y + 34 * u], [x - 36 * u, y + 34 * u]], "#2f6ab8", 2.6 * u); for (const d of [-22, 0, 22]) milkJug(p, x + d * u, y - 14 * u, u, 0.7); p.poly([[x - 40 * u, y - 4 * u], [x + 40 * u, y - 4 * u], [x + 36 * u, y + 34 * u], [x - 36 * u, y + 34 * u]], "#2f6ab8", 2.6 * u); for (const d of [-24, -8, 8, 24]) p.stroke([[x + d * u, y], [x + d * u, y + 30 * u]], 2 * u, "#1f4a8a"); },
  basket: (p, x, y, u) => { p.arc(x, y + 6 * u, 26 * u, 22 * u, 200, 340, 3 * u, "#c9273f"); p.poly([[x - 34 * u, y + 8 * u], [x + 34 * u, y + 8 * u], [x + 28 * u, y + 48 * u], [x - 28 * u, y + 48 * u]], "#d8343f", 2.6 * u); for (const d of [-18, 0, 18]) p.stroke([[x + d * u, y + 12 * u], [x + d * u * 0.85, y + 44 * u]], 1.6 * u, "#a01e2a"); milkJug(p, x + 8 * u, y + 2 * u, u, 0.6); },
  basketFull: (p, x, y, u) => { p.arc(x, y + 6 * u, 26 * u, 30 * u, 200, 340, 3 * u, "#c9273f"); for (const [dx, dy, w, h, c] of [[-22, -10, 14, 22, "#f0c23e"], [-6, -20, 16, 30, "#e8463a"], [12, -14, 12, 24, "#8a5a3a"], [24, -6, 12, 16, "#3aa0b8"], [-16, -2, 26, 10, "#d8a45a"]]) p.poly([[x + (dx - w / 2) * u, y + (dy - h / 2) * u], [x + (dx + w / 2) * u, y + (dy - h / 2) * u], [x + (dx + w / 2) * u, y + (dy + h / 2) * u], [x + (dx - w / 2) * u, y + (dy + h / 2) * u]], c, 1.8 * u); milkJug(p, x + 2 * u, y - 18 * u, u, 0.6); p.poly([[x - 34 * u, y + 8 * u], [x + 34 * u, y + 8 * u], [x + 28 * u, y + 48 * u], [x - 28 * u, y + 48 * u]], "#d8343f", 2.6 * u); for (const d of [-18, 0, 18]) p.stroke([[x + d * u, y + 12 * u], [x + d * u * 0.85, y + 44 * u]], 1.6 * u, "#a01e2a"); },
  cookie: (p, x, y, u) => { p.poly([[x - 16 * u, y - 24 * u], [x + 16 * u, y - 24 * u], [x + 16 * u, y + 8 * u], [x - 16 * u, y + 8 * u]], "#3a6ab8", 2.2 * u); p.ell(x, y - 8 * u, 9 * u, 9 * u, "#d8a45a", 1.4 * u); for (const [a, b] of [[-3, -10], [3, -6], [0, -4]]) p.dot(x + a * u, y + b * u, 1.6 * u, "#5a3a24"); },
  chips: (p, x, y, u) => { p.poly([[x - 16 * u, y - 28 * u], [x + 16 * u, y - 28 * u], [x + 14 * u, y + 8 * u], [x - 14 * u, y + 8 * u]], "#f0c23e", 2.2 * u); p.stroke([[x - 16 * u, y - 24 * u], [x + 16 * u, y - 24 * u]], 1.6 * u, "#c9273f"); p.ell(x, y - 10 * u, 8 * u, 6 * u, "#c9273f", 0); },
  receipt: (p, x, y, u) => { p.poly([[x - 14 * u, y - 46 * u], [x + 14 * u, y - 46 * u], [x + 14 * u, y + 6 * u], [x - 14 * u, y + 6 * u]], "#fdfbf2", 2 * u); for (let i = 0; i < 5; i++) p.stroke([[x - 9 * u, y - 38 * u + i * 8 * u], [x + 7 * u, y - 38 * u + i * 8 * u]], 1.4 * u, "#c8ccd6"); },
});

// ---- vo16 "The Free Bottle" props ----
const bottle = (p, x, y, u, sc = 1, col = "#c8a8e8") => { const w = 9 * u * sc, h = 20 * u * sc; p.poly([[x - w, y - h * 0.5], [x + w, y - h * 0.5], [x + w * 1.1, y + h * 0.5], [x - w * 1.1, y + h * 0.5]], col, 2 * u); p.poly([[x - w * 0.35, y - h * 0.5], [x + w * 0.35, y - h * 0.5], [x + w * 0.35, y - h * 0.85], [x - w * 0.35, y - h * 0.85]], "#e8eef2", 1.6 * u); p.ell(x, y - h * 0.95, w * 0.55, h * 0.12, "#c9364a", 1.4 * u); p.poly([[x - w * 0.7, y - h * 0.1], [x + w * 0.7, y - h * 0.1], [x + w * 0.7, y + h * 0.25], [x - w * 0.7, y + h * 0.25]], "#fbf6e8", 0); };
Object.assign(ZPROP, {
  perfume: (p, x, y, u) => bottle(p, x, y - 6 * u, u, 1.1),
  satchel: (p, x, y, u) => { p.stroke([[x - 6 * u, y - 4 * u], [x - 4 * u, y + 20 * u]], 3 * u, "#5a3a24"); p.poly([[x - 30 * u, y + 18 * u], [x + 26 * u, y + 18 * u], [x + 24 * u, y + 62 * u], [x - 28 * u, y + 62 * u]], "#7a4a2a", 2.8 * u); p.poly([[x - 30 * u, y + 18 * u], [x + 26 * u, y + 18 * u], [x + 22 * u, y + 34 * u], [x - 26 * u, y + 34 * u]], "#5a3420", 2.4 * u); for (const [dx, c] of [[-18, "#c9364a"], [-6, "#2f6ab8"], [6, "#2f8a4a"]]) p.poly([[x + dx * u, y + 8 * u], [x + (dx + 10) * u, y + 8 * u], [x + (dx + 10) * u, y + 20 * u], [x + dx * u, y + 20 * u]], c, 1.6 * u); },
  book: (p, x, y, u) => { p.poly([[x - 18 * u, y - 26 * u], [x + 18 * u, y - 28 * u], [x + 20 * u, y + 14 * u], [x - 16 * u, y + 16 * u]], "#8a2234", 2.6 * u); p.stroke([[x - 12 * u, y - 18 * u], [x + 12 * u, y - 20 * u]], 2 * u, "#e8c45a"); },
  sampleCase: (p, x, y, u) => { p.arc(x, y + 8 * u, 12 * u, 9 * u, 180, 360, 2.6 * u, "#3a2418"); p.poly([[x - 34 * u, y + 10 * u], [x + 34 * u, y + 10 * u], [x + 34 * u, y + 50 * u], [x - 34 * u, y + 50 * u]], "#5a2a3a", 2.6 * u); p.stroke([[x - 34 * u, y + 24 * u], [x + 34 * u, y + 24 * u]], 2 * u, "#e8c45a"); for (const dx of [-20, 0, 20]) bottle(p, x + dx * u, y + 2 * u, u, 0.55); },
  purse: (p, x, y, u) => { p.ell(x, y + 6 * u, 18 * u, 14 * u, "#6a4a2a", 2.4 * u); p.arc(x, y - 6 * u, 8 * u, 6 * u, 180, 360, 2.4 * u, "#c8a24a"); },
  funnel: (p, x, y, u) => { p.poly([[x - 16 * u, y - 24 * u], [x + 16 * u, y - 24 * u], [x + 3 * u, y + 2 * u], [x - 3 * u, y + 2 * u]], "#c8ccd4", 2.2 * u); p.stroke([[x, y + 2 * u], [x, y + 18 * u]], 4 * u, "#c8ccd4"); },
  catalog: (p, x, y, u) => { p.poly([[x - 22 * u, y - 34 * u], [x + 22 * u, y - 36 * u], [x + 24 * u, y + 20 * u], [x - 20 * u, y + 22 * u]], "#f6f2f4", 2.6 * u); p.poly([[x - 16 * u, y - 26 * u], [x + 16 * u, y - 28 * u], [x + 17 * u, y - 4 * u], [x - 15 * u, y - 2 * u]], "#d8487a", 0); bottle(p, x, y + 8 * u, u, 0.6, "#f2c8d8"); },
  flowers: (p, x, y, u) => { p.stroke([[x, y + 10 * u], [x - 4 * u, y - 30 * u]], 2 * u, "#3a7a3a"); p.stroke([[x, y + 10 * u], [x + 8 * u, y - 26 * u]], 2 * u, "#3a7a3a"); for (const [dx, dy, c] of [[-4, -32, "#c86ad8"], [8, -28, "#f2a6c0"], [-10, -22, "#f0d24a"]]) p.ell(x + dx * u, y + dy * u, 7 * u, 7 * u, c, 1.6 * u); },
});

// ---- vo17 "Bees Khaatein" props ----
Object.assign(ZPROP, {
  lantern: (p, x, y, u) => { p.stroke([[x, y - 4 * u], [x, y - 16 * u]], 2 * u, INK); p.arc(x, y - 18 * u, 6 * u, 5 * u, 180, 360, 2 * u, "#5a5a64"); p.poly([[x - 12 * u, y - 2 * u], [x + 12 * u, y - 2 * u], [x + 10 * u, y + 30 * u], [x - 10 * u, y + 30 * u]], "#ffd890", 2.4 * u); p.ell(x, y + 12 * u, 6 * u, 9 * u, "#fff6c8", 0); p.poly([[x - 13 * u, y + 30 * u], [x + 13 * u, y + 30 * u], [x + 13 * u, y + 36 * u], [x - 13 * u, y + 36 * u]], "#5a5a64", 1.8 * u); },
  roti: (p, x, y, u) => { p.ell(x, y - 6 * u, 22 * u, 9 * u, "#e8c48a", 2.2 * u); for (const [dx, dy] of [[-8, -8], [6, -4], [0, -9]]) p.dot(x + dx * u, y + dy * u, 2 * u, "#a8743a"); },
  chai: (p, x, y, u) => { p.poly([[x - 7 * u, y - 16 * u], [x + 7 * u, y - 16 * u], [x + 5 * u, y + 2 * u], [x - 5 * u, y + 2 * u]], "#e8ecf0", 1.8 * u); p.poly([[x - 6.4 * u, y - 13 * u], [x + 6.4 * u, y - 13 * u], [x + 6 * u, y - 8 * u], [x - 6 * u, y - 8 * u]], "#c8843a", 0); p.stroke([[x - 2 * u, y - 22 * u], [x, y - 30 * u]], 1.6 * u, "#e8ecf2"); },
  thali2: (p, x, y, u) => { p.ell(x, y - 6 * u, 32 * u, 11 * u, "#d8dce4", 2.6 * u); for (const [dx, c] of [[-14, "#f0c23e"], [0, "#c9502f"], [14, "#4aa56a"]]) p.ell(x + dx * u, y - 9 * u, 6 * u, 4 * u, c, 1.2 * u); p.ell(x + 3 * u, y - 14 * u, 11 * u, 6 * u, "#e8c48a", 1.6 * u); },
  bucket: (p, x, y, u) => { p.arc(x, y - 4 * u, 14 * u, 10 * u, 180, 360, 2.2 * u, "#5a5a64"); p.poly([[x - 18 * u, y], [x + 18 * u, y], [x + 14 * u, y + 34 * u], [x - 14 * u, y + 34 * u]], "#3a80c4", 2.6 * u); p.ell(x, y, 18 * u, 5 * u, "#8ad0f0", 1.6 * u); },
  keysT: (p, x, y, u) => { p.arc(x, y + 2 * u, 7 * u, 7 * u, 0, 360, 2.2 * u, "#c8ccd4"); p.stroke([[x + 4 * u, y + 8 * u], [x + 10 * u, y + 24 * u]], 3 * u, "#c8a24a"); },
  chalk: (p, x, y, u) => { p.stroke([[x - 2 * u, y + 6 * u], [x + 4 * u, y - 12 * u]], 4 * u + 3, INK); p.stroke([[x - 2 * u, y + 6 * u], [x + 4 * u, y - 12 * u]], 4 * u, "#f6f4ee"); },
  menuCard: (p, x, y, u) => { p.poly([[x - 18 * u, y - 30 * u], [x + 18 * u, y - 30 * u], [x + 18 * u, y + 16 * u], [x - 18 * u, y + 16 * u]], "#1a1418", 2.4 * u); p.stroke([[x - 12 * u, y - 22 * u], [x + 12 * u, y - 22 * u]], 3 * u, "#e8c45a"); for (let i = 0; i < 3; i++) p.stroke([[x - 12 * u, y - 10 * u + i * 8 * u], [x + 8 * u, y - 10 * u + i * 8 * u]], 1.6 * u, "#c8c0b0"); },
});

// ---- vo18 "Aakhri Kona" props ----
Object.assign(ZPROP, {
  kettle: (p, x, y, u) => { p.ell(x, y + 18 * u, 22 * u, 20 * u, "#c8ccd4", 2.6 * u); p.poly([[x + 18 * u, y + 10 * u], [x + 40 * u, y - 4 * u], [x + 42 * u, y], [x + 22 * u, y + 18 * u]], "#c8ccd4", 2.2 * u); p.arc(x, y - 2 * u, 14 * u, 10 * u, 180, 360, 3 * u, "#5a5a64"); p.ell(x, y, 8 * u, 3 * u, "#5a5a64", 1.6 * u); },
  glass: (p, x, y, u) => { p.poly([[x - 7 * u, y - 18 * u], [x + 7 * u, y - 18 * u], [x + 5 * u, y + 2 * u], [x - 5 * u, y + 2 * u]], "rgba(230,240,245,0.9)", 1.8 * u); p.poly([[x - 6.4 * u, y - 12 * u], [x + 6.4 * u, y - 12 * u], [x + 5 * u, y + 1 * u], [x - 5 * u, y + 1 * u]], "#c8843a", 0); },
  kulhad: (p, x, y, u) => { p.poly([[x - 9 * u, y - 16 * u], [x + 9 * u, y - 16 * u], [x + 6 * u, y + 4 * u], [x - 6 * u, y + 4 * u]], "#b8643a", 2 * u); p.ell(x, y - 16 * u, 9 * u, 3 * u, "#d8a46a", 1.4 * u); },
  bigcup: (p, x, y, u) => { p.poly([[x - 12 * u, y - 30 * u], [x + 12 * u, y - 30 * u], [x + 9 * u, y + 4 * u], [x - 9 * u, y + 4 * u]], "#f4f2ec", 2.2 * u); p.stroke([[x - 11 * u, y - 18 * u], [x + 11 * u, y - 18 * u]], 3 * u, "#c9273f"); },
  watchW: (p, x, y, u) => { p.ell(x, y, 10 * u, 10 * u, "#e8c45a", 2.4 * u); p.ell(x, y, 7 * u, 7 * u, "#fbf8f0", 0); p.stroke([[x, y], [x, y - 5 * u]], 1.4 * u, INK); p.stroke([[x, y], [x + 4 * u, y + 1 * u]], 1.4 * u, INK); },
  ledgerR: (p, x, y, u) => { p.poly([[x - 24 * u, y - 32 * u], [x + 24 * u, y - 34 * u], [x + 26 * u, y + 18 * u], [x - 22 * u, y + 20 * u]], "#2a4a8a", 2.6 * u); p.stroke([[x - 18 * u, y - 24 * u], [x + 20 * u, y - 26 * u]], 2 * u, "#e8c45a"); },
  flagG: (p, x, y, u) => { p.stroke([[x, y + 10 * u], [x + 2 * u, y - 60 * u]], 3 * u + 3, INK); p.stroke([[x, y + 10 * u], [x + 2 * u, y - 60 * u]], 3 * u, "#8a6a3a"); p.poly([[x + 2 * u, y - 60 * u], [x + 34 * u, y - 52 * u], [x + 2 * u, y - 38 * u]], "#2f8a4a", 2 * u); },
  certR: (p, x, y, u) => { p.poly([[x - 22 * u, y - 34 * u], [x + 22 * u, y - 34 * u], [x + 22 * u, y + 20 * u], [x - 22 * u, y + 20 * u]], "#fdf6e0", 2.4 * u); p.ell(x, y + 6 * u, 8 * u, 8 * u, "#c9273f", 1.4 * u); for (let i = 0; i < 3; i++) p.stroke([[x - 14 * u, y - 24 * u + i * 8 * u], [x + 14 * u, y - 24 * u + i * 8 * u]], 1.4 * u, "#c8c0b0"); },
});

// ---- vo19 "Do Karod" props ----
Object.assign(ZPROP, {
  potato: (p, x, y, u) => { p.ell(x, y - 6 * u, 15 * u, 11 * u, "#c8955a", 2.4 * u); for (const [dx, dy] of [[-6, -9], [5, -4], [0, -12], [8, -10]]) p.dot(x + dx * u, y + dy * u, 1.6 * u, "#8a5a2a"); },
  potatoRot: (p, x, y, u) => { p.ell(x, y - 6 * u, 15 * u, 11 * u, "#7a6a3a", 2.4 * u); p.ell(x + 4 * u, y - 8 * u, 7 * u, 5 * u, "#4a6a2a", 0); p.dot(x - 6 * u, y - 4 * u, 3 * u, "#3a2a1a"); },
  calc: (p, x, y, u) => { p.poly([[x - 16 * u, y - 30 * u], [x + 16 * u, y - 30 * u], [x + 16 * u, y + 14 * u], [x - 16 * u, y + 14 * u]], "#3a3e48", 2.4 * u); p.poly([[x - 12 * u, y - 26 * u], [x + 12 * u, y - 26 * u], [x + 12 * u, y - 16 * u], [x - 12 * u, y - 16 * u]], "#b8d8a8", 1.2 * u); for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) p.ell(x - 8 * u + c * 8 * u, y - 8 * u + r * 7 * u, 2.6 * u, 2.2 * u, "#e8e4dc", 0.8 * u); },
  nozzle: (p, x, y, u) => { p.poly([[x - 10 * u, y - 6 * u], [x + 18 * u, y - 10 * u], [x + 20 * u, y + 2 * u], [x - 8 * u, y + 8 * u]], "#2a2a30", 2.4 * u); p.stroke([[x + 18 * u, y - 6 * u], [x + 44 * u, y - 14 * u]], 5 * u + 3, INK); p.stroke([[x + 18 * u, y - 6 * u], [x + 44 * u, y - 14 * u]], 5 * u, "#c8ccd4"); p.stroke([[x - 8 * u, y + 2 * u], [x - 30 * u, y + 40 * u]], 6 * u + 3, INK); p.stroke([[x - 8 * u, y + 2 * u], [x - 30 * u, y + 40 * u]], 6 * u, "#1c1c22"); },
  sackH: (p, x, y, u) => { p.poly([[x - 26 * u, y - 40 * u], [x + 26 * u, y - 40 * u], [x + 30 * u, y + 24 * u], [x - 30 * u, y + 24 * u]], "#c8a868", 2.8 * u); p.stroke([[x - 24 * u, y - 34 * u], [x + 24 * u, y - 34 * u]], 2 * u, "#8a6a3a"); p.stroke([[x - 20 * u, y - 4 * u], [x + 20 * u, y - 4 * u]], 3 * u, "#3a6a3a"); },
  appleCrate: (p, x, y, u) => { p.poly([[x - 34 * u, y - 20 * u], [x + 34 * u, y - 20 * u], [x + 34 * u, y + 20 * u], [x - 34 * u, y + 20 * u]], "#c8964a", 2.6 * u); p.stroke([[x - 34 * u, y], [x + 34 * u, y]], 2 * u, "#8a6430"); for (let i = 0; i < 5; i++) p.ell(x - 26 * u + i * 13 * u, y - 24 * u, 7 * u, 7 * u, i % 2 ? "#c9273f" : "#e04a3a", 2 * u); },
  milkCan: (p, x, y, u) => { p.poly([[x - 16 * u, y - 10 * u], [x + 16 * u, y - 10 * u], [x + 18 * u, y + 40 * u], [x - 18 * u, y + 40 * u]], "#c8ccd4", 2.6 * u); p.poly([[x - 9 * u, y - 24 * u], [x + 9 * u, y - 24 * u], [x + 16 * u, y - 10 * u], [x - 16 * u, y - 10 * u]], "#d8dce4", 2.2 * u); p.ell(x, y - 26 * u, 10 * u, 4 * u, "#9aa0aa", 1.8 * u); },
  udhaar: (p, x, y, u) => { p.poly([[x - 24 * u, y - 32 * u], [x + 24 * u, y - 34 * u], [x + 26 * u, y + 18 * u], [x - 22 * u, y + 20 * u]], "#c9273f", 2.6 * u); p.stroke([[x - 16 * u, y - 18 * u], [x + 18 * u, y - 20 * u]], 2 * u, "#f6e8c8"); p.stroke([[x - 16 * u, y - 8 * u], [x + 12 * u, y - 10 * u]], 2 * u, "#f6e8c8"); },
  twoFiles: (p, x, y, u) => { p.poly([[x - 30 * u, y - 30 * u], [x + 10 * u, y - 32 * u], [x + 12 * u, y + 20 * u], [x - 28 * u, y + 22 * u]], "#3a80c4", 2.4 * u); p.poly([[x - 16 * u, y - 36 * u], [x + 26 * u, y - 38 * u], [x + 28 * u, y + 16 * u], [x - 14 * u, y + 18 * u]], "#2f8a4a", 2.4 * u); },
});

// ---- vo20 "Locker 217" props ----
Object.assign(ZPROP, {
  paddle: (p, x, y, u) => { p.stroke([[x, y + 30 * u], [x, y - 10 * u]], 5 * u + 3, INK); p.stroke([[x, y + 30 * u], [x, y - 10 * u]], 5 * u, "#c8a46a"); p.ell(x, y - 34 * u, 26 * u, 26 * u, "#fbf8f0", 2.6 * u); p.g.save(); p.g.fillStyle = INK; p.g.font = `900 ${22 * u}px Avenir Next, Arial`; p.g.textAlign = "center"; p.g.textBaseline = "middle"; p.g.fillText("44", x, y - 33 * u); p.g.restore(); },
  recipeBox: (p, x, y, u) => { p.poly([[x - 30 * u, y - 24 * u], [x + 30 * u, y - 24 * u], [x + 30 * u, y + 18 * u], [x - 30 * u, y + 18 * u]], "#c9502f", 2.8 * u); p.poly([[x - 32 * u, y - 32 * u], [x + 32 * u, y - 32 * u], [x + 32 * u, y - 22 * u], [x - 32 * u, y - 22 * u]], "#a8402a", 2.4 * u); for (let i = 0; i < 4; i++) p.ell(x - 18 * u + i * 12 * u, y - 4 * u, 3 * u, 3 * u, "#f2e6c8", 0); },
  recipeCard: (p, x, y, u) => { p.poly([[x - 28 * u, y - 20 * u], [x + 28 * u, y - 22 * u], [x + 30 * u, y + 16 * u], [x - 26 * u, y + 18 * u]], "#fbf6e2", 2.2 * u); p.stroke([[x - 20 * u, y - 10 * u], [x + 18 * u, y - 11 * u]], 1.6 * u, "#c9273f"); for (let i = 0; i < 3; i++) p.stroke([[x - 20 * u, y + i * 6 * u], [x + 16 * u, y + i * 6 * u - 1 * u]], 1.2 * u, "#5a6aa8"); },
  deskBox: (p, x, y, u) => { p.poly([[x - 44 * u, y - 26 * u], [x + 44 * u, y - 26 * u], [x + 40 * u, y + 30 * u], [x - 40 * u, y + 30 * u]], "#c8a46a", 2.8 * u); p.stroke([[x - 44 * u, y - 14 * u], [x + 44 * u, y - 14 * u]], 2 * u, "#8a6a3a"); p.ell(x - 16 * u, y - 40 * u, 12 * u, 16 * u, "#4a9a4a", 2 * u); p.poly([[x + 8 * u, y - 46 * u], [x + 26 * u, y - 46 * u], [x + 24 * u, y - 24 * u], [x + 10 * u, y - 24 * u]], "#e8e4dc", 2 * u); },
  gavel: (p, x, y, u) => { p.stroke([[x, y + 10 * u], [x + 30 * u, y - 30 * u]], 5 * u + 3, INK); p.stroke([[x, y + 10 * u], [x + 30 * u, y - 30 * u]], 5 * u, "#8a5a3a"); p.poly([[x + 16 * u, y - 46 * u], [x + 46 * u, y - 24 * u], [x + 38 * u, y - 14 * u], [x + 8 * u, y - 36 * u]], "#6a3a24", 2.4 * u); },
  photo: (p, x, y, u) => { p.poly([[x - 24 * u, y - 32 * u], [x + 24 * u, y - 32 * u], [x + 24 * u, y + 20 * u], [x - 24 * u, y + 20 * u]], "#c8a24a", 2.6 * u); p.poly([[x - 18 * u, y - 26 * u], [x + 18 * u, y - 26 * u], [x + 18 * u, y + 14 * u], [x - 18 * u, y + 14 * u]], "#e8dcc0", 1.2 * u); p.ell(x, y - 10 * u, 8 * u, 9 * u, "#d9a77c", 1.2 * u); p.ell(x, y - 18 * u, 9 * u, 4 * u, "#e8e6e2", 0); p.ell(x, y + 8 * u, 12 * u, 6 * u, "#f6f6f2", 1 * u); },
  check: (p, x, y, u) => { p.poly([[x - 44 * u, y - 20 * u], [x + 44 * u, y - 22 * u], [x + 46 * u, y + 14 * u], [x - 42 * u, y + 16 * u]], "#e6f2e6", 2.4 * u); p.stroke([[x - 34 * u, y - 4 * u], [x + 30 * u, y - 5 * u]], 1.6 * u, "#2f8a4a"); p.stroke([[x + 6 * u, y + 6 * u], [x + 34 * u, y + 5 * u]], 1.6 * u, "#2f6ab8"); },
  scrapNum: (p, x, y, u) => { p.poly([[x - 26 * u, y - 14 * u], [x + 24 * u, y - 18 * u], [x + 28 * u, y + 10 * u], [x - 24 * u, y + 14 * u]], "#f6f0d0", 2 * u); p.stroke([[x - 18 * u, y - 2 * u], [x + 18 * u, y - 4 * u]], 2 * u, "#2a3a8a"); },
});
Object.assign(ZPROP, {
  rosaBag: (p, x, y, u) => { p.poly([[x - 22 * u, y - 26 * u], [x + 22 * u, y - 26 * u], [x + 26 * u, y + 30 * u], [x - 26 * u, y + 30 * u]], "#f2a8c0", 2.6 * u); p.g.save(); p.g.fillStyle = "#c9273f"; p.g.font = `italic 900 ${15 * u}px Georgia, serif`; p.g.textAlign = "center"; p.g.textBaseline = "middle"; p.g.fillText("Rosa's", x, y + 4 * u); p.g.restore(); p.arc(x, y - 28 * u, 10 * u, 8 * u, 180, 360, 2.4 * u, "#c9273f"); },
});

// ---- comic expressions (2026-11-15): wink, sarcastic, eye-roll, side-eye, sly ----
FACE.wink = { eye: ["dot", "happy"], brow: [-5, -7], browR: [3, 2], mouth: "smirk" };
FACE.winkGrin = { eye: ["happy", "dot"], brow: [3, 2], browR: [-5, -7], mouth: "grin" };
FACE.sarcastic = { eye: ["lid", "lid"], brow: [2, 2], browR: [-7, -10], mouth: "smirk" };
FACE.eyeroll = { eye: ["up", "up"], brow: [-4, -4], mouth: "dash" };
FACE.sideeye = { eye: ["side", "side"], brow: [3, -2], mouth: "smirk" };
FACE.sly = { eye: ["slit", "slit"], brow: [3, -1], browR: [-3, -7], mouth: "smirk" };
FACE.unimpressed = { eye: ["slit", "slit"], brow: [0, 0], mouth: "dash" };

// ---- vo21 "Knock Twice" props ----
Object.assign(ZPROP, {
  cigarette: (p, x, y, u) => { p.stroke([[x - 4 * u, y], [x + 26 * u, y - 8 * u]], 5 * u + 2.4, INK); p.stroke([[x - 4 * u, y], [x + 20 * u, y - 6.4 * u]], 5 * u, "#f6f4ee"); p.stroke([[x + 20 * u, y - 6.4 * u], [x + 26 * u, y - 8 * u]], 5 * u, "#ff6a2a"); },
  coupons: (p, x, y, u) => { for (let i = 0; i < 3; i++) p.poly([[x - 26 * u + i * 4 * u, y - 18 * u - i * 5 * u], [x + 20 * u + i * 4 * u, y - 20 * u - i * 5 * u], [x + 22 * u + i * 4 * u, y + 10 * u - i * 5 * u], [x - 24 * u + i * 4 * u, y + 12 * u - i * 5 * u]], ["#f0c23e", "#f2a8c0", "#8ad0a0"][i], 2 * u); },
  postCap: (p, x, y, u) => { p.ell(x, y - 8 * u, 26 * u, 14 * u, "#2a4a8a", 2.6 * u); p.poly([[x - 4 * u, y - 4 * u], [x + 30 * u, y - 2 * u], [x + 26 * u, y + 6 * u], [x - 4 * u, y + 4 * u]], "#1a2a5a", 2 * u); },
});
