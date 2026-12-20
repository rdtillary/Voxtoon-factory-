// "Same Time Next Month" insert cards. s.k progress, s.text variant.
const INK = "#241726", FN = "'Avenir Next', Arial", SERIF = "Georgia, 'Times New Roman', serif", HAND = "'Chalkboard SE', 'Marker Felt', 'Bradley Hand', cursive";
const T = (g, t, x, y, sz, col, wt = 800, al = "center", f = FN) => { g.font = `${wt} ${sz}px ${f}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const cl = (v) => Math.max(0, Math.min(1, v));
const ease = (v) => { v = cl(v); return v * v * (3 - 2 * v); };
const tally = (g, x, y, n, col, sz = 1) => { g.strokeStyle = col; g.lineWidth = 7 * sz; g.lineCap = "round"; for (let i = 0; i < n; i++) { const grp = Math.floor(i / 5), j = i % 5, gx = x + grp * 70 * sz; g.beginPath(); if (j < 4) { g.moveTo(gx + j * 13 * sz, y); g.lineTo(gx + j * 13 * sz + 2, y + 50 * sz); } else { g.moveTo(gx - 8 * sz, y + 40 * sz); g.lineTo(gx + 50 * sz, y + 8 * sz); } g.stroke(); } };
export const FX23SIZE = { betBoard: [800, 1000], orders: [800, 1000], tally23: [800, 1000], photo23: [760, 900], tvScore: [900, 700], cal23: [700, 800] };
export const FX23 = {
  /** chalkboard of the regulars' bet; s.text = which column is lit (son|wit|mom) */
  betBoard: (p, s) => { const g = p.g; rr(g, 30, 30, 740, 940, 18, "#24322c", 26, "#8a5a34"); T(g, "THE BET", 400, 110, 84, "#f4f2ea", 700, "center", HAND);
    const cols = [["son", "SECRET", "SON", 9], ["wit", "WITNESS", "PROTECT.", 6], ["mom", "OWES", "MOM $$", 11]];
    cols.forEach(([k, a, b, n], i) => { const y = 230 + i * 240, on = s.text === k; if (on) rr(g, 60, y - 50, 680, 210, 14, "rgba(242,194,62,0.18)", 6, "#f2c23e");
      T(g, a, 210, y, 52, on ? "#f2c23e" : "#e8e6de", 700, "center", HAND); T(g, b, 210, y + 62, 52, on ? "#f2c23e" : "#e8e6de", 700, "center", HAND); tally(g, 400, y - 10, n, on ? "#f2c23e" : "#d8d6ce", 1); }); },
  /** basic training orders; k stamps the date */
  orders: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 40, 40, 720, 920, 8, "#f6f2e6", 8); T(g, "ORDERS", 400, 120, 72, "#2a3a2a", 900, "center", SERIF); g.fillStyle = "#2a3a2a"; g.fillRect(80, 170, 640, 6);
    T(g, "REPORT FOR", 400, 260, 46, "#3a3a3a", 700); T(g, "BASIC TRAINING", 400, 330, 62, "#2a3a2a", 900);
    for (let y = 420; y < 640; y += 50) { g.fillStyle = "#d8d0bc"; g.fillRect(100, y, 600, 10); }
    if (k > 0) { g.save(); g.translate(400, 760); g.rotate(-0.12); const sc = 1 + 0.5 * (1 - ease(k)); g.scale(sc, sc); g.globalAlpha = ease(k); rr(g, -270, -80, 540, 160, 14, null, 12, "#c9273f"); T(g, "MONDAY 0600", 0, 4, 84, "#c9273f", 900); g.restore(); } },
  /** 120 haircuts x $25: tally marks count up with k, total appears at the end */
  tally23: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 40, 40, 720, 920, 10, "#f4eedc", 8); for (let y = 140; y < 900; y += 54) { g.strokeStyle = "#9ab8d8"; g.lineWidth = 3; g.beginPath(); g.moveTo(60, y); g.lineTo(740, y); g.stroke(); }
    T(g, "HAIRCUTS", 400, 95, 58, "#2a3a6a", 900, "center", HAND); const n = Math.round(120 * ease(k));
    for (let i = 0; i < n; i++) { const row = Math.floor(i / 20), j = i % 20; const x = 90 + Math.floor(j / 5) * 160 + (j % 5) * 22, y = 170 + row * 108; g.strokeStyle = "#2a2a30"; g.lineWidth = 6; g.lineCap = "round"; g.beginPath(); if (j % 5 < 4) { g.moveTo(x, y); g.lineTo(x + 3, y + 70); } else { g.moveTo(x - 92, y + 56); g.lineTo(x + 6, y + 14); } g.stroke(); }
    if (k > 0.85) { g.globalAlpha = ease((k - 0.85) / 0.15); rr(g, 120, 820, 560, 100, 14, "#fff6c8", 6, "#2f8a4a"); T(g, "120 × $25 = $3,000", 400, 870, 54, "#2f8a4a", 900); g.globalAlpha = 1; } },
  /** the photo Danny found at 12: young Tony + Rosa + baby */
  photo23: (p, s) => { const g = p.g; rr(g, 40, 40, 680, 820, 8, "#f6f0e2", 8); rr(g, 80, 80, 600, 600, 4, "#c8b08a", 0);
    const face = (x, y, r, skin, hair, slick) => { g.fillStyle = skin; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); g.fillStyle = INK; g.beginPath(); g.ellipse(x - r * 0.3, y, r * 0.09, r * 0.13, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(x + r * 0.3, y, r * 0.09, r * 0.13, 0, 0, 7); g.fill(); g.beginPath(); g.arc(x, y + r * 0.3, r * 0.25, 0.2, Math.PI - 0.2); g.lineWidth = 6; g.stroke(); g.fillStyle = hair; g.beginPath(); g.ellipse(x, y - r * 0.7, r * 0.95, r * (slick ? 0.45 : 0.35), 0, Math.PI, 0); g.fill(); };
    g.fillStyle = "#4a3a34"; g.fillRect(150, 470, 200, 210); g.fillStyle = "#c87a9a"; g.fillRect(400, 470, 200, 210); face(250, 370, 95, "#efcfae", "#1a1210", true); face(500, 380, 90, "#d9a77c", "#2a1a14", false); face(380, 560, 60, "#d9a77c", "#2a1a14", false);
    g.fillStyle = "#1a1210"; g.fillRect(205, 420, 90, 12); T(g, "T + R + baby D.", 380, 760, 54, "#5a4a3a", 700, "center", HAND); g.globalAlpha = 0.15; g.fillStyle = "#6a4a2a"; g.fillRect(40, 40, 680, 820); g.globalAlpha = 1; },
  /** an old TV: the ballgame lost */
  tvScore: (p, s) => { const g = p.g; rr(g, 20, 20, 860, 660, 40, "#3a3a40", 12); rr(g, 80, 80, 740, 540, 30, "#1e3a6a", 8); g.fillStyle = "#2a6a3a"; g.fillRect(84, 420, 732, 196);
    rr(g, 160, 150, 580, 220, 14, "#0e1a30", 6, "#f2f2ea"); T(g, "NY   2", 300, 220, 80, "#f08a1a", 900, "left"); T(g, "ATL  9", 300, 310, 80, "#f2f2ea", 900, "left"); T(g, "FINAL", 640, 265, 48, "#f2c23e", 900);
    g.globalAlpha = 0.1; for (let y = 84; y < 616; y += 8) { g.fillStyle = "#000"; g.fillRect(84, y, 732, 3); } g.globalAlpha = 1; },
  /** month page: s.text = "MARCH|2016" */
  cal23: (p, s) => { const g = p.g, [m, y] = (s.text || "MAY|2015").split("|"); rr(g, 40, 40, 620, 720, 16, "#fbf8f0", 10); g.fillStyle = "#c9273f"; g.fillRect(46, 46, 608, 150); T(g, m, 350, 120, 80, "#fff", 900); T(g, y, 350, 260, 60, "#5a6270", 800);
    for (let i = 0; i < 28; i++) { const x = 90 + (i % 7) * 76, yy = 330 + Math.floor(i / 7) * 96; rr(g, x, yy, 66, 80, 6, i === 19 ? "#fff3c8" : "#fff", 3, "#c8c0b0"); } g.strokeStyle = "#c9273f"; g.lineWidth = 9; g.beginPath(); g.ellipse(90 + 5 * 76 + 33, 330 + 2 * 96 + 40, 52, 56, 0, 0, 7); g.stroke(); T(g, "✂", 90 + 5 * 76 + 33, 330 + 2 * 96 + 40, 44, "#c9273f", 900); },
};
