// "Knock Twice" insert cards (diegetic).
const INK = "#241726", FN = "'Avenir Next', Arial", HAND = "'Bradley Hand', 'Chalkboard SE', 'Marker Felt', cursive";
const T = (g, t, x, y, sz, col, wt = 800, al = "center", f = FN) => { g.font = `${wt} ${sz}px ${f}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const circ = (g, x, y, r, fill, lw = 0) => { g.beginPath(); g.arc(x, y, r, 0, 7); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } };
const cl = (v) => Math.max(0, Math.min(1, v));
const ease = (v) => { v = cl(v); return v * v * (3 - 2 * v); };
export const FX21SIZE = { calRetire: [800, 760], watch940: [600, 800], ringHand: [800, 800], tenMin: [700, 700] };
export const FX21 = {
  /** wall calendar: this week, Friday circled RETIRE; s.k draws the circle */
  calRetire: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 30, 20, 740, 720, 16, "#fbf8f0", 10); g.fillStyle = "#2a4a8a"; g.fillRect(34, 24, 732, 130); T(g, "NOVEMBER", 400, 90, 70, "#fff", 900);
    const D = ["MON", "TUE", "WED", "THU", "FRI"]; D.forEach((d, i) => { const x = 60 + i * 140; T(g, d, x + 60, 200, 34, "#5a6270", 800); rr(g, x, 230, 120, 140, 10, i === 2 ? "#fff3c8" : "#fff", 4, "#c8c0b0"); T(g, String(11 + i), x + 60, 300, 56, INK, 900); });
    if (k > 0) { g.strokeStyle = "#c9273f"; g.lineWidth = 12; g.beginPath(); g.ellipse(680, 300, 90, 100, 0, -1.2, -1.2 + Math.PI * 2 * ease(k)); g.stroke(); }
    if (k > 0.6) { g.globalAlpha = ease((k - 0.6) * 2.5); T(g, "RETIRE!", 680, 450, 56, "#c9273f", 700, "center", HAND); T(g, "3 days", 400, 600, 90, "#2a4a8a", 700, "center", HAND); g.globalAlpha = 1; } },
  /** wristwatch: 9:40 */
  watch940: (p, s) => { const g = p.g; rr(g, 200, 0, 200, 800, 30, "#6a4a2a", 8); circ(g, 300, 400, 210, "#c8ccd4", 12); circ(g, 300, 400, 180, "#fbf8f0", 0); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; g.strokeStyle = INK; g.lineWidth = i % 3 ? 5 : 10; g.beginPath(); g.moveTo(300 + Math.cos(a) * 150, 400 + Math.sin(a) * 150); g.lineTo(300 + Math.cos(a) * 172, 400 + Math.sin(a) * 172); g.stroke(); }
    const hand = (ang, len, w) => { g.strokeStyle = INK; g.lineWidth = w; g.lineCap = "round"; g.beginPath(); g.moveTo(300, 400); g.lineTo(300 + Math.cos(ang) * len, 400 + Math.sin(ang) * len); g.stroke(); };
    hand(((9 + 40 / 60) / 12) * Math.PI * 2 - Math.PI / 2, 95, 16); hand((40 / 60) * Math.PI * 2 - Math.PI / 2, 140, 10); const sa = ((s.t ?? 0) / 60) * Math.PI * 2 - Math.PI / 2; g.strokeStyle = "#c9273f"; g.lineWidth = 4; g.beginPath(); g.moveTo(300, 400); g.lineTo(300 + Math.cos(sa) * 155, 400 + Math.sin(sa) * 155); g.stroke(); circ(g, 300, 400, 14, INK); },
  /** the wedding ring: on his finger (k 0) -> slides off onto a chain (k 1) */
  ringHand: (p, s) => { const g = p.g, k = ease(s.k ?? 0);
    g.save(); g.globalAlpha = 1 - k * 0.9; g.fillStyle = "#efcfae"; g.strokeStyle = INK; g.lineWidth = 10; rr(g, 160, 360, 420, 260, 80, "#efcfae", 10); for (let i = 0; i < 4; i++) rr(g, 180 + i * 100, 160 + (i === 3 ? 60 : 0), 80, 240 - (i === 3 ? 60 : 0), 40, "#efcfae", 10); g.restore();
    const rx = 220 + 260 * k, ry = 300 + 120 * k; if (k > 0.3) { g.globalAlpha = ease((k - 0.3) * 2); g.strokeStyle = "#8a8e96"; g.lineWidth = 8; g.beginPath(); g.moveTo(140, 80); g.quadraticCurveTo(480, 720, 760, 80); g.stroke(); g.globalAlpha = 1; }
    g.lineWidth = 22; g.strokeStyle = "#e8c45a"; g.beginPath(); g.ellipse(rx, ry, 52, 26 + 26 * k, 0, 0, Math.PI * 2); g.stroke(); g.lineWidth = 5; g.strokeStyle = "#fff6c8"; g.beginPath(); g.ellipse(rx, ry, 52, 26 + 26 * k, 0, Math.PI * 1.1, Math.PI * 1.5); g.stroke(); },
  /** "10 more minutes" - a big hospital wall clock with a red 10-minute wedge */
  tenMin: (p, s) => { const g = p.g, k = ease(s.k ?? 1); circ(g, 350, 350, 320, "#2a2a30"); circ(g, 350, 350, 290, "#fbfbf8"); g.beginPath(); g.moveTo(350, 350); g.arc(350, 350, 270, -Math.PI / 2, -Math.PI / 2 + (Math.PI * 2 * 10 / 60) * k); g.closePath(); g.fillStyle = "rgba(201,39,63,0.75)"; g.fill();
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; g.strokeStyle = INK; g.lineWidth = i % 3 ? 6 : 12; g.beginPath(); g.moveTo(350 + Math.cos(a) * 240, 350 + Math.sin(a) * 240); g.lineTo(350 + Math.cos(a) * 275, 350 + Math.sin(a) * 275); g.stroke(); }
    T(g, "10", 350, 360, 160, "#c9273f", 900); T(g, "MIN", 350, 470, 50, INK, 900); },
};
