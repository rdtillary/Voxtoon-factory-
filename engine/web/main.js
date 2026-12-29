// "Scrap Wood" engine: toon world + ink + grade + lens blur + canvas character cards, native 1440x2560.
import * as THREE from "three";
import * as T from "./toon.js";
import * as P from "./paint.js";
import { frameState, TOTAL, XF } from "./story.js";
import { FXK, FXKSIZE } from "./fxkit.js";
import { buildSets } from "./sets_ssb.js";
import { PLAN, TEXTS } from "./plan.js";
import { buildIOPro } from "./io_pro.js";
import { buildStorySets } from "./story_sets.js";
import { FX12 as FXA, FX12SIZE as FXAS } from "./fx12.js";
import { FX13, FX13SIZE } from "./fx13.js";
import { FX14, FX14SIZE } from "./fx14.js";
import { FX15, FX15SIZE } from "./fx15.js";
import { FX16, FX16SIZE } from "./fx16.js";
import { FX17, FX17SIZE } from "./fx17.js";
import { FX18, FX18SIZE } from "./fx18.js";
import { FX19, FX19SIZE } from "./fx19.js";
import { FX20, FX20SIZE } from "./fx20.js";
import { FX21, FX21SIZE } from "./fx21.js";
import { FX22, FX22SIZE } from "./fx22.js";
import { FX23, FX23SIZE } from "./fx23.js";
import { FX24, FX24SIZE } from "./fx24.js";
const FX12 = { ...FXA, ...FX13, ...FX14, ...FX15, ...FX16, ...FX17, ...FX18, ...FX19, ...FX20, ...FX21, ...FX22, ...FX23, ...FX24 }, FX12SIZE = { ...FXAS, ...FX13SIZE, ...FX14SIZE, ...FX15SIZE, ...FX16SIZE, ...FX17SIZE, ...FX18SIZE, ...FX19SIZE, ...FX20SIZE, ...FX21SIZE, ...FX22SIZE, ...FX23SIZE, ...FX24SIZE };

// FORMAT: frame size from render.mjs (format.json); PX scales line widths by the short side
const W = window.FMT?.w ?? 1440, H = window.FMT?.h ?? 2560, PX = Math.min(W, H) / 1080;
const NOINK = 1;
const canvas = document.createElement("canvas");
canvas.width = W; canvas.height = H;
document.body.appendChild(canvas);
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: "high-performance" });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.LinearSRGBColorSpace;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 3000);
camera.layers.enableAll();
scene.fog = new THREE.Fog(0xb8d0ec, 80, 900);

// ---------- materials ----------
const grad = (() => { const d = new Uint8Array([30, 96, 196, 255]); const t = new THREE.DataTexture(d, 4, 1, THREE.RedFormat); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
const ctex = (c, rep = true) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; };
const toon = (opts) => new THREE.MeshToonMaterial({ gradientMap: grad, ...opts });
const triToon = (tex, scale, color = 0xffffff, extra = {}) => {
  const m = toon({ color, ...extra });
  m.customProgramCacheKey = () => "tri";
  m.onBeforeCompile = (sh) => {
    sh.uniforms.tTri = { value: tex }; sh.uniforms.triS = { value: 1 / scale };
    sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vTP; varying vec3 vTN;")
      .replace("#include <worldpos_vertex>", "#include <worldpos_vertex>\n vTP = (modelMatrix * vec4(transformed, 1.0)).xyz; vTN = normalize(mat3(modelMatrix) * objectNormal);");
    sh.fragmentShader = sh.fragmentShader.replace("#include <common>", "#include <common>\nuniform sampler2D tTri; uniform float triS; varying vec3 vTP; varying vec3 vTN;")
      .replace("#include <map_fragment>", `{
        vec3 bw = pow(abs(vTN), vec3(4.0)); bw /= (bw.x + bw.y + bw.z);
        vec3 tc = texture2D(tTri, vTP.zy * triS).rgb * bw.x + texture2D(tTri, vTP.xz * triS).rgb * bw.y + texture2D(tTri, vTP.xy * triS).rgb * bw.z;
        vec3 ta = textureLod(tTri, vec2(0.5), 12.0).rgb;
        tc = mix(tc, ta, smoothstep(70.0, 320.0, distance(vTP, cameraPosition)) * 0.85);
        diffuseColor.rgb *= tc; }`);
  };
  return m;
};
const T_ = (fn, ...a) => ctex(fn(...a));
const MAT = {
  grass: triToon(T_(P.grassTex, 3, 1024, "#86a84f"), 14), leafO: toon({ color: 0xe0782e }), leafR: toon({ color: 0xc9402f }), leafY: toon({ color: 0xe8b43a }),
  trunk: triToon(T_(P.woodTex, 7, 512, "#6a4a36"), 1.5), brick: triToon(T_(P.brickTex, 31, 512, "#a0604c"), 1.6), brick2: triToon(T_(P.brickTex, 38, 512, "#8a4a3e"), 1.6),
  asphalt: triToon(T_(P.asphaltTex, 32), 7), slab: triToon(T_(P.slabTex, 33, 512, "#d6d0c2"), 1.7), curb: toon({ color: 0xe6e0d2 }), iron: toon({ color: 0x2c303a }),
  floor: triToon(T_(P.woodTex, 62, 512, "#9a7a5c"), 2.2), wallIn: triToon(T_(P.wallpaperTex, 35, 512, "#dcd6c6"), 3), brickIn: triToon(T_(P.brickTex, 39, 512, "#a88272"), 1.6),
  walnut: triToon(T_(P.woodTex, 71, 512, "#7a4a2a"), 1.4), oak: triToon(T_(P.woodTex, 72, 512, "#b8946c"), 1.4), cherry: triToon(T_(P.woodTex, 73, 512, "#a2523a"), 1.4), maple: triToon(T_(P.woodTex, 74, 512, "#cdb08a"), 1.4),
  scrap: triToon(T_(P.woodTex, 75, 512, "#c6a27a"), 0.6), cream: toon({ color: 0xf4efe2 }), steel: toon({ color: 0x9aa4ae }), dark: toon({ color: 0x23262f }),
  snow: toon({ color: 0xf4f6fa }), hill: toon({ color: 0x8c9cc0 }), hill2: toon({ color: 0x9aa9c8 }), concrete: triToon(T_(P.slabTex, 81, 512, "#b8b4ac"), 3),
  // FOURPASS ENV: real-set surfaces (texture + wear), use these instead of flat colours on big surfaces
  steelPanel: triToon(T_(P.steelTex, 91, 1024, "#6e7680"), 2.4), corrugated: triToon(T_(P.corrugTex, 92, 512, "#8a929a"), 1.2), plaster: triToon(T_(P.plasterTex, 93, 1024, "#d8ccb4"), 3.2),
  grimeTile: triToon(T_(P.grimeTileTex, 94, 1024, "#e6e2d6"), 2.4), grimeConcrete: triToon(ctex(P.grime(P.slabTex(95, 1024, "#bdb6a8"), 96, 0.8)), 3),
  carpet: triToon(T_(P.flatTex, 52, 256, "#5a6a84"), 4), part: triToon(T_(P.flatTex, 53, 256, "#8a9ab4"), 2),
};
const winMat = new THREE.MeshBasicMaterial({ color: 0x9fc3df });
const world = [];
const addW = (mesh, cast = true, recv = true) => { mesh.castShadow = cast; mesh.receiveShadow = recv; mesh.layers.set(0); scene.add(mesh); world.push(mesh); return mesh; };
const box = (x0, x1, y0, y1, z0, z1, mat, cast = true) => { const m = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), mat); m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); return addW(m, cast, true); };
const cyl = (x, y, z, rt, rb, h, mat, seg = 16, cast = true) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), typeof mat === "number" ? toon({ color: mat }) : mat); m.position.set(x, y, z); return addW(m, cast, true); };
const sph = (x, y, z, r, mat, sx = 1, sy = 1, sz = 1) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(r, 2), typeof mat === "number" ? toon({ color: mat }) : mat); m.position.set(x, y, z); m.scale.set(sx, sy, sz); return addW(m); };
const grp = (g) => { g.traverse((o) => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; world.push(o); } }); scene.add(g); return g; };
const gbox = (g, x0, x1, y0, y1, z0, z1, mat) => { const o = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), mat); o.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); g.add(o); return o; };
const rnd = P.rng(77);
const noInk = (m) => { m.layers.set(NOINK); const i = world.indexOf(m); if (i >= 0) world.splice(i, 1); return m; };
// sign with a painted face (unlit)
const signTex = (draw, w = 1024, h = 256) => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); return ctex(c, false); };
const signM = (tex, x, y, z, w, h, ry = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex })); m.position.set(x, y, z); m.rotation.y = ry; scene.add(m); return m; };

