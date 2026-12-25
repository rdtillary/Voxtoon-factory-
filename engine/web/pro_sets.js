// VOXTOON PRO SETS beyond the IO room: realistic 3D worlds for the flat 2D cast.
// io_pro.js builds the shared parts (file, pen, phone, the two characters, key light) and calls one of these for the world around them.
// Every set keeps the IO room's blocking so all iop_* shots work unchanged:
//   "io" character at x 1.3 facing -x, "hero" at x -0.98 facing +x, a table top at y 0.8 between them (x 0..1, z -0.6..0.6 at least),
//   the board (rows of texts.iop.roll) on a surface at x -3.38 facing +x, centre y 1.72, z -0.55.
//   The close-ups look past the characters at the z- side; the wide shot stands at z 3.5 looking at the table.
// Pick one with texts.iop.set: station | home | conf  (default io = the IO room in io_pro.js)

// ---------- board looks: draw(g, W, H, k = [row1..row5 light 0..1], TX, fit, F) ----------
const pxOf = (g) => +((/(\d+)px/.exec(g.font) || [0, 80])[1]);
const rowY = (i, n) => (n < 5 ? 960 + (i - (n - 1) / 2) * 290 : 440 + i * 218);
const dots = (g, W, H, c, s = 12) => { g.fillStyle = c; for (let y = s / 2; y < H; y += s) for (let x = s / 2; x < W; x += s) { g.beginPath(); g.arc(x, y, s * 0.32, 0, 7); g.fill(); } };
export const BOARDS = {
  // railway LED display: amber dot letters on black; a row types itself in when it lights
  led: (g, W, H, k, TX, fit, F) => {
    g.fillStyle = "#07080a"; g.fillRect(0, 0, W, H); dots(g, W, H, "rgba(255,140,30,0.07)");
    const glow = (t, x, y, px, c, a = 1) => { g.save(); g.globalAlpha = a; g.fillStyle = c; g.shadowColor = c; g.shadowBlur = 26; g.font = `800 ${px}px 'CapMont',${F}`; g.fillText(t, x, y); g.shadowBlur = 0; g.fillText(t, x, y); g.restore(); };
    g.textBaseline = "middle"; g.textAlign = "center"; fit(g, TX.boardTitle, W - 140, 110, `'CapMont',${F}`, 800); const tp = pxOf(g);
    glow(TX.boardTitle, W / 2, 150, tp, "#ffb238"); glow(TX.boardSub, W / 2, 252, 50, "#ff7a1c", 0.85);
    g.fillStyle = "rgba(255,160,50,0.35)"; g.fillRect(70, 318, W - 140, 5);
    const n = TX.roll.length;
    TX.roll.forEach(([t], i) => { const Y = rowY(i, n), on = k[i] || 0; g.textAlign = "left";
      if (on > 0) { g.fillStyle = `rgba(40,255,120,${0.1 + 0.08 * on})`; g.fillRect(56, Y - 92, W - 112, 184); }
      glow(String(i + 1), 86, Y, 84, on > 0 ? "#5dff9a" : "#ffb238", on > 0 ? 1 : 0.8);
      if (on > 0 || !TX.rollHide) { const c = on > 0 ? Math.max(1, Math.round(t.length * Math.min(1, on * 1.6))) : t.length; fit(g, t, W - 290, 84, `'CapMont',${F}`, 800); const px = pxOf(g); glow(t.slice(0, c).toUpperCase(), 190, Y, px, on > 0 ? "#5dff9a" : "#ffb238", on > 0 ? 1 : 0.55); }
      else glow("- - - - - -", 190, Y, 70, "#ffb238", 0.25);
    });
  },
  // cork pin-board with paper slips; a row gets a fat green tick-stroke highlight when it lights
  cork: (g, W, H, k, TX, fit, F) => {
    g.fillStyle = "#b98a55"; g.fillRect(0, 0, W, H); for (let i = 0; i < 9000; i++) { g.fillStyle = Math.random() > 0.5 ? "rgba(90,50,20,0.35)" : "rgba(240,200,140,0.3)"; g.fillRect(Math.random() * W, Math.random() * H, 3, 3); }
    g.save(); g.translate(W / 2, 170); g.rotate(-0.02); g.fillStyle = "#fffdf4"; g.shadowColor = "rgba(0,0,0,0.35)"; g.shadowBlur = 18; g.shadowOffsetY = 8; g.fillRect(-470, -110, 940, 220); g.shadowBlur = 0;
    g.fillStyle = "#c0262d"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, TX.boardTitle, 860, 104, `'CapInter',${F}`, 900); g.fillText(TX.boardTitle, 0, -18); g.fillStyle = "#33415c"; g.font = `700 44px 'CapMont',${F}`; g.fillText(TX.boardSub, 0, 62); g.restore();
    const pin = (x, y, c) => { g.fillStyle = "rgba(0,0,0,0.3)"; g.beginPath(); g.arc(x + 5, y + 7, 17, 0, 7); g.fill(); g.fillStyle = c; g.beginPath(); g.arc(x, y, 17, 0, 7); g.fill(); g.fillStyle = "rgba(255,255,255,0.6)"; g.beginPath(); g.arc(x - 5, y - 5, 6, 0, 7); g.fill(); };
    pin(W / 2, 80, "#e23b3b");
    const n = TX.roll.length, PC = ["#fff6a8", "#c9f0ff", "#ffd6e7", "#d9ffc9", "#fff6a8"];
    TX.roll.forEach(([t], i) => { const Y = rowY(i, n), on = k[i] || 0, rot = ((i * 37) % 7 - 3) * 0.006;
      g.save(); g.translate(W / 2, Y); g.rotate(rot); g.fillStyle = PC[i % 5]; g.shadowColor = "rgba(0,0,0,0.3)"; g.shadowBlur = 14; g.shadowOffsetY = 6; g.fillRect(-500, -86, 1000, 172); g.shadowBlur = 0; g.shadowOffsetY = 0;
      g.textAlign = "left"; g.textBaseline = "middle"; g.fillStyle = "#1d2540"; g.font = `900 80px 'CapInter',${F}`; g.fillText(String(i + 1) + ".", -460, 4);
      if (on > 0 || !TX.rollHide) { fit(g, t, 780, 80, `'CapMont',${F}`, 800); g.fillText(t, -350, 4); }
      if (on > 0) { g.strokeStyle = "rgba(25,170,80,0.9)"; g.lineWidth = 16; g.lineCap = "round"; g.beginPath(); g.moveTo(-360, 52); g.lineTo(-360 + 760 * Math.min(1, on * 1.3), 52 - 6 * on); g.stroke(); }
      g.restore(); pin(W / 2 - 470 + ((i * 53) % 40), Y - 70, ["#2d6be0", "#e23b3b", "#20a060", "#f0a020", "#8a3be0"][i % 5]); });
  },
};
export const SET_BOARD = { station: "led", home: "cork", conf: "wood" };

// small shared builders
const rngF = (s) => () => ((s = (s * 16807) % 2147483647) / 2147483647);
const noise = (g, W, H, n, a, s = 3, seed = 7) => { const R = rngF(seed); for (let i = 0; i < n; i++) { g.fillStyle = R() > 0.5 ? `rgba(255,255,255,${a})` : `rgba(0,0,0,${a})`; g.fillRect(R() * W, R() * H, s, s); } };
// red/blue moulded plastic chair at x, facing dir (+1 = faces +x)
const plasticChair = (K, x, dir, color) => {
  const { THREE, G, add, std, RoundedBoxGeometry } = K, C = new THREE.Group(); C.position.set(x, 0, 0); C.rotation.y = dir > 0 ? 0 : Math.PI; G.add(C);
  const m = std({ color, roughness: 0.38, envMapIntensity: 0.7 }), b = (w, h, d, px, py, pz, rz = 0, r = 0.02) => { const o = add(new RoundedBoxGeometry(w, h, d, 3, r), m, px, py, pz, { par: C }); o.rotation.z = rz; return o; };
  b(0.46, 0.035, 0.46, 0, 0.42, 0); b(0.035, 0.46, 0.44, -0.235, 0.68, 0, 0.1); for (let i = 0; i < 3; i++) b(0.02, 0.05, 0.3, -0.225, 0.62 + i * 0.12, 0, 0.1, 0.008);
  for (const s of [-1, 1]) { b(0.02, 0.22, 0.03, -0.18, 0.58, s * 0.2, -0.3, 0.008); b(0.3, 0.025, 0.04, 0.0, 0.6, s * 0.215, 0, 0.01); }
  for (const [lx, lz] of [[-0.2, -0.2], [-0.2, 0.2], [0.2, -0.2], [0.2, 0.2]]) { const l = add(new THREE.CylinderGeometry(0.018, 0.024, 0.42, 10), m, lx * 1.05, 0.2, lz * 1.05, { par: C }); l.rotation.z = lx * 0.25; l.rotation.x = -lz * 0.25; }
  return C;
};

