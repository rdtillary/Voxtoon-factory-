// "Eleven" insert cards. s.k progress, s.text variant.
const INK = "#241726", FN = "'Avenir Next', Arial", SERIF = "Georgia, 'Times New Roman', serif", HAND = "'Chalkboard SE', 'Marker Felt', 'Bradley Hand', cursive";
const T = (g, t, x, y, sz, col, wt = 800, al = "center", f = FN) => { g.font = `${wt} ${sz}px ${f}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const cl = (v) => Math.max(0, Math.min(1, v));
const ease = (v) => { v = cl(v); return v * v * (3 - 2 * v); };
export const FX24SIZE = { bottleCut: [700, 1000], cal24: [700, 800], photo24: [760, 900] };
export const FX24 = {
  /** the bottle cut open: text "70" = 70% water line rises with k; "tea" = iced tea with lemon + tea-bag tag */
  bottleCut: (p, s) => { const g = p.g, k = ease(s.k ?? 1), tea = s.text === "tea";
    rr(g, 230, 40, 240, 150, 30, "#d8eef6", 10); rr(g, 120, 170, 460, 780, 70, "#e8f6fb", 12);
    const top = 240, bot = 930, lvl = top + 20, hW = bot - (bot - lvl) * (tea ? 1 : 0.7 * k);
    g.save(); g.beginPath(); g.roundRect(126, 176, 448, 768, 64); g.clip();
    g.fillStyle = tea ? "#b8742a" : "#d88a2a"; g.fillRect(126, lvl, 448, bot - lvl + 20);
    if (!tea) { g.fillStyle = "#8ac8ec"; g.fillRect(126, hW, 448, bot - hW + 20); for (let i = 0; i < 6; i++) { g.fillStyle = "rgba(255,255,255,0.6)"; g.beginPath(); g.arc(200 + i * 60, hW + 40 + (i % 3) * 60, 10, 0, 7); g.fill(); } }
    else { for (const [x, y] of [[230, 420], [380, 520], [300, 680]]) { rr(g, x, y, 90, 90, 14, "rgba(232,248,255,0.85)", 4, "#8ac8ec"); } g.fillStyle = "#f2d23e"; g.beginPath(); g.arc(470, 330, 60, 0, 7); g.fill(); g.strokeStyle = INK; g.lineWidth = 6; g.stroke(); }
    g.restore();
    rr(g, 180, 300, 340, 200, 16, "#f2e6c8", 6); T(g, tea ? "ICED TEA" : "JAMESON*", 350, 370, tea ? 54 : 52, INK, 900, "center", SERIF); T(g, tea ? "(don't tell him)" : "*mostly", 350, 440, 34, "#8a2a22", 700, "center", HAND);
    if (!tea && k > 0.6) { g.globalAlpha = ease((k - 0.6) / 0.4); g.strokeStyle = "#c9273f"; g.lineWidth = 8; g.setLineDash([20, 14]); g.beginPath(); g.moveTo(80, hW); g.lineTo(620, hW); g.stroke(); g.setLineDash([]); rr(g, 430, hW - 120, 230, 100, 16, "#fff", 6, "#c9273f"); T(g, "70% H₂O", 545, hW - 70, 44, "#c9273f", 900); g.globalAlpha = 1; }
    if (tea) { g.strokeStyle = "#f2ede0"; g.lineWidth = 5; g.beginPath(); g.moveTo(290, 60); g.lineTo(240, 20); g.stroke(); rr(g, 200, 0, 70, 40, 4, "#f2ede0", 4, INK); } },
  /** calendar page: text "THURSDAY|LAST SHIFT" or "MONTH 18|iced tea" */
  cal24: (p, s) => { const g = p.g, [a, b] = (s.text || "THURSDAY|LAST SHIFT").split("|"), k = ease(s.k ?? 1); rr(g, 40, 40, 620, 720, 16, "#fbf8f0", 10); g.fillStyle = "#2f6a3a"; g.fillRect(46, 46, 608, 150); T(g, "MURPHY'S", 350, 120, 72, "#f2e6c8", 900, "center", SERIF);
    T(g, a, 350, 330, a.length > 9 ? 84 : 110, INK, 900); if (k > 0) { g.strokeStyle = "#c9273f"; g.lineWidth = 12; g.beginPath(); g.ellipse(350, 330, 280, 110, 0, -1.4, -1.4 + Math.PI * 2 * k); g.stroke(); } if (k > 0.7) T(g, b, 350, 560, 66, "#c9273f", 700, "center", HAND); },
  /** wallet photo: little Katie on Mike's shoulders */
  photo24: (p, s) => { const g = p.g; rr(g, 40, 40, 680, 820, 8, "#f6f0e2", 8); rr(g, 80, 80, 600, 600, 4, "#a8c8e0", 0); g.fillStyle = "#6a9a5a"; g.fillRect(80, 520, 600, 160);
    const face = (x, y, r, skin, hair, beard) => { g.fillStyle = skin; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); g.fillStyle = INK; g.beginPath(); g.ellipse(x - r * 0.3, y, r * 0.09, r * 0.13, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(x + r * 0.3, y, r * 0.09, r * 0.13, 0, 0, 7); g.fill(); g.beginPath(); g.arc(x, y + r * 0.28, r * 0.28, 0.2, Math.PI - 0.2); g.lineWidth = 6; g.stroke(); if (beard) { g.fillStyle = beard; g.beginPath(); g.ellipse(x, y + r * 0.55, r * 0.8, r * 0.45, 0, 0, Math.PI); g.fill(); } g.fillStyle = hair; g.beginPath(); g.ellipse(x, y - r * 0.75, r * 0.95, r * 0.35, 0, Math.PI, 0); g.fill(); };
    g.fillStyle = "#c9402f"; g.fillRect(250, 480, 260, 200); face(380, 400, 100, "#efcfae", "#2f6a3a", "#8a4a24"); g.fillStyle = "#e87a9a"; g.fillRect(330, 220, 100, 70); face(380, 200, 60, "#efcfae", "#7a4a2a", null); T(g, "Me + Katie, age 6", 380, 760, 50, "#5a4a3a", 700, "center", HAND); },
};