// ---------- SEATS (real furniture under seated characters) ----------
const weaveTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const g = c.getContext("2d"); g.fillStyle = "#c9a66b"; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 16; i++) for (let j = 0; j < 16; j++) { g.fillStyle = (i + j) % 2 ? "#b08a50" : "#dcbc82"; g.fillRect(i * 16 + 1, j * 16 + 1, 14, 14); g.fillStyle = "rgba(60,40,20,0.35)"; g.fillRect(i * 16, j * 16 + ((i + j) % 2 ? 0 : 14), 16, 2); }
  return ctex(c); })();
const SEATM = { wood: triToon(T_(P.woodTex, 81, 512, "#8a6440"), 0.7), dark: triToon(T_(P.woodTex, 82, 512, "#5a3e28"), 0.7), weave: triToon(weaveTex, 0.5), metal: toon({ color: 0x6a7078 }), stone: triToon(T_(P.slabTex, 83, 512, "#b6b0a4"), 1.2), jute: triToon(T_(P.flatTex, 84, 256, "#b89a62"), 0.6) };
const seatPool = new Map();
const makeSeat = (kind) => {
  const g = new THREE.Group(), b = (x0, x1, y0, y1, z0, z1, m) => gbox(g, x0, x1, y0, y1, z0, z1, m);
  const leg = (x, z, h, r = 0.025, m = SEATM.dark) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 1.15, h, 8), m); o.position.set(x, h / 2, z); g.add(o); };
  if (kind === "stool") { const t = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.19, 0.05, 20), SEATM.wood); t.position.y = 0.415; g.add(t); for (const a of [0, 2.1, 4.2]) leg(Math.cos(a) * 0.14, Math.sin(a) * 0.14, 0.4); }
  else if (kind === "crate") { b(-0.3, 0.3, 0, 0.42, -0.22, 0.22, SEATM.wood); for (const y of [0.13, 0.28]) b(-0.305, 0.305, y, y + 0.025, -0.225, 0.225, SEATM.dark); b(-0.31, 0.31, 0.42, 0.44, -0.23, 0.23, SEATM.dark); }
  else if (kind === "bench") { b(-0.8, 0.8, 0.4, 0.45, -0.2, 0.2, SEATM.wood); for (const x of [-0.65, 0.65]) b(x - 0.04, x + 0.04, 0, 0.4, -0.16, 0.16, SEATM.dark); }
  else if (kind === "charpai") { b(-0.95, 0.95, 0.38, 0.43, -0.48, 0.48, SEATM.weave); for (const z of [-0.5, 0.5]) b(-1.0, 1.0, 0.36, 0.45, z - 0.04, z + 0.04, SEATM.dark); for (const x of [-1.0, 1.0]) b(x - 0.04, x + 0.04, 0.36, 0.45, -0.5, 0.5, SEATM.dark); for (const x of [-0.95, 0.95]) for (const z of [-0.45, 0.45]) leg(x, z, 0.4, 0.045); }
  else if (kind === "chair") { b(-0.23, 0.23, 0.4, 0.45, -0.22, 0.22, SEATM.wood); b(-0.23, 0.23, 0.45, 0.95, -0.24, -0.2, SEATM.wood); for (const x of [-0.2, 0.2]) for (const z of [-0.19, 0.19]) leg(x, z, 0.4); }
  else if (kind === "barber") { const red = toon({ color: 0xb8283a }), chrome = toon({ color: 0xc8ccd4 }); b(-0.26, 0.26, 0.4, 0.5, -0.24, 0.24, red); b(-0.26, 0.26, 0.5, 1.15, -0.3, -0.2, red); b(-0.12, 0.12, 1.18, 1.38, -0.31, -0.25, red); for (const x of [-0.3, 0.3]) b(x - 0.04, x + 0.04, 0.6, 0.66, -0.24, 0.2, chrome); { const o = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.08, 0.4, 12), chrome); o.position.y = 0.2; g.add(o); const d = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.32, 0.04, 20), chrome); d.position.y = 0.02; g.add(d); } b(-0.2, 0.2, 0.1, 0.14, 0.2, 0.42, chrome); }
  else if (kind === "step") { b(-0.6, 0.6, 0, 0.43, -0.3, 0.3, SEATM.stone); }
  else if (kind === "sack") { const o = new THREE.Mesh(new THREE.SphereGeometry(0.3, 16, 10), SEATM.jute); o.scale.set(1.1, 0.72, 0.8); o.position.y = 0.21; g.add(o); }
  grp(g); return g;
};
const glowMat = (hex, k = 1.7) => { const m = new THREE.MeshBasicMaterial({ color: hex }); m.color.multiplyScalar(k); return m; };
const glowify = (mesh, k = 1.6) => { mesh.material.color.setScalar(k); return mesh; };
const ndCardMat = (map, pullU, sharpU = { value: 0 }) => new THREE.ShaderMaterial({
  uniforms: { map: { value: map }, uPull: pullU, uSharp: sharpU }, side: THREE.DoubleSide,
  vertexShader: "uniform float uPull; varying vec2 vUv; varying float vZ; void main(){ vUv = uv; vec4 mv = modelViewMatrix * vec4(position,1.0); float d = length(mv.xyz); mv.xyz *= max(0.15, (d - uPull) / d); vZ = -mv.z; gl_Position = projectionMatrix * mv; }",
  fragmentShader: "uniform sampler2D map; uniform float uSharp; varying vec2 vUv; varying float vZ; void main(){ if (texture2D(map, vUv).a < 0.5) discard; gl_FragColor = vec4(0.0, 0.3 * uSharp, 0.0, vZ); }",
});
// PRO SETS: a reel whose shots are all iop_* builds only the realistic IO room (io_pro.js)
const PRO = !!(PLAN && PLAN.pro);
if (PRO || (PLAN && PLAN.caps)) { for (const [n, u] of [["Cinzel", "Cinzel.ttf"], ["CapInter", "InterDisplay-Black.otf"], ["CapMont", "Montserrat.ttf"]]) { const ff = new FontFace(n, `url(./fonts/${u})`, n !== "CapInter" ? { weight: "400 900" } : {}); document.fonts.add(await ff.load()); } }
const IOROOM = PRO && PLAN.story ? buildStorySets({ THREE, scene, world, renderer, camera, ndCardMat, NOINK, TEXTS }) : PRO ? buildIOPro({ THREE, scene, world, renderer, camera, ndCardMat, NOINK, TEXTS, cast: PLAN.cast3d ? "3d" : "2d" }) : null;
const SETS = PRO ? { update() {} } : buildSets({ THREE, P, scene, world, addW, box, cyl, sph, grp, gbox, MAT, toon, triToon, ctex, T_, winMat, signTex, signM, rnd, NOINK, glowMat, glowify });
// ---------- sky + clouds ----------
const skyMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { top: { value: new THREE.Color() }, mid: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() }, sunSize: { value: 0 }, stars: { value: 0 } },
  vertexShader: "varying vec3 vD; void main(){ vD = normalize(position); vec4 p = projectionMatrix * modelViewMatrix * vec4(position,1.0); gl_Position = p.xyww; }",
  fragmentShader: `uniform vec3 top; uniform vec3 mid; uniform vec3 hor; uniform vec3 sunDir; uniform vec3 sunCol; uniform float sunSize; uniform float stars; varying vec3 vD;
  float h3(vec3 p){ return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453); }
  void main(){ float h = clamp(vD.y, 0.0, 1.0); vec3 c = mix(mix(hor, mid, smoothstep(0.0, 0.22, h)), top, smoothstep(0.18, 0.85, h));
    float s = max(dot(normalize(vD), sunDir), 0.0); c += sunCol * (pow(s, 12.0) * 0.35 + smoothstep(1.0 - sunSize, 1.0 - sunSize * 0.7, s) * 2.0);
    if (stars > 0.0) { vec3 q = floor(normalize(vD) * 420.0); float st = step(0.9975, h3(q)) * smoothstep(0.05, 0.3, h); c += vec3(st) * stars * 0.9; }
    gl_FragColor = vec4(c, 1.0); }`,
});
const sky = new THREE.Mesh(new THREE.SphereGeometry(2000, 32, 16), skyMat);
sky.layers.set(NOINK); sky.renderOrder = -1; sky.frustumCulled = false; scene.add(sky);
const clouds = [];
for (let i = 0; i < 12; i++) {
  const t = ctex(P.cloudCanvas(i + 3), false);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.5), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, fog: false }));
  const a = (i / 12) * Math.PI * 2 + 0.3, r = 850 + (i % 3) * 120;
  m.userData.base = [Math.cos(a) * r, 160 + (i % 4) * 45, Math.sin(a) * r]; m.scale.setScalar(260 + (i % 3) * 90);
  m.layers.set(NOINK); scene.add(m); clouds.push(m);
}
// falling snow / dust particles (screen-near points)
const flakeG = new THREE.BufferGeometry(); { const n = 1600, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { a[i * 3] = rnd(); a[i * 3 + 1] = rnd(); a[i * 3 + 2] = rnd(); } flakeG.setAttribute("position", new THREE.BufferAttribute(a, 3)); }
const flakeMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uT: { value: 0 }, uC: { value: new THREE.Vector3() }, uBox: { value: new THREE.Vector3(30, 14, 30) }, uSize: { value: 14 }, uCol: { value: new THREE.Color(1, 1, 1) }, uFall: { value: 1 }, uA: { value: 1 } },
  vertexShader: "uniform float uT; uniform vec3 uC; uniform vec3 uBox; uniform float uSize; uniform float uFall; void main(){ vec3 p = position; p.y = fract(p.y - uT * uFall * (0.6 + 0.4 * p.x)); p.x = fract(p.x + 0.03 * sin(uT * 6.0 + p.z * 40.0)); vec3 w = uC + (p - 0.5) * uBox; w.y = uC.y + (p.y - 0.4) * uBox.y; vec4 mv = modelViewMatrix * vec4(w, 1.0); gl_PointSize = uSize / max(0.5, -mv.z); gl_Position = projectionMatrix * mv; }",
  fragmentShader: "uniform vec3 uCol; uniform float uA; void main(){ vec2 d = gl_PointCoord - 0.5; float a = smoothstep(0.5, 0.2, length(d)); if (a < 0.02) discard; gl_FragColor = vec4(uCol, a * uA); }" });