export const PRO_SETS = {
  // ======================= STATION: an Indian railway platform at dusk, sleeper coach on the line, chai stall =======================
  station: (K) => {
    const { THREE, G, TX, add, box, cyl, plane, tex, std, mats, placeBoard, NOINK, F, RoundedBoxGeometry } = K, { steel, black, brass, paper } = mats;
    const ZE = -2.05; // platform edge
    // --- platform: worn stone tiles, white line, yellow tactile strip
    const tiles = tex(1024, 1024, (g, W, H) => { const R = rngF(3), n = 4, s = W / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const v = 150 + R() * 30; g.fillStyle = `rgb(${v + 12},${v + 4},${v - 10})`; g.fillRect(i * s, j * s, s, s); } noise(g, W, H, 30000, 0.06, 3, 5); for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(60,45,30,${0.05 + R() * 0.08})`; g.beginPath(); g.ellipse(R() * W, R() * H, 20 + R() * 90, 10 + R() * 50, R() * 3, 0, 7); g.fill(); } g.strokeStyle = "rgba(40,32,24,0.7)"; g.lineWidth = 5; for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * s, 0); g.lineTo(i * s, H); g.stroke(); g.beginPath(); g.moveTo(0, i * s); g.lineTo(W, i * s); g.stroke(); } }, true, 7, 3);
    const fl = add(new THREE.PlaneGeometry(28, 12), std({ map: tiles, roughness: 0.55, envMapIntensity: 0.5 }), 0, 0, ZE + 6, { cast: false }); fl.rotation.x = -Math.PI / 2;
    const strip = (z0, z1, mat) => { const m = add(new THREE.PlaneGeometry(28, z1 - z0), mat, 0, 0.004, (z0 + z1) / 2, { cast: false }); m.rotation.x = -Math.PI / 2; };
    strip(ZE + 0.02, ZE + 0.14, std({ color: "#f2efe6", roughness: 0.6 }));
    strip(ZE + 0.4, ZE + 0.7, std({ roughness: 0.6, map: tex(512, 64, (g, W, H) => { g.fillStyle = "#e8b412"; g.fillRect(0, 0, W, H); for (let x = 8; x < W; x += 16) for (let y = 8; y < H; y += 16) { g.fillStyle = "#c99406"; g.beginPath(); g.arc(x, y, 5, 0, 7); g.fill(); } }, true, 40, 1) }));
    box(-14, 14, -1.1, 0, ZE - 0.12, ZE, std({ color: "#8c8578", roughness: 0.9 }));
    // --- track bed + rails
    { const bal = tex(512, 512, (g, W, H) => { g.fillStyle = "#5d5850"; g.fillRect(0, 0, W, H); const R = rngF(9); for (let i = 0; i < 2600; i++) { const v = 60 + R() * 90; g.fillStyle = `rgb(${v + 8},${v + 4},${v})`; g.beginPath(); g.ellipse(R() * W, R() * H, 3 + R() * 6, 2 + R() * 5, R() * 3, 0, 7); g.fill(); } }, true, 14, 2);
      const b = add(new THREE.PlaneGeometry(28, 6), std({ map: bal, roughness: 1 }), 0, -1.1, ZE - 3, { cast: false }); b.rotation.x = -Math.PI / 2;
      for (const z of [-6.6, -7.3]) box(-14, 14, -1.05, -0.92, z - 0.04, z + 0.04, steel); }
    // --- sleeper coach (ICF blue) standing at the platform
    const CZ0 = ZE - 0.22, CZ1 = CZ0 - 3.1, CY0 = -0.55, CY1 = 3.0, CX0 = -12, CX1 = 12;
    const side = (emit) => tex(2048, 512, (g, W, H) => { // 12 m of coach side, y -0.55..3.0
      const px = (m) => (m / 12) * W, py = (y) => H - ((y - CY0) / (CY1 - CY0)) * H;
      if (!emit) { const b = g.createLinearGradient(0, 0, 0, H); b.addColorStop(0, "#2b4f9c"); b.addColorStop(0.5, "#1e3f86"); b.addColorStop(1, "#16306a"); g.fillStyle = b; g.fillRect(0, 0, W, H); noise(g, W, H, 9000, 0.03, 2, 4);
        g.fillStyle = "#e9e4d6"; g.fillRect(0, py(2.48), W, 10); g.fillRect(0, py(0.42), W, 8); g.fillStyle = "#11204a"; g.fillRect(0, py(-0.2), W, H - py(-0.2));
        g.fillStyle = "rgba(255,255,255,0.12)"; for (let x = 0; x < W; x += px(0.6)) g.fillRect(x, py(2.9), 2, py(0.5) - py(2.9));
        g.fillStyle = "#f2ede0"; g.font = `800 34px ${F}`; g.textAlign = "left"; g.fillText("S4", px(0.7), py(2.66)); g.font = `700 24px ${F}`; g.fillText((TX.coachNo || "SL  04217  NR"), px(8.6), py(0.25)); }
      else { g.fillStyle = "#000"; g.fillRect(0, 0, W, H); }
      for (let i = 0; i < 9; i++) { const x0 = px(1.6 + i * 1.08), w = px(0.78), y0 = py(2.25), h = py(0.95) - py(2.25);
        if (!emit) { g.fillStyle = "#0e1a36"; g.fillRect(x0 - 6, y0 - 6, w + 12, h + 12); }
        const L = g.createLinearGradient(0, y0, 0, y0 + h); L.addColorStop(0, emit ? "#ffd08a" : "#e9b571"); L.addColorStop(1, emit ? "#b8702a" : "#8a5a2c"); g.fillStyle = L; g.fillRect(x0, y0, w, h);
        // berths and passengers seen inside
        g.fillStyle = emit ? "rgba(40,20,8,0.9)" : "#3a2412"; g.fillRect(x0, y0 + h * 0.36, w, 9); g.fillRect(x0, y0 + h * 0.72, w, 12);
        const R = rngF(11 + i); if (R() > 0.35) { const cx = x0 + w * (0.25 + R() * 0.5), hy = y0 + h * (0.5 + R() * 0.1); g.fillStyle = emit ? "rgba(30,14,6,0.95)" : "#2a160a"; g.beginPath(); g.arc(cx, hy, 15, 0, 7); g.fill(); g.beginPath(); g.ellipse(cx, hy + 48, 30, 32, 0, Math.PI, 0); g.fill(); g.fillRect(cx - 30, hy + 48, 60, h); }
        if (!emit) { g.fillStyle = "rgba(20,24,30,0.85)"; for (let b = 1; b < 7; b++) g.fillRect(x0, y0 + (h * b) / 7 - 2, w, 4); g.fillStyle = "rgba(255,255,255,0.18)"; g.fillRect(x0 + 4, y0 + 4, w * 0.3, h - 8); }
        else { g.fillStyle = "rgba(0,0,0,0.9)"; for (let b = 1; b < 7; b++) g.fillRect(x0, y0 + (h * b) / 7 - 2, w, 4); } }
      // door at the end
      const dx = px(0.25), dw = px(0.8); if (!emit) { g.fillStyle = "#16306a"; g.fillRect(dx, py(2.6), dw, py(0.0) - py(2.6)); g.strokeStyle = "#0b1530"; g.lineWidth = 6; g.strokeRect(dx, py(2.6), dw, py(0.0) - py(2.6)); g.fillStyle = "#e9b571"; g.fillRect(dx + dw * 0.2, py(2.3), dw * 0.6, py(1.7) - py(2.3)); }
      else { g.fillStyle = "#c98a40"; g.fillRect(dx + dw * 0.2, py(2.3), dw * 0.6, py(1.7) - py(2.3)); }
    }, true, 2, 1);
    { const cm = std({ map: side(false), emissiveMap: side(true), emissive: new THREE.Color(1, 0.85, 0.6), emissiveIntensity: 0.32, roughness: 0.45, metalness: 0.2, envMapIntensity: 0.6 });
      const sp = add(new THREE.PlaneGeometry(CX1 - CX0, CY1 - CY0), cm, 0, (CY0 + CY1) / 2, CZ0, { cast: false });
      box(CX0, CX1, CY1 - 0.05, CY1 + 0.02, CZ1, CZ0, std({ color: "#1b376f", roughness: 0.6 }));
      const roof = add(new THREE.CylinderGeometry(1.8, 1.8, CX1 - CX0, 40, 1, false, Math.PI / 2 - 0.92, 1.84), std({ color: "#8d9096", roughness: 0.6, metalness: 0.4, side: THREE.DoubleSide }), 0, CY1 + 0.32 - 1.8, (CZ0 + CZ1) / 2); roof.rotation.z = Math.PI / 2;
      // bogies under the coach
      for (const x of [-8.5, 8.5, -0.2]) box(x - 1.3, x + 1.3, -1.05, -0.55, CZ0 - 0.25, CZ0 - 0.05, black); }
    // --- overhead wires + masts beyond the coach, dusk sky and town behind
    { const sky = new THREE.Mesh(new THREE.PlaneGeometry(120, 40), new THREE.MeshBasicMaterial({ fog: false, map: tex(1024, 512, (g, W, H) => { const s = g.createLinearGradient(0, 0, 0, H); s.addColorStop(0, "#2a3c78"); s.addColorStop(0.45, "#7a5a92"); s.addColorStop(0.75, "#f08a5a"); s.addColorStop(1, "#ffc77a"); g.fillStyle = s; g.fillRect(0, 0, W, H);
        const R = rngF(21); g.fillStyle = "#2b2238"; for (let x = 0; x < W; x += 6 + R() * 30) { const h = 30 + R() * 80; g.fillRect(x, H - h, 8 + R() * 40, h); } for (let i = 0; i < 90; i++) { g.fillStyle = R() > 0.5 ? "#ffd27a" : "#ffeab0"; g.fillRect(R() * W, H - R() * 80, 3, 3); }
        g.fillStyle = "#fff1c8"; g.beginPath(); g.arc(W * 0.7, H * 0.83, 26, 0, 7); g.fill(); }) }));
      sky.position.set(0, 9, -40); sky.layers.set(NOINK); G.add(sky);
      const mast = std({ color: "#5d6168", roughness: 0.6, metalness: 0.5 });
      for (const x of [-11, -2.5, 6]) { box(x - 0.12, x + 0.12, -1.1, 6.2, -9.1, -8.9, mast); box(x - 0.06, x + 0.06, 5.6, 5.7, -9.0, -4.4, mast); }
      for (const [y, z] of [[5.55, -5.9], [5.2, -5.9], [5.55, -7.9]]) { const w = cyl(0, y, z, 0.008, 0.008, 28, black, 6, { cast: false }); w.rotation.z = Math.PI / 2; } }
    // --- platform canopy: steel trusses, sheet roof, hanging tube lights + station board
    const HR = 4.4, iron = std({ color: "#3d5a48", roughness: 0.5, metalness: 0.35 });
    { const sheet = std({ color: "#b9b6ae", roughness: 0.7, metalness: 0.3, side: THREE.DoubleSide, map: tex(256, 256, (g, W, H) => { for (let x = 0; x < W; x += 16) { const L = g.createLinearGradient(x, 0, x + 16, 0); L.addColorStop(0, "#8d8a83"); L.addColorStop(0.5, "#dddad2"); L.addColorStop(1, "#8d8a83"); g.fillStyle = L; g.fillRect(x, 0, 16, H); } }, true, 60, 4) });
      const r = add(new THREE.PlaneGeometry(28, 9), sheet, 0, HR + 0.35, ZE + 3.6, { cast: false }); r.rotation.x = Math.PI / 2 - 0.08;
      for (const x of [-9, -4.4, 0.2, 4.8, 9.4]) { box(x - 0.05, x + 0.05, HR - 0.25, HR, ZE + 0.2, ZE + 8, iron); }
      box(-14, 14, HR - 0.18, HR, ZE + 0.15, ZE + 0.3, iron); }
    // cast-iron pillars: the board pillar behind the candidate, one behind the chai stall
    const pillar = (x, z) => { box(x - 0.17, x + 0.17, 0, 1.0, z - 0.17, z + 0.17, std({ color: "#7a2a20", roughness: 0.6 })); box(x - 0.15, x + 0.15, 1.0, HR, z - 0.15, z + 0.15, std({ color: "#e6dcc2", roughness: 0.75 })); box(x - 0.2, x + 0.2, 0.98, 1.06, z - 0.2, z + 0.2, iron); box(x - 0.22, x + 0.22, HR - 0.3, HR - 0.2, z - 0.22, z + 0.22, iron); };
    const BX = K.IOP.board[0], BZ = K.IOP.board[2];
    pillar(BX - 0.25, BZ); pillar(6.4, -0.6);
    // the board: an LED display in a steel case on the pillar
    box(BX - 0.1, BX - 0.04, 0.95, 2.49, BZ - 0.57, BZ + 0.57, std({ color: "#2a2d33", roughness: 0.4, metalness: 0.6 }), { r: 0.02 });
    const tickM = placeBoard(BX - 0.03);
    // hanging station name board (yellow, black letters) + platform number + tube lights
    const nameB = (x, z, w, t1, t2) => { const m = std({ roughness: 0.5, map: tex(1024, 256, (g, W, H) => { g.fillStyle = "#f3c316"; g.fillRect(0, 0, W, H); g.strokeStyle = "#111"; g.lineWidth = 12; g.strokeRect(14, 14, W - 28, H - 28); g.fillStyle = "#111"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `900 110px 'CapInter',${F}`; let px = 110; while (g.measureText(t1).width > W - 90 && px > 40) { px -= 4; g.font = `900 ${px}px 'CapInter',${F}`; } g.fillText(t1, W / 2, H * 0.44); g.font = `700 40px 'CapMont',${F}`; g.fillText(t2, W / 2, H * 0.82); }) });
      const b = add(new THREE.BoxGeometry(w, w / 4, 0.05), [steel, steel, steel, steel, m, m], x, 3.35, z); for (const s of [-1, 1]) cyl(x + s * w * 0.4, (3.35 + w / 8 + HR) / 2, z, 0.012, 0.012, HR - 3.35 - w / 8, steel, 8); return b; };
    nameB(0.35, ZE + 0.55, 1.9, TX.stationName || "PRAYAGRAJ JN.", TX.stationSub || "SSB ALLAHABAD  •  PF 1");
    const tube = (x, z) => { box(x - 0.62, x + 0.62, 3.62, 3.68, z - 0.05, z + 0.05, steel); const t = cyl(x, 3.6, z, 0.018, 0.018, 1.18, new THREE.MeshBasicMaterial({ color: new THREE.Color("#f4fbff").multiplyScalar(2.2) }), 10, { cast: false }); t.rotation.z = Math.PI / 2; for (const s of [-1, 1]) cyl(x + s * 0.5, (3.68 + HR) / 2, z, 0.006, 0.006, HR - 3.68, steel, 6); };
    for (const [x, z] of [[-4.6, ZE + 1.6], [1.8, ZE + 1.6], [4.8, ZE + 4.4], [-2.6, ZE + 4.4]]) tube(x, z);
    // --- the chai stall behind the IO
    { const SX0 = 2.75, SX1 = 4.9, SZ0 = -1.95, SZ1 = -0.95, wd = std({ color: "#7a4a26", roughness: 0.6, map: K.tex(256, 256, K.veneer("#8a5530", "#3a1c0a", 5)) });
      box(SX0, SX1, 0, 1.0, SZ0, SZ1, wd, { r: 0.01 }); box(SX0 - 0.04, SX1 + 0.04, 1.0, 1.04, SZ0 - 0.04, SZ1 + 0.06, steel, { r: 0.008 });
      box(SX0, SX1, 1.04, 2.2, SZ0 - 0.02, SZ0 + 0.04, std({ color: "#ece2c8", roughness: 0.8 }));
      // signboard: CHAI
      const sg = std({ roughness: 0.5, map: tex(1024, 256, (g, W, H) => { g.fillStyle = "#c62828"; g.fillRect(0, 0, W, H); g.fillStyle = "#ffe066"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `900 120px 'CapInter',${F}`; g.fillText(TX.stall || "CHAI  ₹10", W / 2, H * 0.47); g.fillStyle = "#fff"; g.font = `700 34px 'CapMont',${F}`; g.fillText("SAMOSA • BISCUIT • PANI", W / 2, H * 0.85); }), emissive: new THREE.Color(0.25, 0.08, 0.05) });
      add(new THREE.BoxGeometry(SX1 - SX0 + 0.1, 0.5, 0.05), [steel, steel, steel, steel, sg, sg], (SX0 + SX1) / 2, 2.45, SZ1 + 0.02);
      for (const x of [SX0, SX1]) box(x - 0.03, x + 0.03, 1.04, 2.7, SZ1 - 0.03, SZ1 + 0.03, steel);
      // big aluminium kettle on a stove, glass jars, stacked kulhads, chips strips
      const alu = std({ color: "#c9ccd1", metalness: 0.9, roughness: 0.32, envMapIntensity: 1.2 });
      cyl(4.35, 1.1, -1.45, 0.16, 0.16, 0.12, black, 20); const kt = add(new THREE.LatheGeometry([[0, 0], [0.17, 0], [0.19, 0.12], [0.16, 0.26], [0.07, 0.3], [0.05, 0.34], [0, 0.34]].map(([x, y]) => new THREE.Vector2(x, y)), 32), alu, 4.35, 1.16, -1.45); const sp = cyl(4.15, 1.38, -1.45, 0.018, 0.03, 0.22, alu, 10); sp.rotation.z = 0.9;
      const glassJ = new THREE.MeshStandardMaterial({ color: "#e8f4f6", roughness: 0.05, transparent: true, opacity: 0.35, envMap: K.env, envMapIntensity: 2, depthWrite: false });
      [["#d89a3c", 3.0], ["#e9c26a", 3.28], ["#b5541e", 3.56], ["#f0d080", 3.84]].forEach(([c, x]) => { cyl(x, 1.04 + 0.09, -1.2, 0.1, 0.1, 0.18, std({ color: c, roughness: 0.8 }), 20); cyl(x, 1.04 + 0.12, -1.2, 0.115, 0.115, 0.24, glassJ, 24, { cast: false, ink: false }); cyl(x, 1.3, -1.2, 0.08, 0.08, 0.04, std({ color: "#c0392b", roughness: 0.5 }), 20); });
      const clay = std({ color: "#a5532d", roughness: 0.9 }); for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) cyl(4.62 + j * 0.0, 1.07 + i * 0.07, -1.05 - j * 0.11, 0.04, 0.032, 0.07, clay, 12);
      const cols = ["#ff7a1a", "#2a7de1", "#e2342b", "#1fa35b", "#f3c316"]; for (let i = 0; i < 9; i++) { const st = add(new THREE.PlaneGeometry(0.16, 0.95), std({ side: THREE.DoubleSide, roughness: 0.3, map: tex(64, 256, (g, W, H) => { g.fillStyle = cols[i % 5]; g.fillRect(0, 0, W, H); for (let y = 6; y < H; y += 32) { g.fillStyle = "rgba(255,255,255,0.75)"; g.fillRect(6, y, W - 12, 20); } }) }), SX0 + 0.15 + i * 0.2, 1.65, SZ1 + 0.06, { cast: false }); st.rotation.y = 0; }
      const warm = new THREE.PointLight("#ffb060", 3.2, 4.5, 1.6); warm.position.set(3.8, 2.3, -0.7); G.add(warm); }
    // --- the table between them: steel-top canteen table, two plastic chairs, two cutting-chai glasses, a trolley bag and a steel trunk
    { const T = 0.8; box(-0.02, 1.02, T - 0.03, T, -0.75, 0.75, std({ color: "#d9dde2", metalness: 0.85, roughness: 0.28, envMapIntensity: 1.1 }), { r: 0.01 });
      box(0.0, 1.0, T - 0.07, T - 0.03, -0.72, 0.72, std({ color: "#7a7f86", metalness: 0.6, roughness: 0.4 }));
      for (const [x, z] of [[0.05, -0.68], [0.05, 0.68], [0.95, -0.68], [0.95, 0.68]]) cyl(x, (T - 0.07) / 2, z, 0.018, 0.018, T - 0.07, steel, 10);
      plasticChair(K, K.IOP.io[0], -1, "#c3262e"); plasticChair(K, K.IOP.hero[0], 1, "#1f5fb8");
      const glass = new THREE.MeshStandardMaterial({ color: "#f6fbff", roughness: 0.05, transparent: true, opacity: 0.32, envMap: K.env, envMapIntensity: 2, depthWrite: false });
      for (const [x, z] of [[0.28, -0.38], [0.78, 0.5]]) { cyl(x, T + 0.03, z, 0.028, 0.022, 0.05, std({ color: "#b8742e", roughness: 0.3 }), 18); cyl(x, T + 0.042, z, 0.032, 0.025, 0.085, glass, 20, { cast: false, ink: false }); }
      // newspaper
      const np = add(new THREE.PlaneGeometry(0.36, 0.26), std({ roughness: 0.9, map: tex(512, 370, (g, W, H) => { g.fillStyle = "#ece6d4"; g.fillRect(0, 0, W, H); g.fillStyle = "#222"; g.font = `900 46px Georgia,serif`; g.fillText("THE DAILY NEWS", 20, 56); g.fillRect(20, 70, W - 40, 4); for (let i = 0; i < 26; i++) g.fillRect(20 + (i % 2) * (W / 2), 96 + Math.floor(i / 2) * 20, W / 2 - 40, 6); }) }), 0.6, T + 0.004, -0.5, { cast: false }); np.rotation.x = -Math.PI / 2; np.rotation.z = 0.25;
      // trolley bag by the candidate, steel trunk by the IO side
      const bag = std({ color: "#20262e", roughness: 0.45 }); box(-1.75, -1.4, 0.06, 0.72, 0.55, 0.95, bag, { r: 0.04 }); box(-1.6, -1.55, 0.72, 1.05, 0.62, 0.66, steel); box(-1.6, -1.55, 0.72, 1.05, 0.84, 0.88, steel); box(-1.62, -1.53, 1.02, 1.06, 0.6, 0.9, black, { r: 0.01 }); for (const z of [0.6, 0.9]) cyl(-1.7, 0.04, z, 0.03, 0.03, 0.03, black, 10).rotation.x = Math.PI / 2;
      box(1.9, 2.6, 0.0, 0.42, 0.4, 0.85, std({ color: "#3f6f9a", metalness: 0.5, roughness: 0.35 }), { r: 0.015 }); box(1.88, 2.62, 0.42, 0.46, 0.38, 0.87, std({ color: "#3a6488", metalness: 0.5, roughness: 0.35 }), { r: 0.01 }); box(2.2, 2.3, 0.3, 0.38, 0.86, 0.88, brass); }
    // --- platform clutter far left: bench + a couple of waiting passengers as flat silhouettes
    { const bench = std({ color: "#5a6a72", metalness: 0.5, roughness: 0.4 }); box(-7.2, -5.2, 0.42, 0.46, -1.2, -0.75, bench); box(-7.2, -5.2, 0.46, 0.9, -1.24, -1.18, bench); for (const x of [-7.0, -5.4]) box(x - 0.03, x + 0.03, 0, 0.42, -1.2, -0.75, bench);
      const sil = (x, z, h, c, seed) => { const m = new THREE.MeshBasicMaterial({ transparent: true, map: tex(256, 512, (g, W, H) => { g.fillStyle = c; g.beginPath(); g.arc(W / 2, H * 0.12, W * 0.13, 0, 7); g.fill(); g.beginPath(); g.roundRect(W * 0.28, H * 0.22, W * 0.44, H * 0.42, 40); g.fill(); g.fillRect(W * 0.32, H * 0.6, W * 0.15, H * 0.4); g.fillRect(W * 0.53, H * 0.6, W * 0.15, H * 0.4); if (seed % 2) { g.fillRect(W * 0.7, H * 0.3, W * 0.14, H * 0.22); g.fillRect(W * 0.66, H * 0.5, W * 0.3, H * 0.16); } }) }), p = add(new THREE.PlaneGeometry(h / 2, h), m, x, h / 2, z, { cast: false, ink: false }); return p; };
      sil(-8.4, -1.3, 1.7, "#3a3346", 1); sil(-9.1, -0.4, 1.62, "#2e2a38", 2); sil(8.2, 1.2, 1.75, "#3a3346", 3); }
    // lights: cool tube fill from above, warm sodium spill on the platform
    { const a = new THREE.PointLight("#dff2ff", 5, 7, 1.6); a.position.set(-0.4, 3.5, -0.6); G.add(a); const b = new THREE.PointLight("#ffc890", 3, 9, 1.6); b.position.set(-3.5, 3.6, 2.4); G.add(b); const c = new THREE.PointLight("#9bb6ff", 2.5, 10, 1.4); c.position.set(0, 2.2, -3.8); G.add(c); }
    return { tickM };
  },

  // ======================= HOME: a middle-class Indian living-dining room in the evening (papa at the table, the son across) =======================
  home: (K) => {
    const { THREE, G, TX, LK, add, box, cyl, plane, tex, std, mats, placeBoard, NOINK, F, veneer, RoundedBoxGeometry } = K, { steel, black, brass, paper } = mats;
    const X0 = -3.4, X1 = 3.9, Z0 = -2.7, Z1 = 3.7, HH = 2.95;
    const plaster = tex(512, 512, (g, W, H) => { g.fillStyle = "#808080"; g.fillRect(0, 0, W, H); noise(g, W, H, 9000, 0.08, 3, 31); }, false, 3, 3);
    const wall = std({ color: LK.wall || "#e9c79c", roughness: 0.92, bumpMap: plaster, bumpScale: 0.4, envMapIntensity: 0.2 }), white = std({ color: "#f4efe6", roughness: 0.8 });
    // floor: glossy beige vitrified tiles
    { const t = tex(1024, 1024, (g, W, H) => { const R = rngF(8), n = 2, s = W / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const v = 186 + R() * 10; g.fillStyle = `rgb(${v},${v - 12},${v - 30})`; g.fillRect(i * s, j * s, s, s); for (let k = 0; k < 60; k++) { g.strokeStyle = `rgba(160,130,90,${0.05 + R() * 0.07})`; g.lineWidth = 2 + R() * 6; g.beginPath(); const x = i * s + R() * s, y = j * s + R() * s; g.moveTo(x, y); g.bezierCurveTo(x + R() * 200 - 100, y + R() * 100, x + R() * 200 - 100, y + R() * 100, x + R() * 300 - 150, y + R() * 200 - 100); g.stroke(); } } g.strokeStyle = "#9a8a72"; g.lineWidth = 4; for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * s, 0); g.lineTo(i * s, H); g.stroke(); g.beginPath(); g.moveTo(0, i * s); g.lineTo(W, i * s); g.stroke(); } }, true, 6, 6);
      const f = add(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0), std({ map: t, roughness: 0.22, envMapIntensity: 0.6 }), (X0 + X1) / 2, 0, (Z0 + Z1) / 2, { cast: false }); f.rotation.x = -Math.PI / 2; }
    box(X0, X1, HH, HH + 0.1, Z0 - 0.1, Z1, white);
    // walls with a window opening in the back wall
    const WX0 = -1.3, WX1 = 1.5, WY0 = 0.95, WY1 = 2.25;
    box(X0, WX0, 0, HH, Z0 - 0.2, Z0, wall); box(WX1, X1, 0, HH, Z0 - 0.2, Z0, wall); box(WX0, WX1, 0, WY0, Z0 - 0.2, Z0, wall); box(WX0, WX1, WY1, HH, Z0 - 0.2, Z0, wall);
    box(X0 - 0.15, X0, 0, HH, Z0 - 0.2, Z1, wall); box(X1, X1 + 0.15, 0, HH, Z0 - 0.2, Z1, wall);
    const skirt = std({ color: "#b89a72", roughness: 0.3 }); box(X0, X1, 0, 0.09, Z0, Z0 + 0.012, skirt); box(X0, X0 + 0.012, 0, 0.09, Z0, Z1, skirt); box(X1 - 0.012, X1, 0, 0.09, Z0, Z1, skirt);
    // outside: evening sky, the neighbours' building with lit windows, a water tank
    { const out = new THREE.Mesh(new THREE.PlaneGeometry(14, 8), new THREE.MeshBasicMaterial({ fog: false, map: tex(1400, 800, (g, W, H) => { const s = g.createLinearGradient(0, 0, 0, H); s.addColorStop(0, "#27407c"); s.addColorStop(0.55, "#8d6ba0"); s.addColorStop(1, "#f5a46a"); g.fillStyle = s; g.fillRect(0, 0, W, H); const R = rngF(4);
        for (const [x, w, h, c] of [[60, 300, 520, "#5b4a52"], [400, 260, 620, "#6a5258"], [700, 380, 470, "#4f4250"], [1120, 260, 560, "#604c55"]]) { g.fillStyle = c; g.fillRect(x, H - h, w, h); for (let yy = H - h + 30; yy < H - 20; yy += 70) for (let xx = x + 20; xx < x + w - 40; xx += 70) { g.fillStyle = R() > 0.45 ? (R() > 0.5 ? "#ffd58a" : "#f2f6ff") : "#3a3040"; g.fillRect(xx, yy, 40, 44); } g.fillStyle = "#2f2a30"; g.fillRect(x + w * 0.3, H - h - 60, 80, 60); }
        g.strokeStyle = "rgba(20,20,30,0.7)"; g.lineWidth = 3; for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(0, 200 + i * 18); g.quadraticCurveTo(W / 2, 260 + i * 18, W, 190 + i * 22); g.stroke(); } }) }));
      out.position.set(0.1, 1.7, Z0 - 3.2); out.layers.set(NOINK); G.add(out); }
    // window: aluminium sliding frame, MS grill, sill, sheer + printed curtains
    { const alu = std({ color: "#c7c9cc", metalness: 0.8, roughness: 0.35 }), grill = std({ color: "#2b2b2e", metalness: 0.4, roughness: 0.5 });
      box(WX0 - 0.06, WX1 + 0.06, WY0 - 0.08, WY0, Z0 - 0.06, Z0 + 0.1, std({ color: "#3d3a3a", roughness: 0.25 }));
      for (const x of [WX0, (WX0 + WX1) / 2, WX1]) box(x - 0.03, x + 0.03, WY0, WY1, Z0 - 0.14, Z0 - 0.1, alu); for (const y of [WY0, WY1]) box(WX0, WX1, y - 0.03, y + 0.03, Z0 - 0.14, Z0 - 0.1, alu);
      for (let x = WX0 + 0.12; x < WX1; x += 0.14) box(x - 0.008, x + 0.008, WY0, WY1, Z0 - 0.19, Z0 - 0.17, grill, { cast: false });
      for (const y of [WY0 + 0.4, WY0 + 0.85]) box(WX0, WX1, y - 0.01, y + 0.01, Z0 - 0.19, Z0 - 0.17, grill, { cast: false });
      const gl = new THREE.MeshStandardMaterial({ color: "#cfe0ea", roughness: 0.05, metalness: 0.2, transparent: true, opacity: 0.18, envMap: K.env, envMapIntensity: 1.5, depthWrite: false }); plane(WX1 - WX0, WY1 - WY0, gl, (WX0 + WX1) / 2, (WY0 + WY1) / 2, Z0 - 0.12, 0, { ink: false });
      const cur = std({ roughness: 0.85, side: THREE.DoubleSide, envMapIntensity: 0.2, map: tex(512, 512, (g, W, H) => { g.fillStyle = LK.curtain || "#c26a3c"; g.fillRect(0, 0, W, H); const R = rngF(12); for (let i = 0; i < 70; i++) { const x = R() * W, y = R() * H; g.fillStyle = "rgba(255,230,180,0.55)"; for (let k = 0; k < 5; k++) { g.beginPath(); g.ellipse(x + Math.cos(k * 1.26) * 14, y + Math.sin(k * 1.26) * 14, 10, 6, k * 1.26, 0, 7); g.fill(); } g.fillStyle = "#7a2a14"; g.beginPath(); g.arc(x, y, 6, 0, 7); g.fill(); } }, true, 1, 1) });
      for (const sd of [-1, 1]) { const g = new THREE.PlaneGeometry(0.75, WY1 - WY0 + 0.75, 60, 2), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, 0.05 * Math.sin(p.getX(i) * 26)); g.computeVertexNormals(); add(g, cur, sd < 0 ? WX0 - 0.25 : WX1 + 0.25, (WY0 + WY1) / 2 + 0.1, Z0 + 0.09, { cast: false }); }
      const rod = cyl((WX0 + WX1) / 2, WY1 + 0.5, Z0 + 0.1, 0.014, 0.014, WX1 - WX0 + 1.4, brass, 12); rod.rotation.z = Math.PI / 2; }
    // tube-light batten above the window, switchboard, wall clock, calendar
    { box(-0.5, 0.75, 2.58, 2.63, Z0, Z0 + 0.06, white); const t = cyl(0.125, 2.6, Z0 + 0.07, 0.016, 0.016, 1.18, new THREE.MeshBasicMaterial({ color: new THREE.Color("#f2fbff").multiplyScalar(2.4) }), 10, { cast: false }); t.rotation.z = Math.PI / 2;
      const sw = std({ roughness: 0.4, map: tex(400, 200, (g, W, H) => { g.fillStyle = "#f7f4ee"; g.fillRect(0, 0, W, H); for (let i = 0; i < 5; i++) { g.fillStyle = "#e2ddd3"; g.fillRect(24 + i * 62, 40, 46, 80); g.fillStyle = i % 2 ? "#c0392b" : "#555"; g.fillRect(36 + i * 62, 56 + (i % 2) * 30, 22, 18); } g.fillStyle = "#333"; g.beginPath(); g.arc(340, 80, 22, 0, 7); g.fill(); }) }); box(-2.4, -1.85, 1.22, 1.5, Z0, Z0 + 0.03, white, { r: 0.008 }); plane(0.53, 0.26, sw, -2.125, 1.36, Z0 + 0.032);
      const ck = new THREE.Group(); ck.position.set(2.35, 2.3, Z0 + 0.03); G.add(ck); add(new THREE.CylinderGeometry(0.22, 0.22, 0.05, 40), std({ color: "#7a3b1c", roughness: 0.4 }), 0, 0, 0, { par: ck }).rotation.x = Math.PI / 2;
      const face = add(new THREE.CircleGeometry(0.19, 40), std({ roughness: 0.5, map: tex(256, 256, (g, W) => { g.fillStyle = "#fbf6ea"; g.fillRect(0, 0, W, W); g.fillStyle = "#222"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `700 26px ${F}`; for (let i = 1; i <= 12; i++) { const a = (i / 12) * Math.PI * 2; g.fillText(String(i), W / 2 + Math.sin(a) * 100, W / 2 - Math.cos(a) * 100); } g.lineCap = "round"; g.lineWidth = 9; g.beginPath(); g.moveTo(W / 2, W / 2); g.lineTo(W / 2 + 40, W / 2 - 52); g.stroke(); g.lineWidth = 6; g.beginPath(); g.moveTo(W / 2, W / 2); g.lineTo(W / 2 - 4, W / 2 + 86); g.stroke(); }) }), 0, 0, 0.027, { par: ck, cast: false });
      const cal = std({ roughness: 0.8, map: tex(360, 560, (g, W, H) => { const s = g.createLinearGradient(0, 0, 0, 300); s.addColorStop(0, "#ff9a3c"); s.addColorStop(1, "#d23a52"); g.fillStyle = s; g.fillRect(0, 0, W, 300); g.fillStyle = "#ffe8a8"; g.beginPath(); g.arc(W / 2, 150, 90, 0, 7); g.fill(); g.fillStyle = "#fff"; g.fillRect(0, 300, W, H - 300); g.fillStyle = "#c0262d"; g.font = `900 40px ${F}`; g.textAlign = "center"; g.fillText(TX.calMonth || "DECEMBER", W / 2, 345); g.fillStyle = "#333"; g.font = `600 20px ${F}`; for (let i = 0; i < 31; i++) g.fillText(String(i + 1), 40 + (i % 7) * 46, 390 + Math.floor(i / 7) * 34); }) });
      plane(0.36, 0.56, cal, 2.4, 1.55, Z0 + 0.02); }
    // the son's wall (x-): cork board above a study table with books + lamp, a door
    { box(X0, X0 + 0.04, 1.0, 2.44, K.IOP.board[2] - 0.6, K.IOP.board[2] + 0.6, std({ color: "#6b4a2c", roughness: 0.5 }), { r: 0.012 }); }
    const tickM = placeBoard(X0 + 0.05);
    { const wd = std({ map: tex(512, 512, veneer("#9a6a3c", "#4a2a12", 33)), roughness: 0.5 }); box(X0, X0 + 0.55, 0.72, 0.76, -1.6, 0.3, wd, { r: 0.01 }); for (const z of [-1.55, 0.25]) box(X0 + 0.02, X0 + 0.52, 0, 0.72, z - 0.025, z + 0.025, wd);
      const C = ["#1d3f8a", "#c0392b", "#2c7a4b", "#e0a020", "#6a3d9a", "#333"]; for (let i = 0; i < 7; i++) box(X0 + 0.08, X0 + 0.34, 0.76, 0.79 + (i % 3) * 0.02, -1.4 + i * 0.0, -1.4 + 0.22, std({ color: C[i % 6], roughness: 0.6 })).position.y = 0.775 + i * 0.03;
      for (let i = 0; i < 9; i++) box(X0 + 0.06, X0 + 0.3, 0.76, 0.76 + 0.2 + (i % 3) * 0.03, -0.4 + i * 0.045, -0.4 + i * 0.045 + 0.04, std({ color: C[(i + 2) % 6], roughness: 0.6 }));
      cyl(X0 + 0.3, 0.77, -0.95, 0.07, 0.08, 0.02, black, 20); const arm = cyl(X0 + 0.3, 0.98, -0.95, 0.008, 0.008, 0.42, black, 8); arm.rotation.x = 0.2; const sh = add(new THREE.ConeGeometry(0.08, 0.12, 24, 1, true), std({ color: "#1f6f5a", roughness: 0.5, side: THREE.DoubleSide }), X0 + 0.32, 1.2, -0.88); sh.rotation.x = -0.6;
      const lp = new THREE.PointLight("#ffcf8a", 0.55, 1.6, 2); lp.position.set(X0 + 0.32, 1.1, -0.85); G.add(lp);
      // army poster
      plane(0.5, 0.7, std({ roughness: 0.6, map: tex(400, 560, (g, W, H) => { const s = g.createLinearGradient(0, 0, 0, H); s.addColorStop(0, "#3d5a2a"); s.addColorStop(1, "#1d2a14"); g.fillStyle = s; g.fillRect(0, 0, W, H); g.fillStyle = "#e8d8a0"; g.textAlign = "center"; g.font = `900 64px 'CapInter',${F}`; g.fillText("NDA", W / 2, 110); g.font = `700 30px 'CapMont',${F}`; g.fillText(TX.poster || "SERVICE BEFORE SELF", W / 2, 160); g.fillStyle = "#c9b070"; for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(W / 2 - 90 + i * 90, 420); g.lineTo(W / 2 - 60 + i * 90, 300); g.lineTo(W / 2 - 30 + i * 90, 420); g.fill(); } g.fillRect(40, 420, W - 80, 6); }) }), X0 + 0.02, 1.6, 1.0, Math.PI / 2);
      // door
      const a = 1.75, b = 2.65; box(X0, X0 + 0.06, 0, 2.15, a - 0.08, a, white); box(X0, X0 + 0.06, 0, 2.15, b, b + 0.08, white); box(X0, X0 + 0.06, 2.1, 2.2, a - 0.08, b + 0.08, white); box(X0, X0 + 0.035, 0, 2.1, a, b, std({ map: tex(512, 512, veneer("#7a4a26", "#3a1c0a", 44)), roughness: 0.45 })); }
    // papa's wall (x+): TV unit + glass showcase with trophies and family photos
    { const wd = std({ map: tex(512, 512, veneer("#6a3a1c", "#2a1206", 51)), roughness: 0.4, envMapIntensity: 0.5 }), Xs = X1 - 0.45;
      box(Xs, X1, 0, 0.55, -1.9, 1.3, wd, { r: 0.01 }); for (const z of [-1.1, -0.3, 0.5]) box(Xs - 0.005, Xs, 0.08, 0.5, z - 0.37, z + 0.37, std({ map: wd.map, roughness: 0.3 }));
      // TV
      box(X1 - 0.12, X1 - 0.06, 1.0, 1.72, -1.15, 0.15, black, { r: 0.01 }); const tv = std({ roughness: 0.25, map: tex(640, 360, (g, W, H) => { const s = g.createLinearGradient(0, 0, W, H); s.addColorStop(0, "#1a3a7a"); s.addColorStop(1, "#0a1630"); g.fillStyle = s; g.fillRect(0, 0, W, H); g.fillStyle = "#c0262d"; g.fillRect(0, H - 70, W, 46); g.fillStyle = "#fff"; g.font = `800 26px ${F}`; g.fillText(TX.tv || "BREAKING NEWS  •  NDA 1 RESULT DECLARED", 20, H - 38); g.fillStyle = "#f3c316"; g.fillRect(0, H - 24, W, 24); g.fillStyle = "#ddd"; g.beginPath(); g.arc(W * 0.3, 140, 54, 0, 7); g.fill(); g.fillRect(W * 0.3 - 80, 190, 160, 120); }), emissive: new THREE.Color(1, 1, 1), emissiveIntensity: 0.35 }); plane(1.26, 0.68, tv, X1 - 0.125, 1.36, -0.5, -Math.PI / 2, { ink: false });
      // showcase (glass shelves) on the right
      box(Xs, X1, 0.55, 2.2, 0.55, 1.3, wd); for (const y of [0.95, 1.35, 1.75]) box(Xs + 0.03, X1 - 0.02, y, y + 0.015, 0.58, 1.27, std({ color: "#dfeef2", roughness: 0.05, transparent: true, opacity: 0.5 }));
      for (const [y, z, c, h] of [[0.97, 0.75, "#e0a63c", 0.22], [0.97, 1.05, "#c0c4ca", 0.18], [1.37, 0.85, "#e0a63c", 0.28], [1.77, 0.75, "#c0c4ca", 0.2], [1.77, 1.1, "#e0a63c", 0.16]]) { cyl(Xs + 0.22, y + 0.03, z, 0.05, 0.06, 0.04, black, 14); cyl(Xs + 0.22, y + 0.05 + h / 2, z, 0.03, 0.015, h, std({ color: c, metalness: 0.9, roughness: 0.25 }), 14); add(new THREE.SphereGeometry(0.045, 16, 12), std({ color: c, metalness: 0.9, roughness: 0.25 }), Xs + 0.22, y + 0.06 + h, z); }
      // framed family photo + a garland-free plain frame
      const ph = (z, y, w, h, seed) => { box(X1 - 0.03, X1, y - h / 2 - 0.03, y + h / 2 + 0.03, z - w / 2 - 0.03, z + w / 2 + 0.03, std({ color: "#c49a42", metalness: 0.6, roughness: 0.35 })); plane(w, h, std({ roughness: 0.4, map: tex(400, 300, (g, W, H) => { const s = g.createLinearGradient(0, 0, 0, H); s.addColorStop(0, "#9ec4d8"); s.addColorStop(1, "#d8c8a0"); g.fillStyle = s; g.fillRect(0, 0, W, H); const R = rngF(seed); for (let i = 0; i < 4; i++) { const x = 70 + i * 85, c = ["#c0392b", "#1d3f8a", "#e0a020", "#2c7a4b"][i]; g.fillStyle = c; g.beginPath(); g.roundRect(x - 30, 150 + (i % 2) * 20, 60, 160, 20); g.fill(); g.fillStyle = "#e8b88a"; g.beginPath(); g.arc(x, 125 + (i % 2) * 20, 26, 0, 7); g.fill(); g.fillStyle = "#2a1a12"; g.beginPath(); g.arc(x, 115 + (i % 2) * 20, 26, Math.PI, 0); g.fill(); } }) }), X1 - 0.035, y, z, -Math.PI / 2); };
      ph(-0.5, 2.25, 0.7, 0.5, 3); ph(-2.1, 1.6, 0.36, 0.28, 9);
      // money plant on the unit
      cyl(Xs + 0.2, 0.66, -1.7, 0.1, 0.08, 0.22, std({ color: "#d8d2c4", roughness: 0.3 }), 20); const lf = std({ color: "#3d8a3a", roughness: 0.5, side: THREE.DoubleSide }); const R = rngF(7); for (let i = 0; i < 22; i++) { const l = add(new THREE.CircleGeometry(0.05, 10), lf, Xs + 0.2 + (R() - 0.5) * 0.3, 0.8 - R() * 0.4, -1.7 + (R() - 0.5) * 0.5, { cast: false }); l.rotation.set(R() * 3, R() * 3, 0); } }
    // ceiling fan
    const fan = new THREE.Group(); fan.position.set(0.2, HH - 0.38, 0.0); G.add(fan); { const fm = std({ color: "#e9e4da", roughness: 0.4 }); cyl(0.2, HH - 0.2, 0, 0.012, 0.012, 0.36, fm, 8); add(new THREE.CylinderGeometry(0.1, 0.12, 0.09, 24), fm, 0, 0, 0, { par: fan }); for (let i = 0; i < 3; i++) { const p = new THREE.Group(); p.rotation.y = (i * Math.PI * 2) / 3; fan.add(p); add(new THREE.BoxGeometry(0.62, 0.008, 0.11), fm, 0.42, -0.01, 0, { par: p }); } }
    // dining table with a checked plastic cloth, steel jug + glasses, a covered roti box, a bowl
    { const T = 0.8, wd = std({ map: tex(512, 512, veneer("#7a4422", "#331405", 71)), roughness: 0.45 });
      const cl = std({ roughness: 0.35, envMapIntensity: 0.6, map: tex(512, 512, (g, W, H) => { g.fillStyle = "#f6f1e6"; g.fillRect(0, 0, W, H); g.fillStyle = "rgba(200,40,50,0.55)"; for (let i = 0; i < 8; i++) { g.fillRect(i * 64, 0, 32, H); g.fillRect(0, i * 64, W, 32); } }, true, 3, 3) });
      box(-0.05, 1.05, T - 0.035, T, -0.85, 0.85, cl, { r: 0.006 }); box(-0.02, 1.02, T - 0.09, T - 0.035, -0.82, 0.82, wd);
      for (const [x, z] of [[0.04, -0.78], [0.04, 0.78], [0.96, -0.78], [0.96, 0.78]]) box(x - 0.03, x + 0.03, 0, T - 0.09, z - 0.03, z + 0.03, wd);
      const ss = std({ color: "#e4e8ee", metalness: 0.75, roughness: 0.22, envMapIntensity: 1.6 });
      add(new THREE.LatheGeometry([[0, 0], [0.07, 0], [0.075, 0.12], [0.06, 0.2], [0.045, 0.24], [0.05, 0.26], [0, 0.26]].map(([x, y]) => new THREE.Vector2(x, y)), 28), ss, 0.5, T, -0.55);
      for (const [x, z] of [[0.3, -0.35], [0.82, 0.55]]) cyl(x, T + 0.055, z, 0.036, 0.03, 0.11, ss, 24);
      add(new THREE.CylinderGeometry(0.13, 0.12, 0.09, 32), ss, 0.55, T + 0.045, 0.72); add(new THREE.SphereGeometry(0.13, 28, 12, 0, Math.PI * 2, 0, Math.PI / 2), ss, 0.55, T + 0.09, 0.72).scale.y = 0.35;
      // wooden dining chairs with cushions
      for (const [x, d] of [[K.IOP.io[0], -1], [K.IOP.hero[0], 1]]) { const C = new THREE.Group(); C.position.set(x, 0, 0); C.rotation.y = d > 0 ? 0 : Math.PI; G.add(C); const b = (w, h, dd, px, py, pz, m, rz = 0) => { const o = add(new RoundedBoxGeometry(w, h, dd, 3, 0.01), m, px, py, pz, { par: C }); o.rotation.z = rz; };
        b(0.46, 0.04, 0.46, 0, 0.4, 0, wd); b(0.42, 0.05, 0.42, 0, 0.44, 0, std({ color: "#8a2a3a", roughness: 0.85 })); for (const [lx, lz] of [[-0.2, -0.2], [-0.2, 0.2], [0.2, -0.2], [0.2, 0.2]]) b(0.04, 0.4, 0.04, lx, 0.2, lz, wd);
        for (const s of [-1, 1]) b(0.04, 0.6, 0.04, -0.21, 0.7, s * 0.2, wd, 0.06); b(0.03, 0.1, 0.42, -0.225, 0.96, 0, wd, 0.06); b(0.03, 0.08, 0.42, -0.215, 0.72, 0, wd, 0.06); } }
    // lights: the tube light (cool), the lamp, a warm bounce from the kitchen side
    { const a = new THREE.PointLight("#e8f6ff", 6, 7, 1.5); a.position.set(0.1, 2.45, -2.2); G.add(a); const b = new THREE.PointLight("#ffd2a0", 3, 8, 1.6); b.position.set(2.2, 2.5, 2.4); G.add(b); }
    return { tickM, fan };
  },

  // ======================= CONF: Day 5 board conference: the President at the long table with the board around him, the candidate alone in front =======================
  conf: (K) => {
    const { THREE, G, H, TX, LK, add, box, cyl, plane, tex, std, mats, placeBoard, NOINK, F, SF, veneer, RoundedBoxGeometry, makeActor2D, env } = K, { steel, black, brass, walnut, walnutD, leather, tufted, cream } = mats;
    const X0 = -3.4, X1 = 3.9, Z0 = -2.7, Z1 = 3.7, HH = 3.4;
    const wall = std({ color: LK.wall || "#e8dcc2", roughness: 0.9, envMapIntensity: 0.2 });
    // floor: dark parquet + a maroon runner under the candidate's chair
    { const t = tex(1024, 1024, (g, W, H2) => { const R = rngF(17); for (let y = 0; y < H2; y += 64) for (let x = (y / 64) % 2 ? -128 : 0; x < W; x += 256) { const v = R(); g.fillStyle = `rgb(${92 + v * 30},${50 + v * 18},${28 + v * 10})`; g.fillRect(x, y, 254, 62); } noise(g, W, H2, 20000, 0.05, 2, 3); }, true, 4, 4);
      const f = add(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0), std({ map: t, roughness: 0.3, envMapIntensity: 0.6 }), (X0 + X1) / 2, 0, (Z0 + Z1) / 2, { cast: false }); f.rotation.x = -Math.PI / 2;
      const r = add(new THREE.PlaneGeometry(2.6, 1.5), std({ roughness: 0.95, map: tex(512, 300, (g, W, H2) => { g.fillStyle = "#7a1a26"; g.fillRect(0, 0, W, H2); g.strokeStyle = "#d9a74a"; g.lineWidth = 8; g.strokeRect(16, 16, W - 32, H2 - 32); g.lineWidth = 3; g.strokeRect(34, 34, W - 68, H2 - 68); }) }), -1.0, 0.006, 0.1, { cast: false }); r.rotation.x = -Math.PI / 2; }
    box(X0, X1, HH, HH + 0.1, Z0 - 0.1, Z1, std({ color: "#f2ede2", roughness: 0.95 }));
    box(X0, X1, 0, HH, Z0 - 0.2, Z0, wall); box(X0 - 0.15, X0, 0, HH, Z0 - 0.2, Z1, wall); box(X1, X1 + 0.15, 0, HH, Z0 - 0.2, Z1, wall);
    // walnut wainscot all round, panelled back wall
    const wa = (x0, x1, z0, z1) => { box(x0, x1, 0, 1.05, z0, z1, walnut); box(x0, x1, 1.02, 1.08, z0 - (z1 - z0 > 0.5 ? 0 : 0.02), z1 + (z1 - z0 > 0.5 ? 0 : 0.02), walnutD); };
    wa(X0, X1, Z0, Z0 + 0.03); wa(X0, X0 + 0.03, Z0, Z1); wa(X1 - 0.03, X1, Z0, Z1);
    // back wall: big crest between the three service flags, "BOARD CONFERENCE" in brass letters
    { box(-1.9, 2.4, 1.15, 3.2, Z0, Z0 + 0.04, std({ map: tex(512, 512, veneer("#6a2c12", "#2a0c04", 81)), roughness: 0.45, envMapIntensity: 0.6 }), { r: 0.01 });
      const cr = tex(1024, 1024, (g, W) => { const c = W / 2; const m = g.createRadialGradient(c - 120, c - 160, 40, c, c, 500); m.addColorStop(0, "#f1cf7c"); m.addColorStop(0.5, "#c1913d"); m.addColorStop(1, "#7d5719"); g.fillStyle = m; g.beginPath(); g.arc(c, c, 500, 0, 7); g.fill(); g.fillStyle = "#1b2a4a"; g.beginPath(); g.arc(c, c, 430, 0, 7); g.fill(); g.fillStyle = "#e9c879"; g.font = `900 64px ${SF}`; g.textAlign = "center"; g.textBaseline = "middle"; const t = (TX.crest || "SERVICES SELECTION BOARD") + " ★ "; for (let i = 0; i < t.length; i++) { g.save(); g.translate(c, c); g.rotate((i / t.length) * Math.PI * 2 - Math.PI * 0.86); g.fillText(t[i], 0, -370); g.restore(); } g.strokeStyle = "#e9c879"; g.lineCap = "round"; for (const s2 of [-1, 1]) { g.save(); g.translate(c, c + 10); g.rotate(s2 * 0.72); g.lineWidth = 26; g.beginPath(); g.moveTo(0, 200); g.lineTo(0, -230); g.stroke(); g.restore(); } g.fillStyle = "#e9c879"; g.beginPath(); g.arc(c, c, 70, 0, 7); g.fill(); });
      const d = cyl(0.25, 2.3, Z0 + 0.06, 0.55, 0.55, 0.04, [brass, std({ map: cr, metalness: 0.5, roughness: 0.35 }), brass], 64); d.rotation.x = Math.PI / 2; d.rotation.y = Math.PI;
      const ltr = std({ roughness: 0.4, transparent: true, map: tex(1024, 128, (g, W, H2) => { g.fillStyle = "#e8b65a"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `700 84px ${SF}`; g.fillText(TX.confTitle || "BOARD CONFERENCE", W / 2, H2 / 2); }), metalness: 0.7, envMapIntensity: 1 }); plane(2.6, 0.32, ltr, 0.25, 1.45, Z0 + 0.05);
      const flag = (x, cols) => { cyl(x, 0.04, Z0 + 0.5, 0.13, 0.15, 0.06, walnutD); cyl(x, 1.25, Z0 + 0.5, 0.013, 0.013, 2.45, brass, 14); add(new THREE.ConeGeometry(0.028, 0.08, 14), brass, x, 2.52, Z0 + 0.5);
        const t2 = tex(300, 450, (g, W, H2) => { cols.forEach((c, i) => { g.fillStyle = c; g.fillRect(0, (i * H2) / cols.length, W, H2 / cols.length + 1); }); }); const g2 = new THREE.PlaneGeometry(0.5, 1.15, 30, 20), pp = g2.attributes.position; for (let i = 0; i < pp.count; i++) { const u = pp.getX(i) + 0.25, v = pp.getY(i); pp.setZ(i, 0.06 * Math.sin(u * 22) * (0.4 + u)); pp.setX(i, pp.getX(i) * (1 - 0.35 * (0.57 - v) / 1.15)); } g2.computeVertexNormals(); add(g2, std({ map: t2, roughness: 0.7, side: THREE.DoubleSide }), x + 0.27, 1.85, Z0 + 0.5, { cast: false }); };
      flag(-2.6, ["#f08a24", "#f7f4ec", "#1d7a34"]); flag(2.9, ["#a81f2b", "#17264f", "#5f9fd0"]); flag(3.4, ["#f7f4ec", "#1b2f6a", "#f7f4ec"]); }
    // tall windows with maroon drapes on the president's wall (x+)
    { for (const z of [-1.6, 1.4]) { box(X1 - 0.05, X1, 1.1, 3.0, z - 0.55, z + 0.55, new THREE.MeshBasicMaterial({ color: new THREE.Color("#dfeeff").multiplyScalar(1.15) })); for (const s2 of [-1, 1]) { const g2 = new THREE.PlaneGeometry(0.5, 2.6, 40, 2), pp = g2.attributes.position; for (let i = 0; i < pp.count; i++) pp.setZ(i, 0.06 * Math.sin(pp.getX(i) * 30)); g2.computeVertexNormals(); const c = add(g2, std({ color: LK.curtain || "#7a1a26", roughness: 0.75, side: THREE.DoubleSide }), X1 - 0.12, 1.85, z + s2 * 0.62, { cast: false }); c.rotation.y = -Math.PI / 2; } } }
    // the candidate's wall (x-): the board + a door
    box(X0, X0 + 0.05, 0.95, 2.49, K.IOP.board[2] - 0.56, K.IOP.board[2] + 0.56, walnutD, { r: 0.014 });
    const tickM = placeBoard(X0 + 0.055);
    { const a = 1.4, b = 2.42; box(X0, X0 + 0.06, 0, 2.3, a - 0.1, a, walnutD); box(X0, X0 + 0.06, 0, 2.3, b, b + 0.1, walnutD); box(X0, X0 + 0.06, 2.24, 2.34, a - 0.1, b + 0.1, walnutD); box(X0, X0 + 0.035, 0, 2.24, a, b, walnut); }
    // the long table with green baize down to the floor, nameplates, glasses, files
    const T = 0.8, TZ0 = -2.45, TZ1 = 1.05;
    { const baize = std({ color: "#1d5a3a", roughness: 0.95, envMapIntensity: 0.1 }); box(-0.02, 1.02, T - 0.03, T, TZ0, TZ1, mats.walnutH, { r: 0.01 }); box(-0.04, -0.02, 0.06, T - 0.01, TZ0, TZ1, baize); box(-0.02, 1.0, 0.06, T - 0.03, TZ0, TZ0 + 0.02, baize); box(-0.02, 1.0, 0.06, T - 0.03, TZ1 - 0.02, TZ1, baize);
      const glass = new THREE.MeshStandardMaterial({ color: "#eef8fb", roughness: 0.04, transparent: true, opacity: 0.3, envMap: env, envMapIntensity: 2, depthWrite: false });
      const seats = [[-1.85, TX.n3 || "PSYCHOLOGIST"], [-0.95, TX.n2 || "DY PRESIDENT"], [0, TX.n1 || "PRESIDENT"]];
      for (const [z, n] of seats) { const pl = std({ roughness: 0.35, metalness: 0.3, map: tex(600, 110, (g, W, H2) => { g.fillStyle = "#1c1a18"; g.fillRect(0, 0, W, H2); g.fillStyle = "#e8c46a"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `700 54px ${SF}`; let px = 54; while (g.measureText(n).width > W - 30 && px > 20) { px -= 3; g.font = `700 ${px}px ${SF}`; } g.fillText(n, W / 2, H2 / 2 + 2); }) });
        const np = new THREE.Group(); np.position.set(0.09, T, z + (z === 0 ? -0.25 : 0)); G.add(np); add(new THREE.BoxGeometry(0.03, 0.07, 0.36), walnutD, 0, 0.035, 0, { par: np }); const pm = add(new THREE.PlaneGeometry(0.34, 0.062), pl, -0.016, 0.036, 0, { par: np, cast: false }); pm.rotation.y = -Math.PI / 2;
        if (z) { cyl(0.32, T + 0.06, z + 0.3, 0.034, 0.029, 0.12, glass, 24, { ink: false, cast: false }); box(0.45, 0.8, T, T + 0.02, z - 0.16, z + 0.16, std({ color: ["#a8672c", "#1d3f8a", "#7a1c22"][Math.abs(Math.round(z * 3)) % 3], roughness: 0.8 })); } }
      // high-back chairs for the board
      for (const z of [-1.85, -0.95, 0]) { const C = new THREE.Group(); C.position.set(K.IOP.io[0], 0, z); G.add(C); const b = (w, h, d, x, y, zz, m, r = 0.03, rx = 0) => { const o = add(new RoundedBoxGeometry(w, h, d, 4, r), m, x, y, zz, { par: C }); o.rotation.z = rx; };
        b(0.56, 0.12, 0.56, 0.02, 0.42, 0, leather, 0.04); b(0.12, 1.0, 0.58, 0.31, 0.98, 0, tufted, 0.05, -0.08); for (const s2 of [-1, 1]) b(0.38, 0.06, 0.07, 0.02, 0.66, s2 * 0.31, leather, 0.025); cyl(K.IOP.io[0] + 0.02, 0.2, z, 0.03, 0.03, 0.36, steel); }
      // candidate's lone chair
      { const C = new THREE.Group(); C.position.set(K.IOP.hero[0], 0, 0); G.add(C); const b = (w, h, d, x, y, z, m, r = 0.02, rz = 0) => { const o = add(new RoundedBoxGeometry(w, h, d, 3, r), m, x, y, z, { par: C }); o.rotation.z = rz; }; const wd = walnutD;
        b(0.48, 0.05, 0.48, 0, 0.41, 0, wd); b(0.44, 0.04, 0.44, 0, 0.445, 0, std({ color: "#7a1a26", roughness: 0.85 })); for (const [lx, lz] of [[-0.21, -0.21], [-0.21, 0.21], [0.21, -0.21], [0.21, 0.21]]) b(0.045, 0.41, 0.045, lx, 0.2, lz, wd); b(0.05, 0.55, 0.46, -0.23, 0.72, 0, wd, 0.02, 0.06); } }
    // the rest of the board, seated: 2D cast posed from the IO's own frame, looking at the candidate
    const crew = [[-0.95, { seed: 83, top: "uniform", body: "#5d6b3c", bodyD: "#3a4524", badge: "DY PRES", cuff: "#5d6b3c", hairStyle: "side", hair: "#8d8a8c", hairD: "#5f5c62", moustache: "#4a4448", wide: 1.1 }, 21],
      [-1.85, { seed: 53, suit: true, body: "#7a2348", bodyD: "#4c1029", lapel: "#5e1735", tie: "#e0b04a", tieD: "#a87a24", hairStyle: "bun", hair: "#5a4a50", hairD: "#35282e", glasses: "#2a2226", lashes: true, wide: 1.02 }, 30]].map(([z, S, yaw], i) => {
      const a = makeActor2D(THREE, { hair: "#2a1d1a", hairD: "#150d0b", brow: "#1f1512", shirt: "#f6f2ea", cuff: "#f7f3f6", tie: "#c5283a", tieD: "#8f1626", shoe: "#2a1c16", pants: "#1b2440", wide: 1, res: 1500, ...S }, env, H); a.root.position.set(K.IOP.io[0], 0, z); a.root.rotation.y = -Math.PI / 2; G.add(a.root); for (const d of a.decals) d.layers.set(NOINK); return { a, yaw, i }; });
    const update = (w, cam) => { if (!w.io) return; for (const { a, yaw, i } of crew) { const t = w.t + i * 3.1, bl = (t * 30) % (97 + i * 13) < 5 ? 1 : 0; a.pose({ ...w.io, open: 0, wide: 0, hy: yaw + 2 * Math.sin(t * 0.7), hp: -3 + Math.sin(t * 0.5), hr: Math.sin(t * 0.4), gx: -yaw * 0.5, gy: 0, blink: bl, mo: 0, sm: 0 }, cam); } };
    // light: chandelier glow + cool window fill
    { const c = new THREE.Group(); c.position.set(0.3, HH - 0.6, 0.2); G.add(c); cyl(0, 0.3, 0, 0.01, 0.01, 0.6, brass, 8, { par: c }); for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; add(new THREE.SphereGeometry(0.05, 12, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color("#fff0d0").multiplyScalar(2) }), Math.cos(a) * 0.4, 0, Math.sin(a) * 0.4, { par: c, cast: false }); } add(new THREE.TorusGeometry(0.4, 0.012, 8, 48), brass, 0, -0.03, 0, { par: c }).rotation.x = Math.PI / 2;
      const p = new THREE.PointLight("#ffe2b0", 4, 8, 1.5); p.position.set(0.3, HH - 0.8, 0.2); G.add(p); const q = new THREE.PointLight("#cfe2ff", 3, 6, 1.5); q.position.set(3.2, 2.2, 0); G.add(q); }
    return { tickM, update };
  },
};
