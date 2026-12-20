// "Bees Khaatein" insert cards (diegetic, Hindi).
const INK = "#241726", FD = "'Kohinoor Devanagari', 'Devanagari Sangam MN', 'Mukta', 'Avenir Next', Arial";
const T = (g, t, x, y, sz, col, wt = 800, al = "center") => { g.font = `${wt} ${sz}px ${FD}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const chalkLine = (g, x0, y0, x1, y1, w = 12) => { g.strokeStyle = "rgba(246,244,238,0.92)"; g.lineWidth = w; g.lineCap = "round"; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); };
export const FX17SIZE = { kist: [700, 900], bahi: [800, 900], tally: [900, 560], bill17: [800, 640], diya: [256, 256] };
export const FX17 = {
  /** bank installment notice */
  kist: (p, s) => { const g = p.g, k = s.k ?? 0; rr(g, 30, 20, 640, 860, 10, "#fdfaf0", 10); g.fillStyle = "#22304e"; g.fillRect(34, 24, 632, 120); T(g, "बैंक · लोन किस्त", 350, 86, 60, "#ffffff"); for (let i = 0; i < 4; i++) { g.fillStyle = "#c8ccd6"; g.fillRect(90, 210 + i * 46, i % 2 ? 380 : 480, 16); }
    T(g, "अगले महीने की किस्त", 350, 460, 46, "#5a6270", 700); T(g, "₹40,000", 350, 570, 130, k >= 1 ? "rgba(201,39,63,0.25)" : "#c9273f", 900); T(g, "अंतिम तारीख: 1 तारीख", 350, 690, 40, INK, 700);
    if (k >= 1) { g.save(); g.translate(350, 570); g.rotate(-0.16); g.fillStyle = "rgba(253,250,240,0.85)"; g.fillRect(-250, -84, 500, 168); g.strokeStyle = "#2f8a4a"; g.lineWidth = 16; g.strokeRect(-250, -84, 500, 168); T(g, "भर दी ✓", 0, 6, 110, "#2f8a4a", 900); g.restore(); } },
  /** the day's customer book: s.k = customers */
  bahi: (p, s) => { const g = p.g, n = Math.round(s.k ?? 4); rr(g, 40, 20, 720, 860, 10, "#f2e6c8", 10, "#5a3a24"); g.fillStyle = "#b8242a"; g.fillRect(44, 24, 712, 100); T(g, "आज के ग्राहक", 400, 76, 58, "#fff6d8");
    for (let i = 0; i < 12; i++) { g.strokeStyle = "rgba(120,90,50,0.35)"; g.lineWidth = 3; g.beginPath(); g.moveTo(80, 190 + i * 52); g.lineTo(720, 190 + i * 52); g.stroke(); }
    for (let i = 0; i < Math.min(n, 12); i++) { T(g, `${i + 1}.`, 100, 170 + i * 52, 34, "#3a2a1a", 700, "left"); T(g, "₹100", 700, 170 + i * 52, 36, "#3a2a1a", 800, "right"); }
    if (n <= 4) { g.save(); g.translate(400, 700); g.rotate(-0.08); T(g, `सिर्फ ${n}`, 0, 0, 110, "#c9273f", 900); g.restore(); } },
  /** chalk tally on the blackboard: s.k = trucks counted, s.n = night */
  tally: (p, s) => { const g = p.g, n = Math.round(s.k ?? 0); g.fillStyle = "#2a3a2a"; g.fillRect(0, 0, 900, 560); g.lineWidth = 18; g.strokeStyle = "#6a4a2a"; g.strokeRect(9, 9, 882, 542);
    g.font = `800 64px ${FD}`; g.fillStyle = "rgba(246,244,238,0.92)"; g.textAlign = "left"; g.fillText(`रात ${s.n ?? 1}  ·  ट्रक`, 60, 90);
    for (let i = 0; i < n; i++) { const grp = Math.floor(i / 5), j = i % 5, x0 = 70 + (grp % 4) * 200, y0 = 160 + Math.floor(grp / 4) * 190; if (j < 4) chalkLine(g, x0 + j * 34, y0, x0 + j * 34 + 4, y0 + 140); else chalkLine(g, x0 - 16, y0 + 120, x0 + 128, y0 + 20); }
    g.font = `900 120px ${FD}`; g.textAlign = "right"; g.fillStyle = n >= 20 ? "#f2d27a" : "rgba(246,244,238,0.92)"; g.fillText(String(n), 850, 500); },
  /** two bills side by side: trucker ₹100 vs family ₹1,200; k reveals the second */
  bill17: (p, s) => { const g = p.g, k = s.k ?? 1; const one = (x, title, lines, total, col) => { rr(g, x, 40, 340, 560, 8, "#fdfbf2", 8); T(g, title, x + 170, 100, 40, col, 800); lines.forEach(([a, b], i) => { T(g, a, x + 30, 180 + i * 56, 34, INK, 700, "left"); T(g, b, x + 310, 180 + i * 56, 34, INK, 700, "right"); }); g.fillStyle = INK; g.fillRect(x + 30, 470, 280, 5); T(g, total, x + 170, 530, 64, col, 900); };
    one(30, "ट्रक वाला", [["दाल", "40"], ["रोटी", "40"], ["चाय", "20"]], "₹100", "#5a6270"); if (k > 0.3) one(430, "फैमिली", [["पनीर", "320"], ["दाल मखनी", "280"], ["नान", "240"], ["लस्सी", "360"]], "₹1,200", "#2f8a4a"); },
  diya: (p) => { const g = p.g, gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, "rgba(255,220,140,1)"); gr.addColorStop(1, "rgba(255,160,60,0)"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); },
};
