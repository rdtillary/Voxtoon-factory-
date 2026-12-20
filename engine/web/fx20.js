// "Locker 217" insert cards (diegetic). Every card takes s.k (0..1 reveal) unless noted.
const INK = "#241726", FN = "'Avenir Next', Arial", HAND = "'Bradley Hand', 'Chalkboard SE', 'Marker Felt', 'Comic Sans MS', cursive";
const T = (g, t, x, y, sz, col, wt = 800, al = "center", f = FN) => { g.font = `${wt} ${sz}px ${f}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const circ = (g, x, y, r, fill, lw = 0) => { g.beginPath(); g.arc(x, y, r, 0, 7); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } };
const cl = (v) => Math.max(0, Math.min(1, v));
const ease = (v) => { v = cl(v); return v * v * (3 - 2 * v); };
const stamp = (g, x, y, t, col, k, sz = 80, rot = -0.14) => { if (k <= 0) return; const s = 1 + 0.6 * (1 - ease(k * 3)); g.save(); g.globalAlpha = cl(k * 3); g.translate(x, y); g.rotate(rot); g.scale(s, s); g.font = `900 ${sz}px ${FN}`; const w = g.measureText(t).width + 60; g.lineWidth = 12; g.strokeStyle = col; g.strokeRect(-w / 2, -sz * 0.75, w, sz * 1.5); T(g, t, 0, 4, sz, col, 900); g.restore(); };
const bill = (g, x, y, w, h, rot) => { g.save(); g.translate(x, y); g.rotate(rot); rr(g, -w / 2, -h / 2, w, h, 8, "#cfe0c8", 5); rr(g, -w / 2 + 14, -h / 2 + 12, w - 28, h - 24, 4, null, 3, "#5a8a5a"); circ(g, 0, 0, h * 0.28, "#e8f0e0", 0); T(g, "100", -w / 2 + 50, -h / 2 + 34, 30, "#3a6a3a", 900); T(g, "100", w / 2 - 50, h / 2 - 34, 30, "#3a6a3a", 900); g.restore(); };
export const FX20SIZE = { cash500: [800, 620], phoneScrap: [900, 520], pinkSlip: [700, 900], rentCal: [640, 760], timer30: [700, 760], tag217: [800, 520], recipe20: [900, 620], call20: [600, 1060], cal14: [640, 760], check8k: [1000, 480], priceTag: [520, 300], soldTag: [700, 360] };
export const FX20 = {
  /** the last $500, fanned; s.k counts the bills down onto the table */
  cash500: (p, s) => { const g = p.g, n = Math.max(1, Math.round(5 * (s.k ?? 1))); for (let i = 0; i < n; i++) bill(g, 400 + (i - 2) * 46, 360 - Math.abs(i - 2) * 12, 360, 170, (i - 2) * 0.16); T(g, "$" + n * 100, 400, 90, 110, "#2f6a3a", 900); },
  /** a scrap of paper with a phone number */
  phoneScrap: (p, s) => { const g = p.g; g.save(); g.translate(450, 260); g.rotate(-0.06); g.fillStyle = "#f6f0d0"; g.beginPath(); g.moveTo(-400, -170); for (let x = -400; x <= 400; x += 40) g.lineTo(x, -170 + (x / 40 % 2 ? 10 : -6)); g.lineTo(400, 180); g.lineTo(-400, 186); g.closePath(); g.fill(); g.lineWidth = 6; g.strokeStyle = "#c8b890"; g.stroke(); g.fillStyle = "rgba(230,200,120,0.6)"; g.fillRect(-120, -200, 240, 60);
    T(g, "call Rosa's girl —", -330, -60, 54, "#2a3a8a", 700, "left", HAND); T(g, "(505) 555-0142", 0, 70, 104, "#2a3a8a", 700, "center", HAND); g.restore(); },
  /** termination notice */
  pinkSlip: (p, s) => { const g = p.g; rr(g, 30, 20, 640, 860, 6, "#f6d0d8", 8); T(g, "VANTEX CORP.", 350, 110, 46, "#5a2a3a", 900); T(g, "NOTICE OF", 350, 240, 60, INK, 900); T(g, "TERMINATION", 350, 320, 70, "#c9273f", 900); for (let i = 0; i < 6; i++) { g.fillStyle = "rgba(60,30,40,0.25)"; g.fillRect(90, 420 + i * 50, 520 - (i % 3) * 80, 14); } stamp(g, 350, 760, "EFFECTIVE TODAY", "#c9273f", s.k ?? 1, 46); },
  /** calendar: rent due, s.k counts down the days (9) */
  rentCal: (p, s) => { const g = p.g; rr(g, 40, 20, 560, 720, 16, "#fbf8f0", 10); g.fillStyle = "#c9273f"; g.fillRect(44, 24, 552, 140); T(g, "RENT DUE", 320, 94, 70, "#fff", 900); const d = Math.max(1, 9 - Math.floor((s.k ?? 0) * 0)); T(g, String(d), 320, 380, 260, INK, 900); T(g, "DAYS LEFT", 320, 590, 60, "#5a6270", 800); for (const x of [180, 460]) circ(g, x, 34, 14, "#5a5a64"); },
  /** a 30-second stopwatch; s.k elapsed fraction */
  timer30: (p, s) => { const g = p.g, k = cl(s.k ?? 0), left = Math.ceil(30 * (1 - k)); circ(g, 350, 430, 300, "#1a1418"); circ(g, 350, 430, 268, "#fbf8f0"); rr(g, 310, 70, 80, 70, 10, "#1a1418", 0); g.beginPath(); g.moveTo(350, 430); g.arc(350, 430, 250, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * k); g.closePath(); g.fillStyle = k > 0.8 ? "rgba(201,39,63,0.85)" : "rgba(232,116,42,0.8)"; g.fill(); circ(g, 350, 430, 150, "#fbf8f0"); T(g, String(left), 350, 440, 150, k > 0.8 ? "#c9273f" : INK, 900); T(g, "SEC", 350, 545, 44, "#5a6270", 800); },
  /** the unit tag: 217 / 10 x 15 */
  tag217: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 760, 480, 20, "#f0c23e", 10); T(g, "UNIT", 400, 100, 60, INK, 900); T(g, "217", 400, 250, 190, INK, 900); if (k > 0.4) { g.globalAlpha = ease((k - 0.4) * 3); T(g, "10 ft × 15 ft", 400, 420, 70, "#5a3a1a", 900); g.globalAlpha = 1; } },
  /** a handwritten recipe card; s.t picks the recipe, signed Rosa */
  recipe20: (p, s) => { const g = p.g, R = [["Green Chile Stew", ["4 roasted green chiles", "1 lb pork shoulder", "2 potatoes, cubed", "slow, 3 hrs — don't rush it"]], ["Abuela's Tamales", ["masa, lard, salt", "red chile pork", "corn husks, soaked", "steam 90 min"]], ["Sopapillas", ["2 cups flour", "1 tsp baking powder", "warm water", "fry till they puff!"]]][Math.round(s.t ?? 0) % 3];
    g.save(); g.translate(450, 310); g.rotate(-0.04 + 0.05 * Math.round(s.t ?? 0)); rr(g, -420, -280, 840, 560, 8, "#fbf6e2", 6, "#b8a880"); g.strokeStyle = "#c9273f"; g.lineWidth = 4; g.beginPath(); g.moveTo(-400, -170); g.lineTo(400, -170); g.stroke(); for (let i = 0; i < 6; i++) { g.strokeStyle = "rgba(90,106,168,0.35)"; g.lineWidth = 2; g.beginPath(); g.moveTo(-400, -110 + i * 58); g.lineTo(400, -110 + i * 58); g.stroke(); }
    T(g, R[0], -380, -220, 64, "#2a3a8a", 700, "left", HAND); R[1].forEach((l, i) => T(g, l, -370, -135 + i * 58, 40, "#3a3a5a", 600, "left", HAND)); T(g, "— Rosa", 360, 225, 76, "#c9273f", 700, "right", HAND); g.restore(); },
  /** phone call screen; s.k: 0 dialing, >0.5 connected to Elena */
  call20: (p, s) => { const g = p.g, k = s.k ?? 0; rr(g, 40, 20, 520, 1020, 60, "#1a1418", 0); rr(g, 62, 90, 476, 880, 20, k > 0.5 ? "#1e4a3a" : "#22304e", 0); circ(g, 300, 330, 110, "#e8e4dc"); T(g, k > 0.5 ? "E" : "?", 300, 336, 110, "#5a6270", 900);
    T(g, k > 0.5 ? "Elena Ruiz" : "(505) 555-0142", 300, 520, k > 0.5 ? 60 : 50, "#fff", 800); T(g, k > 0.5 ? "00:0" + Math.min(9, Math.floor((k - 0.5) * 18)) : "calling…", 300, 590, 40, "#c8d4e0", 600); circ(g, 300, 850, 56, "#c9273f"); },
  /** calendar: +14 days */
  cal14: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 40, 20, 560, 720, 16, "#fbf8f0", 10); g.fillStyle = "#2f6ab8"; g.fillRect(44, 24, 552, 140); T(g, "TWO WEEKS", 320, 94, 64, "#fff", 900); T(g, String(1 + Math.round(13 * ease(k))), 320, 400, 260, INK, 900); T(g, "DAYS LATER", 320, 600, 56, "#5a6270", 800); },
  /** the $8,000 check */
  check8k: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 960, 440, 16, "#e6f2e6", 8, "#5a8a5a"); T(g, "ROSA'S DINER", 70, 80, 40, "#2f6a3a", 900, "left"); T(g, "No. 0001", 930, 80, 34, "#5a6270", 700, "right");
    T(g, "PAY TO", 70, 190, 34, "#5a6270", 800, "left"); T(g, "Marcus Hill", 230, 190, 60, "#2a3a8a", 700, "left", HAND); rr(g, 700, 150, 240, 80, 8, "#fff", 4, "#5a8a5a"); T(g, "$" + Math.round(8000 * ease(k)).toLocaleString("en-US"), 820, 192, 50, "#2f6a3a", 900);
    T(g, "Eight thousand & 00/100", 70, 290, 48, "#2a3a8a", 700, "left", HAND); g.fillStyle = "#5a8a5a"; g.fillRect(560, 400, 360, 4); T(g, "Elena Ruiz", 740, 370, 50, "#2a3a8a", 700, "center", HAND); },
  /** a price tag on the gear; s.text = price, s.a = item */
  priceTag: (p, s) => { const g = p.g; g.save(); g.translate(260, 150); g.rotate(-0.08); g.beginPath(); g.moveTo(-230, -110); g.lineTo(160, -110); g.lineTo(240, 0); g.lineTo(160, 110); g.lineTo(-230, 110); g.closePath(); g.fillStyle = "#f0c23e"; g.fill(); g.lineWidth = 8; g.strokeStyle = INK; g.stroke(); circ(g, 170, 0, 18, "#fff", 4); T(g, s.a || "", -30, -50, 40, "#5a3a1a", 800); T(g, s.text || "$3,200", -30, 40, 86, INK, 900); g.restore(); },
  /** SOLD tag; s.text */
  soldTag: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 660, 320, 20, "#fbf8f0", 10); T(g, "LOT 217", 350, 90, 50, "#5a6270", 900); stamp(g, 350, 220, s.text || "SOLD · $500", "#c9273f", k, 84, -0.08); },
};
