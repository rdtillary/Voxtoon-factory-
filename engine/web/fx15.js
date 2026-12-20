// "Milk at the Back" insert cards (all diegetic).
const INK = "#241726", F = "Avenir Next, Arial";
const T = (g, t, x, y, sz, col, wt = 900, al = "center", fam = F) => { g.font = `${wt} ${sz}px ${fam}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const circ = (g, x, y, r, fill, lw = 0) => { g.beginPath(); g.arc(x, y, r, 0, 7); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } };
const phone = (g, scr = "#f4f6fa") => { rr(g, 60, 30, 480, 940, 60, "#1d1f27", 12); rr(g, 90, 100, 420, 800, 20, scr, 0); };
const MONO = "Courier New, monospace";
export const FX15SIZE = { rent: [700, 900], bank15: [600, 1000], receipt15: [600, 1000], dime: [800, 600], drawer: [900, 600], jug15: [500, 800], copy: [800, 560] };
export const FX15 = {
  /** rent notice with three months; k = months crossed off (0..3); k >= 4 = PAID stamp */
  rent: (p, s) => { const g = p.g, k = s.k ?? 0; rr(g, 30, 20, 640, 860, 10, "#fdfaf0", 10); g.fillStyle = "#1f2440"; g.fillRect(34, 24, 632, 120); T(g, "RENT DUE", 350, 86, 76, "#e8c45a"); T(g, "SAL'S GROCERY · $3,000 / MONTH", 350, 186, 30, "#5a6270", 800);
    ["MONTH 1", "MONTH 2", "MONTH 3"].forEach((m, i) => { const y = 280 + i * 150, done = i < Math.min(k, 3); rr(g, 90, y, 520, 120, 14, done ? "#e6e0d4" : "#fff", 6); T(g, m, 140, y + 60, 50, done ? "#a89a88" : INK, 900, "left"); T(g, "$3,000", 570, y + 60, 50, done ? "#a89a88" : "#c9273f", 900, "right"); if (done && k < 4) { g.strokeStyle = "#c9273f"; g.lineWidth = 12; g.beginPath(); g.moveTo(110, y + 100); g.lineTo(590, y + 20); g.stroke(); } });
    if (k >= 4) { g.save(); g.translate(350, 520); g.rotate(-0.25); g.strokeStyle = "#2f8a4a"; g.lineWidth = 16; g.strokeRect(-250, -90, 500, 180); T(g, "PAID", 0, 6, 150, "#2f8a4a"); g.restore(); } else T(g, `${3 - Math.min(3, k)} MONTHS LEFT`, 350, 790, 52, "#c9273f"); },
  /** savings app; s.v = balance */
  bank15: (p, s) => { const g = p.g, v = Math.round(s.k ?? s.v ?? 900); phone(g); g.fillStyle = "#2f8a5a"; g.fillRect(90, 100, 420, 200); T(g, "SAVINGS", 300, 170, 50, "#fff"); T(g, "SAL'S GROCERY", 300, 240, 30, "#d8f0e0", 800);
    T(g, `$${v.toLocaleString("en-US")}`, 300, 420, 120, v < 1500 ? "#c9273f" : INK); g.strokeStyle = "#c9273f"; g.lineWidth = 12; g.lineJoin = "round"; g.beginPath(); [12, 11, 10.5, 9, 7.5, 6, 4.5, 3, 1.6, 0.9].forEach((y, i) => { const X = 130 + i * 38, Y = 820 - y * 24; i ? g.lineTo(X, Y) : g.moveTo(X, Y); }); g.stroke(); T(g, "▼ this week", 300, 560, 40, "#c9273f", 800); },
  /** till receipt: mode 0 = milk only, mode 1 = the walk to the back; k reveals lines */
  receipt15: (p, s) => { const g = p.g, m = s.mode || 0, k = s.k ?? 1; g.fillStyle = "#fdfbf2"; g.beginPath(); g.moveTo(60, 20); for (let i = 0; i <= 12; i++) g.lineTo(60 + i * 40, i % 2 ? 40 : 20); g.lineTo(540, 940); for (let i = 12; i >= 0; i--) g.lineTo(60 + i * 40, i % 2 ? 920 : 940); g.closePath(); g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke();
    T(g, "SAL'S GROCERY", 300, 110, 46, INK, 900, "center", MONO); T(g, "- - - - - - - - - - -", 300, 160, 34, "#8a94a2", 700, "center", MONO);
    const L = m ? [["COOKIES", "3.49"], ["CHIPS", "4.29"], ["BREAD", "3.99"], ["ICE CREAM", "3.25"], ["MILK", "3.98"]] : [["MILK 1 GAL", "3.98"]], n = Math.ceil(L.length * Math.min(1, k));
    L.slice(0, n).forEach(([a, b], i) => { T(g, a, 100, 230 + i * 80, 44, INK, 800, "left", MONO); T(g, b, 500, 230 + i * 80, 44, INK, 800, "right", MONO); });
    if (k >= 1) { T(g, "- - - - - - - - - - -", 300, 700, 34, "#8a94a2", 700, "center", MONO); T(g, "TOTAL", 100, 790, 60, INK, 900, "left", MONO); T(g, m ? "$19.00" : "$3.98", 500, 790, 70, m ? "#2f8a4a" : "#c9273f", 900, "right", MONO); } },
  /** what a gallon of milk makes Sal; k 0..1, the dime pops in */
  dime: (p, s) => { const g = p.g, k = s.k ?? 1, c = Math.max(0, Math.min(1, (k - 0.5) * 2)); rr(g, 20, 20, 760, 560, 30, "#fdfaf0", 10); T(g, "1 GALLON OF MILK", 400, 90, 54, "#2f6ab8");
    [["SELLS FOR", "$3.98", INK], ["COSTS SAL", "$3.88", "#c9273f"]].forEach(([a, b, cl], i) => { T(g, a, 80, 200 + i * 90, 46, "#5a6270", 800, "left"); T(g, b, 720, 200 + i * 90, 50, cl, 900, "right"); });
    g.strokeStyle = INK; g.lineWidth = 6; g.beginPath(); g.moveTo(80, 340); g.lineTo(720, 340); g.stroke(); T(g, "PROFIT", 80, 430, 56, INK, 900, "left");
    if (c > 0) { circ(g, 620, 430, 80 * c, "#c9ccd4", 8); circ(g, 620, 430, 62 * c, "#dfe2e8", 0); T(g, "10¢", 620, 434, 50 * c, "#5a5f6a"); } },
  /** the till drawer filling up: k 0..1 */
  drawer: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 860, 560, 24, "#3a3e4a"); for (let i = 0; i < 5; i++) { const x = 60 + i * 162; rr(g, x, 60, 146, 470, 10, "#2a2e38", 6); const n = Math.round(k * (8 + i * 3)); for (let j = 0; j < n; j++) rr(g, x + 10, 500 - j * 22, 126, 20, 4, ["#8cc47a", "#7ab868", "#9ad48a"][j % 3], 3); } },
  /** gallon close-up */
  jug15: (p) => { const g = p.g; rr(g, 100, 200, 300, 560, 40, "#fbfbf6", 12); g.fillStyle = "#fbfbf6"; g.beginPath(); g.moveTo(140, 210); g.lineTo(200, 90); g.lineTo(300, 90); g.lineTo(360, 210); g.closePath(); g.fill(); g.lineWidth = 12; g.strokeStyle = INK; g.stroke(); rr(g, 210, 40, 80, 60, 10, "#d8263a", 10); g.lineWidth = 16; g.beginPath(); g.arc(380, 300, 70, -1.2, 1.2); g.stroke(); rr(g, 120, 360, 260, 220, 10, "#2f6ab8", 0); T(g, "MILK", 250, 440, 80, "#fff"); T(g, "1 GALLON", 250, 520, 40, "#d8e6f8", 800); },
  /** MegaMart's copycat sign */
  copy: (p) => { const g = p.g; rr(g, 20, 20, 760, 520, 20, "#c9273f"); rr(g, 50, 50, 700, 460, 10, "#fff", 0); T(g, "NOTICE", 400, 120, 70, "#c9273f"); T(g, "MILK HAS MOVED", 400, 240, 70, INK); T(g, "TO THE BACK", 400, 330, 70, INK); T(g, "AISLE 6 · PAST EVERYTHING →", 400, 450, 38, "#5a6270", 800); },
};