const flakes = new THREE.Points(flakeG, flakeMat); flakes.frustumCulled = false; flakes.layers.set(NOINK); scene.add(flakes);

// ---------- lights ----------
const hemi = new THREE.HemisphereLight(0xffffff, 0xffffff, 1); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xffffff, 1);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.03;
scene.add(sun); scene.add(sun.target);

// ---------- cards ----------
const SC = 0.00225;
// FOURPASS: shared uniforms for card shading (set per frame from the sun as the camera sees it)
const shadeU = { uL: { value: new THREE.Vector3() }, uTx: { value: new THREE.Vector2(1 / 2000, 1 / 2300) }, uRimC: { value: new THREE.Color(1, 0.96, 0.88) }, uShC: { value: new THREE.Color(0.72, 0.74, 0.9) }, uRimK: { value: 1 } };
const LOOK4 = () => !window.CLASSIC;
// ---------- GLOW (2026-11-15 #7): practical lights on faces + set, light beams ----------
const GLOWN = 4;
const glowPL = Array.from({ length: GLOWN }, () => { const l = new THREE.PointLight(0xffffff, 0, 6, 2); l.castShadow = false; scene.add(l); return l; });
const beamGeo = (() => { const g = new THREE.ConeGeometry(1, 1, 32, 1, true); g.translate(0, -0.5, 0); return g; })();
const beams = Array.from({ length: GLOWN }, () => { const m = new THREE.Mesh(beamGeo, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false,
  uniforms: { uC: { value: new THREE.Color() }, uA: { value: 0.3 } },
  vertexShader: "varying float vY; varying vec3 vN; varying vec3 vV; void main(){ vY = position.y; vec4 mv = modelViewMatrix * vec4(position,1.0); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }",
  fragmentShader: "uniform vec3 uC; uniform float uA; varying float vY; varying vec3 vN; varying vec3 vV; void main(){ float e = abs(dot(normalize(vN), normalize(vV))); float t = clamp(-vY, 0.0, 1.0); float a = 2.2 * uA * (1.0 - t) * smoothstep(0.0, 0.7, e) * smoothstep(0.0, 0.06, t); gl_FragColor = vec4(uC * a, 1.0); }" }));
  m.layers.set(NOINK); m.visible = false; m.renderOrder = 5; scene.add(m); return m; });
const glowCol = (c) => (Array.isArray(c) ? c : [1, 0.85, 0.5]);
const cards = new Map();
const drawFn = { front: (p, a) => T.personFront(p, a.outfit, a.opts), side: (p, a) => T.personSide(p, a.outfit, a.opts), dog: (p, a) => T.dogSide(p, a.outfit, a.opts), elephant: (p, a) => T.elephantSide(p, a.opts) };
const blobTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 128; T.fxBlob(new T.Pen(c.getContext("2d")), "#7d7f96"); return ctex(c, false); })();
const multiply = (map) => new THREE.MeshBasicMaterial({ map, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.ZeroFactor, blendDst: THREE.SrcColorFactor, fog: false, polygonOffset: true, polygonOffsetFactor: -2 });
const getCard = (id, DW, DH, sc) => {
  let c = cards.get(id);
  if (c && c.DW === DW && c.DH === DH && c.sc === sc) return c;
  if (c) { scene.remove(c.mesh); scene.remove(c.blob); if (c.proxy) scene.remove(c.proxy); c.tex.dispose(); }
  const cv = document.createElement("canvas"); cv.width = Math.round(DW * sc); cv.height = Math.round(DH * sc);
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const geo = new THREE.PlaneGeometry(DW * SC, DH * SC); geo.translate(0, (DH * SC) / 2 - 25 * SC, 0);
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.5, side: THREE.DoubleSide });
  const pullU = { value: 0.3 };
  const glowU = { uGd: { value: Array.from({ length: 4 }, () => new THREE.Vector4()) }, uGc: { value: Array.from({ length: 4 }, () => new THREE.Color(0, 0, 0)) } };
  mat.customProgramCacheKey = () => "cardpull";
  mat.onBeforeCompile = (sh) => { sh.uniforms.uPull = pullU; sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nuniform float uPull;").replace("#include <project_vertex>", "#include <project_vertex>\n{ float d = length(mvPosition.xyz); mvPosition.xyz *= max(0.15, (d - uPull) / d); gl_Position = projectionMatrix * mvPosition; }"); sh.uniforms.uL = shadeU.uL; sh.uniforms.uTx = shadeU.uTx; sh.uniforms.uRimC = shadeU.uRimC; sh.uniforms.uShC = shadeU.uShC; sh.uniforms.uRimK = shadeU.uRimK; sh.uniforms.uGd = glowU.uGd; sh.uniforms.uGc = glowU.uGc;
    sh.fragmentShader = sh.fragmentShader.replace("#include <common>", "#include <common>\nuniform vec3 uL; uniform vec2 uTx; uniform vec3 uRimC; uniform vec3 uShC; uniform float uRimK; uniform vec4 uGd[4]; uniform vec3 uGc[4];")
      .replace("#include <map_fragment>", `#include <map_fragment>
 diffuseColor.rgb *= mix(0.8, 1.0, smoothstep(0.02, 0.32, vMapUv.y)) * mix(1.04, 0.96, smoothstep(0.55, 1.0, vMapUv.y));
 // FOURPASS SHADING: pale rim streak on the lit edge, cool rounded core shadow on the far edge, soft gradient across
 if (uL.z > 0.001) {
   vec2 ld = uL.xy; float k = uL.z;
   float lum = dot(sampledDiffuseColor.rgb, vec3(0.299, 0.587, 0.114));
   float fill = smoothstep(0.1, 0.24, lum);
   float dR = 9.0;
   for (int i = 1; i <= 7; i++) { if (dR > 8.0 && texture2D(map, vMapUv + ld * uTx * float(i) * 6.0).a < 0.45) dR = float(i); }
   float rim = smoothstep(1.2, 2.2, dR) * (1.0 - smoothstep(4.5, 7.0, dR)); // gap next to the ink line, then the pale streak
   float jit = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453);
   float dE = 17.0;
   for (int i = 1; i <= 16; i++) { if (dE > 16.5 && texture2D(map, vMapUv - ld * uTx * (float(i) - jit) * 6.5).a < 0.45) dE = float(i) - jit; }
   float core = 1.0 - smoothstep(0.5, 16.0, dE); core = core * core * (3.0 - 2.0 * core);
   diffuseColor.rgb *= 1.0 + 0.1 * k * dot(vMapUv - 0.5, ld) * 2.0;
   diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * uShC, core * 0.6 * k * fill);
   diffuseColor.rgb = mix(diffuseColor.rgb, max(diffuseColor.rgb, uRimC), min(0.85, rim * 0.6 * k * uRimK) * fill);
 }
 // GLOW: practical lights tint the side of the figure that faces them + a soft coloured edge-glow (ink stays dark)
 { float gLum = dot(sampledDiffuseColor.rgb, vec3(0.299, 0.587, 0.114)); float gFill = smoothstep(0.1, 0.24, gLum);
   for (int gi = 0; gi < 4; gi++) {
     vec4 gd = uGd[gi]; if (gd.z <= 0.002) continue;
     vec2 gl = gd.xy; float gk = gd.z, gdir = length(gl);
     float side = gdir > 0.05 ? clamp(0.5 + dot(vMapUv - vec2(0.5, 0.55), gl / gdir) * 1.7, 0.0, 1.0) : 0.75;
     float w = min(1.4, gk * 1.35) * mix(0.55, 1.0, side * side);
     float dG = 9.0; if (gdir > 0.05) { for (int i = 1; i <= 7; i++) { if (dG > 8.0 && texture2D(map, vMapUv + (gl / gdir) * uTx * float(i) * 6.5).a < 0.45) dG = float(i); } }
     float edge = (1.0 - smoothstep(1.5, 6.5, dG)) * step(dG, 8.0);
     vec3 gc = uGc[gi];
     vec3 gHue = gc / max(max(gc.r, gc.g), max(gc.b, 0.01)); vec3 gCast = diffuseColor.rgb * mix(vec3(1.0), gHue, 0.72) * (1.0 + 0.25 * w); // soft coloured cast, not a white-out
     diffuseColor.rgb = mix(diffuseColor.rgb, gCast, min(0.9, w * 0.9) * mix(0.4, 1.0, gFill));
     diffuseColor.rgb = mix(diffuseColor.rgb, max(diffuseColor.rgb, gc * 0.82 + diffuseColor.rgb * 0.2), edge * min(1.0, w) * 0.7 * gFill);
   } }`); };
  const mesh = new THREE.Mesh(geo, mat);
  mesh.rotation.order = "YXZ"; mesh.castShadow = true; mesh.layers.set(NOINK);
  mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tex, alphaTest: 0.5, side: THREE.DoubleSide });
  const sharpU = { value: 0 };
  mesh.userData.nd = ndCardMat(tex, pullU, sharpU);
  // FOURPASS SHADOW: an invisible copy of the card, turned to face the sun, casts the shadow
  const proxy = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex, alphaTest: 0.5, side: THREE.DoubleSide, colorWrite: false, depthWrite: false }));
  proxy.rotation.order = "YXZ"; proxy.castShadow = true; proxy.layers.set(NOINK); proxy.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tex, alphaTest: 0.5, side: THREE.DoubleSide }); scene.add(proxy);
  const bg = new THREE.PlaneGeometry(1.1, 0.55); bg.rotateX(-Math.PI / 2);
  const blob = new THREE.Mesh(bg, multiply(blobTex)); blob.layers.set(NOINK);
  scene.add(mesh); scene.add(blob);
  c = { id, DW, DH, sc, cv, g: cv.getContext("2d"), tex, mesh, blob, key: "", pullU, sharpU, proxy, glowU };
  cards.set(id, c);
  return c;
};
const fxCards = new Map();
const fxDraw = {
  puff: (p, s) => T.fxPuff2(p, s.t), glow: (p) => T.fxGlow(p),
  halo: (p) => { const g = p.g, gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.18, "rgba(255,255,255,0.75)"); gr.addColorStop(0.45, "rgba(255,255,255,0.25)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); }, spark: (p, s) => T.fxSpark(p, s.t),
  bank: (p, s) => T.fxBank(p, s.k ?? 1), ptag: (p, s) => T.fxPTag(p, s.text, s.k || 0), cal: (p, s) => T.fxCal(p, s.k ?? 0), coin: (p, s) => T.fxCoin(p, s.t || 0),
  cash: (p, s) => T.fxCashStack(p, s.k ?? 1), splat: (p, s) => T.fxSplat(p, s.t ?? 0.5, s.seed || 1), sign11: (p, s) => T.fxSign11(p, s.a, s.k || 0), order: (p, s) => T.fxOrder11(p, s.k || 0), fly: (p) => T.fxFly(p), dollar: (p, s) => T.fxDollar(p, s.k || 0), bill: (p, s) => T.fxBillP(p, s.text, s.a, s.k || 0, s.seed), total: (p, s) => T.fxTotal(p, s.k ?? 1), board: (p, s) => T.fxBoard9(p, s.k ?? 1500), check: (p, s) => T.fxCheck(p, s.text), sold: (p, s) => T.fxBoardSign(p, s.text), ring: (p, s) => T.fxRing9(p, s.t || 0), confetti: (p, s) => T.fxConfetti(p, s.t, s.seed || 2, s.k || 0), heart: (p) => T.fxHeart(p, 1),
};
Object.assign(fxDraw, FX12, FXK);
const FXSIZE = { ...FX12SIZE, ...FXKSIZE, halo: [256, 256], splat: [800, 800], sign11: [1000, 640], order: [800, 900], fly: [96, 96], dollar: [800, 380], bill: [600, 800], total: [700, 900], board: [900, 520], check: [1200, 560], puff: [300, 300], glow: [256, 256], spark: [256, 256], bank: [600, 1100], ptag: [700, 420], cal: [600, 700], coin: [300, 300], cash: [800, 1000], sold: [800, 440], ring: [600, 1000], confetti: [600, 1000], heart: [256, 256] };
const getFx = (id, kind) => {
  let c = fxCards.get(id);
  if (c && c.kind === kind) return c;
  const [w, h] = FXSIZE[kind], sc = /glow|halo|speed|note|spark|puff|confetti|splat|steam|honk|smoke|fire|sparkle|glint|sweat|dust|pop/.test(kind) ? 1 : 2;
  const cv = document.createElement("canvas"); cv.width = w * sc; cv.height = h * sc;
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(1, h / w), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: !/glow|halo|speed|sparkle|glint|fire/.test(kind), blending: /glow|halo|speed|sparkle|glint|fire/.test(kind) ? THREE.AdditiveBlending : THREE.NormalBlending }));
  mesh.layers.set(NOINK); scene.add(mesh); if (!/glow|halo|speed|note|spark|puff|confetti|splat|steam|honk|drop|tear|smoke|fire|sparkle|glint|sweat|dust|pop/.test(kind)) mesh.userData.nd = ndCardMat(tex, { value: 0 });
  c = { id, kind, cv, sc, g: cv.getContext("2d"), tex, mesh, key: "" };
  fxCards.set(id, c);
  return c;
};

