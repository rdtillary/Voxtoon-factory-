// "Aakhri Kona" insert cards (diegetic, Hindi).
const INK = "#241726", FD = "'Kohinoor Devanagari', 'Devanagari Sangam MN', 'Mukta', 'Avenir Next', Arial";
const T = (g, t, x, y, sz, col, wt = 800, al = "center") => { g.font = `${wt} ${sz}px ${FD}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const circ = (g, x, y, r, fill, lw = 0) => { g.beginPath(); g.arc(x, y, r, 0, 7); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } };
const hands = (g, cx, cy, R, h, m) => { const ha = ((h % 12) + m / 60) / 12 * Math.PI * 2 - Math.PI / 2, ma = m / 60 * Math.PI * 2 - Math.PI / 2; g.lineCap = "round"; g.strokeStyle = INK; g.lineWidth = R * 0.08; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(ha) * R * 0.5, cy + Math.sin(ha) * R * 0.5); g.stroke(); g.lineWidth = R * 0.05; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(ma) * R * 0.78, cy + Math.sin(ma) * R * 0.78); g.stroke(); circ(g, cx, cy, R * 0.06, "#c9273f"); };
export const FX18SIZE = { notice18: [700, 900], sclock: [600, 600], wwatch: [600, 800], hisaab18: [800, 900], licence: [700, 900], cupcount: [700, 600], margin: [800, 520] };
export const FX18 = {
  /** the station master's notice */
  notice18: (p, s) => { const g = p.g; rr(g, 30, 20, 640, 860, 8, "#fdfaf0", 10); g.fillStyle = "#22304e"; g.fillRect(34, 24, 632, 130); T(g, "भारतीय रेल", 350, 70, 46, "#fff"); T(g, "रामपुर जंक्शन · सूचना", 350, 122, 38, "#f0c23e");
    T(g, "सभी चाय विक्रेता ध्यान दें", 350, 230, 42, INK); T(g, "एक महीने बाद", 350, 360, 60, "#5a6270"); T(g, "सिर्फ 1 को", 350, 470, 96, "#c9273f", 900); T(g, "लाइसेंस", 350, 580, 96, "#c9273f", 900); T(g, "जिसकी कमाई सबसे ज़्यादा", 350, 710, 44, INK); T(g, "— स्टेशन मास्टर", 470, 810, 34, "#5a6270", 700); },
  /** platform clock: s.h, s.m */
  sclock: (p, s) => { const g = p.g; circ(g, 300, 300, 280, "#1a1418"); circ(g, 300, 300, 248, "#fbf8f0"); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; g.strokeStyle = INK; g.lineWidth = i % 3 ? 8 : 16; g.beginPath(); g.moveTo(300 + Math.cos(a) * 210, 300 + Math.sin(a) * 210); g.lineTo(300 + Math.cos(a) * 240, 300 + Math.sin(a) * 240); g.stroke(); } hands(g, 300, 300, 230, s.h ?? 4, s.m ?? 10); },
  /** wristwatch close-up, 4:10 */
  wwatch: (p, s) => { const g = p.g; rr(g, 200, 0, 200, 800, 30, "#6a4a2a", 8); circ(g, 300, 400, 200, "#e8c45a", 12); circ(g, 300, 400, 170, "#fbf8f0", 0); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; g.strokeStyle = INK; g.lineWidth = i % 3 ? 5 : 10; g.beginPath(); g.moveTo(300 + Math.cos(a) * 140, 400 + Math.sin(a) * 140); g.lineTo(300 + Math.cos(a) * 160, 400 + Math.sin(a) * 160); g.stroke(); } hands(g, 300, 400, 160, s.h ?? 4, s.m ?? 10); },
  /** month-end accounts; k reveals rows; row 4 wins */
  hisaab18: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 30, 20, 740, 860, 10, "#fdfaf0", 10); g.fillStyle = "#b8242a"; g.fillRect(34, 24, 732, 110); T(g, "हिसाब · एक महीना", 400, 80, 58, "#fff");
    T(g, "विक्रेता", 90, 180, 34, "#5a6270", 700, "left"); T(g, "कप", 470, 180, 34, "#5a6270", 700, "center"); T(g, "मुनाफ़ा", 720, 180, 34, "#5a6270", 700, "right");
    const R = [["₹5 वाला", "3,000", "₹3,000", INK], ["बड़ा कप", "1,800", "− ₹900", "#c9273f"], ["कुल्हड़", "400", "₹4,000", INK], ["आख़िरी कोना", "2,100", "₹12,600", "#2f8a4a"]];
    R.forEach(([a, b, c, col], i) => { if (k * 4 < i + 1) return; const y = 270 + i * 130; if (i === 3) rr(g, 60, y - 50, 680, 100, 14, "#e6f4e6", 0); T(g, a, 90, y, 42, INK, 800, "left"); T(g, b, 470, y, 40, "#5a6270", 700); T(g, c, 720, y, 46, col, 900, "right"); });
    if (k >= 1) { g.save(); g.translate(400, 790); g.rotate(-0.06); rr(g, -260, -50, 520, 100, 50, "#2f8a4a", 0); T(g, "लाइसेंस: चौथे को", 0, 4, 48, "#fff", 900); g.restore(); } },
  /** the licence */
  licence: (p, s) => { const g = p.g; rr(g, 30, 20, 640, 860, 6, "#fdf6e0", 10, "#8a6a2a"); rr(g, 50, 40, 600, 820, 4, null, 4, "#c8a24a"); T(g, "भारतीय रेल", 350, 120, 56, "#22304e"); T(g, "विक्रय लाइसेंस", 350, 210, 64, "#8a2234", 900); for (let i = 0; i < 5; i++) { g.fillStyle = "#c8c0b0"; g.fillRect(110, 300 + i * 48, i % 2 ? 380 : 480, 14); } T(g, "प्लेटफ़ॉर्म 1 · आख़िरी कोना", 350, 580, 42, INK); circ(g, 500, 730, 80, "#c9273f", 6); T(g, "स्वीकृत", 500, 732, 34, "#fff", 900); T(g, "रघु", 200, 730, 64, "#22304e", 900); },
  /** cups sold in the two-minute halt: s.k */
  cupcount: (p, s) => { const g = p.g, n = Math.round(s.k ?? 0); rr(g, 20, 20, 660, 560, 30, "#1a1418"); for (let i = 0; i < Math.min(n, 70); i++) { const x = 70 + (i % 14) * 41, y = 380 - Math.floor(i / 14) * 60; g.fillStyle = "rgba(230,240,245,0.95)"; g.beginPath(); g.moveTo(x - 14, y - 40); g.lineTo(x + 14, y - 40); g.lineTo(x + 10, y); g.lineTo(x - 10, y); g.closePath(); g.fill(); g.fillStyle = "#c8843a"; g.fillRect(x - 11, y - 28, 22, 26); } T(g, `${n} कप`, 350, 500, 90, "#f0c23e", 900); T(g, "2 मिनट", 350, 70, 50, "#fbf8f0", 800); },
  /** ₹10 sale vs ₹4 cost */
  margin: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 760, 480, 30, "#fdfaf0", 10); T(g, "एक कप", 400, 80, 50, INK); T(g, "बेचा", 220, 190, 44, "#5a6270", 700); T(g, "₹10", 220, 300, 130, "#2f8a4a", 900); if (k > 0.4) { T(g, "लागत", 580, 190, 44, "#5a6270", 700); T(g, "₹4", 580, 300, 130, "#c9273f", 900); } if (k >= 1) T(g, "बचत ₹6 / कप", 400, 430, 52, INK, 900); },
};
