// "Ice King" insert cards (diegetic: calendars, maps, ledgers, newspaper, slates). s.k = progress 0..1, s.text = variant.
const INK = "#241726", FN = "'Avenir Next', Arial", SERIF = "Georgia, 'Times New Roman', serif", HAND = "'Chalkboard SE', 'Marker Felt', 'Bradley Hand', cursive";
const T = (g, t, x, y, sz, col, wt = 800, al = "center", f = FN) => { g.font = `${wt} ${sz}px ${f}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const circ = (g, x, y, r, fill, lw = 0, st = INK) => { g.beginPath(); g.arc(x, y, r, 0, 7); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = st; g.stroke(); } };
const blob = (g, pts, fill, lw = 6) => { g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i <= pts.length; i++) { const a = pts[i % pts.length], b = pts[(i + 1) % pts.length]; g.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); } g.closePath(); g.fillStyle = fill; g.fill(); g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); };
const cl = (v) => Math.max(0, Math.min(1, v));
const ease = (v) => { v = cl(v); return v * v * (3 - 2 * v); };
const parchment = (g, w, h) => { rr(g, 20, 20, w - 40, h - 40, 24, "#f2e2b8", 12); g.fillStyle = "rgba(160,110,50,0.12)"; for (let i = 0; i < 40; i++) { g.beginPath(); g.arc((i * 137) % w, (i * 251) % h, 10 + (i % 5) * 8, 0, 7); g.fill(); } };
const shipIcon = (g, x, y, s = 1) => { g.save(); g.translate(x, y); g.scale(s, s); g.beginPath(); g.moveTo(-34, 0); g.lineTo(34, 0); g.lineTo(24, 16); g.lineTo(-26, 16); g.closePath(); g.fillStyle = "#6a4a30"; g.fill(); g.lineWidth = 4; g.strokeStyle = INK; g.stroke();
  g.fillStyle = "#fbf6e8"; for (const [dx, h] of [[-10, 44], [14, 36]]) { g.beginPath(); g.moveTo(dx, -4); g.lineTo(dx, -h); g.quadraticCurveTo(dx + 22, -h / 2, dx, -4); g.fill(); g.stroke(); } g.restore(); };
const route = (g, pts, k, col = "#c9273f") => { // dashed path, drawn up to k; returns the point at k
  const L = []; let tot = 0; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
  let rem = tot * cl(k), p = pts[0]; g.setLineDash([22, 16]); g.lineWidth = 9; g.strokeStyle = col; g.lineCap = "round"; g.beginPath(); g.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) { if (rem <= 0) break; const t = Math.min(1, rem / L[i - 1]); p = [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * t, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * t]; g.lineTo(p[0], p[1]); rem -= L[i - 1]; }
  g.stroke(); g.setLineDash([]); return p; };
const pin = (g, x, y, col = "#c9273f", s = 1) => { g.beginPath(); g.moveTo(x, y); g.lineTo(x - 18 * s, y - 34 * s); g.arc(x, y - 40 * s, 20 * s, Math.PI * 0.8, Math.PI * 2.2); g.closePath(); g.fillStyle = col; g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); circ(g, x, y - 40 * s, 7 * s, "#fff"); };
const sun = (g, x, y, r) => { g.fillStyle = "#f6c21a"; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; g.beginPath(); g.moveTo(x + Math.cos(a) * r * 1.2, y + Math.sin(a) * r * 1.2); g.lineTo(x + Math.cos(a + 0.18) * r * 1.6, y + Math.sin(a + 0.18) * r * 1.6); g.lineTo(x + Math.cos(a - 0.18) * r * 1.6, y + Math.sin(a - 0.18) * r * 1.6); g.fill(); } circ(g, x, y, r, "#f6c21a", 6); };

export const FX22SIZE = { cal22: [800, 900], voyage: [1000, 900], worldMap: [1100, 900], ledger22: [800, 900], indiaMap: [900, 1000], paper22: [900, 1100], billSale: [760, 900], slate22: [800, 600] };
export const FX22 = {
  /** tear-off calendar: text "1806|BOSTON"; k flips the page in */
  cal22: (p, s) => { const g = p.g, [yr, place] = (s.text || "1806|BOSTON").split("|"), k = ease(s.k ?? 1); rr(g, 60, 60, 680, 800, 20, "#fbf8f0", 12); g.fillStyle = "#2a4a6a"; g.fillRect(66, 66, 668, 170); T(g, place, 400, 152, 92, "#e8f2ff", 900, "center", SERIF);
    for (const x of [200, 400, 600]) { circ(g, x, 66, 18, "#c8ccd4", 6); } g.save(); g.globalAlpha = k; T(g, yr, 400, 480 - 40 * (1 - k), 260, INK, 900, "center", SERIF); g.restore(); T(g, "❄  WINTER  ❄", 400, 720, 54, "#5a8ac8", 800); },
  /** voyage map Boston -> Martinique; k = ship progress */
  voyage: (p, s) => { const g = p.g, k = s.k ?? 0; parchment(g, 1000, 900); g.fillStyle = "#a8d0e8"; g.fillRect(50, 50, 900, 800);
    blob(g, [[50, 50], [460, 50], [430, 200], [330, 260], [300, 380], [210, 520], [120, 560], [50, 520]], "#c8d8a0"); // North America
    blob(g, [[620, 610], [700, 590], [760, 640], [700, 670], [640, 660]], "#c8d8a0", 5); blob(g, [[560, 640], [600, 630], [610, 660], [570, 670]], "#c8d8a0", 4); blob(g, [[760, 700], [790, 690], [800, 720], [770, 730]], "#d8e8a8", 4); // islands
    blob(g, [[620, 760], [900, 740], [950, 850], [600, 850]], "#c8d8a0");
    T(g, "BOSTON", 330, 200, 42, INK, 900, "center", SERIF); T(g, "MARTINIQUE", 800, 655, 40, INK, 900, "center", SERIF); pin(g, 360, 240, "#2a4a8a", 0.9); pin(g, 785, 715, "#c9273f", 0.9);
    const at = route(g, [[372, 232], [520, 330], [640, 470], [740, 600], [782, 700]], k); shipIcon(g, at[0], at[1] - 10, 1.2); sun(g, 860, 150, 40 * (0.6 + 0.6 * k));
    T(g, `WEEK ${1 + Math.floor(cl(k) * 5.99)}`, 180, 790, 58, "#2a4a6a", 900, "center", HAND); },
  /** world map Boston -> Cape -> Calcutta; k = progress; text "eq" highlights the equator */
  worldMap: (p, s) => { const g = p.g, k = s.k ?? 0; parchment(g, 1100, 900); g.fillStyle = "#a8d0e8"; g.fillRect(50, 50, 1000, 800);
    blob(g, [[60, 90], [330, 80], [300, 240], [230, 330], [150, 330], [70, 260]], "#c8d8a0"); blob(g, [[240, 380], [330, 400], [320, 560], [270, 700], [240, 560]], "#c8d8a0"); // Americas
    blob(g, [[480, 90], [640, 80], [620, 200], [520, 220], [470, 160]], "#c8d8a0"); blob(g, [[480, 250], [640, 250], [660, 380], [600, 560], [560, 600], [520, 420], [470, 320]], "#d8c890"); // Europe, Africa
    blob(g, [[650, 90], [1040, 90], [1040, 330], [900, 330], [820, 300], [740, 230], [660, 220]], "#c8d8a0"); blob(g, [[760, 280], [840, 290], [810, 400], [790, 410]], "#d8c890", 5); // Asia + India
    const ey = 430; g.setLineDash([14, 12]); g.lineWidth = 6; g.strokeStyle = s.text === "eq" ? "#c9273f" : "rgba(42,74,106,0.6)"; g.beginPath(); g.moveTo(50, ey); g.lineTo(1050, ey); g.stroke(); g.setLineDash([]);
    T(g, "EQUATOR", 980, ey - 26, 30, s.text === "eq" ? "#c9273f" : "#2a4a6a", 900);
    pin(g, 300, 210, "#2a4a8a", 0.8); pin(g, 812, 330, "#c9273f", 0.8); T(g, "BOSTON", 300, 130, 34, INK, 900, "center", SERIF); T(g, "CALCUTTA", 860, 380, 34, INK, 900, "center", SERIF);
    const at = route(g, [[308, 205], [420, 330], [470, 520], [560, 690], [700, 560], [760, 460], [806, 330]], k); shipIcon(g, at[0], at[1] - 8, 0.9);
    const miles = Math.round(16000 * ease(cl(k * 1.05))); rr(g, 80, 740, 470, 90, 16, "#fbf8f0", 6); T(g, `${miles.toLocaleString("en-US")} MILES`, 315, 787, 52, "#c9273f", 900);
    rr(g, 600, 740, 400, 90, 16, "#fbf8f0", 6); T(g, `MONTH ${Math.min(4, 1 + Math.floor(cl(k) * 4))} OF 4`, 800, 787, 48, "#2a4a6a", 900);
    if (s.text === "eq") { const crossings = (at[1] > ey ? 1 : 0) + (k > 0.82 ? 1 : 0); T(g, `× ${crossings}`, 560, ey + 40, 56, "#c9273f", 900, "center", HAND); } },
  /** ledger: text "debt" (red figures stacking up) | "profit" (CALCUTTA bar shoots up) */
  ledger22: (p, s) => { const g = p.g, k = s.k ?? 0; rr(g, 40, 40, 720, 820, 16, "#f6f0dc", 12); for (let y = 160; y < 840; y += 60) { g.strokeStyle = "#9ab8d8"; g.lineWidth = 3; g.beginPath(); g.moveTo(60, y); g.lineTo(740, y); g.stroke(); } g.strokeStyle = "#d87a7a"; g.beginPath(); g.moveTo(140, 50); g.lineTo(140, 850); g.stroke();
    if (s.text === "profit") { T(g, "PROFIT", 400, 110, 72, "#2f6a4a", 900, "center", SERIF); const bars = [["BOSTON", 0.25], ["HAVANA", 0.35], ["CALCUTTA", 0.35 + 0.6 * ease(k)]];
      bars.forEach(([n, v], i) => { const x = 190 + i * 190, h = 560 * v; rr(g, x, 780 - h, 130, h, 8, i === 2 ? "#3aa05a" : "#a8c8a8", 6); T(g, n, x + 65, 818, 30, INK, 900); }); if (k > 0.6) T(g, "$$$", 570, 180, 70, "#2f8a4a", 900, "center", HAND); }
    else { T(g, "DEBT", 400, 110, 80, "#c9273f", 900, "center", SERIF); const n = 1 + Math.floor(ease(k) * 9); let tot = 0; for (let i = 0; i < n; i++) { const v = 400 + ((i * 731) % 900); tot += v; T(g, `- $${v.toLocaleString("en-US")}`, 700, 190 + i * 60, 44, "#c9273f", 700, "right", HAND); }
      rr(g, 160, 780, 560, 64, 10, "#fbe0e0", 6); T(g, `OWED: $${(tot * 10).toLocaleString("en-US")}`, 440, 812, 46, "#c9273f", 900); } },
  /** India map: three ice houses pop in (k) */
  indiaMap: (p, s) => { const g = p.g, k = s.k ?? 0; parchment(g, 900, 1000); g.fillStyle = "#a8d0e8"; g.fillRect(50, 50, 800, 900);
    blob(g, [[120, 120], [420, 80], [720, 140], [800, 330], [640, 420], [560, 600], [470, 860], [400, 870], [330, 640], [220, 470], [130, 380], [90, 240]], "#e8d8a0");
    const P3 = [["CALCUTTA", 650, 420, 0.0], ["BOMBAY", 230, 520, 0.33], ["MADRAS", 500, 700, 0.66]];
    for (const [n, x, y, t] of P3) { const v = cl((k - t) / 0.2); if (v <= 0) continue; const sc = 0.4 + 0.6 * ease(v) + 0.15 * Math.sin(v * Math.PI);
      g.save(); g.translate(x, y); g.scale(sc, sc); rr(g, -50, -60, 100, 60, 6, "#f4f0e6", 6); g.beginPath(); g.ellipse(0, -60, 52, 34, 0, Math.PI, 0); g.fillStyle = "#8ab4c8"; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); T(g, "❄", 0, -30, 40, "#2a6a9a", 900); g.restore();
      T(g, n, x, y + 34, 40, INK, 900, "center", SERIF); } },
  /** newspaper: THE ICE KING with a portrait of Fred */
  paper22: (p, s) => { const g = p.g; rr(g, 40, 40, 820, 1020, 8, "#f4efe0", 10); T(g, "THE BOSTON GAZETTE", 450, 120, 58, INK, 900, "center", SERIF); g.fillStyle = INK; g.fillRect(70, 160, 760, 8); T(g, "THE ICE KING", 450, 250, 104, INK, 900, "center", SERIF);
    rr(g, 250, 330, 400, 460, 6, "#e8e0c8", 6); circ(g, 450, 560, 130, "#f7e6d6", 8); g.beginPath(); g.ellipse(450, 470, 150, 30, 0, 0, 7); g.fillStyle = "#2a2a30"; g.fill(); g.stroke(); g.beginPath(); g.ellipse(450, 440, 100, 80, 0, Math.PI, 0); g.fill(); g.stroke();
    circ(g, 405, 560, 14, INK); circ(g, 495, 560, 14, INK); g.beginPath(); g.arc(450, 610, 40, 0.2, Math.PI - 0.2); g.lineWidth = 8; g.stroke(); g.fillStyle = "#c8c8cc"; g.fillRect(400, 640, 100, 18);
    if ((s.k ?? 1) > 0.5) { g.beginPath(); g.moveTo(370, 380); g.lineTo(380, 330); g.lineTo(410, 360); g.lineTo(450, 320); g.lineTo(490, 360); g.lineTo(520, 330); g.lineTo(530, 380); g.closePath(); g.fillStyle = "#bfe8fa"; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); }
    for (let i = 0; i < 9; i++) { g.fillStyle = "#b8b0a0"; g.fillRect(80 + (i % 3) * 260, 840 + Math.floor(i / 3) * 60, 220, 18); } },
  /** bill of sale for the ship; k stamps PAID */
  billSale: (p, s) => { const g = p.g, k = s.k ?? 0; rr(g, 40, 40, 680, 820, 10, "#f6ecd0", 10); T(g, "BILL OF SALE", 380, 130, 70, INK, 900, "center", SERIF); T(g, "the brig FAVORITE", 380, 220, 50, "#5a3a24", 700, "center", HAND);
    for (let y = 300; y < 640; y += 56) { g.fillStyle = "#c8b890"; g.fillRect(100, y, 560, 10); } T(g, "F. Tudor", 520, 720, 64, "#2a3a6a", 700, "center", HAND); g.fillStyle = INK; g.fillRect(400, 760, 260, 5);
    if (k > 0) { g.save(); g.translate(250, 560); g.rotate(-0.25); const sc = 1 + 0.6 * (1 - ease(k)); g.scale(sc, sc); g.globalAlpha = ease(k); rr(g, -160, -70, 320, 140, 16, null, 14, "#c9273f"); T(g, "PAID", 0, 6, 110, "#c9273f", 900); g.restore(); } },
  /** chalk slate: text */
  slate22: (p, s) => { const g = p.g; rr(g, 30, 30, 740, 540, 16, "#2a3430", 26, "#8a6a3a"); const [a, b] = (s.text || "100 TONS|ICE").split("|"); T(g, a, 400, 250, 150, "#f4f2ea", 700, "center", HAND); T(g, b, 400, 420, 96, "#bfe6f6", 700, "center", HAND);
    if ((s.k ?? 1) < 1) { g.strokeStyle = "#f4f2ea"; g.lineWidth = 10; g.beginPath(); g.moveTo(140, 500); g.lineTo(140 + 520 * (s.k ?? 1), 500); g.stroke(); } },
};
