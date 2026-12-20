// FX KIT (2026-11-15): small engaging effects. Every kind takes s.t (0..1 life) and s.seed.
// smoke: grey billow that rises and spreads (anything burning, a chimney, a smoking engine, a hot pan)
// fire: flickering flame tongues with a bright core            sparkle: a 4-point twinkle star (coins, gold, rings, cash, a check)
// glint: a white shine streak (polished metal, glass, screens)  sweat: a sweat drop flying off a head      dust: a ground puff (landing, footsteps, dropped boxes)
// pop: a comic "!" burst for surprise
const cl = (v) => Math.max(0, Math.min(1, v));
const rnd = (seed) => { let x = Math.sin(seed * 127.1) * 43758.5453; return x - Math.floor(x); };
export const FXKSIZE = { counter: [1000, 520], marquee: [1200, 640], note: [200, 260], speed: [1000, 1000], smoke: [400, 400], fire: [300, 400], sparkle: [256, 256], glint: [400, 400], sweat: [160, 200], dust: [500, 260], pop: [300, 300] };
export const FXK = {
  /** RC: mechanical flip counter. s.text digits, s.k 0..1 rolls the last digit to the next, s.a { label, col } */
  counter: (p, s) => { const g = p.g, txt = String(s.text ?? "0"), n = txt.length, k = Math.max(0, Math.min(1, s.k ?? 0)), A = s.a || {};
    const lab = A.label || "", top = lab ? 150 : 40, cw = Math.min(200, 900 / n), ch = 300, x0 = 500 - (cw * n) / 2;
    const rr = (x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
    if (lab) { g.font = "900 104px Arial Black, Arial, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; let fs = 104; while (g.measureText(lab).width > 960 && fs > 40) { fs -= 4; g.font = `900 ${fs}px Arial Black, Arial, sans-serif`; }
      g.lineWidth = 18; g.strokeStyle = "#1a1220"; g.lineJoin = "round"; g.strokeText(lab, 500, 72); g.fillStyle = A.col || "#ffd23a"; g.fillText(lab, 500, 72); }
    rr(x0 - 26, top - 20, cw * n + 52, ch + 40, 30); g.fillStyle = "#2a2230"; g.fill(); g.lineWidth = 12; g.strokeStyle = "#120c16"; g.stroke();
    for (let i = 0; i < n; i++) { const x = x0 + i * cw + 8, w = cw - 16; g.save(); rr(x, top, w, ch, 16); g.fillStyle = "#fbf6ea"; g.fill(); g.clip();
      const roll = i === n - 1 ? k : 0, d = txt[i], nx = /[0-9]/.test(d) ? String((+d + 1) % 10) : d; g.fillStyle = "#18121c"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `900 ${Math.round(ch * 0.78)}px Arial Black, Arial, sans-serif`;
      g.fillText(d, x + w / 2, top + ch / 2 + 10 - roll * ch); if (roll > 0) g.fillText(nx, x + w / 2, top + ch / 2 + 10 + (1 - roll) * ch);
      g.fillStyle = "rgba(0,0,0,0.16)"; g.fillRect(x, top + ch / 2 - 3, w, 6); const gr = g.createLinearGradient(0, top, 0, top + ch); gr.addColorStop(0, "rgba(0,0,0,0.22)"); gr.addColorStop(0.18, "rgba(0,0,0,0)"); gr.addColorStop(0.82, "rgba(0,0,0,0)"); gr.addColorStop(1, "rgba(0,0,0,0.25)"); g.fillStyle = gr; g.fillRect(x, top, w, ch); g.restore();
      rr(x, top, w, ch, 16); g.lineWidth = 8; g.strokeStyle = "#120c16"; g.stroke(); } },
  /** RC: big readable sign with chasing bulbs. s.text main words (auto-fit), s.a { sub, bg, fg, bulbs }, s.t chase phase */
  marquee: (p, s) => { const g = p.g, A = s.a || {}, txt = String(s.text ?? ""), sub = A.sub || "", t = s.t ?? 0, W = 1200, H = 640, m = 40;
    const rr = (x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
    rr(m, m, W - 2 * m, H - 2 * m, 46); g.fillStyle = A.bg || "#c8283a"; g.fill(); g.lineWidth = 16; g.strokeStyle = "#1a1220"; g.stroke();
    rr(m + 44, m + 44, W - 2 * m - 88, H - 2 * m - 88, 26); g.lineWidth = 8; g.strokeStyle = "rgba(255,255,255,0.35)"; g.stroke();
    g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; const fit = (str, max, w) => { let fs = max; g.font = `900 ${fs}px Arial Black, Arial, sans-serif`; while (g.measureText(str).width > w && fs > 30) { fs -= 4; g.font = `900 ${fs}px Arial Black, Arial, sans-serif`; } return fs; };
    const ty = sub ? 280 : 320; fit(txt, sub ? 230 : 280, W - 2 * m - 150); g.lineWidth = 20; g.strokeStyle = "#1a1220"; g.strokeText(txt, W / 2, ty); g.fillStyle = A.fg || "#fff4d0"; g.fillText(txt, W / 2, ty);
    if (sub) { fit(sub, 96, W - 2 * m - 180); g.lineWidth = 12; g.strokeText(sub, W / 2, 455); g.fillStyle = A.fg2 || "#ffd23a"; g.fillText(sub, W / 2, 455); }
    if (A.bulbs !== false) { const pts = []; const per = (W - 2 * m) * 2 + (H - 2 * m) * 2, nB = 34; for (let i = 0; i < nB; i++) { let d = (i / nB) * per, x, y; const w = W - 2 * m - 44, h = H - 2 * m - 44; const pw = w * 2 + h * 2; d = (i / nB) * pw;
        if (d < w) { x = m + 22 + d; y = m + 22; } else if (d < w + h) { x = m + 22 + w; y = m + 22 + d - w; } else if (d < 2 * w + h) { x = m + 22 + w - (d - w - h); y = m + 22 + h; } else { x = m + 22; y = m + 22 + h - (d - 2 * w - h); } pts.push([x, y]); }
      pts.forEach(([x, y], i) => { const on = ((i + Math.floor(t * 10)) % 3) !== 0; g.beginPath(); g.arc(x, y, 13, 0, 7); g.fillStyle = on ? "#fff6c8" : "#8a6a3a"; g.fill(); g.lineWidth = 4; g.strokeStyle = "#1a1220"; g.stroke(); if (on) { g.beginPath(); g.arc(x, y, 22, 0, 7); g.fillStyle = "rgba(255,240,170,0.35)"; g.fill(); } }); } },
  /** a music note (whistling / humming); s.t 0..1 fades it */
  note: (p, s) => { const g = p.g, t = s.t ?? 0, a = Math.max(0, 1 - t); g.globalAlpha = a; g.fillStyle = "#241726"; g.strokeStyle = "#241726"; g.lineWidth = 12; g.beginPath(); g.ellipse(70, 200, 34, 26, -0.4, 0, 7); g.fill(); g.beginPath(); g.moveTo(100, 192); g.lineTo(100, 40); g.quadraticCurveTo(150, 60, 160, 110); g.stroke(); g.globalAlpha = 1; },
  /** speed lines: streaks pointing at the centre (t shuffles them) */
  speed: (p, s) => { const g = p.g, t = s.t ?? 0; g.lineCap = "round"; for (let i = 0; i < 46; i++) { const a = i * 2.39996 + t * 7.3, r0 = 330 + ((i * 53 + t * 97) % 120), r1 = r0 + 160 + ((i * 31) % 140); g.strokeStyle = i % 3 ? "rgba(255,255,255,0.85)" : "rgba(255,240,200,0.7)"; g.lineWidth = 3 + (i % 4) * 2;
    g.beginPath(); g.moveTo(500 + Math.cos(a) * r0, 500 + Math.sin(a) * r0); g.lineTo(500 + Math.cos(a) * r1, 500 + Math.sin(a) * r1); g.stroke(); } },
  smoke: (p, s) => { const g = p.g, t = cl(s.t ?? 0.5), seed = s.seed || 1, dark = s.dark ?? 0.35;
    for (let i = 0; i < 7; i++) { const a = rnd(seed * 7 + i) * Math.PI * 2, r = (40 + 60 * t) * (0.4 + 0.6 * rnd(seed + i * 3)), x = 200 + Math.cos(a) * r * 0.8, y = 220 - t * 40 + Math.sin(a) * r * 0.6, R = (50 + 70 * t) * (0.6 + 0.5 * rnd(seed * 3 + i));
      const v = Math.round(255 * (0.86 - dark * (0.6 + 0.4 * rnd(i + seed)))), grd = g.createRadialGradient(x - R * 0.3, y - R * 0.3, R * 0.1, x, y, R); grd.addColorStop(0, `rgba(${v + 25},${v + 25},${v + 28},${0.85 * (1 - t * 0.7)})`); grd.addColorStop(0.75, `rgba(${v},${v},${v + 4},${0.7 * (1 - t * 0.7)})`); grd.addColorStop(1, `rgba(${v},${v},${v},0)`); g.fillStyle = grd; g.beginPath(); g.arc(x, y, R, 0, 7); g.fill(); } },
  fire: (p, s) => { const g = p.g, t = s.t ?? 0, seed = s.seed || 1;
    const tongue = (col, w, h, ph) => { g.fillStyle = col; g.beginPath(); g.moveTo(150 - w, 380); for (let i = 0; i <= 10; i++) { const k = i / 10, x = 150 - w + 2 * w * k, y = 380 - h * Math.sin(Math.PI * k) * (0.7 + 0.3 * Math.sin(t * 40 + i * 1.7 + ph + seed)); g.lineTo(x, y); } g.closePath(); g.fill(); };
    tongue("rgba(255,96,32,0.95)", 120, 330, 0); tongue("rgba(255,168,48,0.95)", 85, 250, 1.3); tongue("rgba(255,236,150,0.98)", 45, 150, 2.1); },
  sparkle: (p, s) => { const g = p.g, t = cl(s.t ?? 0.5), k = Math.sin(Math.PI * t), R = 110 * k; if (R < 1) return; g.save(); g.translate(128, 128); g.rotate(t * 1.2);
    const grd = g.createRadialGradient(0, 0, 0, 0, 0, R * 0.9); grd.addColorStop(0, "rgba(255,255,240,0.9)"); grd.addColorStop(1, "rgba(255,230,140,0)"); g.fillStyle = grd; g.beginPath(); g.arc(0, 0, R * 0.9, 0, 7); g.fill();
    g.fillStyle = "#fffbe6"; g.beginPath(); for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2, r = i % 2 ? R * 0.16 : R; g.lineTo(Math.cos(a) * r, Math.sin(a) * r); } g.closePath(); g.fill(); g.restore(); },
  glint: (p, s) => { const g = p.g, t = cl(s.t ?? 0.5); g.save(); g.beginPath(); g.arc(200, 200, 190, 0, 7); g.clip(); g.translate(-260 + 720 * t, 0); g.rotate(-0.6); const grd = g.createLinearGradient(-40, 0, 40, 0); grd.addColorStop(0, "rgba(255,255,255,0)"); grd.addColorStop(0.5, "rgba(255,255,255,0.9)"); grd.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = grd; g.fillRect(-40, -300, 80, 900); g.fillRect(70, -300, 22, 900); g.restore(); },
  sweat: (p, s) => { const g = p.g, t = cl(s.t ?? 0.5); g.save(); g.translate(80, 60 + 60 * t); g.globalAlpha = 1 - t * 0.6; g.fillStyle = "#9fd4ff"; g.strokeStyle = "#241726"; g.lineWidth = 6; g.beginPath(); g.moveTo(0, -40); g.quadraticCurveTo(30, 10, 0, 30); g.quadraticCurveTo(-30, 10, 0, -40); g.fill(); g.stroke(); g.restore(); },
  dust: (p, s) => { const g = p.g, t = cl(s.t ?? 0.5), seed = s.seed || 1; for (let i = 0; i < 9; i++) { const side = i % 2 ? 1 : -1, x = 250 + side * (30 + 170 * t) * (0.4 + 0.6 * rnd(seed + i)), y = 200 - 60 * t * rnd(i + seed * 2), R = (24 + 40 * t) * (0.6 + 0.6 * rnd(i * 5 + seed)); g.fillStyle = `rgba(214,196,168,${0.8 * (1 - t)})`; g.beginPath(); g.arc(x, y, R, 0, 7); g.fill(); } },
  pop: (p, s) => { const g = p.g, t = cl(s.t ?? 0.5), k = t < 0.3 ? t / 0.3 : 1, R = 120 * (0.6 + 0.4 * k); g.save(); g.translate(150, 150); g.scale(k, k); g.fillStyle = "#ffd25a"; g.strokeStyle = "#241726"; g.lineWidth = 8; g.beginPath(); for (let i = 0; i < 20; i++) { const a = (i / 20) * Math.PI * 2, r = i % 2 ? R * 0.62 : R; g.lineTo(Math.cos(a) * r, Math.sin(a) * r); } g.closePath(); g.fill(); g.stroke(); g.fillStyle = "#c9273f"; g.font = "900 130px Avenir Next, Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("!", 0, 8); g.restore(); },
};