// ---------- post ----------
const rtColor = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const rtSub = PRO ? new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType }) : null; // pro room, moving frames: the blur itself smooths the edges, so no MSAA there
const rtND = new THREE.WebGLRenderTarget(W, H, { type: THREE.FloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const rtPost = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType });
const ndWorld = new THREE.ShaderMaterial({
  side: THREE.DoubleSide,
  vertexShader: "varying vec3 vN; varying float vZ; void main(){ vN = normalize(normalMatrix * normal); vec4 mv = modelViewMatrix * vec4(position,1.0); vZ = -mv.z; gl_Position = projectionMatrix * mv; }",
  fragmentShader: "varying vec3 vN; varying float vZ; void main(){ vec3 n = normalize(vN) * (gl_FrontFacing ? 1.0 : -1.0); gl_FragColor = vec4(n, vZ); }",
});
const FSV = "varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }";
const fsScene = new THREE.Scene(), fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
const fsQuad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); fsQuad.frustumCulled = false; fsScene.add(fsQuad);
const inkMat = new THREE.ShaderMaterial({
  uniforms: {
    tColor: { value: rtColor.texture }, tND: { value: rtND.texture }, texel: { value: new THREE.Vector2(1 / W, 1 / H) }, px: { value: PX },
    inkCol: { value: new THREE.Color(0x0b0a0c) }, fogCol: { value: new THREE.Color() }, sat: { value: 1.08 }, expo: { value: 1 },
    lift: { value: new THREE.Vector3(0.02, 0.025, 0.05) }, gain: { value: new THREE.Vector3(1, 1, 1) }, vign: { value: 0.18 }, flash: { value: 0 }, fade: { value: 0 }, ff: { value: 0 }, seed: { value: 0 }, inkK: { value: 1 }, depthK: { value: 1 }, film: { value: 0 }, uPool: { value: new THREE.Vector4(0.5, 0.5, 0.4, 0) }, uIris: { value: new THREE.Vector4(0.5, 0.5, 0.25, 0) }, uIrisS: { value: 0.02 }, uPoolC: { value: new THREE.Color(1, 0.85, 0.6) }, uTint: { value: new THREE.Color(0, 0, 0) }, uHalo: { value: 0 },
  },
  vertexShader: FSV,
  fragmentShader: `uniform sampler2D tColor; uniform sampler2D tND; uniform vec2 texel; uniform float px; uniform vec3 inkCol; uniform vec3 fogCol;
  uniform float sat; uniform float expo; uniform vec3 lift; uniform vec3 gain; uniform float vign; uniform float flash; uniform float fade; uniform float ff; uniform float seed; uniform float inkK; uniform float depthK; uniform float film; uniform vec4 uPool; uniform vec4 uIris; uniform float uIrisS; uniform vec3 uPoolC; uniform vec3 uTint; uniform float uHalo; varying vec2 vUv;
  vec3 shoulder(vec3 x){ return mix(x, 0.78 + 0.3 * (1.0 - exp(-(x - 0.78) / 0.3)), step(0.78, x)); }
  float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7)) + seed * 17.13) * 43758.5453); }
  void main(){
    vec3 c = texture2D(tColor, vUv).rgb * expo;
    if (ff > 0.0) { vec2 d = (vUv - 0.5) * texel * 9.0 * px * ff; c.r = texture2D(tColor, vUv + d).r * expo; c.b = texture2D(tColor, vUv - d).b * expo; }
    vec4 nd = texture2D(tND, vUv); float zc = nd.a > 0.0 ? nd.a : 1e5; vec3 nc = nd.xyz;
    // ---- DEPTH PASS: normal-aware ambient occlusion, bloom, aerial perspective ----
    bool isWorld = dot(nc, nc) > 0.25;
    if (isWorld && zc < 900.0 && depthK > 0.0) {
      float rad = clamp(380.0 / zc, 8.0, 64.0) * px, occ = 0.0;
      for (int i = 0; i < 16; i++) {
        float fi = float(i) + 0.5, ang = fi * 2.39996, rr = sqrt(fi / 16.0) * rad;
        vec4 sm = texture2D(tND, vUv + vec2(cos(ang), sin(ang)) * rr * texel); float zs = sm.a > 0.0 ? sm.a : 1e5;
        float dz = zc - zs, range = 0.6 + zc * 0.09;
        float diff = dot(sm.xyz, sm.xyz) < 0.25 ? 1.0 : 1.0 - smoothstep(0.55, 0.9, dot(sm.xyz, nc));
        occ += diff * smoothstep(0.01 * zc + 0.02, 0.08 * zc + 0.1, dz) * (1.0 - smoothstep(range, range * 2.2, dz));
      }
      float ao = clamp(occ / 16.0 * 1.6, 0.0, 1.0);
      c *= 1.0 - 0.6 * depthK * ao; // DEPTH V2
      float far = smoothstep(28.0, 280.0, zc);
      vec3 hz = mix(vec3(dot(c, vec3(0.3333))), fogCol * expo, 0.55);
      c = mix(c, hz, 0.3 * far * depthK);
    }
    { vec3 bl = vec3(0.0), av = vec3(0.0);
      for (int i = 0; i < 12; i++) { float fi = float(i) + 0.5, ang = fi * 2.39996 + 0.7, rr = sqrt(fi / 12.0) * 30.0 * px; vec3 sb = texture2D(tColor, vUv + vec2(cos(ang), sin(ang)) * rr * texel).rgb * expo; float lb = dot(sb, vec3(0.2126, 0.7152, 0.0722)); bl += sb * smoothstep(1.05, 1.7, lb); av += sb; }
      c += (c - av / 12.0) * 0.12 * depthK;
      c += bl / 12.0 * 0.6 * depthK * vec3(1.0, 0.94, 0.84); }
    if (uHalo > 0.0) { vec3 hb = vec3(0.0); // HALATION: soft wide glow around everything bright
      for (int i = 0; i < 16; i++) { float fi = float(i) + 0.5, ang = fi * 2.39996 + 1.3, rr = sqrt(fi / 16.0) * 70.0 * px; vec3 sb = texture2D(tColor, vUv + vec2(cos(ang), sin(ang)) * rr * texel).rgb * expo; float lb = dot(sb, vec3(0.2126, 0.7152, 0.0722)); hb += sb * smoothstep(0.62, 1.2, lb); }
      c += hb / 16.0 * 0.22 * uHalo; }
    float ink = 0.0;
    if (inkK > 0.0 && dot(nc, nc) > 0.25 && zc < 4000.0) {
      float w = mix(5.0, 3.2, smoothstep(1.8, 4.5, log(zc))) * px;
      float bD = 99.0, bC = 99.0;
      for (int d = 0; d < 4; d++) {
        vec2 st = d == 0 ? vec2(1.0, 0.0) : d == 1 ? vec2(0.0, 1.0) : d == 2 ? vec2(0.7071, 0.7071) : vec2(0.7071, -0.7071);
        for (int s = 1; s <= 8; s++) {
          float fs = float(s); float fl = fs * (d > 1 ? 1.4142 : 1.0);
          if (fl > w + 1.0) break;
          vec2 o = st * texel * fs;
          vec4 a = texture2D(tND, vUv + o), b = texture2D(tND, vUv - o);
          if (a.a <= 0.0) a.a = 1e5; if (b.a <= 0.0) b.a = 1e5;
          float k = 2.0 - zc / a.a - zc / b.a;
          if (k > 0.02) bD = min(bD, fl);
          if (dot(a.xyz, a.xyz) > 0.25 && abs(a.a - zc) < zc * 0.03 && dot(a.xyz, nc) < 0.7) bC = min(bC, fl);
          if (dot(b.xyz, b.xyz) > 0.25 && abs(b.a - zc) < zc * 0.03 && dot(b.xyz, nc) < 0.7) bC = min(bC, fl);
        }
      }
      float iD = 1.0 - smoothstep(w - 0.6, w + 0.4, bD);
      float iC = (1.0 - smoothstep(w * 0.7 - 0.6, w * 0.7 + 0.4, bC)) * 0.85;
      ink = max(iD, iC) * (1.0 - smoothstep(170.0, 560.0, zc)) * inkK;
    }
    vec3 ic = mix(inkCol, fogCol * 0.55, 0.3 * smoothstep(60.0, 400.0, zc));
    c = mix(c, ic, ink);
    float l = dot(c, vec3(0.2126, 0.7152, 0.0722));
    c = mix(vec3(l), c, sat);
    c = c * gain + lift * (1.0 - clamp(c, 0.0, 1.0));
    c = shoulder(c);
    { c = max(c - 0.03, 0.0) * 1.04; c = mix(c, c * c * (3.0 - 2.0 * c), 0.38 - 0.2 * film); // POLISH BRIGHT: lighter blacks, gentler S-curve
      float l2 = clamp(dot(c, vec3(0.2126, 0.7152, 0.0722)), 0.0, 1.0);
      c += (1.0 - l2) * (1.0 - l2) * mix(vec3(0.004, 0.0, 0.016), vec3(0.0, 0.003, 0.006), film) + l2 * l2 * vec3(0.03, 0.012, -0.025) * (1.0 - 0.6 * film);
      float l3 = dot(c, vec3(0.2126, 0.7152, 0.0722)); c = mix(vec3(l3), c, 1.08 - 0.12 * film); }
    if (uIris.w > 0.0) { vec2 iq = (vUv - uIris.xy) * (texel.x < texel.y ? vec2(texel.y / texel.x, 1.0) : vec2(1.0, texel.x / texel.y)); // RC IRIS
      float ir = smoothstep(uIris.z, uIris.z + uIrisS, length(iq)); c = mix(c, c * 0.05 + vec3(0.006, 0.004, 0.014), ir * uIris.w); }
    if (uPool.w > 0.0) { vec2 pq = (vUv - uPool.xy) * (texel.x < texel.y ? vec2(texel.y / texel.x, 1.0) : vec2(1.0, texel.x / texel.y)); // LIGHT POOL
      float pr = 1.0 - smoothstep(uPool.z * 0.35, uPool.z * 1.25, length(pq));
      c *= mix(1.0 - 0.42 * uPool.w, 1.0 + 0.1 * uPool.w, pr); c += pr * pr * uPoolC * 0.07 * uPool.w; }
    if (dot(uTint, uTint) > 0.0) { float lt = clamp(dot(c, vec3(0.2126, 0.7152, 0.0722)), 0.0, 1.0); c += (1.0 - lt) * (1.0 - lt) * (1.0 - lt) * uTint * 0.16; } // coloured shadows, never black
    vec2 q = (vUv - 0.5) * (texel.x < texel.y ? vec2(1.0, 0.75) : vec2(0.75, 1.0));
    c *= 1.0 - (vign * 0.7 + ff * 0.25) * smoothstep(0.3, 0.8, length(q));
    if (ff > 0.0) { float n = hash(floor(vUv / texel / 2.0)) - 0.5; c += n * 0.07 * ff; float l4 = dot(c, vec3(0.299, 0.587, 0.114)); c = mix(c, vec3(l4) * vec3(1.03, 1.0, 0.94), 0.12 * ff); c = c * (1.0 + 0.06 * ff * sin(seed * 1.7)); }
    c = mix(c, vec3(1.0), flash);
    c = mix(c, vec3(0.0), fade);
    gl_FragColor = vec4(c, 1.0);
  }`,
});
const dofMat = new THREE.ShaderMaterial({
  uniforms: { tColor: { value: rtPost.texture }, tND: { value: rtND.texture }, texel: { value: new THREE.Vector2(1 / W, 1 / H) }, focus: { value: 10 }, cInf: { value: 0 }, cMax: { value: 24 }, taps: { value: 64 } },
  vertexShader: FSV,
  fragmentShader: `uniform sampler2D tColor; uniform sampler2D tND; uniform vec2 texel; uniform float focus; uniform float cInf; uniform float cMax; uniform float taps; varying vec2 vUv;
  float coc(float z){ z = z > 0.0 ? z : 1e5; return min(cMax, cInf * abs(1.0 - focus / max(z, 0.05))); }
  float cocN(vec4 n){ return (n.y > 0.2 && abs(n.x) < 0.01 && abs(n.z) < 0.01) ? 0.0 : coc(n.a); } // FOURPASS: sharp actors
  vec3 enc(vec3 c){ c = clamp(c, 0.0, 1.0); return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, c)); }
  void main(){
    vec3 c0 = texture2D(tColor, vUv).rgb;
    float cc = cocN(texture2D(tND, vUv));
    if (cInf < 0.3 || cc < 0.6) { gl_FragColor = vec4(enc(c0), 1.0); return; }
    vec3 acc = c0; float ws = 1.0;
    for (int i = 0; i < 64; i++) {
      if (float(i) >= taps) break;
      float fi = float(i) + 0.5, r = sqrt(fi / taps) * cc, a = fi * 2.39996;
      vec2 uv = vUv + vec2(cos(a), sin(a)) * r * texel;
      float cq = cocN(texture2D(tND, uv));
      float w = clamp(cq - r + 1.0, 0.0, 1.0);
      acc += texture2D(tColor, uv).rgb * w; ws += w;
    }
    gl_FragColor = vec4(enc(acc / ws), 1.0);
  }`,
});

