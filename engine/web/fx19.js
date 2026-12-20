// "Do Karod" insert cards (diegetic, Hindi). Every card takes s.k (0..1 reveal) unless noted.
const INK = "#241726", FD = "'Kohinoor Devanagari', 'Devanagari Sangam MN', 'Mukta', 'Avenir Next', Arial", FN = "'Avenir Next', Arial";
const T = (g, t, x, y, sz, col, wt = 800, al = "center", f = FD) => { g.font = `${wt} ${sz}px ${f}`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(t, x, y); };
const rr = (g, x, y, w, h, r, fill, lw = 10, stroke = INK) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const circ = (g, x, y, r, fill, lw = 0) => { g.beginPath(); g.arc(x, y, r, 0, 7); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } };
const cl = (v) => Math.max(0, Math.min(1, v));
const ease = (v) => { v = cl(v); return v * v * (3 - 2 * v); };
const stamp = (g, x, y, t, col, k, sz = 70, rot = -0.14) => { if (k <= 0) return; const s = 1 + 0.6 * (1 - ease(k * 3)); g.save(); g.globalAlpha = cl(k * 3); g.translate(x, y); g.rotate(rot); g.scale(s, s); g.font = `900 ${sz}px ${FD}`; const w = g.measureText(t).width + 60; g.lineWidth = 10; g.strokeStyle = col; g.strokeRect(-w / 2, -sz * 0.75, w, sz * 1.5); T(g, t, 0, 4, sz, col, 900); g.restore(); };
const paper = (g, w, h, head, headCol = "#22304e") => { rr(g, 20, 20, w - 40, h - 40, 10, "#fdfaf0", 10); if (head) { g.fillStyle = headCol; g.fillRect(24, 24, w - 48, 120); T(g, head, w / 2, 86, 54, "#fff"); } };
const note = (g, x, y, w, h, col = "#9a8aa8") => { rr(g, x, y, w, h, 6, col, 4); rr(g, x + w * 0.38, y + 2, w * 0.24, h - 4, 0, "#f2e6c8", 0); };
const bar = (g, x, y, w, h, col, k) => { rr(g, x, y + h * (1 - k), w, h * k, 8, col, 6); };
const fmt = (n) => { const s = Math.round(n).toString(); if (s.length <= 3) return s; const last3 = s.slice(-3); let rest = s.slice(0, -3); const parts = []; while (rest.length > 2) { parts.unshift(rest.slice(-2)); rest = rest.slice(0, -2); } if (rest) parts.unshift(rest); return parts.join(",") + "," + last3; };
export const FX19SIZE = { cash4: [1000, 640], form19: [700, 900], commission: [900, 760], expenses: [900, 820], bars19: [900, 760], salesCtr: [900, 420], ebill: [700, 900], scale19: [1000, 700], yearCal: [600, 720], months12: [1000, 560], udhaarBook: [720, 920], potatoPrice: [900, 640], farmerCalc: [720, 860], commentPhone: [600, 1060], tempPanel: [520, 360], receipt19: [720, 900], loanFlow: [1200, 520], hisaab1: [860, 900], hisaab2: [860, 900], bankApp: [600, 1060], question19: [1200, 620], blueprint: [1000, 640] };
export const FX19 = {
  /** ₹4 crore splits into two ₹2 crore halves: s.k */
  cash4: (p, s) => { const g = p.g, k = ease(s.k ?? 0); const W = 1000, H = 640; rr(g, 20, 20, 960, 600, 30, "#fdfaf0", 10);
    const pileAt = (cx, label, alpha) => { g.save(); g.globalAlpha = alpha; for (let j = 0; j < 3; j++) for (let i = 0; i < 4; i++) note(g, cx - 170 + i * 85 + j * 8, 290 - j * 36, 76, 150); T(g, label, cx, 520, 72, "#2f8a4a", 900); g.restore(); };
    if (k < 0.5) { const a = 1 - k * 2; g.save(); g.globalAlpha = a; for (let j = 0; j < 4; j++) for (let i = 0; i < 8; i++) note(g, 160 + i * 85 + j * 8, 290 - j * 36, 76, 150); g.restore(); T(g, "₹4 करोड़", W / 2, 100, 110, "#2f8a4a", 900); g.globalAlpha = 1; }
    if (k > 0.3) { const b = ease((k - 0.3) / 0.7); pileAt(W / 2 - 60 - 180 * b, "₹2 करोड़", b); pileAt(W / 2 + 60 + 180 * b, "₹2 करोड़", b); g.strokeStyle = "#c9273f"; g.lineWidth = 8; g.setLineDash([24, 18]); g.globalAlpha = b; g.beginPath(); g.moveTo(W / 2, 140); g.lineTo(W / 2, 600); g.stroke(); g.setLineDash([]); g.globalAlpha = 1; } },
  /** dealership application; s.k: 0 blank, 0.5 signed, 1 approved stamp */
  form19: (p, s) => { const g = p.g, k = s.k ?? 0; paper(g, 700, 900, "डीलरशिप आवेदन", "#c9273f"); T(g, "राष्ट्रीय पेट्रोलियम", 350, 190, 40, "#5a6270", 700);
    [["आवेदक", "रमेश शर्मा"], ["स्थान", "हाईवे NH-19, किमी 42"], ["पूँजी", "₹2,00,00,000"], ["प्रकार", "पेट्रोल / डीज़ल"]].forEach(([a, b], i) => { const y = 280 + i * 100; T(g, a, 70, y, 38, "#5a6270", 700, "left"); g.strokeStyle = "#c8c0b0"; g.lineWidth = 3; g.beginPath(); g.moveTo(250, y + 26); g.lineTo(640, y + 26); g.stroke(); T(g, b, 260, y, 40, "#22304e", 800, "left"); });
    if (k > 0.25) { g.strokeStyle = "#22304e"; g.lineWidth = 5; g.beginPath(); const e = cl((k - 0.25) / 0.25); for (let i = 0; i <= 30 * e; i++) { const x = 380 + i * 7, y = 720 + Math.sin(i * 0.9) * 18; i ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); T(g, "हस्ताक्षर", 470, 790, 30, "#8a8a92", 700); }
    stamp(g, 200, 720, "स्वीकृत", "#2f8a4a", cl((k - 0.6) / 0.4) * 1.5, 64); },
  /** 1 litre of petrol: who gets what. s.k */
  commission: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 860, 720, 30, "#fdfaf0", 10); T(g, "1 लीटर पेट्रोल", 450, 90, 64, INK, 900); T(g, "₹104.60", 450, 190, 110, "#c9273f", 900, "center", FN);
    const a = ease(k * 2), b = ease(k * 2 - 1); g.globalAlpha = a; rr(g, 70, 290, 760, 170, 20, "#e8eef6", 6); T(g, "कंपनी + टैक्स", 110, 375, 50, "#22304e", 800, "left"); T(g, "₹101", 790, 375, 74, "#22304e", 900, "right", FN);
    g.globalAlpha = b; rr(g, 70, 500, 760, 170, 20, "#e6f4e6", 6); T(g, "पंप वाले का कमीशन", 110, 585, 50, "#2f8a4a", 800, "left"); T(g, "₹3.5", 790, 585, 84, "#2f8a4a", 900, "right", FN); g.globalAlpha = 1; },
  /** commission minus salaries, electricity, machines. s.k */
  expenses: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 860, 780, 30, "#fdfaf0", 10); T(g, "हर लीटर पर", 450, 90, 54, "#5a6270", 800); T(g, "कमीशन  ₹3.50", 450, 180, 76, "#2f8a4a", 900);
    [["तनख़्वाह", "− ₹1.20"], ["बिजली", "− ₹0.70"], ["मशीनें / मरम्मत", "− ₹0.60"]].forEach(([a, b], i) => { const e = ease(k * 4 - i); if (e <= 0) return; g.globalAlpha = e; const y = 300 + i * 105; T(g, a, 110, y, 48, INK, 800, "left"); T(g, b, 790, y, 56, "#c9273f", 900, "right", FN); g.globalAlpha = 1; });
    const e = ease(k * 4 - 3); if (e > 0) { g.globalAlpha = e; g.fillStyle = INK; g.fillRect(90, 615, 720, 8); T(g, "बचा", 110, 700, 56, INK, 900, "left"); T(g, "₹1.00", 790, 700, 90, "#c8641a", 900, "right", FN); g.globalAlpha = 1; } },
  /** sales vs earnings bars. s.k grows sales, earnings stay tiny; s.a = [label1, label2] */
  bars19: (p, s) => { const g = p.g, k = ease(s.k ?? 1); rr(g, 20, 20, 860, 720, 30, "#fdfaf0", 10); g.fillStyle = "#c8c0b0"; g.fillRect(90, 600, 720, 6);
    bar(g, 170, 150, 220, 450, "#2f6ab8", k); bar(g, 510, 150, 220, 450, "#2f8a4a", 0.09 * k); const [l1, l2] = s.a || ["बिक्री", "कमाई"];
    T(g, l1, 280, 660, 60, "#2f6ab8", 900); T(g, l2, 620, 660, 60, "#2f8a4a", 900); if (k > 0.8) { T(g, "↑ बड़ी", 280, 110, 46, "#2f6ab8", 800); T(g, "छोटी", 620, 520, 46, "#2f8a4a", 800); } },
  /** daily sales counter: s.k -> ₹ value between s.v0 and s.v1 */
  salesCtr: (p, s) => { const g = p.g, k = ease(s.k ?? 1), v = (s.v0 ?? 0) + ((s.v1 ?? 840000) - (s.v0 ?? 0)) * k; rr(g, 20, 20, 860, 380, 30, "#1a1418", 0); T(g, s.text || "आज की बिक्री", 450, 100, 54, "#f0c23e", 800); rr(g, 70, 170, 760, 180, 20, "#0e2a1a", 0); T(g, "₹ " + fmt(v), 450, 262, 110, "#7aff9a", 900, "center", FN); },
  /** electricity bill */
  ebill: (p, s) => { const g = p.g, k = s.k ?? 1; paper(g, 700, 900, "बिजली बिल", "#c8641a"); T(g, "सुरेश कोल्ड स्टोरेज", 350, 190, 40, "#5a6270", 700);
    [["यूनिट", "92,000"], ["मशीनें", "24 घंटे × 30 दिन"], ["दर", "₹5.2 / यूनिट"]].forEach(([a, b], i) => { const y = 300 + i * 90; T(g, a, 70, y, 38, "#5a6270", 700, "left"); T(g, b, 630, y, 40, INK, 800, "right"); });
    g.fillStyle = INK; g.fillRect(60, 560, 580, 6); T(g, "कुल देय", 70, 640, 48, INK, 900, "left"); T(g, "₹" + fmt(478400 * ease(k)), 630, 640, 66, "#c9273f", 900, "right", FN); stamp(g, 350, 790, "हर महीने", "#c9273f", cl((k - 0.5) * 2), 56); },
  /** balance: rent (left) vs bill (right); s.k tilts toward the bill */
  scale19: (p, s) => { const g = p.g, t = ((s.k ?? 0.5) - 0.5) * 0.5 * Math.sin((s.t ?? 0) * 0.15 + 1) + (s.lean ?? 0); rr(g, 20, 20, 960, 660, 30, "#fdfaf0", 10); const cx = 500, cy = 220;
    g.fillStyle = INK; g.fillRect(cx - 10, cy, 20, 400); rr(g, cx - 140, 610, 280, 40, 10, "#8a6a3a", 6); circ(g, cx, cy, 22, "#c8a24a", 6);
    g.save(); g.translate(cx, cy); g.rotate(t); g.fillStyle = INK; g.fillRect(-380, -8, 760, 16);
    for (const [sx, lab, col] of [[-1, "किराया", "#2f8a4a"], [1, "बिजली बिल", "#c9273f"]]) { g.save(); g.translate(sx * 360, 0); g.rotate(-t); g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); g.moveTo(0, 0); g.lineTo(-100, 160); g.moveTo(0, 0); g.lineTo(100, 160); g.stroke(); rr(g, -130, 160, 260, 50, 20, col, 6); T(g, lab, 0, 270, 58, col, 900); g.restore(); }
    g.restore(); T(g, "?", cx, 90, 120, "#c8641a", 900, "center", FN); },
  /** wall calendar page "साल N"; s.text, s.k = page-turn 0..1 */
  yearCal: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 40, 20, 520, 680, 16, "#fbf8f0", 10); g.fillStyle = "#c9273f"; g.fillRect(44, 24, 512, 160); T(g, s.sub || "", 300, 104, 60, "#fff", 800);
    g.save(); g.globalAlpha = ease(k); T(g, s.text || "साल 1", 300, 420, 150, INK, 900); g.restore(); for (const x of [180, 420]) circ(g, x, 34, 14, "#5a5a64"); },
  /** 12 months; s.n months filled, s.col fill colour, s.text title */
  months12: (p, s) => { const g = p.g, n = s.n ?? Math.round((s.k ?? 1) * 12); rr(g, 20, 20, 960, 520, 30, "#fdfaf0", 10); T(g, s.text || "साल भर", 500, 90, 56, INK, 900); const M = ["जन", "फ़र", "मार", "अप्र", "मई", "जून", "जुल", "अग", "सित", "अक्ट", "नव", "दिस"];
    M.forEach((m, i) => { const x = 70 + (i % 6) * 145, y = 170 + Math.floor(i / 6) * 175, on = (s.set ? s.set.includes(i) : i < n); rr(g, x, y, 130, 150, 16, on ? (s.col || "#2f8a4a") : "#e8e2d4", 6); T(g, m, x + 65, y + 75, 44, on ? "#fff" : "#9a948a", 800); }); },
  /** udhaar khata: rows reveal, total counts to s.total */
  udhaarBook: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 680, 880, 10, "#f6e8c8", 10, "#7a2a1a"); g.fillStyle = "#c9273f"; g.fillRect(24, 24, 672, 120); T(g, "उधार खाता", 360, 86, 60, "#fff6d8", 900);
    const R = [["गिल ट्रांसपोर्ट", "₹18,40,000"], ["राणा रोडवेज़", "₹9,60,000"], ["यादव कैरियर", "₹7,20,000"], ["बाकी 11 ट्रक", "₹4,80,000"]];
    R.forEach(([a, b], i) => { if (k * 5 < i + 1) return; const y = 220 + i * 110; T(g, a, 60, y, 42, INK, 800, "left"); T(g, b, 660, y, 44, "#c9273f", 900, "right", FN); g.strokeStyle = "rgba(122,42,26,0.3)"; g.lineWidth = 2; g.beginPath(); g.moveTo(50, y + 50); g.lineTo(670, y + 50); g.stroke(); });
    g.fillStyle = "#7a2a1a"; g.fillRect(50, 680, 620, 6); T(g, "कुल बाकी", 60, 760, 50, INK, 900, "left"); T(g, "₹" + fmt((s.total ?? 4000000) * ease(k)), 660, 760, 64, "#c9273f", 900, "right", FN); },
  /** potato price board: s.k 0 -> 1 crash from v0 to v1 per quintal */
  potatoPrice: (p, s) => { const g = p.g, k = ease(s.k ?? 1), v = Math.round((s.v0 ?? 1400) + ((s.v1 ?? 350) - (s.v0 ?? 1400)) * k); rr(g, 20, 20, 860, 600, 20, "#1a1418", 0); T(g, "मंडी भाव · आलू", 450, 90, 58, "#f0c23e", 800);
    g.strokeStyle = "#5a5a64"; g.lineWidth = 3; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(80, 200 + i * 90); g.lineTo(820, 200 + i * 90); g.stroke(); }
    g.strokeStyle = "#ff5a4a"; g.lineWidth = 12; g.lineJoin = "round"; g.beginPath(); const pts = [[90, 220], [220, 240], [340, 210], [460, 260], [580, 380], [700, 470], [810, 520]]; const n = 1 + Math.floor(k * (pts.length - 1)); pts.slice(0, n + 1).forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.stroke();
    T(g, "₹" + v + " / क्विंटल", 450, 565, 64, k > 0.5 ? "#ff5a4a" : "#fbf8f0", 900); },
  /** the farmer's sum on paper: rows reveal with s.k */
  farmerCalc: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 680, 820, 6, "#fbf8f0", 8); for (let i = 0; i < 14; i++) { g.strokeStyle = "rgba(80,120,200,0.25)"; g.lineWidth = 2; g.beginPath(); g.moveTo(40, 120 + i * 52); g.lineTo(680, 120 + i * 52); g.stroke(); }
    T(g, "1 बोरी आलू", 360, 80, 52, "#22304e", 900);
    const R = [["बाज़ार में बिकेगा", "₹180", "#22304e"], ["स्टोरेज किराया", "− ₹170", "#c9273f"], ["भाड़ा (ढुलाई)", "− ₹60", "#c9273f"]];
    R.forEach(([a, b, c], i) => { if (k * 4 < i + 1) return; const y = 200 + i * 110; T(g, a, 70, y, 44, INK, 700, "left"); T(g, b, 650, y, 50, c, 900, "right", FN); });
    if (k >= 0.9) { g.fillStyle = INK; g.fillRect(60, 520, 600, 6); T(g, "घाटा", 70, 610, 60, "#c9273f", 900, "left"); T(g, "− ₹50", 650, 610, 76, "#c9273f", 900, "right", FN); stamp(g, 360, 740, "नहीं निकालेंगे", "#c9273f", (k - 0.9) * 10, 54); } },
  /** phone with a comment box: s.k types the prompt */
  commentPhone: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 40, 20, 520, 1020, 60, "#1a1418", 0); rr(g, 62, 90, 476, 880, 20, "#fbfbf8", 0); T(g, "कमेंट्स", 300, 140, 44, INK, 900);
    [["रमेश की, उधार नहीं देना था", "#2f6ab8"], ["सुरेश की, आलू पर सब लगा दिया", "#2f8a4a"], ["दोनों की!", "#c8641a"]].forEach(([t, c], i) => { if (k * 4 < i + 1) return; const y = 230 + i * 150; circ(g, 115, y, 34, c); rr(g, 165, y - 50, 350, 100, 20, "#eef0f4", 0); T(g, t, 180, y, 28, INK, 700, "left"); });
    rr(g, 80, 860, 440, 80, 40, "#fff", 4, "#c8c8d0"); const pr = "अपना जवाब लिखो…"; T(g, pr.slice(0, Math.ceil(pr.length * cl(k * 1.3))), 110, 900, 34, "#8a8a92", 700, "left"); },
  /** digital temperature controller: s.a label, s.t value */
  tempPanel: (p, s) => { const g = p.g; rr(g, 20, 20, 480, 320, 24, "#2a2e36", 8); rr(g, 50, 60, 420, 150, 14, "#0a1a12", 0); const tv = typeof s.t === "string" ? s.t : (s.t ?? 2) + "°C"; T(g, tv, 260, 138, typeof s.t === "string" ? 70 : 110, "#7aff9a", 900, "center", FN); T(g, s.text || "चैम्बर 1", 260, 270, 54, "#f0c23e", 800); },
  /** warehouse receipt; s.k > 0.5 stamps "बैंक के पास गिरवी" */
  receipt19: (p, s) => { const g = p.g, k = s.k ?? 0; paper(g, 720, 900, "गोदाम रसीद", "#2f5a7a"); T(g, "सुरेश कोल्ड स्टोरेज", 360, 190, 40, "#5a6270", 700);
    [["किसान", "रामदीन"], ["माल", "आलू · 60 बोरी"], ["चैम्बर", "3 / रैक B"], ["तारीख", "12 मार्च"]].forEach(([a, b], i) => { const y = 290 + i * 95; T(g, a, 70, y, 38, "#5a6270", 700, "left"); T(g, b, 650, y, 42, INK, 800, "right"); });
    stamp(g, 360, 730, s.stampText || "बैंक के पास गिरवी", "#c9273f", cl((k - 0.4) * 2), 56); },
  /** receipt -> bank -> loan; s.k reveals */
  loanFlow: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 1160, 480, 30, "#fdfaf0", 10);
    const box3 = (x, t, sub, col, e) => { if (e <= 0) return; g.globalAlpha = ease(e); rr(g, x, 120, 280, 240, 24, col, 6); T(g, t, x + 140, 210, 56, "#fff", 900); T(g, sub, x + 140, 290, 34, "#fff", 700); g.globalAlpha = 1; };
    box3(60, "रसीद", "आलू स्टोरेज में", "#2f5a7a", k * 3); box3(460, "बैंक", "रसीद गिरवी", "#22304e", k * 3 - 1); box3(860, "लोन", "उसी दिन", "#2f8a4a", k * 3 - 2);
    g.strokeStyle = INK; g.lineWidth = 10; for (const [x0, e] of [[350, k * 3 - 1], [750, k * 3 - 2]]) if (e > 0) { g.beginPath(); g.moveTo(x0, 240); g.lineTo(x0 + 100 * ease(e), 240); g.stroke(); } T(g, "किसान को पैसा, सस्ते में बेचने की मजबूरी नहीं", 600, 430, 40, "#5a6270", 800); },
  /** father's file, page 1: total sales over 5 years; s.k grows bars */
  hisaab1: (p, s) => { const g = p.g, k = ease(s.k ?? 1); paper(g, 860, 900, "हिसाब · पांच साल", "#7a2a1a"); T(g, "कुल बिक्री", 430, 200, 50, "#5a6270", 800); g.fillStyle = "#c8c0b0"; g.fillRect(90, 720, 680, 6);
    bar(g, 170, 260, 220, 460, "#2f6ab8", k); bar(g, 470, 260, 220, 460, "#2f8a4a", 0.16 * k); T(g, "रमेश", 280, 770, 52, "#2f6ab8", 900); T(g, "सुरेश", 580, 770, 52, "#2f8a4a", 900);
    if (k > 0.6) { T(g, "₹48 करोड़", 280, 230, 48, "#2f6ab8", 900); T(g, "₹7.5 करोड़", 580, 620, 44, "#2f8a4a", 900); } },
  /** page 2: what is really in hand; s.k reveals rows */
  hisaab2: (p, s) => { const g = p.g, k = s.k ?? 1; paper(g, 860, 900, "असली हिसाब", "#7a2a1a");
    const row = (i, who, a, b, col) => { if (k * 3 < i + 1) return; const y = 260 + i * 210; rr(g, 60, y - 70, 740, 170, 20, i === 0 ? "#fbe8e4" : "#e6f4e6", 0); T(g, who, 90, y - 20, 46, col, 900, "left"); T(g, a, 90, y + 45, 36, INK, 700, "left"); T(g, b, 780, y + 10, 50, col, 900, "right", FD); };
    row(0, "रमेश", "मुनाफ़ा बाज़ार के उधार में फंसा", "₹1.4 करोड़", "#c9273f"); row(1, "सुरेश", "स्टोरेज की कीमत", "₹2 → ₹4 करोड़", "#2f8a4a"); row(2, "सुरेश", "किराया हर महीने खाते में", "✓ 12/12", "#2f8a4a"); },
  /** bank app: rent credits stacking; s.k */
  bankApp: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 40, 20, 520, 1020, 60, "#1a1418", 0); rr(g, 62, 90, 476, 880, 20, "#f4f6fa", 0); g.fillStyle = "#22304e"; g.fillRect(62, 90, 476, 150); T(g, "खाता · सुरेश", 300, 140, 40, "#fff", 800); T(g, "₹" + fmt(3200000 * ease(k)), 300, 200, 58, "#7aff9a", 900, "center", FN);
    const M = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून"]; M.forEach((m, i) => { if (k * 6 < i + 0.5) return; const y = 300 + i * 110; rr(g, 80, y - 40, 440, 90, 14, "#fff", 0); T(g, "किराया · " + m, 100, y + 4, 32, INK, 700, "left"); T(g, "+₹5,30,000", 500, y + 4, 32, "#2f8a4a", 900, "right", FN); }); },
  /** final question: petrol pump or cold storage */
  question19: (p, s) => { const g = p.g, k = s.k ?? 1; rr(g, 20, 20, 1160, 580, 30, "#fdfaf0", 10); T(g, "₹2 करोड़ हाथ में हों तो…", 600, 100, 60, INK, 900);
    rr(g, 70, 170, 480, 330, 26, "#fbe8e4", 6); rr(g, 650, 170, 480, 330, 26, "#e6eef8", 6);
    // pump icon
    g.fillStyle = "#c9273f"; g.fillRect(250, 220, 120, 180); g.fillStyle = "#1a1418"; g.fillRect(270, 250, 80, 50); g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.moveTo(370, 260); g.lineTo(410, 290); g.lineTo(410, 360); g.stroke(); T(g, "पेट्रोल पंप", 310, 450, 52, "#c9273f", 900);
    // cold storage icon
    g.fillStyle = "#2f5a7a"; g.fillRect(800, 230, 180, 160); g.fillStyle = "#8ad0f0"; for (let i = 0; i < 3; i++) g.fillRect(820 + i * 55, 300, 40, 70); T(g, "❄", 890, 260, 60, "#fff", 900, "center", FN); T(g, "कोल्ड स्टोरेज", 890, 450, 52, "#2f5a7a", 900);
    T(g, "या", 600, 335, 80, "#c8641a", 900); if (k > 0.6) T(g, "कमेंट में बताओ", 600, 555, 40, "#5a6270", 800); },
  /** cold storage blueprint; s.k draws it */
  blueprint: (p, s) => { const g = p.g, k = ease(s.k ?? 1); rr(g, 20, 20, 960, 600, 10, "#1e4a7a", 0); g.strokeStyle = "rgba(255,255,255,0.15)"; g.lineWidth = 2; for (let x = 40; x < 960; x += 40) { g.beginPath(); g.moveTo(x, 30); g.lineTo(x, 610); g.stroke(); } for (let y = 40; y < 610; y += 40) { g.beginPath(); g.moveTo(30, y); g.lineTo(970, y); g.stroke(); }
    g.strokeStyle = "#eaf6ff"; g.lineWidth = 6; g.save(); g.beginPath(); g.rect(120, 160, 760 * k, 340); g.clip(); g.strokeRect(120, 160, 760, 340); for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(120 + i * 190, 160); g.lineTo(120 + i * 190, 500); g.stroke(); } g.restore();
    T(g, "कोल्ड स्टोरेज · 4 चैम्बर", 500, 100, 50, "#eaf6ff", 800); if (k > 0.8) for (let i = 0; i < 4; i++) T(g, "चैम्बर " + (i + 1), 215 + i * 190, 330, 30, "#8ad0f0", 700); T(g, "5000 टन", 500, 560, 36, "#f0c23e", 800); },
};
