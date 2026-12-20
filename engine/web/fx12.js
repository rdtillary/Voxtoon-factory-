// "Jam Cones" insert cards (all diegetic: dials, displays, paper, signs).
const INK = "#241726", F = "Avenir Next, Arial";
const T = (g, t, x, y, sz, col, wt = 900, al = "center") => { g.font = `${wt} ${sz}px ${F}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const circ = (g, x, y, r, fill, lw = 0) => { g.beginPath(); g.arc(x, y, r, 0, 7); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } };
export const FX12SIZE = { thermo: [800, 800], freezer: [900, 520], tray: [1000, 700], cool: [1000, 700], calc: [600, 1000], week: [700, 900], timer: [700, 520], honk: [400, 400], steam: [400, 400], drop: [96, 96], melt: [500, 800], tow: [600, 1000] };
export const FX12 = {
  /** round outdoor thermometer; k 0..1 = 86..106 F */
  thermo: (p, s) => { const g = p.g, k = s.k ?? 1, cx = 400, cy = 400; circ(g, cx, cy, 380, "#e8463a", 14); circ(g, cx, cy, 330, "#fdf8ee", 8);
    for (let i = 0; i <= 12; i++) { const a = Math.PI * (0.8 + 1.4 * i / 12), r0 = i % 3 ? 280 : 262; g.strokeStyle = i >= 9 ? "#d8263a" : INK; g.lineWidth = i % 3 ? 8 : 14; g.beginPath(); g.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); g.lineTo(cx + Math.cos(a) * 310, cy + Math.sin(a) * 310); g.stroke(); }
    g.strokeStyle = "#d8263a"; g.lineWidth = 26; g.beginPath(); g.arc(cx, cy, 236, Math.PI * (0.8 + 1.4 * 0.75), Math.PI * 2.2); g.stroke();
    const a = Math.PI * (0.8 + 1.4 * (0.25 + 0.7 * k)); g.strokeStyle = INK; g.lineWidth = 20; g.lineCap = "round"; g.beginPath(); g.moveTo(cx - Math.cos(a) * 40, cy - Math.sin(a) * 40); g.lineTo(cx + Math.cos(a) * 250, cy + Math.sin(a) * 250); g.stroke(); circ(g, cx, cy, 30, "#e8463a", 8);
    T(g, `${Math.round(86 + 20 * k)}°F`, cx, cy + 190, 120, k > 0.7 ? "#d8263a" : INK); },
  /** freezer control panel; k < 0.5 running (-18), k >= 0.5 OFF */
  freezer: (p, s) => { const g = p.g, off = (s.k ?? 0) >= 0.5; rr(g, 20, 20, 860, 480, 40, "#d8dee6"); rr(g, 70, 80, 520, 260, 24, "#10141c", 8);
    T(g, off ? "OFF" : "-18°C", 330, 214, off ? 170 : 150, off ? "#ff3a2a" : "#5af0ff"); if (!off) { g.globalAlpha = 0.25; T(g, "-18°C", 330, 214, 156, "#5af0ff"); g.globalAlpha = 1; }
    T(g, "FREEZER", 330, 400, 60, "#5a6270"); circ(g, 730, 150, 46, off ? "#3a1414" : "#4af07a", 8); circ(g, 730, 300, 46, off ? "#ff3a2a" : "#3a1414", 8); T(g, "ON", 730, 222, 34, "#5a6270"); T(g, "FAULT", 730, 372, 34, "#5a6270"); for (const [x, y] of [[50, 50], [850, 50], [50, 470], [850, 470]]) circ(g, x, y, 10, "#8a94a2", 3); },
  /** freezer bin seen from above, 18 ice creams; k 0..1 melting */
  tray: (p, s) => { const g = p.g, k = s.k ?? 0; rr(g, 20, 20, 960, 660, 50, "#c8d0da"); rr(g, 70, 70, 860, 560, 30, "#eef4fa", 6);
    const C = ["#f79ab8", "#fdf6e4", "#8a5a3a", "#8ad8c8", "#ff7a5a", "#f0c23e"];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) { const x = 150 + c * 140, y = 170 + r * 180, col = C[(r * 2 + c) % 6], m = Math.max(0, Math.min(1, k * 1.5 - ((c * 5 + r * 3) % 7) * 0.07));
      if (m > 0) { g.globalAlpha = 0.75; g.fillStyle = col; g.beginPath(); g.ellipse(x + 6, y + 10, 54 + 34 * m, 44 + 26 * m, 0.3, 0, 7); g.fill(); g.globalAlpha = 1; }
      if ((r + c) % 2) { g.fillStyle = "#e8d2a0"; g.fillRect(x - 7, y + 30, 14, 46); rr(g, x - 34 * (1 - 0.35 * m), y - 66 * (1 - 0.4 * m), 68 * (1 - 0.35 * m), 104 * (1 - 0.4 * m), 26, col, 7); }
      else { g.fillStyle = "#d8a45a"; g.beginPath(); g.moveTo(x - 30, y + 20); g.lineTo(x + 30, y + 20); g.lineTo(x, y + 84); g.closePath(); g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); circ(g, x, y - 6 + 10 * m, 46 * (1 - 0.3 * m), col, 7); } } },
  /** cooler seen from above filling up; k = number of ice creams (0..12) */
  cool: (p, s) => { const g = p.g, n = Math.round(s.k ?? 0); rr(g, 20, 20, 960, 660, 60, "#2f8ad8"); rr(g, 80, 80, 840, 540, 30, "#dff2ff", 8);
    for (let i = 0; i < 26; i++) { const x = 130 + ((i * 173) % 740), y = 130 + ((i * 97) % 440); g.save(); g.translate(x, y); g.rotate(i); rr(g, -26, -26, 52, 52, 10, "rgba(255,255,255,0.9)", 3, "#9ac8e8"); g.restore(); }
    const C = ["#f79ab8", "#ff7a5a", "#8ad8c8", "#fdf6e4", "#f0c23e", "#8a5a3a"];
    for (let i = 0; i < n; i++) { const x = 180 + (i % 6) * 128, y = 230 + Math.floor(i / 6) * 240, col = C[i % 6]; g.save(); g.translate(x, y); g.rotate(((i * 37) % 9 - 4) * 0.06); g.fillStyle = "#e8d2a0"; g.fillRect(-8, 40, 16, 60); g.lineWidth = 5; g.strokeStyle = INK; g.strokeRect(-8, 40, 16, 60); rr(g, -42, -80, 84, 130, 32, col, 8); g.fillStyle = "rgba(255,255,255,0.5)"; g.fillRect(-24, -58, 12, 60); g.restore(); } },
  /** phone calculator: 300 x $3 = $900 */
  calc: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 60, 30, 480, 940, 60, "#1d1f27", 12); rr(g, 96, 90, 408, 250, 20, "#dfe8d8", 6); T(g, "300 × $3", 480, 150, 54, "#5a6a5a", 800, "right"); T(g, k >= 1 ? "$900" : "", 480, 258, 120, INK, 900, "right");
    for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) rr(g, 100 + c * 104, 390 + r * 132, 88, 108, 20, c === 3 ? "#f0a23a" : r === 3 && c === 2 ? "#4af07a" : "#3a3e4a", 0); },
  /** clipboard: a normal week of sales */
  week: (p, s) => { const g = p.g; rr(g, 30, 60, 640, 820, 24, "#b8834a"); rr(g, 70, 110, 560, 740, 8, "#fdfaf0", 6); rr(g, 250, 30, 200, 90, 16, "#9aa2ac"); T(g, "A NORMAL WEEK", 350, 180, 50, INK);
    const D = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"], V = [60, 75, 55, 80, 110, 140, 120]; D.forEach((d, i) => { T(g, d, 110, 262 + i * 64, 42, "#5a6270", 800, "left"); T(g, `$${V[i]}`, 590, 262 + i * 64, 44, INK, 800, "right"); g.strokeStyle = "#d8dce4"; g.lineWidth = 3; g.beginPath(); g.moveTo(110, 292 + i * 64); g.lineTo(590, 292 + i * 64); g.stroke(); });
    g.strokeStyle = INK; g.lineWidth = 6; g.beginPath(); g.moveTo(110, 716); g.lineTo(590, 716); g.stroke(); T(g, "TOTAL", 110, 776, 50, INK, 900, "left"); T(g, "$640", 590, 776, 76, "#c9273f", 900, "right"); },
  /** kitchen timer with a display text */
  timer: (p, s) => { const g = p.g; rr(g, 20, 20, 660, 480, 70, "#f79ab8"); rr(g, 70, 80, 560, 240, 24, "#141a14", 8); T(g, s.text || "2:00:00", 350, 204, 150, "#ff5a3a"); circ(g, 200, 410, 44, "#fdf6e4", 8); circ(g, 500, 410, 44, "#d8344a", 8); T(g, "MELT TIMER", 350, 410, 34, "#7a2a44"); },
  /** horn rings; t 0..1 */
  honk: (p, s) => { const g = p.g, t = s.t ?? 0.5; g.lineCap = "round"; for (let i = 0; i < 3; i++) { const r = 50 + ((t + i / 3) % 1) * 140; g.globalAlpha = 1 - ((t + i / 3) % 1); g.strokeStyle = "#ffd21a"; g.lineWidth = 22; g.beginPath(); g.arc(200, 200, r, -0.7, 0.7); g.stroke(); g.beginPath(); g.arc(200, 200, r, Math.PI - 0.7, Math.PI + 0.7); g.stroke(); } g.globalAlpha = 1; },
  /** soft steam blob; t 0..1 life */
  steam: (p, s) => { const g = p.g, t = s.t ?? 0.5; for (let i = 0; i < 6; i++) { const a = i * 1.05 + (s.seed || 1), r = 60 + 50 * t; g.fillStyle = `rgba(238,242,248,${0.5 * (1 - t * 0.8)})`; g.beginPath(); g.arc(200 + Math.cos(a) * r * 0.7, 200 + Math.sin(a) * r * 0.6, 70 + 40 * t, 0, 7); g.fill(); } },
  drop: (p) => { const g = p.g; g.fillStyle = "#f79ab8"; g.beginPath(); g.moveTo(48, 8); g.quadraticCurveTo(84, 60, 48, 88); g.quadraticCurveTo(12, 60, 48, 8); g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); },
  /** one cone, melting: k 0..1 */
  melt: (p, s) => { const g = p.g, k = s.k ?? 0; g.fillStyle = "#d8a45a"; g.beginPath(); g.moveTo(170, 400); g.lineTo(330, 400); g.lineTo(250, 760); g.closePath(); g.fill(); g.lineWidth = 10; g.strokeStyle = INK; g.stroke(); g.lineWidth = 4; g.strokeStyle = "#a8742a"; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(190 + i * 36, 410); g.lineTo(236 + i * 10, 640 - i * 30); g.stroke(); }
    g.fillStyle = "#f79ab8"; g.beginPath(); g.ellipse(250, 300 + 70 * k, 120 + 30 * k, 120 - 50 * k, 0, 0, 7); g.fill(); g.lineWidth = 10; g.strokeStyle = INK; g.stroke();
    for (const [dx, l] of [[-70, 160], [10, 240], [80, 120]]) { g.fillStyle = "#f79ab8"; rr(g, 250 + dx - 22, 380, 44, 30 + l * k, 22, "#f79ab8", 8); }
    if (k < 0.6) { g.fillStyle = "#fdf6e4"; g.beginPath(); g.ellipse(250, 190 + 90 * k, 90, 84 - 40 * k, 0, 0, 7); g.fill(); g.lineWidth = 10; g.strokeStyle = INK; g.stroke(); circ(g, 262, 108 + 100 * k, 26, "#d8263a", 8); } },
  /** phone: tow truck ETA */
  tow: (p, s) => { const g = p.g; rr(g, 60, 30, 480, 940, 60, "#1d1f27", 12); rr(g, 90, 100, 420, 800, 20, "#f4f6fa", 0); T(g, "TOW TRUCK", 300, 220, 60, INK); rr(g, 150, 300, 300, 170, 30, "#f0a23a", 8); circ(g, 220, 480, 40, "#2a2a34", 6); circ(g, 390, 480, 40, "#2a2a34", 6); T(g, "ARRIVES IN", 300, 620, 48, "#5a6270", 800); T(g, "3 HOURS", 300, 730, 96, "#d8263a"); },
};