// ---------- per-frame ----------
const v3 = (a) => new THREE.Vector3(a[0], a[1], a[2]);
const col = (c) => new THREE.Color(c);
const lerpN = (a, b, t) => a + (b - a) * t;
const applyLight = (L, S) => {
  const d = new THREE.Vector3(Math.cos(L.el * Math.PI / 180) * Math.cos(L.az * Math.PI / 180), Math.sin(L.el * Math.PI / 180), Math.cos(L.el * Math.PI / 180) * Math.sin(L.az * Math.PI / 180)).normalize();
  sun.color.setRGB(L.sun[0], L.sun[1], L.sun[2]); sun.intensity = Math.PI * 1.12;
  hemi.color.setRGB(L.amb[0], L.amb[1], L.amb[2]); hemi.groundColor.setRGB(L.gnd[0], L.gnd[1], L.gnd[2]); hemi.intensity = Math.PI * 0.8;
  const c = v3(S.shadow.c), r = S.shadow.r;
  const sd = S.shadow.tight || 200; sun.position.copy(c).addScaledVector(d, sd); sun.target.position.copy(c);
  const sc = sun.shadow.camera; sc.left = -r; sc.right = r; sc.top = r; sc.bottom = -r; sc.near = S.shadow.tight ? 0.1 : 1; sc.far = S.shadow.tight ? sd * 2 : 420; sun.shadow.normalBias = 0.03; sun.shadow.bias = S.shadow.tight ? -0.0012 : -0.0005; sc.updateProjectionMatrix();
  skyMat.uniforms.top.value.copy(col(L.top)).convertSRGBToLinear(); skyMat.uniforms.hor.value.copy(col(L.hor)).convertSRGBToLinear(); skyMat.uniforms.mid.value.copy(col(L.mid)).convertSRGBToLinear();
  skyMat.uniforms.sunDir.value.copy(d); skyMat.uniforms.sunCol.value.setRGB(L.sun[0] * 0.6, L.sun[1] * 0.5, L.sun[2] * 0.4); skyMat.uniforms.sunSize.value = L.disc || 0; skyMat.uniforms.stars.value = L.stars || 0;
  scene.fog.color.copy(col(L.hor)).convertSRGBToLinear(); scene.fog.near = L.fog[0]; scene.fog.far = L.fog[1];
  inkMat.uniforms.fogCol.value.copy(scene.fog.color);
  inkMat.uniforms.sat.value = L.sat; inkMat.uniforms.expo.value = L.expo ?? 1;
  inkMat.uniforms.lift.value.set(L.lift[0], L.lift[1], L.lift[2]); inkMat.uniforms.gain.value.set(L.gain[0], L.gain[1], L.gain[2]);
};
const allWins = []; scene.traverse((o) => { if (o.isMesh && o.userData.win) allWins.push(o); });
const camRightOf = () => { const r = new THREE.Vector3(); camera.matrixWorld.extractBasis(r, new THREE.Vector3(), new THREE.Vector3()); return r; };
const SEASON = { leaf: [[0xe0782e, 0xc9402f, 0xe8b43a], [0x8a7a6a, 0x8a7a6a, 0x8a7a6a], [0x8ac45a, 0xf2a6c0, 0x6fb04a]] };
let SUB = false, FAST = false; // pro room: motion-blur sub-frames reuse the pose and the shadows of the first one (only the camera moves)
const renderCore = (f, forceIdx) => {
  const S = frameState(f, forceIdx);
  camera.position.set(...S.cam.pos); camera.up.set(0, 1, 0); camera.lookAt(...S.cam.look);
  camera.fov = S.cam.fov; camera.near = S.cam.near ?? 0.05; camera.updateProjectionMatrix();
  if (S.cam.roll) camera.rotateZ((S.cam.roll * Math.PI) / 180);
  camera.updateMatrixWorld();
  const camR = camRightOf();
  applyLight(S.light, S);
  const sunD = sun.position.clone().sub(sun.target.position).normalize();
  { const U = new THREE.Vector3(), Fw = new THREE.Vector3(); camera.matrixWorld.extractBasis(new THREE.Vector3(), U, Fw); Fw.negate();
    const lx = sunD.dot(camR), ly = sunD.dot(U), l2 = Math.hypot(lx, ly) || 1, back = Math.max(0, sunD.dot(Fw));
    const shK = LOOK4() ? (S.look?.shade ?? 1) : 0;
    shadeU.uL.value.set(lx / l2, ly / l2, shK * Math.min(1, 0.45 + l2));
    shadeU.uRimK.value = 1 + 0.8 * back;
    shadeU.uRimC.value.setRGB(Math.min(0.96, 0.5 + 0.46 * S.light.sun[0]), Math.min(0.95, 0.5 + 0.44 * S.light.sun[1]), Math.min(0.92, 0.5 + 0.4 * S.light.sun[2])); // stays under the bloom threshold
    const a = S.light.amb; shadeU.uShC.value.setRGB(0.5 + 0.14 * a[0], 0.52 + 0.14 * a[1], 0.66 + 0.14 * a[2]); }
  // set pieces
  { const w = S.world, n = w.lamps ?? 0;
    winMat.color.setRGB(lerpN(0.55, 1.6, n), lerpN(0.72, 1.05, n), lerpN(0.85, 0.45, n));
    SETS.update(w, f); if (IOROOM && w.iop && !SUB) IOROOM.update(w.iop);
    { const used = new Set();
      for (const st of w.seats || []) {
        const key = st.id + ":" + st.kind; used.add(key);
        let g = seatPool.get(key); if (!g) { g = makeSeat(st.kind); seatPool.set(key, g); }
        const dx = camera.position.x - st.pos[0], dz = camera.position.z - st.pos[1], dl = Math.hypot(dx, dz) || 1, back = st.back ?? 0.12;
        g.visible = true; g.position.set(st.pos[0] - (dx / dl) * back, st.y ?? 0, st.pos[1] - (dz / dl) * back);
        g.rotation.set(0, st.ry ?? Math.atan2(dx, dz), 0); g.scale.setScalar(st.s ?? 1);
      }
      for (const [k, g] of seatPool) if (!used.has(k)) g.visible = false; }
    const fl = w.flakes; flakes.visible = !!fl; if (fl) { flakeMat.uniforms.uT.value = f / 30 * (fl.speed ?? 0.12); flakeMat.uniforms.uC.value.set(...fl.c); flakeMat.uniforms.uBox.value.set(...(fl.box || [30, 14, 30])); flakeMat.uniforms.uSize.value = (fl.size ?? 14) * PX; flakeMat.uniforms.uCol.value.setRGB(...(fl.col || [1, 1, 1])); flakeMat.uniforms.uFall.value = fl.fall ?? 1; flakeMat.uniforms.uA.value = fl.a ?? 1; }
  }
  // cards
  const GL = (S.world.glow || []).slice(0, GLOWN), camU_ = new THREE.Vector3(); camera.matrixWorld.extractBasis(new THREE.Vector3(), camU_, new THREE.Vector3());
  if (PRO) for (const l of glowPL) l.visible = false; // the pro room has its own lights: unused lamps cost render time
  glowPL.forEach((l, i) => { const g = GL[i]; if (!g || !LOOK4()) { l.intensity = 0; return; } const c = glowCol(g.col); l.position.set(...g.p); l.color.setRGB(c[0], c[1], c[2]); l.distance = (g.r ?? 3) * 1.6; l.decay = 2; l.intensity = (g.k ?? 1) * (g.set ?? 1) * 2; });
  { const BM = (S.world.beams || []).slice(0, GLOWN); beams.forEach((m, i) => { const b = BM[i]; m.visible = !!b && LOOK4(); if (!m.visible) return; const from = new THREE.Vector3(...b.p), to = new THREE.Vector3(...b.to), d = to.clone().sub(from), len = d.length();
    m.position.copy(from); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), d.normalize()); m.scale.set(b.r ?? 0.6, len, b.r ?? 0.6); const c = glowCol(b.col); m.material.uniforms.uC.value.setRGB(c[0], c[1], c[2]); m.material.uniforms.uA.value = b.a ?? 0.3; }); }
  const seen = new Set();
  for (const a of S.actors) {
    const DW = 1000, DH = 1150, sc = a.hi ? 2.6 : a.lo ? 0.6 : 2; // RC: a.lo = cheap crowd card
    const c = getCard(a.id, DW, DH, sc); seen.add(a.id);
    const key = a.kind + JSON.stringify(a.opts) + (a.outfit ? (a.outfit.key || a.outfit) : "");
    if (key !== c.key) {
      c.key = key;
      c.g.setTransform(1, 0, 0, 1, 0, 0); c.g.clearRect(0, 0, c.cv.width, c.cv.height);
      c.g.setTransform(c.sc, 0, 0, c.sc, 0, 0); c.g.translate((DW - 600) / 2, DH - 1000);
      drawFn[a.kind](new T.Pen(c.g), a);
      c.tex.needsUpdate = true;
    }
    const y = a.y ?? 0;
    c.mesh.position.set(a.pos[0], y + (a.lift || 0), a.pos[1]);
    const s = a.scale || 1;
    let mirror = 1;
    if ((a.kind === "side" || a.kind === "dog" || a.kind === "elephant") && a.dir) mirror = a.dir[0] * camR.x + a.dir[1] * camR.z < 0 ? -1 : 1;
    if (a.mirror) mirror *= -1;
    c.mesh.scale.set(s * mirror, s, s);
    c.mesh.rotation.set(0, Math.atan2(camera.position.x - a.pos[0], camera.position.z - a.pos[1]), ((a.roll || 0) * Math.PI) / 180);
    c.mesh.material.color.setRGB(...S.light.card);
    c.pullU.value = a.pull ?? 0.3;
    shadeU.uTx.value.set(1 / c.cv.width, 1 / c.cv.height);
    c.sharpU.value = LOOK4() && !a.soft ? 1 : 0;
    { const s_ = a.scale || 1, ax = a.pos[0], ay = (a.y ?? 0) + (a.opts && a.opts.sit ? 0.75 : 1.0) * s_, az = a.pos[1];
      for (let i = 0; i < 4; i++) { const g = GL[i], v = c.glowU.uGd.value[i]; if (!g || !LOOK4() || a.noGlow) { v.set(0, 0, 0, 0); continue; }
        const L = new THREE.Vector3(g.p[0] - ax, g.p[1] - ay, g.p[2] - az), d = L.length(), r = g.r ?? 3, att = Math.max(0, 1 - d / r);
        const lx = L.dot(camR), ly = L.dot(camU_), l2 = Math.hypot(lx, ly), n = Math.max(d, 1e-3);
        v.set(lx / n, ly / n, (g.k ?? 1) * att, 0); const col = glowCol(g.col); c.glowU.uGc.value[i].setRGB(col[0], col[1], col[2]); } }
    { const on = LOOK4() && a.visible !== false; c.mesh.castShadow = !LOOK4(); c.proxy.visible = on;
      if (on) { const th = Math.atan2(sunD.x, sunD.z), px_ = Math.cos(th), pz_ = -Math.sin(th); let pm = 1;
        if ((a.kind === "side" || a.kind === "dog" || a.kind === "elephant") && a.dir) pm = a.dir[0] * px_ + a.dir[1] * pz_ < 0 ? -1 : 1;
        if (a.mirror) pm *= -1;
        c.proxy.position.copy(c.mesh.position); c.proxy.scale.set(s * pm, s, s); c.proxy.rotation.set(0, th, ((a.roll || 0) * Math.PI) / 180); } }
    c.mesh.visible = a.visible !== false;
    c.blob.visible = a.visible !== false && a.blob !== false && !a.lift;
    c.blob.position.set(a.pos[0], y + 0.012, a.pos[1]);
    c.blob.scale.setScalar(s); c.blob.rotation.y = c.mesh.rotation.y;
  }
  for (const [id, c] of cards) if (!seen.has(id)) { c.mesh.visible = false; c.blob.visible = false; if (c.proxy) c.proxy.visible = false; }
  const seenFx = new Set();
  for (const e of S.fx) {
    const c = getFx(e.id, e.kind); seenFx.add(e.id);
    const key = JSON.stringify([e.t, e.seed, e.k, e.text, e.a]);
    if (key !== c.key) { c.key = key; c.g.setTransform(1, 0, 0, 1, 0, 0); c.g.clearRect(0, 0, c.cv.width, c.cv.height); c.g.setTransform(c.sc, 0, 0, c.sc, 0, 0); fxDraw[e.kind](new T.Pen(c.g), e); c.tex.needsUpdate = true; }
    c.mesh.position.set(...e.pos);
    if (e.flat) c.mesh.rotation.set(-Math.PI / 2, 0, e.rot || 0);
    else if (e.ry !== undefined) c.mesh.rotation.set(0, e.ry, e.rot || 0);
    else { c.mesh.quaternion.copy(camera.quaternion); if (e.rot) c.mesh.rotateZ(e.rot); }
    c.mesh.scale.set(e.size, e.size, e.size);
    c.mesh.material.opacity = e.alpha ?? 1;
    c.mesh.visible = (e.alpha ?? 1) > 0.01 && Math.abs(e.size) > 0.0005;
    { const base = e.col ? e.col : /glow|halo|sparkle|glint|fire/.test(e.kind) || e.bright ? [1, 1, 1] : S.light.card, bo = e.boost ?? 1; c.mesh.material.color.setRGB(base[0] * bo, base[1] * bo, base[2] * bo); }
  }
  for (const [id, c] of fxCards) if (!seenFx.has(id)) c.mesh.visible = false;
  for (const [i, m] of clouds.entries()) { const b = m.userData.base; m.position.set(b[0] + camera.position.x * 0.9 + f * 0.25 * (1 + (i % 3) * 0.3), b[1], b[2]); m.quaternion.copy(camera.quaternion); m.material.color.setRGB(...S.light.cloud); }
  sky.position.copy(camera.position);
  // pass 1: colour
  renderer.shadowMap.enabled = true; renderer.shadowMap.autoUpdate = !SUB; renderer.shadowMap.needsUpdate = !SUB;
  const rtC = FAST ? rtSub : rtColor; inkMat.uniforms.tColor.value = rtC.texture; dofMat.uniforms.taps.value = FAST ? 20 : 64;
  renderer.setRenderTarget(rtC); renderer.setClearColor(0x000000, 1); renderer.clear();
  renderer.render(scene, camera);
  // pass 2: normal + depth
  const hidden = [], swapped = [];
  scene.traverse((o) => {
    if (!(o.isMesh || o.isPoints) || !o.visible) return;
    if (o.userData.nd) { swapped.push([o, o.material]); o.material = o.userData.nd; }
    else if (world.includes(o)) { swapped.push([o, o.material]); o.material = ndWorld; }
    else { hidden.push(o); o.visible = false; }
  });
  const fog = scene.fog; scene.fog = null; renderer.shadowMap.enabled = false;
  renderer.setRenderTarget(rtND); renderer.setClearColor(0x000000, 0); renderer.clear();
  renderer.render(scene, camera);
  scene.fog = fog;
  for (const [o, m] of swapped) o.material = m;
  for (const o of hidden) o.visible = true;
  // pass 3: ink + grade
  { const lk = S.look || {}, po = lk.pool; if (po && LOOK4()) { let u = po.c; if (po.at) { const v = new THREE.Vector3(...po.at).project(camera); u = [v.x * 0.5 + 0.5, v.y * 0.5 + 0.5]; }
      inkMat.uniforms.uPool.value.set(u[0], u[1], po.r ?? 0.45, po.k ?? 0.7); const pc = po.col || [1, 0.85, 0.6]; inkMat.uniforms.uPoolC.value.setRGB(pc[0], pc[1], pc[2]); } else inkMat.uniforms.uPool.value.w = 0;
    { const ir = lk.iris; if (ir) { let u = ir.c || [0.5, 0.5]; if (ir.at) { const v = new THREE.Vector3(...ir.at).project(camera); u = [v.x * 0.5 + 0.5, v.y * 0.5 + 0.5]; } inkMat.uniforms.uIris.value.set(u[0], u[1], ir.r ?? 0.25, ir.k ?? 1); inkMat.uniforms.uIrisS.value = ir.soft ?? 0.02; } else inkMat.uniforms.uIris.value.w = 0; } // RC IRIS
    const tn = LOOK4() && lk.tint ? lk.tint : [0, 0, 0]; inkMat.uniforms.uTint.value.setRGB(tn[0], tn[1], tn[2]); inkMat.uniforms.uHalo.value = LOOK4() ? (lk.halo ?? 0) : 0; }
  inkMat.uniforms.inkK.value = FAST ? 0 : S.look?.ink ?? 1; inkMat.uniforms.depthK.value = S.look?.depth ?? 1; inkMat.uniforms.film.value = S.look?.film ?? 0; // film 1 = neutral, photographic grade (pro sets)
  inkMat.uniforms.flash.value = S.flash || 0; inkMat.uniforms.vign.value = S.vign ?? 0.18; inkMat.uniforms.fade.value = S.fade || 0; inkMat.uniforms.ff.value = S.ff || 0; inkMat.uniforms.seed.value = f % 97;
  fsQuad.material = inkMat; renderer.setRenderTarget(rtPost); renderer.render(fsScene, fsCam);
  // pass 4: lens blur -> screen
  dofMat.uniforms.focus.value = S.dof.focus; dofMat.uniforms.cInf.value = window.NODOF ? 0 : S.dof.cInf * PX; dofMat.uniforms.cMax.value = (S.dof.cMax ?? 18) * PX;
  fsQuad.material = dofMat; renderer.setRenderTarget(null); renderer.render(fsScene, fsCam);
  return S;
};
const accum = document.createElement("canvas"); accum.width = W; accum.height = H; const actx = accum.getContext("2d");
const drawBlurred = (f, forceIdx) => {
  const S0 = frameState(f, forceIdx), b = S0.blur;
  if (!b || window.NOBLUR) { renderCore(f, forceIdx); actx.globalAlpha = 1; actx.drawImage(canvas, 0, 0); return; }
  for (let i = 0; i < b.n; i++) { FAST = PRO; SUB = PRO && i > 0; renderCore(f + b.span * (i / (b.n - 1) - 0.5), forceIdx); actx.globalAlpha = 1 / (i + 1); actx.drawImage(canvas, 0, 0); }
  actx.globalAlpha = 1; SUB = FAST = false;
};
// CAPTIONS (reel.yaml `cap:`): PLAN.caps = [{a, b, t, big, who}], *word* = highlight
// normal captions come one to three words at a time, timed by their length inside the line; "!" captions stay whole and big
const CAPS = ((PLAN && PLAN.caps) || []).flatMap((c) => { if (c.big) return [c]; const ch = []; for (const w of c.t.split(" ")) { const p = ch[ch.length - 1], n = (t) => t.replace(/\*/g, "").length; if (p && p.length < 3 && n(p.join(" ")) + n(w) < 13 && !/[.,?!]$/.test(p[p.length - 1])) p.push(w); else ch.push([w]); } const L = ch.map((x) => x.join(" ").replace(/\*/g, "").length + 3), S = L.reduce((x, y) => x + y, 0); let k = 0; return ch.map((x, i) => { const a = c.a + ((c.b - c.a) * k) / S; k += L[i]; return { ...c, t: x.join(" "), a: Math.round(a), b: Math.round(c.a + ((c.b - c.a) * k) / S) }; }); });
const capAt = (c, f) => { if (!PLAN.capY) return c.y; const m = Math.min(c.b - 1, c.a + Math.round((c.b - c.a) * 0.6)), b = PLAN.beats.findLast((x) => x.a <= m) || PLAN.beats[0]; return PLAN.capY[b.shot]; }; // each caption keeps clear of the text of the shot it is mostly on
const drawCaps = (g, f) => { const c = CAPS.find((x) => f >= x.a && f < x.b); if (!c) return; const u = W / 1080, k = Math.min(1, (f - c.a + 1) / 5), e = 1 - Math.pow(1 - k, 3), px = (c.big ? 180 : 92) * u, y0 = ((capAt(c, f) ?? c.y) ?? (c.big ? 1360 : 1230)) * (H / 1920);
  g.save(); g.font = `900 ${px}px CapMont, Inter, Arial`; g.textBaseline = "middle"; g.textAlign = "left"; g.lineJoin = "round"; const sp = g.measureText(" ").width, L = [[]]; let w = 0;
  for (const raw of c.t.split(" ")) { const hi = raw.startsWith("*"), t = raw.replace(/\*/g, ""), m = g.measureText(t).width; if (w + m > 900 * u && L[L.length - 1].length) { L.push([]); w = 0; } L[L.length - 1].push({ t, m, hi }); w += m + sp; }
  g.globalAlpha = Math.min(1, k * 2.5); L.forEach((l, i) => { const tw = l.reduce((s, x) => s + x.m, 0) + sp * (l.length - 1); let x = W / 2 - tw / 2; const y = y0 + (i - (L.length - 1) / 2) * px * 1.18 + (1 - e) * 26 * u; for (const q of l) { g.shadowColor = "rgba(0,0,0,0.65)"; g.shadowBlur = 22 * u; g.shadowOffsetY = 5 * u; g.strokeStyle = "rgba(14,10,8,0.92)"; g.lineWidth = px * 0.17; g.strokeText(q.t, x, y); g.shadowColor = "transparent"; g.fillStyle = q.hi ? "#ffc83a" : "#fffdf6"; g.fillText(q.t, x, y); x += q.m + sp; } }); g.restore(); };
