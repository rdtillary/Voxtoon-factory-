// VOXTOON SSB WORLD (reusable: voxtoon-library/environments/sets_ssb.js). One connected world, ground y = 0, so a drone
// camera can fly through all of it without a cut:
//   STATION   x -72..-46 : platform (top y 0), track + blue coaches at x -63.5, canopy, yellow station board, 2:00 clock
//   WALL/GATE x -42      : compound wall with the "SERVICES SELECTION BOARD" arch over the gate (z 0)
//   HALL      x -32..0, z -11..11, walls 6.5 m; west wall has a big open window (z -3..3, y 1.4..5.2) to fly through
//     desks (OIR / PPDT writing) x -28..-19 ; PPDT screen on a stand at x -16 facing -x (picture + 4:00 timer)
//     GD circle centre GD = [-8, 0] r 2.1 (8 chairs) ; assessor desk at [-8, -5.2] ; blackboard on the north wall (z -10.9)
//     big LED end screen on the east wall (x -0.15) facing -x
// world flags read by update(w, f): w.camPos, w.ticket {stamp 0..1}, w.timer seconds, w.stamps [{at:[x,y,z], kind:"out"|"in", k}],
//   w.board 0..2 (lines shown), w.endk 0..1 (end screen text), w.clock (hour float), w.train (x offset of the coaches)
export const GD = [-8, 0], GDR = 2.1;
export const GD_SEATS = Array.from({ length: 8 }, (_, i) => { const a = Math.PI / 2 + (i / 8) * Math.PI * 2; return [GD[0] + Math.cos(a) * GDR, GD[1] + Math.sin(a) * GDR]; });
export const DESKS = (() => { const o = []; for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) o.push([-27.5 + r * 3.2, -5.4 + c * 3.6]); return o; })();
export const SCREEN = { x: -16, z: 0, y0: 1.5, w: 4.6, h: 3.2 };
export const ENDSCR = { x: -0.15, z: 0, y0: 1.15, w: 2.5, h: 4.0 };
export const ASSESSOR_AT = [-8, -5.6];
export const BOARD = { x: -8, z: -10.85, y0: 1.0, w: 3.8, h: 3.0 };
// IO ROOM annexe (x 0.3..10.3, z 1.5..11, door in the hall's east wall at z 7..9): IO behind the desk, candidate (hero) facing him
export const IODOOR = [7, 9];
export const IO_AT = [7.5, 6.0], HERO_AT = [4.55, 6.0], IODESK = { x0: 5.5, x1: 6.7, z0: 4.9, z1: 7.1, y: 0.8 }, PIQ_AT = [6.0, 0.815, 5.55];
// GTO GROUND (outdoors south of the hall, x -38..-12, z 14..36): PGT structures, red out-of-bounds, snake, individual obstacles
export const GTO_C = [-25, 22], GTO_OFF = [-19.5, 19.2];
export const GTO_SPOTS = Array.from({ length: 8 }, (_, i) => [-27.6 + (i % 4) * 1.15 + (i >= 4 ? 0.55 : 0), 18.2 - (i >= 4 ? 1.1 : 0)]);
export const OBST = [[-33, 31.5, "1"], [-28.8, 31.5, "2"], [-24.6, 31.5, "3"], [-20.4, 31.5, "4"], [-16.2, 31.5, "5"]];
// CONFERENCE ROOM (Day 5) annexe: x 0.3..10.3, z -11..-1.5, door in the hall's east wall at z -9..-7; the board behind a long table, candidate alone
export const CONFDOOR = [-9, -7];
export const BOARD_SEATS = { psych: [7.8, -8.65], io: [7.8, -7.45], pres: [7.8, -6.25], gto: [7.8, -5.05], techo: [7.8, -3.85] }, CONF_HERO = [3.9, -6.25];
// HOME (north of the hall, open-front living room x -30..-18, z -26..-16)
export const HOME_MOM = [-25.6, -23.4], HOME_DAD = [-21.8, -22.6], HOME_HERO = [-23.6, -19.6];
// LECTURETTE stage in the hall (south-east corner), podium + topic stand
export const PODIUM = [-9.6, 9.0], STAGE_Y = 0.35;
export const TICKET_AT = [-55.85, 1.12, 1.45]; // hero traveller holds it at chest (hero stands at [-56.2, 1.4])

import { TEXTS, PLAN as SPLAN } from "./plan.js";
// texts a reel can change (reel.yaml "texts:"); defaults = the PPDT reel
const TX = { stationHi: "एस.एस.बी. जंक्शन", station: "SSB JUNCTION", gate1: "SERVICES", gate2: "SELECTION BOARD", notice1: "SCREENING", notice2: "DAY 1", notice3: "OIR  ·  PPDT",
  screenLabel: "PPDT", stampOut: "SCREENED OUT", stampIn: "SCREENED IN", ticketFrom: "SSB", ticketTo: "GHAR", ticketDay: "DAY 1  ·  TIME", ticketTime: "2:00 PM", ticketStamp: "SCREENED OUT",
  board: ["Sabse zyada|kaun bola", "Group ko saath|kaun laaya"], ioPlate: "INTERVIEWING OFFICER", piqTitle: "PIQ FORM", piqName: "CHEST NO. 14",
  piq: ["Hobbies: Reading", "Sports: Cricket", "NCC: C certificate", "Attempts: 2", "Strength: Leadership"], ioClock: 11, gtoSign: "GTO GROUND", gtoSub: "GROUP TESTING", confSign: "CONFERENCE", confSub: "DAY 5  ·  BOARD", homeCal: "SSB  ·  14 MARCH", homeLetter: "CALL UP LETTER", lectTopic: "LECTURETTE", lectCards: ["Social media", "Agniveer", "My hero", "Climate"], lectTime: "3:00", endTop: "COMMENT", endWord: "PRO", endLines: ["PPDT • TAT • WAT", "SRT • AI Interview", "sab ek jagah"], endBottom: "link DM mein", ...(TEXTS || {}) };
