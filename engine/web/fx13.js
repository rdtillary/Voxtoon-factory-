// "Thirty Seconds" insert cards (all diegetic).
const INK = "#241726", F = "Avenir Next, Arial";
const T = (g, t, x, y, sz, col, wt = 900, al = "center") => { g.font = `${wt} ${sz}px ${F}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const circ = (g, x, y, r, fill, lw = 0) => { g.beginPath(); g.arc(x, y, r, 0, 7); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } };
export const FX13SIZE = { dash: [900, 460], watch: [600, 900], comp: [800, 900], warn: [700, 900], ecg: [900, 640], year: [600, 760], sheet: [200, 260], tear: [96, 96] };
export const FX13 = {
  /** the bus's dash clock: DOOR OPEN timer. text = "0:30"; k = 1 turns it red */
  dash: (p, s) => { const g = p.g, hot = (s.k || 0) >= 1; rr(g, 20, 20, 860, 420, 50, "#2a2a34"); rr(g, 70, 70, 760, 240, 24, "#0c1010", 8); T(g, s.text || "0:00", 450, 196, 210, hot ? "#ff4a3a" : "#ffb020"); g.globalAlpha = 0.22; T(g, s.text || "0:00", 450, 196, 218, hot ? "#ff4a3a" : "#ffb020"); g.globalAlpha = 1; T(g, "DOOR OPEN", 250, 372, 50, "#8a94a2"); circ(g, 560, 372, 22, "#4af07a", 6); circ(g, 650, 372, 22, "#3a3e4a", 6); circ(g, 740, 372, 22, "#3a3e4a", 6); },
  /** smart watch stopwatch: text = "00:29.4"; k 0..1 ring */
  watch: (p, s) => { const g = p.g, k = s.k ?? 0; rr(g, 190, 0, 220, 900, 40, "#3a3e4a", 8); rr(g, 60, 190, 480, 520, 110, "#101218", 14); rr(g, 540, 330, 34, 90, 12, "#8a94a2", 6);
    g.lineCap = "round"; g.strokeStyle = "#23303a"; g.lineWidth = 26; g.beginPath(); g.arc(300, 450, 190, 0, 7); g.stroke(); g.strokeStyle = k >= 1 ? "#ff4a3a" : "#4af07a"; g.beginPath(); g.arc(300, 450, 190, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * Math.min(1, k)); g.stroke();
    T(g, s.text || "00:00", 300, 440, 80, "#ffffff"); T(g, "STOPWATCH", 300, 540, 34, "#8a94a2", 800); },
  /** a stack of complaint forms; k = number on the top one */
  comp: (p, s) => { const g = p.g, n = Math.round(s.k ?? 11); for (let i = Math.min(n, 10); i >= 0; i--) { g.save(); g.translate(400 + Math.sin(i * 2.7) * 16, 470 - i * 9); g.rotate(Math.sin(i * 1.9) * 0.05); rr(g, -300, -390, 600, 780, 8, "#fdfaf0", i ? 5 : 8); g.restore(); }
    g.save(); g.translate(400, 470 - Math.min(n, 10) * 9); rr(g, -300, -390, 600, 120, 8, "#c9273f", 0); T(g, "COMPLAINT", 0, -328, 76, "#ffffff"); T(g, "FORM", -250, -230, 36, "#5a6270", 800, "left"); T(g, `No. ${n}`, 250, -226, 60, INK, 900, "right");
    for (let i = 0; i < 4; i++) { g.fillStyle = "#c8ccd6"; g.fillRect(-250, -170 + i * 52, i % 2 ? 380 : 480, 18); } T(g, "“THE DRIVER", 0, 90, 46, "#2f4a8a", 900); T(g, "JUST SITS THERE!!”", 0, 150, 46, "#2f4a8a", 900);
    for (let i = 0; i < 3; i++) { g.fillStyle = "#c8ccd6"; g.fillRect(-250, 220 + i * 46, 420 - i * 60, 16); } g.restore(); },
  /** final written warning; k = stamp in */
  warn: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 30, 20, 640, 860, 8, "#fdfaf0", 8); g.fillStyle = "#22304e"; g.fillRect(34, 24, 632, 110); T(g, "CITY TRANSIT", 350, 80, 60, "#ffffff"); T(g, "FINAL WARNING", 350, 220, 70, "#c9273f"); T(g, "ROUTE 9 · MAPLE ST STOP", 350, 300, 34, "#5a6270", 800);
    for (let i = 0; i < 5; i++) { g.fillStyle = "#c8ccd6"; g.fillRect(90, 360 + i * 50, i % 2 ? 420 : 520, 18); }
    T(g, "ONE MORE TIME", 350, 660, 52, INK); T(g, "AND YOU'RE DONE.", 350, 726, 52, INK);
    if (k > 0) { g.save(); g.translate(470, 800); g.rotate(-0.2); g.globalAlpha = Math.min(1, k); g.strokeStyle = "#c9273f"; g.lineWidth = 10; g.strokeRect(-150, -42, 300, 84); T(g, "SIGNED", 0, 2, 60, "#c9273f"); g.restore(); } },
  /** ER monitor: k = 0 flat line, 1 beating; t = phase; text = timer */
  ecg: (p, s) => { const g = p.g, k = s.k ?? 0, t = s.t ?? 0; rr(g, 20, 20, 860, 600, 40, "#d8dee6"); rr(g, 60, 60, 780, 430, 20, "#08100c", 8);
    g.strokeStyle = k >= 0.5 ? "#4af07a" : "#ff4a3a"; g.lineWidth = 9; g.lineJoin = "round"; g.beginPath();
    for (let x = 0; x <= 740; x += 6) { const u = ((x / 240 + t) % 1 + 1) % 1; let y = 0; if (k >= 0.5) { if (u > 0.4 && u < 0.45) y = -30; else if (u >= 0.45 && u < 0.5) y = 150; else if (u >= 0.5 && u < 0.55) y = -60; else if (u > 0.7 && u < 0.8) y = 26 * Math.sin((u - 0.7) * 31.4); } const X = 80 + x, Y = 260 - y; x ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.stroke();
    T(g, s.text || "0:30", 720, 120, 80, "#ffb020", 900, "right"); T(g, k >= 0.5 ? "♥ 72" : "♥ --", 110, 430, 70, k >= 0.5 ? "#4af07a" : "#ff4a3a", 900, "left");
    for (let i = 0; i < 4; i++) circ(g, 150 + i * 90, 556, 26, i === 0 ? "#4af07a" : "#8a94a2", 6); },
  /** tear-off wall calendar showing a year; text = "2010" */
  year: (p, s) => { const g = p.g; rr(g, 40, 80, 520, 640, 18, "#fbf8f0"); g.fillStyle = "#22304e"; g.beginPath(); g.roundRect(40, 80, 520, 170, [18, 18, 0, 0]); g.fill(); rr(g, 40, 80, 520, 640, 18, null); for (const x of [170, 430]) { g.beginPath(); g.ellipse(x, 80, 16, 34, 0, 0, 7); g.fillStyle = "#d8dce4"; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); }
    T(g, "CITY TRANSIT", 300, 172, 52, "#ffffff"); T(g, s.text || "2010", 300, 440, 210, INK); T(g, "ROUTE 9", 300, 640, 54, "#5a6270", 800); },
  sheet: (p) => { const g = p.g; rr(g, 16, 16, 168, 228, 6, "#fdfbf2", 7); for (let i = 0; i < 5; i++) { g.fillStyle = "#c8ccd6"; g.fillRect(40, 50 + i * 36, i % 2 ? 90 : 120, 10); } g.fillStyle = "#c9273f"; g.font = `900 46px ${F}`; g.fillText("A+", 110, 226); },
  tear: (p) => { const g = p.g; g.fillStyle = "#9adcff"; g.beginPath(); g.moveTo(48, 8); g.quadraticCurveTo(84, 60, 48, 88); g.quadraticCurveTo(12, 60, 48, 8); g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); },
};