// OVERLAYS (PLAN.paid = frames the "Paid partnership" label stays; PLAN.over = [{a, b, kind, ...}]: ring (countdown), chip (time / place), tag (who is who), flash)
const drawOver = (g, f) => { const u = W / 1080, F0 = "CapMont, Inter, Arial", pop = (a, n = 7) => { const k = Math.max(0, Math.min(1, (f - a + 1) / n)); return 1 + 1.9 * Math.pow(k - 1, 3) + 0.9 * Math.pow(k - 1, 2); };
  for (const o of PLAN.over || []) { if (f < o.a || f >= o.b) continue; const k = pop(o.a), out = Math.min(1, (o.b - f) / 5); g.save(); g.globalAlpha = Math.min(1, out);
    if (o.kind === "ring") { const x = (o.x ?? 540) * u, y = (o.y ?? 470) * u, r = 118 * u * k, n = o.n ?? 30, q = Math.max(0, 1 - (f - o.a) / (o.b - o.a - 4)), s = Math.ceil(n * q), c = q < 0.34 ? "#ff4a3a" : "#ffc83a"; g.beginPath(); g.arc(x, y, r * 1.2, 0, 7); g.fillStyle = "rgba(10,13,24,0.86)"; g.fill(); g.lineWidth = 24 * u; g.strokeStyle = "rgba(255,255,255,0.16)"; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.strokeStyle = c; g.lineCap = "round"; g.beginPath(); g.arc(x, y, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * Math.max(0.002, q)); g.stroke(); g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `900 ${112 * u * Math.max(0.1, k)}px ${F0}`; g.fillText(String(s), x, y + 6 * u); }
    if (o.kind === "chip" || o.kind === "tag") { const px = (o.px ?? (o.kind === "chip" ? 62 : 54)) * u, x = (o.x ?? 540) * u, y = (o.y ?? 400) * u; g.translate(x, y); g.scale(Math.max(0.05, k), Math.max(0.05, k)); g.font = `900 ${px}px ${F0}`; const w = g.measureText(o.t).width + px * 1.15, h = px * 1.62; g.shadowColor = "rgba(0,0,0,0.5)"; g.shadowBlur = 24 * u; g.shadowOffsetY = 6 * u; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, h * (o.kind === "chip" ? 0.5 : 0.28)); g.fillStyle = o.bg || "#101b45"; g.fill(); g.shadowColor = "transparent"; g.lineWidth = 6 * u; g.strokeStyle = o.line || "#ffc83a"; g.stroke(); g.fillStyle = o.c || "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(o.t, 0, px * 0.05); }
    if (o.kind === "stamp") { const z = 1 + (1 - Math.min(1, (f - o.a + 1) / 5)) * 1.2; g.translate((o.x ?? 540) * u, (o.y ?? 520) * u); g.rotate(-0.1); g.scale(z, z); g.font = `900 ${(o.px ?? 104) * u}px ${F0}`; const w = g.measureText(o.t).width + 70 * u, h = (o.px ?? 104) * 1.5 * u; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 22 * u); g.fillStyle = "rgba(255,253,244,0.95)"; g.fill(); g.lineWidth = 13 * u; g.strokeStyle = o.c || "#e0243a"; g.stroke(); g.fillStyle = o.c || "#e0243a"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(o.t, 0, 6 * u); }
    g.restore(); }
  if (PLAN.paid && f < PLAN.paid) { g.save(); g.globalAlpha = Math.min(1, (PLAN.paid - f) / 12); const px = 34 * u, t = "Paid partnership"; g.font = `700 ${px}px Inter, CapMont, Arial`; const w = g.measureText(t).width + 44 * u, x = 48 * u, y = 232 * u; g.beginPath(); g.roundRect(x, y, w, 62 * u, 31 * u); g.fillStyle = "rgba(10,12,20,0.66)"; g.fill(); g.fillStyle = "#fff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(t, x + 22 * u, y + 32 * u); g.restore(); } };
const tmp = document.createElement("canvas"); tmp.width = W; tmp.height = H; const tctx = tmp.getContext("2d");
window.renderFrame = (f) => {
  actx.globalAlpha = 1; actx.clearRect(0, 0, W, H);
  const xf = XF(f);
  if (!xf) { drawBlurred(f); if (PLAN && PLAN.caps && !window.NOCAPS) { drawOver(actx, f); drawCaps(actx, f); } return accum.toDataURL("image/jpeg", 0.95); }
  drawBlurred(f, xf.from); tctx.globalAlpha = 1; tctx.drawImage(accum, 0, 0);
  actx.clearRect(0, 0, W, H); drawBlurred(f, xf.to);
  tctx.globalAlpha = xf.k; tctx.drawImage(accum, 0, 0); tctx.globalAlpha = 1;
  return tmp.toDataURL("image/jpeg", 0.95);
};
window.TOTAL = TOTAL;
Promise.all(window.__assets || []).then(() => { window.ready = true; });