const fitFont = (g, t, maxW, px, font) => { let s = px; g.font = `900 ${s}px ${font}`; while (s > 30 && g.measureText(t).width > maxW) { s -= 6; g.font = `900 ${s}px ${font}`; } return s; };
export const buildSets = (H) => {
  const { THREE, P, scene, world, addW, box, cyl, gbox, MAT, toon, triToon, ctex, T_, signTex, rnd, NOINK, glowMat } = H;
  const U = {};
  window.__assets = window.__assets || [];
  const noInk = (m, parent = scene) => { m.layers.set(NOINK); parent.add(m); return m; };
  const F = "'Arial Black', 'Avenir Next', Arial, sans-serif", HF = "'Nirmala UI', 'Kohinoor Devanagari', Arial, sans-serif";
  const canvasPlane = (cw, ch, w, h, x, y, z, ry, tr = false) => {
    const c = document.createElement("canvas"); c.width = cw; c.height = ch; const tex = ctex(c, false);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, transparent: tr, depthWrite: !tr }));
    m.position.set(x, y, z); m.rotation.y = ry; noInk(m); m.userData = { c, g: c.getContext("2d"), tex, key: null }; return m; };
  const redraw = (m, key, fn) => { if (m.userData.key === key) return; m.userData.key = key; const { c, g } = m.userData; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); fn(g, c.width, c.height); m.userData.tex.needsUpdate = true; };
  const tint = (fn, seed, col, sc, gk = 0.5) => triToon(ctex(P.grime(fn(seed, 512, col), seed + 1, gk)), sc);
  const gm = (hex, k) => (glowMat ? glowMat(hex, k) : new THREE.MeshBasicMaterial({ color: hex }));
  const dark = toon({ color: 0x2a2a32 }), white = toon({ color: 0xf2f0ea }), steel = toon({ color: 0x8a929c });
  const wood = tint(P.woodTex, 901, "#8a5a34", 1.3, 0.3), wood2 = tint(P.woodTex, 902, "#5a3a22", 1.2, 0.3);
  const plaster = tint(P.plasterTex || P.slabTex, 903, "#e6dcc4", 3, 0.35), plasterOut = tint(P.plasterTex || P.slabTex, 904, "#e8c8a0", 3, 0.45);
  const tileF = tint(P.grimeTileTex || P.slabTex, 905, "#d8d2c4", 2.0, 0.25), concrete = tint(P.slabTex, 906, "#bdb6a8", 2.5, 0.5);
  const redBrick = tint(P.brickTex, 907, "#a8584a", 1.4, 0.4), olive = toon({ color: 0x5f6b3a });

  // ground: grass campus + asphalt road + gravel by the track
  { const g = new THREE.PlaneGeometry(900, 900); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, MAT.grass); m.position.y = -0.02; addW(m, false, true); }
  box(-90, -40, -0.02, 0.005, -60, 60, triToon(T_(P.asphaltTex, 32, 1024, "#6a6458"), 6), false);

  // ================= STATION =================
  { // platform
    box(-61, -46, 0, 0.02, -26, 26, concrete, false); box(-61.2, -60.9, -0.6, 0.03, -26, 26, toon({ color: 0xe8d23a }), false); // yellow edge line
    box(-66, -61, -0.6, -0.55, -60, 60, triToon(T_(P.asphaltTex, 41, 512, "#7a6a5a"), 2), false); // ballast pit
    box(-66, -61, -0.62, -0.02, -60, 60, toon({ color: 0x6a5e52 }), false);
    for (const x of [-64.3, -62.7]) { const r = box(x - 0.05, x + 0.05, -0.5, -0.38, -60, 60, steel, false); }
    for (let z = -58; z < 58; z += 0.9) box(-64.9, -62.1, -0.55, -0.48, z, z + 0.3, wood2, false);
    // canopy: columns + corrugated roof
    for (let z = -22; z <= 22; z += 5.5) { cyl(-55, 2.2, z, 0.14, 0.16, 4.4, toon({ color: 0x3a6a8a }), 10); }
    box(-59.5, -50.5, 4.35, 4.55, -24, 24, MAT.corrugated || dark); box(-59.7, -59.5, 4.0, 4.55, -24, 24, toon({ color: 0xc8402f }));
    // benches + trunks
    for (const z of [-15, -9, 9, 15]) { box(-52.6, -51.2, 0.42, 0.48, z - 0.9, z + 0.9, wood); for (const dz of [-0.7, 0.7]) box(-52.4, -51.4, 0, 0.42, z + dz - 0.05, z + dz + 0.05, dark); box(-51.25, -51.15, 0.48, 1.0, z - 0.9, z + 0.9, wood); }
    // yellow station board (Indian railway style): real 3D sign, steel frame + two pipe posts, painted face in the ink pass
    { const BX = -50.8, BY = 3.0, BZ = -4.5, BW = 4.2, BH = 1.48;
      const frameM = toon({ color: 0x1c1d22 }), postM = toon({ color: 0x22242a });
      box(BX - 0.07, BX + 0.03, BY - BH / 2 - 0.07, BY + BH / 2 + 0.07, BZ - BW / 2 - 0.07, BZ + BW / 2 + 0.07, frameM);
      for (const z of [BZ - BW / 2 + 0.45, BZ + BW / 2 - 0.45]) { cyl(BX - 0.13, (BY + BH / 2 + 0.05) / 2, z, 0.055, 0.06, BY + BH / 2 + 0.05, postM, 14); cyl(BX - 0.13, BY + BH / 2 + 0.07, z, 0.075, 0.075, 0.04, postM, 14); }
      const faceC = document.createElement("canvas"); faceC.width = 2048; faceC.height = 722; const fg = faceC.getContext("2d");
      { const g = fg, w = 2048, h = 722; let sd = 11; const R = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
        const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#f7d23a"); gr.addColorStop(0.55, "#f1c62a"); gr.addColorStop(1, "#dcae22"); g.fillStyle = gr; g.fillRect(0, 0, w, h);
        for (let i = 0; i < 2600; i++) { g.fillStyle = R() < 0.5 ? "rgba(255,240,170,0.10)" : "rgba(120,80,0,0.07)"; g.fillRect(R() * w, R() * h, 2 + R() * 10, 1 + R() * 4); }   // brush/paint texture
        for (let i = 0; i < 26; i++) { const x = R() * w, y = h * (0.55 + R() * 0.45), l = 30 + R() * 140; const sg = g.createLinearGradient(0, y, 0, y + l); sg.addColorStop(0, "rgba(110,70,20,0.18)"); sg.addColorStop(1, "rgba(110,70,20,0)"); g.fillStyle = sg; g.fillRect(x, y, 3 + R() * 6, l); } // drips of grime
        const vg = g.createRadialGradient(w / 2, h / 2, h * 0.3, w / 2, h / 2, w * 0.62); vg.addColorStop(0, "rgba(0,0,0,0)"); vg.addColorStop(1, "rgba(70,45,0,0.22)"); g.fillStyle = vg; g.fillRect(0, 0, w, h);
        g.strokeStyle = "#141418"; g.lineWidth = 22; g.strokeRect(24, 24, w - 48, h - 48); g.lineWidth = 6; g.strokeRect(54, 54, w - 108, h - 108);
        for (const [x, y] of [[40, 40], [w - 40, 40], [40, h - 40], [w - 40, h - 40], [w / 2, 40], [w / 2, h - 40]]) { const rg = g.createLinearGradient(x, y + 10, x, y + 70); rg.addColorStop(0, "rgba(140,70,20,0.35)"); rg.addColorStop(1, "rgba(140,70,20,0)"); if (y < h / 2) { g.fillStyle = rg; g.fillRect(x - 4, y + 8, 8, 60); }
          g.fillStyle = "#3a3a40"; g.beginPath(); g.arc(x, y, 11, 0, 7); g.fill(); g.fillStyle = "rgba(255,255,255,0.45)"; g.beginPath(); g.arc(x - 3, y - 3, 4, 0, 7); g.fill(); }
        g.textAlign = "center"; g.textBaseline = "middle";
        const txt = (t, y, font, sp = 0) => { g.font = font; g.fillStyle = "rgba(255,235,150,0.35)"; g.fillText(t, w / 2 + 3, y + 4); g.fillStyle = "#121216"; g.fillText(t, w / 2, y); };
        txt(TX.stationHi, 210, `900 ${fitFont(g, TX.stationHi, w - 200, 172, HF)}px ${HF}`); txt(TX.station, 440, `900 ${fitFont(g, TX.station, w - 200, 196, F)}px ${F}`);
        g.fillStyle = "#121216"; g.fillRect(260, 556, w - 520, 5);
        txt("समुद्र तल से ऊँचाई 503.42 मी.   ·   HEIGHT ABOVE MSL 503.42 M", 618, `800 50px ${F}`);
        g.globalCompositeOperation = "multiply"; for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(160,130,60,${0.05 + R() * 0.08})`; g.beginPath(); g.arc(R() * w, R() * h, 1 + R() * 3, 0, 7); g.fill(); } g.globalCompositeOperation = "source-over"; }
      const faceT = ctex(faceC, false); faceT.anisotropy = 8;
      const fm = new THREE.Mesh(new THREE.PlaneGeometry(BW, BH), new THREE.MeshBasicMaterial({ map: faceT })); fm.position.set(BX + 0.035, BY, BZ); fm.rotation.y = Math.PI / 2; addW(fm, false, false); U.stBoard = fm;
      const bm = new THREE.Mesh(new THREE.PlaneGeometry(BW, BH), new THREE.MeshBasicMaterial({ map: faceT })); bm.position.set(BX - 0.075, BY, BZ); bm.rotation.y = -Math.PI / 2; addW(bm, false, false); }
    // platform clock on the pillar at z -11: bracket, black case, chrome bezel, glass glare. Face is redrawn each second.
    { const CX = -54.72, CY = 3.1, CZ = -11, CR = 0.62;
      const caseM = toon({ color: 0x1b1c20 }), chrome = toon({ color: 0xcfd4da });
      box(-54.86, -54.78, CY - 0.18, CY + 0.18, CZ - 0.09, CZ + 0.09, caseM);                       // bracket into the pillar
      const cs = cyl(CX, CY, CZ, CR, CR, 0.14, caseM, 48); cs.rotation.z = Math.PI / 2;               // case
      const bz = new THREE.Mesh(new THREE.TorusGeometry(CR - 0.02, 0.04, 12, 64), chrome); bz.position.set(CX + 0.075, CY, CZ); bz.rotation.y = Math.PI / 2; addW(bz);
      const c = document.createElement("canvas"); c.width = c.height = 1024; const tex = ctex(c, false); tex.anisotropy = 8;
      const fm = new THREE.Mesh(new THREE.CircleGeometry(CR - 0.05, 64), new THREE.MeshBasicMaterial({ map: tex })); fm.position.set(CX + 0.072, CY, CZ); fm.rotation.y = Math.PI / 2; addW(fm, false, false);
      fm.userData = { c, g: c.getContext("2d"), tex, key: null }; U.clock = fm; }
    // the train (blue Indian coaches) - U.train moves with w.train
    U.train = new THREE.Group(); const blue = toon({ color: 0x2f5a9a }), cream = toon({ color: 0xe8e0c8 }), roofM = toon({ color: 0x8a8e96 }), winD = gm(0x9fc3df, 1.0);
    for (let i = 0; i < 6; i++) { const z0 = -70 + i * 23.5; gbox(U.train, -65.0, -62.0, 0.35, 3.55, z0, z0 + 22.5, blue); gbox(U.train, -65.02, -61.98, 1.9, 2.3, z0 + 0.2, z0 + 22.3, cream);
      const rf = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 22.4, 16, 1, false, 0, Math.PI), roofM); rf.rotation.set(Math.PI / 2, 0, -Math.PI / 2); rf.rotation.order = "ZXY"; rf.position.set(-63.5, 3.5, z0 + 11.25); rf.scale.set(1, 1, 0.28); U.train.add(rf);
      for (let k = 0; k < 9; k++) { const wn = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.8), winD); wn.position.set(-61.97, 2.65, z0 + 1.6 + k * 2.3); wn.rotation.y = Math.PI / 2; U.train.add(wn); }
      const dr = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 2.2), toon({ color: 0x23324a })); dr.position.set(-61.96, 1.5, z0 + 0.8); dr.rotation.y = Math.PI / 2; U.train.add(dr); }
    U.train.traverse((o) => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; world.push(o); } }); scene.add(U.train);
    // poles + wires
    for (let z = -50; z <= 50; z += 20) { cyl(-66.5, 3.3, z, 0.1, 0.12, 6.6, steel, 8); box(-66.5, -62.5, 6.2, 6.3, z - 0.05, z + 0.05, steel); }
  }
  // road / trees between station and SSB
  const tree = (x, z, s = 1) => { cyl(x, 1.1 * s, z, 0.14 * s, 0.2 * s, 2.2 * s, MAT.trunk, 8); const c = new THREE.Mesh(new THREE.IcosahedronGeometry(1.4 * s, 1), toon({ color: [0x4f8a3a, 0x5f9a42, 0x3f7a34][Math.floor(rnd() * 3)] })); c.position.set(x, 2.9 * s, z); addW(c); };
  for (let z = -40; z <= 40; z += 7) { const zz = z + (rnd() - 0.5) * 2, ss = 0.9 + rnd() * 0.4; if (Math.abs(zz) > 12) tree(-45, zz, ss); { const z2 = z + 3 + (rnd() - 0.5) * 2, s2 = 0.9 + rnd() * 0.5; if (Math.abs(z2) > 4.5) tree(-37, z2, s2); } }

  // ================= COMPOUND WALL + GATE =================
  { box(-42.3, -41.7, 0, 2.6, -45, -3.2, redBrick); box(-42.3, -41.7, 0, 2.6, 3.2, 45, redBrick); box(-42.4, -41.6, 2.6, 2.75, -45, 45, white);
    for (const z of [-3.0, 3.0]) box(-42.6, -41.4, 0, 6.9, z - 0.4, z + 0.4, white);
    box(-42.5, -41.5, 4.9, 6.7, -2.6, 2.6, olive);
    U.gateSign = canvasPlane(1600, 600, 4.8, 1.8, -42.55, 5.8, 0, -Math.PI / 2);
    redraw(U.gateSign, "g", (g, w, h) => { g.fillStyle = "#4f5a2c"; g.fillRect(0, 0, w, h); g.strokeStyle = "#e8c45a"; g.lineWidth = 12; g.strokeRect(12, 12, w - 24, h - 24); g.fillStyle = "#fff4d0"; g.textAlign = "center"; g.textBaseline = "middle"; fitFont(g, TX.gate1, w - 80, 190, F); g.fillText(TX.gate1, w / 2, 200); fitFont(g, TX.gate2, w - 80, 150, F); g.fillText(TX.gate2, w / 2, 430); g.font = `700 60px ${F}`; });
    U.gateSign2 = canvasPlane(1600, 600, 4.8, 1.8, -41.45, 5.8, 0, Math.PI / 2); U.gateSign2.material.map = U.gateSign.material.map;
    // iron gate leaves (open)
    for (const s of [-1, 1]) for (let i = 0; i < 9; i++) box(-42.0 + s * 0 + i * 0.22 * 0, -41.95, 0.1, 2.2, s * 3.1 - s * i * 0.02, s * 3.1 - s * i * 0.02 + 0.04, dark);
    // drive to the hall
    box(-41.7, -32, -0.01, 0.012, -2.5, 2.5, triToon(T_(P.asphaltTex, 33, 512, "#55524c"), 4), false);
    for (const z of [-2.7, 2.7]) for (let x = -41; x < -33; x += 1.2) { const s = new THREE.Mesh(new THREE.IcosahedronGeometry(0.28, 1), toon({ color: 0xf0f0ea })); s.position.set(x, 0.15, z); s.scale.y = 0.5; addW(s); }
    // flag pole
    cyl(-36, 4, 7, 0.06, 0.08, 8, white, 8); U.flag = canvasPlane(300, 200, 1.5, 1.0, -36, 7.4, 7.8, -Math.PI / 2 + 0.3);
    redraw(U.flag, "f", (g, w, h) => { g.fillStyle = "#ff9933"; g.fillRect(0, 0, w, h / 3); g.fillStyle = "#ffffff"; g.fillRect(0, h / 3, w, h / 3); g.fillStyle = "#138808"; g.fillRect(0, (2 * h) / 3, w, h / 3); g.strokeStyle = "#000080"; g.lineWidth = 4; g.beginPath(); g.arc(w / 2, h / 2, h / 7, 0, Math.PI * 2); g.stroke(); });
  }

  // ================= THE HALL =================
  { const X0 = -32, X1 = 0, Z0 = -11, Z1 = 11, HH = 6.5;
    box(X0, X1, -0.02, 0.012, Z0, Z1, tileF, false);
    box(X0 - 0.3, X1 + 0.3, HH, HH + 0.3, Z0 - 0.3, Z1 + 0.3, concrete); box(X0 - 0.4, X1 + 0.4, HH + 0.3, HH + 0.9, Z0 - 0.4, Z0 - 0.1, plasterOut); box(X0 - 0.4, X1 + 0.4, HH + 0.3, HH + 0.9, Z1 + 0.1, Z1 + 0.4, plasterOut);
    // west wall with the open fly-through window
    box(X0 - 0.3, X0, 0, HH, Z0, -3, plasterOut); box(X0 - 0.3, X0, 0, HH, 3, Z1, plasterOut); box(X0 - 0.3, X0, 0, 1.4, -3, 3, plasterOut); box(X0 - 0.3, X0, 5.2, HH, -3, 3, plasterOut);
    box(X0 - 0.45, X0 + 0.1, 1.3, 1.45, -3.2, 3.2, white); // sill
    // other walls (inside plaster, outside warm plaster), windows with glow
    box(X0, X1, 0, HH, Z0 - 0.3, Z0, plaster); box(X0, X1, 0, HH, Z1, Z1 + 0.3, plaster); box(X1, X1 + 0.3, 0, HH, Z0, CONFDOOR[0], plaster); box(X1, X1 + 0.3, 0, HH, CONFDOOR[1], IODOOR[0], plaster); box(X1, X1 + 0.3, 2.6, HH, CONFDOOR[0], CONFDOOR[1], plaster); box(X1 - 0.08, X1 + 0.38, 2.6, 2.75, CONFDOOR[0] - 0.1, CONFDOOR[1] + 0.1, wood2); box(X1 - 0.08, X1 + 0.38, 0, 2.75, CONFDOOR[0] - 0.1, CONFDOOR[0], wood2); box(X1 - 0.08, X1 + 0.38, 0, 2.75, CONFDOOR[1], CONFDOOR[1] + 0.1, wood2); box(X1, X1 + 0.3, 0, HH, IODOOR[1], Z1, plaster); box(X1, X1 + 0.3, 2.6, HH, IODOOR[0], IODOOR[1], plaster); // door to the IO room
    box(X1 - 0.08, X1 + 0.38, 2.6, 2.75, IODOOR[0] - 0.1, IODOOR[1] + 0.1, wood2); box(X1 - 0.08, X1 + 0.38, 0, 2.75, IODOOR[0] - 0.1, IODOOR[0], wood2); box(X1 - 0.08, X1 + 0.38, 0, 2.75, IODOOR[1], IODOOR[1] + 0.1, wood2);
    box(X0, X1, 0, 1.1, Z0, Z0 + 0.05, wood2); box(X0, X1, 0, 1.1, Z1 - 0.05, Z1, wood2); // wainscot
    for (let x = -29; x < -1; x += 5) { const wn = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 2.4), gm(0xcfe6ff, 1.25)); wn.position.set(x, 3.6, Z1 - 0.02); wn.rotation.y = Math.PI; noInk(wn); box(x - 1.2, x + 1.2, 2.3, 2.4, Z1 - 0.15, Z1, white); }
    for (let x = -29; x < -14; x += 5) { const wn = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 2.4), gm(0xcfe6ff, 1.25)); wn.position.set(x, 3.6, Z0 + 0.02); noInk(wn); }
    // tube lights + ceiling fans
    U.fans = [];
    for (let x = -28; x < -1; x += 6) for (const z of [-5, 5]) { const t = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.06, 0.08), gm(0xfff8e8, 1.6)); t.position.set(x, HH - 0.25, z); noInk(t);
      const fan = new THREE.Group(); for (let k = 0; k < 3; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.02, 0.14), toon({ color: 0xe8e4da })); b.position.x = 0.4; const p = new THREE.Group(); p.add(b); p.rotation.y = (k * Math.PI * 2) / 3; fan.add(p); }
      fan.position.set(x + 3, HH - 0.6, z); fan.add(new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.12, 10), toon({ color: 0x6a6a72 }))); scene.add(fan); U.fans.push(fan); cyl(x + 3, HH - 0.3, z, 0.015, 0.015, 0.6, dark, 4); }
    // portraits / notice board on the south wall
    U.notice = canvasPlane(1024, 600, 3.0, 1.75, -22, 3.0, Z1 - 0.06, Math.PI);
    redraw(U.notice, "n", (g, w, h) => { g.fillStyle = "#7a5a3a"; g.fillRect(0, 0, w, h); g.fillStyle = "#e8dcc0"; g.fillRect(24, 24, w - 48, h - 48); g.fillStyle = "#1f3f72"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `900 92px ${F}`; g.fillText(TX.notice1, w / 2, 150); g.font = `800 70px ${F}`; g.fillStyle = "#2a2730"; g.fillText(TX.notice2, w / 2, 280); g.fillStyle = "#b5202f"; g.font = `900 64px ${F}`; g.fillText(TX.notice3, w / 2, 420); });
    // desks + chairs + OIR sheets
    U.sheets = [];
    for (const [x, z] of DESKS) { box(x - 0.55, x + 0.55, 0.72, 0.77, z - 0.75, z + 0.75, wood); for (const [dx, dz] of [[-0.5, -0.7], [0.5, -0.7], [-0.5, 0.7], [0.5, 0.7]]) box(x + dx - 0.03, x + dx + 0.03, 0, 0.72, z + dz - 0.03, z + dz + 0.03, dark);
      const sh = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.3), new THREE.MeshBasicMaterial({ map: signTex((g, w, h) => { g.fillStyle = "#fbf8ee"; g.fillRect(0, 0, w, h); g.fillStyle = "#2a2730"; g.font = "900 64px Arial"; g.fillText("OIR", 20, 70); for (let i = 0; i < 6; i++) g.fillRect(20, 100 + i * 24, 160 + ((i * 47) % 70), 8); }, 256, 256) }));
      sh.rotation.set(-Math.PI / 2, 0, Math.PI / 2); sh.position.set(x + 0.1, 0.775, z); noInk(sh); U.sheets.push(sh); }
    // PPDT screen on a stand (faces -x) + 4:00 timer panel
    const S = SCREEN;
    box(S.x + 0.02, S.x + 0.2, S.y0 - 0.15, S.y0 + S.h + 0.15, S.z - S.w / 2 - 0.15, S.z + S.w / 2 + 0.15, dark);
    for (const s of [-1, 1]) { box(S.x + 0.05, S.x + 0.15, 0, S.y0, S.z + s * (S.w / 2 - 0.2) - 0.05, S.z + s * (S.w / 2 - 0.2) + 0.05, steel); box(S.x - 0.4, S.x + 0.5, 0, 0.06, S.z + s * (S.w / 2 - 0.2) - 0.08, S.z + s * (S.w / 2 - 0.2) + 0.08, steel); }
    U.ppdtMat = new THREE.MeshBasicMaterial({ color: 0xffffff }); U.ppdtMat.color.setScalar(1.05);
    const loader = new THREE.TextureLoader();
    window.__assets.push(new Promise((res) => loader.load("ppdt.jpg", (t) => { t.colorSpace = THREE.SRGBColorSpace; U.ppdtMat.map = t; U.ppdtMat.needsUpdate = true; res(); }, undefined, () => res())));
    const scr = new THREE.Mesh(new THREE.PlaneGeometry(S.w, S.h), U.ppdtMat); scr.position.set(S.x, S.y0 + S.h / 2, S.z); scr.rotation.y = -Math.PI / 2; noInk(scr); U.screen = scr;
    // back of the screen (seen from the GD side)
    U.timer = canvasPlane(512, 220, 1.5, 0.64, S.x - 0.03, S.y0 + S.h - 0.42, S.z, -Math.PI / 2, true);
    U.ppdtLabel = canvasPlane(700, 150, 1.6, 0.34, S.x - 0.03, S.y0 + 0.3, S.z - S.w / 2 + 0.95, -Math.PI / 2, true);
    redraw(U.ppdtLabel, "l", (g, w, h) => { g.fillStyle = "rgba(20,20,28,0.78)"; g.beginPath(); g.roundRect(0, 0, w, h, 30); g.fill(); g.fillStyle = "#ffd23a"; g.font = `900 92px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(TX.screenLabel, w / 2, h / 2 + 4); });
    // projector on a trolley
    box(-24.5, -23.9, 0, 0.9, -0.3, 0.3, dark); box(-24.6, -23.8, 0.9, 1.15, -0.35, 0.35, toon({ color: 0xd8d8dc })); U.lens = new THREE.Mesh(new THREE.SphereGeometry(0.08, 10, 8), gm(0xfff6d0, 2.0)); U.lens.position.set(-23.76, 1.02, 0); noInk(U.lens);
    // GD circle: rug + chairs come from world.seats in the story; assessor desk + chair
    { const rug = new THREE.Mesh(new THREE.CircleGeometry(3.3, 48), tint(P.flatTex, 910, "#8a3a3a", 1.2, 0.25)); rug.rotation.x = -Math.PI / 2; rug.position.set(GD[0], 0.015, GD[1]); addW(rug, false, true);
      const ring = new THREE.Mesh(new THREE.RingGeometry(3.05, 3.2, 48), toon({ color: 0xe8c45a })); ring.rotation.x = -Math.PI / 2; ring.position.set(GD[0], 0.02, GD[1]); addW(ring, false, true); }
    { const [ax, az] = ASSESSOR_AT; box(ax - 1.1, ax + 1.1, 0.74, 0.8, az + 0.35, az + 1.05, wood); box(ax - 1.1, ax + 1.1, 0, 0.74, az + 0.95, az + 1.05, wood2);
      const nm = canvasPlane(512, 128, 0.9, 0.22, ax, 0.55, az + 1.07, 0); redraw(nm, "a", (g, w, h) => { g.fillStyle = "#f4efe2"; g.fillRect(0, 0, w, h); g.fillStyle = "#1f3f72"; g.font = `900 70px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("ASSESSOR", w / 2, h / 2 + 4); });
      const lamp = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.18, 14, 1, true), toon({ color: 0x2f6a3a, side: THREE.DoubleSide })); lamp.position.set(ax + 0.7, 1.22, az + 0.6); addW(lamp); cyl(ax + 0.7, 1.0, az + 0.6, 0.012, 0.012, 0.45, dark, 4);
      const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), gm(0xfff0c8, 1.9)); bulb.position.set(ax + 0.7, 1.15, az + 0.6); noInk(bulb);
      const file = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.03, 0.3), toon({ color: 0xc8a24a })); file.position.set(ax - 0.3, 0.82, az + 0.7); addW(file); }
    // blackboard (north wall) - comparison lines
    const B = BOARD; box(B.x - B.w / 2 - 0.12, B.x + B.w / 2 + 0.12, B.y0 - 0.12, B.y0 + B.h + 0.12, B.z - 0.05, B.z + 0.02, wood2);
    U.board = canvasPlane(1216, 960, B.w, B.h, B.x, B.y0 + B.h / 2, B.z + 0.04, 0);
    // big LED end screen (east wall)
    const E = ENDSCR; box(E.x - 0.12, E.x, E.y0 - 0.12, E.y0 + E.h + 0.12, E.z - E.w / 2 - 0.12, E.z + E.w / 2 + 0.12, dark);
    U.scrImgs = []; for (let i = 1; i <= (SPLAN.screenN || 0); i++) { const im = new Image(); window.__assets.push(new Promise((res) => { im.onload = res; im.onerror = res; })); im.src = `screen/s${String(i).padStart(3, "0")}.jpg`; U.scrImgs.push(im); }
    U.endS = canvasPlane(1000, 1600, E.w, E.h, E.x - 0.3, E.y0 + E.h / 2, E.z, -Math.PI / 2); U.endS.material.color.setScalar(1.12);
    // flags / crest on the east wall above the screen
    U.crest = canvasPlane(1024, 200, 3.4, 0.66, E.x - 0.03, E.y0 + E.h + 0.55, E.z, -Math.PI / 2, true);
    redraw(U.crest, "c", (g, w, h) => { g.fillStyle = "#e8c45a"; g.font = `900 104px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("SSB ARENA", w / 2, h / 2 + 4); });
  }


  // ================= IO ROOM (annexe east of the hall) =================
  { const X0 = 0.3, X1 = 10.3, Z0 = 1.5, Z1 = 11, HH = 3.6;
    const wallIO = tint(P.plasterTex || P.slabTex, 920, "#d8e2d6", 3, 0.3), carpet = tint(P.flatTex || P.slabTex, 921, "#7a2a30", 1.4, 0.25), teak = tint(P.woodTex, 922, "#6a3a1e", 1.1, 0.25), green = toon({ color: 0x2f5a3a });
    box(X0, X1, -0.02, 0.012, Z0, Z1, tint(P.woodTex, 923, "#9a6a3e", 2.2, 0.25), false);
    { const r = new THREE.Mesh(new THREE.PlaneGeometry(6.4, 4.6), carpet); r.rotation.x = -Math.PI / 2; r.position.set(5.9, 0.018, 6.0); addW(r, false, true); }
    box(X0, X1, 0, HH, Z0 - 0.3, Z0, wallIO); box(X0, X1, 0, HH, Z1, Z1 + 0.3, wallIO); box(X1, X1 + 0.3, 0, 1.1, Z0, Z1, wallIO); box(X1, X1 + 0.3, 2.7, HH, Z0, Z1, wallIO);
    box(X1, X1 + 0.3, 1.1, 2.7, Z0, 3.6, wallIO); box(X1, X1 + 0.3, 1.1, 2.7, 8.4, Z1, wallIO);
    box(X0 - 0.3, X1 + 0.3, HH, HH + 0.25, Z0 - 0.3, Z1 + 0.3, concrete); box(X0 - 0.3, X1 + 0.3, HH + 0.25, HH + 0.5, Z0 - 0.4, Z0 - 0.1, plasterOut);
    box(X0, X1, 0, 0.9, Z0, Z0 + 0.04, teak); box(X0, X1, 0, 0.9, Z1 - 0.04, Z1, teak); box(X1 - 0.04, X1, 0, 1.1, Z0, Z1, teak);
    // window behind the IO (daylight + curtains)
    { const wn = new THREE.Mesh(new THREE.PlaneGeometry(4.8, 1.6), gm(0xdcefff, 1.35)); wn.position.set(X1 + 0.02, 1.9, 6.0); wn.rotation.y = -Math.PI / 2; noInk(wn);
      box(X1 - 0.12, X1, 1.05, 1.12, 3.6, 8.4, white); box(X1 - 0.08, X1, 1.86, 1.94, 3.6, 8.4, white); for (const z of [4.8, 6.0, 7.2]) box(X1 - 0.08, X1, 1.1, 2.7, z - 0.04, z + 0.04, white);
      const cur = toon({ color: 0x8a2a2a }); for (const [a, b] of [[3.3, 4.1], [7.9, 8.7]]) box(X1 - 0.22, X1 - 0.1, 0.4, 2.95, a, b, cur); box(X1 - 0.24, X1 - 0.04, 2.95, 3.05, 3.2, 8.8, wood2); }
    // the IO's desk: teak, green baize top, nameplate, PIQ file, pen stand, glass, lamp, mini flag, bell
    { const D = IODESK; box(D.x0, D.x1, D.y - 0.06, D.y, D.z0, D.z1, teak); box(D.x0 + 0.08, D.x1 - 0.08, D.y, D.y + 0.006, D.z0 + 0.1, D.z1 - 0.1, green, false);
      box(D.x0 + 0.02, D.x0 + 0.06, 0, D.y - 0.06, D.z0 + 0.02, D.z1 - 0.02, teak); for (const z of [D.z0 + 0.04, D.z1 - 0.1]) box(D.x0 + 0.06, D.x1 - 0.04, 0, D.y - 0.06, z, z + 0.06, teak);
      U.ioPlate = canvasPlane(900, 170, 0.78, 0.15, D.x0 - 0.035, D.y + 0.075, 6.3, -Math.PI / 2);
      box(D.x0 - 0.02, D.x0 + 0.05, D.y, D.y + 0.16, 5.88, 6.72, wood2);
      redraw(U.ioPlate, "p", (g, w, h) => { g.fillStyle = "#1c1a16"; g.fillRect(0, 0, w, h); g.strokeStyle = "#d8b45a"; g.lineWidth = 8; g.strokeRect(8, 8, w - 16, h - 16); g.fillStyle = "#f0d68a"; g.textAlign = "center"; g.textBaseline = "middle"; fitFont(g, TX.ioPlate, w - 60, 78, F); g.fillText(TX.ioPlate, w / 2, h / 2 + 3); });
      U.piq = canvasPlane(800, 1040, 0.36, 0.468, PIQ_AT[0], PIQ_AT[1], PIQ_AT[2], 0); U.piq.rotation.set(-Math.PI / 2, 0, -Math.PI / 2 + 0.12); U.piq.renderOrder = 3;
      box(PIQ_AT[0] - 0.26, PIQ_AT[0] + 0.26, D.y + 0.003, D.y + 0.012, PIQ_AT[2] - 0.2, PIQ_AT[2] + 0.2, toon({ color: 0xc8a24a }), false);
      cyl(6.35, D.y + 0.07, 6.95, 0.045, 0.04, 0.14, dark, 12); for (let k = 0; k < 3; k++) { const pn = cyl(6.35 + (k - 1) * 0.015, D.y + 0.2, 6.95 + (k - 1) * 0.012, 0.006, 0.006, 0.18, [0x1f3f8a, 0xc8202a, 0x1c1c22][k], 6); pn.rotation.z = (k - 1) * 0.15; }
      { const gl = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.034, 0.13, 16), new THREE.MeshBasicMaterial({ color: 0xcfe6f2, transparent: true, opacity: 0.55 })); gl.position.set(5.75, D.y + 0.065, 6.95); noInk(gl); cyl(5.75, D.y + 0.04, 6.95, 0.036, 0.032, 0.07, 0x9ccfe6, 12, false); }
      cyl(6.4, D.y + 0.015, 5.1, 0.09, 0.1, 0.03, 0x2a2a30, 16); cyl(6.4, D.y + 0.2, 5.1, 0.012, 0.012, 0.36, 0xc8a24a, 6);
      const lampS = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.09, 0.28, 16, 1, true, 0, Math.PI), toon({ color: 0x1f6a3a, side: THREE.DoubleSide })); lampS.rotation.set(0, 0, Math.PI / 2); lampS.position.set(6.4, D.y + 0.42, 5.1); addW(lampS);
      U.ioBulb = new THREE.Mesh(new THREE.SphereGeometry(0.04, 8, 6), gm(0xfff0c8, 2.0)); U.ioBulb.position.set(6.4, D.y + 0.37, 5.1); noInk(U.ioBulb);
      cyl(6.55, D.y + 0.12, 6.55, 0.006, 0.008, 0.24, steel, 6); U.ioFlag = canvasPlane(300, 200, 0.16, 0.1, 6.55, D.y + 0.2, 6.6, -Math.PI / 2 + 0.4);
      redraw(U.ioFlag, "f", (g, w, h) => { g.fillStyle = "#ff9933"; g.fillRect(0, 0, w, h / 3); g.fillStyle = "#ffffff"; g.fillRect(0, h / 3, w, h / 3); g.fillStyle = "#138808"; g.fillRect(0, (2 * h) / 3, w, h / 3); g.strokeStyle = "#000080"; g.lineWidth = 6; g.beginPath(); g.arc(w / 2, h / 2, h / 7, 0, 7); g.stroke(); });
      const bell = new THREE.Mesh(new THREE.SphereGeometry(0.045, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), toon({ color: 0xcfd4da })); bell.position.set(6.45, D.y, 6.25); addW(bell); }
    // IO chair (high back leather) + candidate chair (plain wooden)
    { const lea = toon({ color: 0x3a1f18 }); const [x, z] = IO_AT; box(x - 0.3, x + 0.3, 0.42, 0.52, z - 0.32, z + 0.32, lea); box(x + 0.24, x + 0.36, 0.52, 1.62, z - 0.34, z + 0.34, lea); for (const s of [-1, 1]) box(x - 0.3, x + 0.3, 0.6, 0.7, z + s * 0.36 - 0.05, z + s * 0.36 + 0.05, lea); cyl(x, 0.22, z, 0.04, 0.04, 0.4, dark, 8); box(x - 0.3, x + 0.3, 0.02, 0.06, z - 0.04, z + 0.04, dark); box(x - 0.04, x + 0.04, 0.02, 0.06, z - 0.3, z + 0.3, dark); }
    // shelves with files, framed crest, wall clock, AC unit, plant
    { const sx = 9.4; for (let r = 0; r < 4; r++) box(sx, 10.25, 0.3 + r * 0.6, 0.34 + r * 0.6, 9.0, 10.9, wood2); box(sx, 10.25, 0, 2.7, 8.98, 9.02, wood2); box(sx, 10.25, 0, 2.7, 10.88, 10.92, wood2);
      const FC = [0xc8a24a, 0x2f5a9a, 0xb5202f, 0x5f6b3a, 0xe8e0c8]; for (let r = 0; r < 4; r++) for (let k = 0; k < 9; k++) { const z = 9.08 + k * 0.2; box(sx + 0.1, sx + 0.7, 0.34 + r * 0.6, 0.34 + r * 0.6 + 0.4 + ((k * 7 + r) % 3) * 0.04, z, z + 0.15, toon({ color: FC[(k + r * 2) % 5] })); } }
    U.ioCrest = canvasPlane(700, 860, 0.9, 1.1, 4.2, 2.15, Z1 - 0.06, Math.PI);
    box(3.7, 4.7, 1.55, 2.75, Z1 - 0.05, Z1 - 0.01, wood2);
    redraw(U.ioCrest, "c", (g, w, h) => { g.fillStyle = "#f2ead6"; g.fillRect(0, 0, w, h); g.strokeStyle = "#c8a24a"; g.lineWidth = 22; g.strokeRect(30, 30, w - 60, h - 60); g.fillStyle = "#1f3f72"; g.beginPath(); g.moveTo(w / 2, 150); g.lineTo(w / 2 + 170, 260); g.lineTo(w / 2 + 130, 560); g.lineTo(w / 2, 650); g.lineTo(w / 2 - 130, 560); g.lineTo(w / 2 - 170, 260); g.closePath(); g.fill();
      g.fillStyle = "#e8c45a"; g.font = `900 120px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("SSB", w / 2, 410); g.font = `800 52px ${F}`; g.fillStyle = "#1f3f72"; g.fillText("SERVICE BEFORE SELF", w / 2, 750); });
    { const CX = 1.6, CY = 2.75, CZ = Z0 + 0.03; cyl(CX, CY, CZ + 0.02, 0.32, 0.32, 0.05, 0x3a2a1a, 32).rotation.x = Math.PI / 2;
      U.ioClock = canvasPlane(512, 512, 0.56, 0.56, CX, CY, CZ + 0.05, 0); }
    box(2.4, 3.6, 2.9, 3.25, Z1 - 0.28, Z1 - 0.02, toon({ color: 0xf4f2ec })); box(2.45, 3.55, 2.92, 2.95, Z1 - 0.3, Z1 - 0.26, toon({ color: 0xbfc4c8 }));
    { cyl(9.6, 0.25, 2.2, 0.2, 0.15, 0.5, 0x8a4a2a, 12); for (let k = 0; k < 6; k++) { const lf = new THREE.Mesh(new THREE.IcosahedronGeometry(0.22, 0), toon({ color: [0x3f7a34, 0x4f8a3a][k % 2] })); lf.position.set(9.6 + 0.16 * Math.cos(k), 0.75 + (k % 3) * 0.18, 2.2 + 0.16 * Math.sin(k * 1.7)); addW(lf); } }
    // ceiling: one tube light + fan
    { const t = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.05, 0.08), gm(0xfff8e8, 1.5)); t.position.set(3.5, HH - 0.06, 6); noInk(t);
      const fan = new THREE.Group(); for (let k = 0; k < 3; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.02, 0.14), toon({ color: 0xe8e4da })); b.position.x = 0.4; const pv = new THREE.Group(); pv.add(b); pv.rotation.y = (k * Math.PI * 2) / 3; fan.add(pv); }
      fan.position.set(5.6, HH - 0.45, 6.0); fan.add(new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.12, 10), toon({ color: 0x6a6a72 }))); scene.add(fan); U.fans.push(fan); cyl(5.6, HH - 0.2, 6.0, 0.015, 0.015, 0.4, dark, 4); }
  }

  // ================= GTO GROUND (outdoors, south of the hall) =================
  { const red = toon({ color: 0xc8302a }), whiteP = toon({ color: 0xf4f2ea }), plank = tint(P.woodTex, 930, "#b07a44", 1.0, 0.3), drumM = toon({ color: 0x2f5a9a }), rope = toon({ color: 0xd8c08a }), sand = toon({ color: 0xc8b48a });
    // trimmed ground patch + boundary
    box(-39, -11, -0.01, 0.006, 13.5, 36, tint(P.flatTex || P.slabTex, 931, "#8aa85a", 3, 0.35), false);
    for (const [a, b, c, d] of [[-39, -11, 13.5, 13.62], [-39, -11, 35.88, 36], [-39, -38.88, 13.5, 36], [-11.12, -11, 13.5, 36]]) box(a, b, 0.006, 0.012, c, d, whiteP, false);
    // PGT: four structures (white pillars, red tops) with red out-of-bounds ground between them
    { const [cx, cz] = GTO_C; const P4 = [[cx - 2.6, cz + 1.0, 0.9], [cx - 0.4, cz + 2.6, 1.2], [cx + 1.8, cz + 1.2, 0.75], [cx + 3.6, cz + 3.0, 1.05]];
      const oob = new THREE.Mesh(new THREE.PlaneGeometry(9.4, 4.2), toon({ color: 0xb8342c })); oob.rotation.x = -Math.PI / 2; oob.position.set(cx + 0.6, 0.014, cz + 2.0); addW(oob, false, true);
      for (const [x, z, h] of P4) { box(x - 0.45, x + 0.45, 0, h, z - 0.45, z + 0.45, whiteP); box(x - 0.47, x + 0.47, h, h + 0.08, z - 0.47, z + 0.47, red); }
      box(cx - 4.2, cx - 3.9, 0.006, 0.02, cz - 0.3, cz + 4.2, whiteP, false); box(cx + 4.7, cx + 5.0, 0.006, 0.02, cz - 0.3, cz + 4.2, whiteP, false);
      // helping material at the start line: planks, a log, ropes, the load (drum)
      for (let k = 0; k < 3; k++) box(cx - 5.4, cx - 4.4, 0.02 + k * 0.07, 0.08 + k * 0.07, cz - 0.6 + k * 0.05, cz + 2.6 - k * 0.04, plank);
      { const lg = cyl(cx - 5.8, 0.14, cz + 3.2, 0.12, 0.13, 2.6, MAT.trunk || wood2, 12); lg.rotation.x = Math.PI / 2; }
      for (let k = 0; k < 3; k++) { const rc = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.03, 8, 24), rope); rc.rotation.x = Math.PI / 2; rc.position.set(cx - 4.8, 0.04 + k * 0.05, cz + 3.6); addW(rc); }
      cyl(cx - 5.1, 0.45, cz + 4.4, 0.3, 0.3, 0.9, drumM, 18); }
    // snake (sand-bag tube) for the group obstacle race
    for (let k = 0; k < 9; k++) { const sg = cyl(-15.5 + k * 0.42, 0.14, 17 + 0.25 * Math.sin(k * 0.8), 0.14, 0.14, 0.4, sand, 12); sg.rotation.z = Math.PI / 2; }
    { const hd = new THREE.Mesh(new THREE.SphereGeometry(0.17, 12, 10), sand); hd.position.set(-15.7, 0.15, 17); addW(hd); }
    // individual obstacles, each with a number board
    const numBoard = (x, z, n) => { cyl(x - 1.3, 0.7, z - 1.6, 0.04, 0.04, 1.4, steel, 8); const b = canvasPlane(256, 256, 0.5, 0.5, x - 1.3, 1.45, z - 1.58, 0); redraw(b, "n" + n, (g, w, h) => { g.fillStyle = "#f4d23a"; g.fillRect(0, 0, w, h); g.strokeStyle = "#1c1c22"; g.lineWidth = 14; g.strokeRect(7, 7, w - 14, h - 14); g.fillStyle = "#1c1c22"; g.font = `900 180px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(n, w / 2, h / 2 + 10); }); };
    { const [x, z] = OBST[0]; box(x - 1.2, x + 1.2, 0, 0.06, z - 0.5, z + 0.5, plank); for (const s of [-1, 1]) { const r = box(x - 0.8, x + 0.8, 0, 0.12, z + s * 0.45 - 0.06, z + s * 0.45 + 0.06, wood2); } // single ramp
      const rp = box(x - 1.2, x + 0.6, 0.5, 0.58, z - 0.5, z + 0.5, plank); rp.rotation.z = 0.5; box(x + 0.4, x + 1.2, 0, 1.0, z - 0.5, z + 0.5, whiteP); numBoard(x, z, "1"); }
    { const [x, z] = OBST[1]; for (const dx of [-0.5, 0.5]) { const d = cyl(x + dx, 0.45, z, 0.3, 0.3, 0.9, drumM, 18); d.rotation.x = Math.PI / 2; } numBoard(x, z, "2"); }   // double barrel
    { const [x, z] = OBST[2]; for (const dx of [-1.4, 1.4]) { cyl(x + dx, 1.4, z - 0.4, 0.07, 0.08, 2.8, wood2, 8); cyl(x + dx, 1.4, z + 0.4, 0.07, 0.08, 2.8, wood2, 8); }   // burma bridge
      for (const [y, dz] of [[1.2, 0], [2.0, -0.4], [2.0, 0.4]]) { const r = cyl(x, y, z + dz, 0.025, 0.025, 2.8, rope, 6); r.rotation.z = Math.PI / 2; } numBoard(x, z, "3"); }
    { const [x, z] = OBST[3]; box(x - 0.1, x + 0.1, 0, 1.8, z - 0.9, z + 0.9, redBrick); box(x - 0.14, x + 0.14, 1.8, 1.88, z - 0.94, z + 0.94, whiteP); numBoard(x, z, "4"); }   // screen / wall jump
    { const [x, z] = OBST[4]; box(x - 1.4, x - 0.6, 0, 1.6, z - 0.5, z + 0.5, whiteP); box(x - 1.42, x - 0.58, 1.6, 1.66, z - 0.52, z + 0.52, red); cyl(x + 1.0, 1.3, z - 0.6, 0.05, 0.05, 2.6, steel, 8); cyl(x + 1.0, 1.3, z + 0.6, 0.05, 0.05, 2.6, steel, 8);   // tiger leap
      const bar = cyl(x + 1.0, 2.4, z, 0.04, 0.04, 1.2, steel, 8); bar.rotation.x = Math.PI / 2; const r = cyl(x + 1.0, 1.7, z, 0.02, 0.02, 1.4, rope, 6); numBoard(x, z, "5"); }
    // GTO's spot: small table + clipboard + sign board
    { const [x, z] = GTO_OFF; box(x + 0.6, x + 1.6, 0.72, 0.78, z - 0.4, z + 0.4, wood); for (const [dx, dz] of [[0.65, -0.35], [1.55, -0.35], [0.65, 0.35], [1.55, 0.35]]) box(x + dx - 0.03, x + dx + 0.03, 0, 0.72, z + dz - 0.03, z + dz + 0.03, dark);
      cyl(x + 1.1, 1.3, z, 0.02, 0.02, 1.1, steel, 6); const um = new THREE.Mesh(new THREE.ConeGeometry(1.0, 0.4, 10, 1, true), toon({ color: 0x2f6a3a, side: THREE.DoubleSide })); um.position.set(x + 1.1, 2.0, z); addW(um); }
    { const sx = -12.6, sz = 15.2; for (const dz of [-1.0, 1.0]) cyl(sx, 1.1, sz + dz, 0.06, 0.06, 2.2, dark, 8);
      U.gtoSign = canvasPlane(1200, 500, 2.4, 1.0, sx - 0.05, 2.0, sz, -Math.PI / 2); box(sx - 0.02, sx + 0.06, 1.45, 2.55, sz - 1.25, sz + 1.25, dark);
      redraw(U.gtoSign, "s", (g, w, h) => { g.fillStyle = "#4f5a2c"; g.fillRect(0, 0, w, h); g.strokeStyle = "#e8c45a"; g.lineWidth = 14; g.strokeRect(14, 14, w - 28, h - 28); g.fillStyle = "#fff4d0"; g.textAlign = "center"; g.textBaseline = "middle"; fitFont(g, TX.gtoSign, w - 100, 170, F); g.fillText(TX.gtoSign, w / 2, 200); g.fillStyle = "#e8c45a"; fitFont(g, TX.gtoSub, w - 140, 90, F); g.fillText(TX.gtoSub, w / 2, 370); }); }
    // a few trees round the edge
    for (const [x, z, s2] of [[-37.5, 15.5, 1.1], [-12, 34.5, 1.2], [-37.5, 34, 1.0], [-24, 36.8, 1.3], [-12.2, 25, 0.9]]) tree(x, z, s2);
  }


  // ================= CONFERENCE ROOM (Day 5) =================
  { const X0 = 0.3, X1 = 10.3, Z0 = -11, Z1 = -1.5, HH = 3.8;
    const wallC = tint(P.plasterTex || P.slabTex, 940, "#e4dcc8", 3, 0.3), teak = tint(P.woodTex, 941, "#5a321a", 1.1, 0.25), carpetB = tint(P.flatTex || P.slabTex, 942, "#2a3a6a", 1.4, 0.25);
    box(X0, X1, -0.02, 0.012, Z0, Z1, tint(P.woodTex, 943, "#8a5a34", 2.2, 0.25), false);
    { const r = new THREE.Mesh(new THREE.PlaneGeometry(8.6, 8.0), carpetB); r.rotation.x = -Math.PI / 2; r.position.set(5.4, 0.018, -6.25); addW(r, false, true); }
    box(X0, X1, 0, HH, Z0 - 0.3, Z0, wallC); box(X0, X1, 0, HH, Z1, Z1 + 0.3, wallC); box(X1, X1 + 0.3, 0, HH, Z0, Z1, wallC);
    box(X0 - 0.3, X1 + 0.3, HH, HH + 0.25, Z0 - 0.3, Z1 + 0.3, concrete); box(X0 - 0.3, X1 + 0.3, HH + 0.25, HH + 0.5, Z0 - 0.4, Z0 - 0.1, plasterOut);
    box(X0, X1, 0, 1.0, Z0, Z0 + 0.04, teak); box(X0, X1, 0, 1.0, Z1 - 0.04, Z1, teak); box(X1 - 0.04, X1, 0, 1.0, Z0, Z1, teak);
    // long board table with green top, nameplates, glasses, files
    box(6.5, 7.3, 0.74, 0.8, -9.3, -3.2, teak); box(6.55, 7.25, 0.8, 0.806, -9.25, -3.25, toon({ color: 0x2f5a3a }), false); box(6.5, 6.56, 0, 0.74, -9.3, -3.2, teak);
    const NP = { psych: "PSYCHOLOGIST", io: "INTERVIEWING OFFICER", pres: "PRESIDENT", gto: "G.T.O.", techo: "TECH. OFFICER" };
    for (const [k, [x, z]] of Object.entries(BOARD_SEATS)) { const np = canvasPlane(800, 160, 0.62, 0.124, 6.47, 0.87, z, -Math.PI / 2); box(6.49, 6.56, 0.8, 0.94, z - 0.33, z + 0.33, wood2);
      redraw(np, "n", (g, w, h) => { g.fillStyle = k === "pres" ? "#6a1a1a" : "#1c1a16"; g.fillRect(0, 0, w, h); g.strokeStyle = "#d8b45a"; g.lineWidth = 8; g.strokeRect(8, 8, w - 16, h - 16); g.fillStyle = "#f0d68a"; g.textAlign = "center"; g.textBaseline = "middle"; fitFont(g, NP[k], w - 60, 80, F); g.fillText(NP[k], w / 2, h / 2 + 3); });
      box(6.75, 7.1, 0.806, 0.83, z - 0.2, z + 0.2, toon({ color: [0xc8a24a, 0x2f5a9a, 0xb5202f, 0x5f6b3a, 0xe8e0c8][Object.keys(NP).indexOf(k)] }), false);
      { const gl = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.03, 0.12, 14), new THREE.MeshBasicMaterial({ color: 0xcfe6f2, transparent: true, opacity: 0.55 })); gl.position.set(6.7, 0.87, z + 0.36); noInk(gl); }
      const ch = toon({ color: 0x3a1f18 }); box(x - 0.28, x + 0.28, 0.42, 0.52, z - 0.3, z + 0.3, ch); box(x + 0.22, x + 0.34, 0.52, 1.5, z - 0.32, z + 0.32, ch); }
    // candidate's chair alone in the middle
    { const [x, z] = CONF_HERO; box(x - 0.25, x + 0.25, 0.42, 0.48, z - 0.25, z + 0.25, wood); box(x - 0.29, x - 0.23, 0.48, 1.15, z - 0.25, z + 0.25, wood); for (const [dx, dz] of [[-0.22, -0.22], [0.22, -0.22], [-0.22, 0.22], [0.22, 0.22]]) box(x + dx - 0.025, x + dx + 0.025, 0, 0.42, z + dz - 0.025, z + dz + 0.025, dark); }
    // east wall: crest banner + flags; side walls: portraits
    U.confSign = canvasPlane(1400, 560, 3.6, 1.44, X1 - 0.05, 2.75, -6.25, -Math.PI / 2);
    redraw(U.confSign, "s", (g, w, h) => { g.fillStyle = "#1f3f72"; g.fillRect(0, 0, w, h); g.strokeStyle = "#e8c45a"; g.lineWidth = 16; g.strokeRect(16, 16, w - 32, h - 32); g.fillStyle = "#e8c45a"; g.textAlign = "center"; g.textBaseline = "middle"; fitFont(g, TX.confSign, w - 120, 190, F); g.fillText(TX.confSign, w / 2, 220); g.fillStyle = "#ffffff"; fitFont(g, TX.confSub, w - 160, 100, F); g.fillText(TX.confSub, w / 2, 410); });
    for (const [z, cols] of [[-9.9, ["#ff9933", "#ffffff", "#138808"]], [-2.6, ["#b5202f", "#1f3f72", "#5aa0e0"]]]) { cyl(X1 - 0.4, 1.1, z, 0.025, 0.03, 2.2, 0xc8a24a, 8); const fl = canvasPlane(300, 200, 0.7, 0.46, X1 - 0.42, 1.9, z + 0.37, -Math.PI / 2); redraw(fl, "f", (g, w, h) => { cols.forEach((c, i) => { g.fillStyle = c; g.fillRect(0, (i * h) / 3, w, h / 3 + 1); }); }); }
    for (const x of [2.4, 5.0, 7.6]) { const pf = canvasPlane(400, 500, 0.7, 0.88, x, 2.3, Z0 + 0.04, 0); box(x - 0.4, x + 0.4, 1.81, 2.79, Z0 + 0.005, Z0 + 0.03, wood2); redraw(pf, "p", (g, w, h) => { g.fillStyle = "#d8d0bc"; g.fillRect(0, 0, w, h); g.fillStyle = "#5f6b3a"; g.beginPath(); g.ellipse(w / 2, h * 0.75, w * 0.36, h * 0.3, 0, 0, 7); g.fill(); g.fillStyle = "#b47a52"; g.beginPath(); g.arc(w / 2, h * 0.38, w * 0.2, 0, 7); g.fill(); g.fillStyle = "#4a5530"; g.fillRect(w * 0.27, h * 0.12, w * 0.46, h * 0.1); }); }
    for (let x = 2.5; x < 9; x += 3) { const t = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.05, 0.08), gm(0xfff8e8, 1.5)); t.position.set(x, HH - 0.06, -6.25); noInk(t); }
  }

  // ================= HOME (open-front living room, north of the hall) =================
  { const X0 = -30, X1 = -18, Z0 = -26, Z1 = -16, HH = 3.2;
    const wallH = tint(P.plasterTex || P.slabTex, 950, "#f0d8b0", 3, 0.3), tileH = tint(P.grimeTileTex || P.slabTex, 951, "#e8e2d4", 2.2, 0.2), fab = toon({ color: 0x6a3a6a }), teakH = tint(P.woodTex, 952, "#7a4a28", 1.1, 0.25);
    box(X0, X1, -0.02, 0.03, Z0, Z1, tileH, false);
    box(X0, X1, 0, HH, Z0 - 0.3, Z0, wallH); box(X0 - 0.3, X0, 0, HH, Z0, Z1, wallH); box(X1, X1 + 0.3, 0, HH, Z0, -19.5, wallH); box(X1, X1 + 0.3, 2.3, HH, -19.5, -17.6, wallH); box(X1, X1 + 0.3, 0, HH, -17.6, Z1, wallH);
    box(X0 - 0.4, X1 + 0.4, HH, HH + 0.2, Z0 - 0.4, Z1 + 0.6, toon({ color: 0xb8a890 })); box(X1 - 0.02, X1 + 0.32, 0, 2.3, -19.5, -19.38, teakH);
    { const dr = box(X1 + 0.05, X1 + 0.12, 0.02, 2.28, -19.4, -18.5, teakH); }
    // back wall: window with sky, curtains; family photo; calendar
    { const wn = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 1.4), gm(0xd8ecff, 1.3)); wn.position.set(-20.6, 1.9, Z0 + 0.02); noInk(wn); for (const x of [-21.8, -19.4]) box(x - 0.04, x + 0.04, 1.2, 2.6, Z0, Z0 + 0.1, white); box(-21.9, -19.3, 1.16, 1.24, Z0, Z0 + 0.12, white); box(-21.9, -19.3, 2.56, 2.64, Z0, Z0 + 0.1, white);
      for (const [a, b] of [[-22.4, -21.8], [-19.4, -18.8]]) box(a, b, 0.9, 2.75, Z0 + 0.06, Z0 + 0.16, toon({ color: 0x2f7a6a })); }
    U.homePhoto = canvasPlane(600, 440, 1.1, 0.8, -25.6, 2.2, Z0 + 0.05, 0); box(-26.2, -25.0, 1.75, 2.65, Z0 + 0.005, Z0 + 0.04, teakH);
    redraw(U.homePhoto, "p", (g, w, h) => { g.fillStyle = "#e8dcc0"; g.fillRect(0, 0, w, h); const P3 = [[0.25, "#c8402f", "#b47a52"], [0.5, "#8ec4ec", "#d9a77c"], [0.75, "#efe6cf", "#b47a52"]]; for (const [x, c, sk] of P3) { g.fillStyle = c; g.beginPath(); g.ellipse(w * x, h * 0.85, w * 0.11, h * 0.25, 0, 0, 7); g.fill(); g.fillStyle = sk; g.beginPath(); g.arc(w * x, h * 0.42, w * 0.075, 0, 7); g.fill(); g.fillStyle = "#1a1210"; g.beginPath(); g.arc(w * x, h * 0.37, w * 0.075, Math.PI, 0); g.fill(); } });
    U.homeCal = canvasPlane(400, 520, 0.5, 0.65, X0 + 0.05, 2.0, -21.0, Math.PI / 2);
    redraw(U.homeCal, "c", (g, w, h) => { g.fillStyle = "#fbf8ee"; g.fillRect(0, 0, w, h); g.fillStyle = "#c8202a"; g.fillRect(0, 0, w, 110); g.fillStyle = "#fff"; g.font = `900 64px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("MARCH", w / 2, 58); g.fillStyle = "#2a2730"; g.font = `700 34px ${F}`; for (let i = 0; i < 30; i++) g.fillText(String(i + 1), 50 + (i % 6) * 60, 170 + Math.floor(i / 6) * 62);
      g.strokeStyle = "#c8202a"; g.lineWidth = 8; g.beginPath(); g.arc(50 + (13 % 6) * 60, 170 + Math.floor(13 / 6) * 62, 28, 0, 7); g.stroke(); g.fillStyle = "#c8202a"; fitFont(g, TX.homeCal, w - 30, 40, F); g.fillText(TX.homeCal, w / 2, h - 40); });
    // sofa (mother), armchair (father), centre table with tea, TV on a cabinet, suitcase by the door, fan
    { const [x, z] = HOME_MOM; box(x - 1.3, x + 1.3, 0.25, 0.45, z - 0.45, z + 0.45, fab); box(x - 1.3, x + 1.3, 0.45, 1.0, z - 0.6, z - 0.4, fab); for (const s2 of [-1, 1]) box(x + s2 * 1.3 - 0.15, x + s2 * 1.3 + 0.15, 0.25, 0.65, z - 0.6, z + 0.45, fab); box(x - 1.25, x + 1.25, 0, 0.25, z - 0.5, z + 0.4, dark); }
    { const [x, z] = HOME_DAD; const fm = toon({ color: 0x8a5a2a }); box(x - 0.4, x + 0.4, 0.25, 0.45, z - 0.4, z + 0.4, fm); box(x + 0.3, x + 0.45, 0.45, 1.05, z - 0.4, z + 0.4, fm); for (const s2 of [-1, 1]) box(x - 0.4, x + 0.4, 0.45, 0.62, z + s2 * 0.42 - 0.06, z + s2 * 0.42 + 0.06, fm); box(x - 0.38, x + 0.38, 0, 0.25, z - 0.38, z + 0.38, dark); }
    box(-24.6, -23.0, 0.42, 0.47, -22.3, -21.5, teakH); for (const [dx, dz] of [[-0.7, -0.35], [0.7, -0.35], [-0.7, 0.35], [0.7, 0.35]]) box(-23.8 + dx - 0.03, -23.8 + dx + 0.03, 0, 0.42, -21.9 + dz - 0.03, -21.9 + dz + 0.03, teakH);
    for (const dx of [-0.25, 0.2]) { cyl(-23.8 + dx, 0.52, -21.9, 0.05, 0.04, 0.1, 0xe8e4da, 12); }
    box(X0, X0 + 0.5, 0, 0.6, -25.2, -23.4, teakH); U.tv = box(X0 + 0.15, X0 + 0.22, 0.75, 1.55, -25.0, -23.6, dark); { const sc = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 0.7), gm(0x6a9ad8, 1.2)); sc.position.set(X0 + 0.23, 1.15, -24.3); sc.rotation.y = Math.PI / 2; noInk(sc); }
    { const sb = toon({ color: 0x2a3a5a }); box(-19.2, -18.6, 0, 0.75, -18.4, -17.9, sb); box(-19.0, -18.8, 0.75, 0.85, -18.25, -18.05, dark); box(-19.6, -19.0, 0, 0.5, -17.6, -17.25, toon({ color: 0x6a4a2a })); }
    { const fan = new THREE.Group(); for (let k = 0; k < 3; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.02, 0.14), toon({ color: 0xe8e4da })); b.position.x = 0.4; const pv = new THREE.Group(); pv.add(b); pv.rotation.y = (k * Math.PI * 2) / 3; fan.add(pv); } fan.position.set(-24, HH - 0.4, -21); scene.add(fan); U.fans.push(fan); cyl(-24, HH - 0.2, -21, 0.015, 0.015, 0.4, dark, 4); }
    // the call-up letter on the centre table (TX.homeLetter)
    U.homeLetter = canvasPlane(600, 420, 0.32, 0.22, -23.5, 0.48, -21.8, 0); U.homeLetter.rotation.set(-Math.PI / 2, 0, 0.2);
    redraw(U.homeLetter, "l", (g, w, h) => { g.fillStyle = "#fbf8ee"; g.fillRect(0, 0, w, h); g.fillStyle = "#1f3f72"; g.fillRect(0, 0, w, 80); g.fillStyle = "#fff"; g.font = `900 44px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; fitFont(g, TX.homeLetter, w - 40, 44, F); g.fillText(TX.homeLetter, w / 2, 42); g.fillStyle = "#c8c2b0"; for (let i = 0; i < 6; i++) g.fillRect(40, 130 + i * 44, w - 80 - (i % 3) * 60, 10); });
    // garden path + a lamp post outside
    box(-25, -23, -0.01, 0.02, -16, -12, concrete, false);
  }

  // ================= LECTURETTE stage (inside the hall, south-east) =================
  { const [px, pz] = PODIUM, Y = STAGE_Y; box(-12.5, -7, 0, Y, 6.5, 10.9, tint(P.woodTex, 960, "#8a5a34", 1.5, 0.25)); box(-12.5, -7, Y - 0.06, Y, 6.42, 6.5, toon({ color: 0xe8c45a }));
    box(px - 0.35, px + 0.35, Y, Y + 1.12, pz - 0.28, pz + 0.28, tint(P.woodTex, 961, "#5a3a22", 1.0, 0.25)); const top = box(px - 0.42, px + 0.42, Y + 1.12, Y + 1.18, pz - 0.36, pz + 0.3, wood);
    const mic = cyl(px, Y + 1.32, pz - 0.2, 0.008, 0.008, 0.3, dark, 6); mic.rotation.x = -0.5; const mh = new THREE.Mesh(new THREE.SphereGeometry(0.035, 10, 8), dark); mh.position.set(px, Y + 1.46, pz - 0.28); addW(mh);
    U.lectCrest = canvasPlane(800, 300, 0.62, 0.23, px, Y + 0.75, pz - 0.29, Math.PI); redraw(U.lectCrest, "c", (g, w, h) => { g.fillStyle = "#1f3f72"; g.fillRect(0, 0, w, h); g.fillStyle = "#e8c45a"; g.font = `900 120px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("SSB", w / 2, h / 2 + 6); });
    // topic stand (board) beside the podium: 4 topic cards, one circled (w.lect)
    cyl(-11.6, (Y + 1.2) / 2 + Y / 2, 8.4, 0.03, 0.03, 1.4, steel, 8); U.lectBoard = canvasPlane(900, 1000, 1.1, 1.22, -11.6, Y + 1.85, 8.38, Math.PI); box(-12.2, -11.0, Y + 1.2, Y + 2.48, 8.4, 8.45, dark);
    U.lectTimer = canvasPlane(500, 220, 0.6, 0.26, -8.0, Y + 1.5, 10.7, Math.PI, true); cyl(-8.0, Y + 0.65, 10.72, 0.025, 0.025, 1.3, steel, 6);
  }

  // ================= stamps (billboards that face the camera) =================
  const mkStamp = (txt, col) => { const m = canvasPlane(1024, 300, 1.9, 0.56, 0, -50, 0, 0, true); redraw(m, txt, (g, w, h) => {
      g.translate(w / 2, h / 2); g.rotate(-0.12); g.fillStyle = "rgba(255,252,240,0.82)"; g.beginPath(); g.roundRect(-w / 2 + 30, -h / 2 + 40, w - 60, h - 80, 26); g.fill(); g.strokeStyle = col; g.lineWidth = 22; g.beginPath(); g.roundRect(-w / 2 + 30, -h / 2 + 40, w - 60, h - 80, 26); g.stroke();
      g.lineWidth = 6; g.beginPath(); g.roundRect(-w / 2 + 52, -h / 2 + 62, w - 104, h - 124, 16); g.stroke();
      g.fillStyle = col; g.font = `900 ${txt.length > 12 ? 118 : 128}px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, 8);
      g.globalCompositeOperation = "destination-out"; for (let i = 0; i < 260; i++) { g.globalAlpha = 0.25 + Math.random() * 0.5; g.fillRect((Math.random() - 0.5) * w, (Math.random() - 0.5) * h, 3 + Math.random() * 8, 2 + Math.random() * 5); } });
    m.renderOrder = 5; m.material.depthTest = false; return m; };
  U.stampPool = { out: [0, 1, 2, 3].map(() => mkStamp(TX.stampOut, "#d8202a")), in: [0, 1, 2].map(() => mkStamp(TX.stampIn, "#1f9a3f")) };

  // ================= per-frame =================
  const drawTicket = (g, w, h, k) => {
    g.fillStyle = "#f6edd6"; g.fillRect(0, 0, w, h); g.fillStyle = "#e8d8b2"; for (let i = 0; i < 30; i++) g.fillRect(0, i * (h / 30), w, 1);
    g.fillStyle = "#c8402f"; g.fillRect(0, 0, w, 120); g.fillStyle = "#fff4dc"; g.font = `900 64px ${F}`; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("INDIAN RAILWAYS  ·  GENERAL", 40, 62);
    g.fillStyle = "#1c1c22"; g.font = `900 150px ${F}`; g.fillText(TX.ticketFrom, 50, 255); const tw = g.measureText(TX.ticketFrom).width; g.font = `900 120px ${F}`; g.fillText("➜", 80 + tw, 250); fitFont(g, TX.ticketTo, w - 400 - tw, 150, F); g.fillText(TX.ticketTo, 235 + tw, 255);
    g.font = `800 62px ${F}`; g.fillStyle = "#3a3a44"; g.fillText(TX.ticketDay, 50, 395); g.fillStyle = "#c8402f"; g.font = `900 104px ${F}`; g.fillText(TX.ticketTime, 600, 395);
    g.setLineDash([16, 12]); g.strokeStyle = "#8a7a5a"; g.lineWidth = 5; g.beginPath(); g.moveTo(w - 150, 130); g.lineTo(w - 150, h - 10); g.stroke(); g.setLineDash([]);
    if (k > 0) { g.save(); g.translate(w / 2 - 40, h - 105); const s = 0.74 * (1 + 1.6 * Math.pow(1 - Math.min(1, k), 3)); g.scale(s, s); g.rotate(-0.16); g.globalAlpha = Math.min(1, k * 2.5);
      g.strokeStyle = "#d8202a"; g.lineWidth = 18; g.beginPath(); g.roundRect(-400, -95, 800, 190, 24); g.stroke(); g.fillStyle = "#d8202a"; g.font = `900 122px ${F}`; g.textAlign = "center"; fitFont(g, TX.ticketStamp, 740, 122, F); g.fillText(TX.ticketStamp, 0, 10);
      g.globalCompositeOperation = "destination-out"; let sd = 7; const R = () => ((sd = (sd * 16807) % 2147483647) / 2147483647); for (let i = 0; i < 300; i++) { g.globalAlpha = 0.3 + R() * 0.5; g.fillRect(-420 + R() * 840, -110 + R() * 220, 3 + R() * 9, 2 + R() * 6); } g.restore(); }
  };
  U.ticket = canvasPlane(1100, 680, 0.62, 0.383, TICKET_AT[0], TICKET_AT[1], TICKET_AT[2], Math.PI / 2 - 0.2);
  U.ticket.renderOrder = 4;
  // small tickets for the other travellers (static)
  const fmt = (s) => `${Math.floor(Math.max(0, s) / 60)}:${String(Math.floor(Math.max(0, s) % 60)).padStart(2, "0")}`;
  return {
    U,
    update(w, f) {
      const cam = w.camPos || [0, 5, 0];
      U.train.position.z = w.train ?? 0;
      for (const fan of U.fans) fan.rotation.y = f * 0.35;
      // clock (2:00 PM, second hand ticks)
      const hr = w.clock ?? 2, sec = Math.floor(f / 30) % 60;
      redraw(U.clock, `${hr}:${sec}`, (g, W, Hh) => { const r = W / 2; g.translate(r, r);
        const fg = g.createRadialGradient(-r * 0.2, -r * 0.25, r * 0.1, 0, 0, r); fg.addColorStop(0, "#fffef8"); fg.addColorStop(0.75, "#f4efe0"); fg.addColorStop(1, "#d9d1bb"); g.fillStyle = fg; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill();
        g.strokeStyle = "#1a1b20"; g.lineWidth = 6; g.beginPath(); g.arc(0, 0, r * 0.9, 0, 7); g.stroke();
        for (let i = 0; i < 60; i++) { g.save(); g.rotate((i / 60) * Math.PI * 2); g.fillStyle = "#1a1b20"; if (i % 5) g.fillRect(-3, -r * 0.89, 6, r * 0.05); else g.fillRect(-9, -r * 0.89, 18, r * 0.11); g.restore(); }
        g.fillStyle = "#1a1b20"; g.font = `700 ${Math.round(r * 0.17)}px Georgia, 'Times New Roman', serif`; g.textAlign = "center"; g.textBaseline = "middle";
        for (let i = 1; i <= 12; i++) { const a = (i / 12) * Math.PI * 2; g.fillText(String(i), Math.sin(a) * r * 0.64, -Math.cos(a) * r * 0.64 + 4); }
        g.font = `700 ${Math.round(r * 0.06)}px ${F}`; g.fillStyle = "#6a6458"; g.fillText("SSB JN.", 0, r * 0.22); g.font = `600 ${Math.round(r * 0.045)}px ${F}`; g.fillText("QUARTZ", 0, r * 0.31);
        const hand = (a, l, tail, wd, c, sh = true) => { g.save(); g.rotate(a); if (sh) { g.save(); g.translate(6, 8); g.fillStyle = "rgba(0,0,0,0.22)"; g.beginPath(); g.moveTo(-wd / 2, tail); g.lineTo(-wd * 0.18, -l); g.lineTo(wd * 0.18, -l); g.lineTo(wd / 2, tail); g.fill(); g.restore(); }
          g.fillStyle = c; g.beginPath(); g.moveTo(-wd / 2, tail); g.lineTo(-wd * 0.18, -l); g.lineTo(wd * 0.18, -l); g.lineTo(wd / 2, tail); g.fill(); g.restore(); };
        hand(((hr % 12) / 12) * Math.PI * 2, r * 0.5, r * 0.1, 30, "#15161a"); hand(0, r * 0.78, r * 0.12, 22, "#15161a");
        g.save(); g.rotate((sec / 60) * Math.PI * 2); g.fillStyle = "#c81e28"; g.fillRect(-3, -r * 0.82, 6, r * 1.0); g.beginPath(); g.arc(0, r * 0.14, 16, 0, 7); g.fill(); g.restore();
        g.fillStyle = "#15161a"; g.beginPath(); g.arc(0, 0, 22, 0, 7); g.fill(); g.fillStyle = "#c81e28"; g.beginPath(); g.arc(0, 0, 10, 0, 7); g.fill();
        g.save(); g.beginPath(); g.arc(0, 0, r, 0, 7); g.clip(); g.rotate(-0.6); const gl = g.createLinearGradient(-r, 0, r, 0); gl.addColorStop(0.18, "rgba(255,255,255,0)"); gl.addColorStop(0.3, "rgba(255,255,255,0.32)"); gl.addColorStop(0.42, "rgba(255,255,255,0)"); gl.addColorStop(0.55, "rgba(255,255,255,0.12)"); gl.addColorStop(0.6, "rgba(255,255,255,0)"); g.fillStyle = gl; g.fillRect(-r, -r, 2 * r, 2 * r); g.restore();
        const ig = g.createRadialGradient(0, 0, r * 0.82, 0, 0, r); ig.addColorStop(0, "rgba(0,0,0,0)"); ig.addColorStop(1, "rgba(0,0,0,0.28)"); g.fillStyle = ig; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); });
      // IO room: wall clock (TX.ioClock) + PIQ file (w.piq = line circled, 0 = none)
      redraw(U.ioClock, "c" + sec, (g, W, Hh) => { const r = W / 2; g.translate(r, r); g.fillStyle = "#fbf8ee"; g.beginPath(); g.arc(0, 0, r * 0.96, 0, 7); g.fill(); g.strokeStyle = "#2a1f16"; g.lineWidth = 16; g.stroke();
        g.fillStyle = "#1a1b20"; for (let i = 0; i < 12; i++) { g.save(); g.rotate((i / 12) * Math.PI * 2); g.fillRect(-6, -r * 0.86, 12, r * 0.14); g.restore(); }
        const hh = TX.ioClock % 12; g.strokeStyle = "#15161a"; g.lineCap = "round"; g.lineWidth = 18; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.sin((hh / 12) * 6.283) * r * 0.45, -Math.cos((hh / 12) * 6.283) * r * 0.45); g.stroke();
        g.lineWidth = 11; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, -r * 0.7); g.stroke(); g.strokeStyle = "#c81e28"; g.lineWidth = 5; g.beginPath(); g.moveTo(0, r * 0.12); g.lineTo(Math.sin((sec / 60) * 6.283) * r * 0.78, -Math.cos((sec / 60) * 6.283) * r * 0.78); g.stroke(); });
      const pq = w.piq ?? 0; redraw(U.piq, "q" + pq, (g, W, Hh) => { g.fillStyle = "#fbf8ee"; g.fillRect(0, 0, W, Hh); g.fillStyle = "#1f3f72"; g.fillRect(0, 0, W, 130); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; fitFont(g, TX.piqTitle, W - 80, 84, F); g.fillText(TX.piqTitle, 40, 68);
        g.fillStyle = "#2a2730"; g.font = `800 46px ${F}`; g.fillText(TX.piqName, 40, 190); g.fillStyle = "#c8c2b0"; g.fillRect(40, 225, W - 80, 4);
        (TX.piq || []).slice(0, 6).forEach((t, i) => { const y = 300 + i * 120; g.fillStyle = "#2a2730"; fitFont(g, t, W - 90, 50, F); g.fillText(t, 44, y); g.fillStyle = "#d8d2c0"; g.fillRect(40, y + 40, W - 80, 3);
          if (pq === i + 1) { g.strokeStyle = "#d8202a"; g.lineWidth = 12; g.beginPath(); g.ellipse(W / 2, y, W / 2 - 14, 58, -0.03, 0, 7); g.stroke(); } }); });
      // lecturette: topic cards (w.lect = card picked, 0 none) + 3:00 timer (w.lectT seconds)
      const lc = w.lect ?? 0; redraw(U.lectBoard, "l" + lc + "_" + Math.floor(w.lectT ?? 180), (g, W, Hh) => { g.fillStyle = "#24402e"; g.fillRect(0, 0, W, Hh); g.fillStyle = "#f4f2ea"; g.textAlign = "center"; g.textBaseline = "middle"; fitFont(g, TX.lectTopic, W - 80, 96, F); g.fillText(TX.lectTopic, W / 2, 90); const lt2 = w.lectT ?? 180; g.fillStyle = lt2 < 30 ? "#ff5a4a" : "#ffd23a"; g.font = `900 92px ${F}`; g.fillText(fmt(lt2), W / 2, Hh - 70);
        (TX.lectCards || []).slice(0, 4).forEach((t, i) => { const y = 250 + i * 190; g.fillStyle = lc === i + 1 ? "#ffd23a" : "#f4f2ea"; g.fillRect(70, y - 70, W - 140, 140); g.fillStyle = "#1c1c22"; fitFont(g, t, W - 200, 70, F); g.fillText(t, W / 2, y + 4); if (lc === i + 1) { g.strokeStyle = "#ff4a3a"; g.lineWidth = 14; g.strokeRect(56, y - 84, W - 112, 168); } }); });
      const lt = w.lectT ?? 180; redraw(U.lectTimer, "t" + Math.floor(lt), (g, W, Hh) => { g.fillStyle = "rgba(16,16,22,0.88)"; g.beginPath(); g.roundRect(0, 0, W, Hh, 30); g.fill(); g.fillStyle = lt < 30 ? "#ff5a4a" : "#ffffff"; g.font = `900 140px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(fmt(lt), W / 2, Hh / 2 + 8); });
      // ticket + stamp
      const tk = w.ticket ? Math.round((w.ticket.stamp ?? 0) * 20) / 20 : 0;
      redraw(U.ticket, "t" + tk, (g, W, Hh) => drawTicket(g, W, Hh, tk));
      // PPDT timer
      const ts = w.timer ?? 240; redraw(U.timer, "tm" + Math.floor(ts), (g, W, Hh) => { g.fillStyle = "rgba(16,16,22,0.86)"; g.beginPath(); g.roundRect(0, 0, W, Hh, 36); g.fill(); g.strokeStyle = ts < 30 ? "#ff4a3a" : "#ffd23a"; g.lineWidth = 10; g.stroke();
        g.fillStyle = ts < 30 ? "#ff5a4a" : "#ffffff"; g.font = `900 150px ${F}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(fmt(ts), W / 2, Hh / 2 + 8); });
      // blackboard
      const bd = w.board ?? 0; redraw(U.board, "b" + bd, (g, W, Hh) => { g.fillStyle = "#24402e"; g.fillRect(0, 0, W, Hh); g.fillStyle = "rgba(255,255,255,0.05)"; let sd = 3; const R = () => ((sd = (sd * 16807) % 2147483647) / 2147483647); for (let i = 0; i < 40; i++) g.fillRect(R() * W, R() * Hh, 200, 30);
        g.textAlign = "left"; g.textBaseline = "middle"; g.font = `900 118px ${F}`;
        const cross = (x, y) => { g.strokeStyle = "#ff4a3a"; g.lineWidth = 30; g.lineCap = "round"; g.beginPath(); g.moveTo(x - 55, y - 55); g.lineTo(x + 55, y + 55); g.moveTo(x + 55, y - 55); g.lineTo(x - 55, y + 55); g.stroke(); };
        const tick = (x, y) => { g.strokeStyle = "#5aff7a"; g.lineWidth = 32; g.lineCap = "round"; g.beginPath(); g.moveTo(x - 60, y); g.lineTo(x - 14, y + 50); g.lineTo(x + 66, y - 60); g.stroke(); };
        const BL = (TX.board || []).map((t) => String(t).split("|")), bfit = (t) => fitFont(g, t, W - 330, 118, F);
        if (bd >= 1 && BL[0]) { g.fillStyle = "#f4f2ea"; bfit(BL[0][0]); g.fillText(BL[0][0], 60, 130); if (BL[0][1]) { bfit(BL[0][1]); g.fillText(BL[0][1], 60, 270); } cross(W - 150, 200); }
        if (bd >= 2 && BL[1]) { g.fillStyle = "#fff6b0"; bfit(BL[1][0]); g.fillText(BL[1][0], 60, 600); if (BL[1][1]) { bfit(BL[1][1]); g.fillText(BL[1][1], 60, 740); } tick(W - 150, 680); g.strokeStyle = "rgba(255,240,150,0.9)"; g.lineWidth = 10; g.beginPath(); g.moveTo(60, 820); g.lineTo(780, 815); g.stroke(); } });
      // end screen (portrait LED)
      const ek = Math.round((w.endk ?? 0) * 10) / 10;
      if (w.scr != null && w.scr >= 0 && U.scrImgs.length && ek <= 0) redraw(U.endS, "s" + w.scr, (g, W, Hh) => { const im = U.scrImgs[w.scr % U.scrImgs.length]; g.fillStyle = "#0a0c12"; g.fillRect(0, 0, W, Hh);
          const ih = Hh - 60, iw = ih * (im.naturalWidth / Math.max(1, im.naturalHeight)), x = (W - iw) / 2; g.save(); g.beginPath(); g.roundRect(x - 14, 16, iw + 28, ih + 28, 60); g.fillStyle = "#1c1e26"; g.fill(); g.beginPath(); g.roundRect(x, 30, iw, ih, 46); g.clip(); g.drawImage(im, x, 30, iw, ih); g.restore(); });
      else redraw(U.endS, "e" + ek, (g, W, Hh) => { const gr = g.createLinearGradient(0, 0, 0, Hh); gr.addColorStop(0, "#14203a"); gr.addColorStop(1, "#0a1020"); g.fillStyle = gr; g.fillRect(0, 0, W, Hh);
        g.textAlign = "center"; g.textBaseline = "middle"; g.globalAlpha = Math.min(1, ek * 2);
        g.fillStyle = "#ffffff"; g.font = `900 150px ${F}`; fitFont(g, TX.endTop, W - 120, 150, F); g.fillText(TX.endTop, W / 2, 230);
        g.save(); g.translate(W / 2, 520); const sc = 1 + 0.05 * Math.sin(ek * 12); g.scale(sc, sc); g.fillStyle = "#ffd23a"; g.beginPath(); g.roundRect(-430, -170, 860, 340, 60); g.fill(); g.fillStyle = "#14203a"; fitFont(g, TX.endWord, 780, 240, F); g.fillText(TX.endWord, 0, 16); g.restore();
        g.globalAlpha = Math.max(0, Math.min(1, ek * 2 - 0.6)); g.fillStyle = "#cfe0ff"; (TX.endLines || []).slice(0, 3).forEach((t, i) => { fitFont(g, t, W - 120, 92, F); g.fillText(t, W / 2, 860 + i * 130); });
        fitFont(g, TX.endBottom, W - 120, 100, F); g.fillStyle = "#7affa0"; g.fillText(TX.endBottom, W / 2, 1340); g.globalAlpha = 1; });
      // stamps facing the camera
      const pools = { out: [...U.stampPool.out], in: [...U.stampPool.in] };
      for (const arr of Object.values(U.stampPool)) for (const m of arr) m.visible = false;
      for (const s of w.stamps || []) { const m = pools[s.kind].shift(); if (!m) continue; const k = Math.max(0, Math.min(1, s.k)); if (k <= 0) continue;
        m.visible = true; m.position.set(...s.at); m.lookAt(cam[0], cam[1], cam[2]); const sc = (s.size || 1) * (1 + 1.4 * Math.pow(1 - k, 3)); m.scale.setScalar(sc); m.material.opacity = Math.min(1, k * 2.2); }
    },
  };
};

