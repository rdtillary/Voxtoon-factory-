// VOXTOON SSB CAST (reusable, voxtoon-library/characters/ssb_cast.js)
// Candidates are built with cand(n, look): the chest-number bib comes from toon.js (o.bib, patched in by the library).
// Change the number with withBib(o, "9") - it gives a new outfit key so the card cache redraws.
const S1 = "#f7e6d6", S2 = "#efcfae", S3 = "#d9a77c", S4 = "#b47a52", S5 = "#8a5a3c";
const L = (label, o, opts = {}) => ({ label, kind: "front", o, opts });
export const withBib = (o, n, ex = {}) => ({ ...o, ...ex, bib: String(n), key: `${o.key.split("#")[0]}#${n}` });

// --- candidate looks (formal: shirt + trousers, as in SSB screening). Hair / glasses / shirt colour tell them apart.
export const CAND_BASE = {
  calm: { key: "cCalm", build: "adult", skin: S3, hairStyle: "man", hair: "#1a1210", top: "#8ec4ec", collar: "#ffffff", pants: "#2a3346", shoe: "#1c1c22", belt: "#2a2430" },
  loud: { key: "cLoud", build: "big", skin: S2, hairStyle: "man", hair: "#2a1a14", top: "#f2a33a", collar: "#fff4dc", pants: "#3a2f2a", shoe: "#5a3a24", belt: "#5a3a24" },
  shy: { key: "cShy", build: "slim", skin: S4, hairStyle: "man", hair: "#1a1210", glasses2: true, top: "#7fbf8a", collar: "#f4fff4", pants: "#3a4250", shoe: "#1c1c22" },
  a: { key: "cA", build: "adult", skin: S4, hairStyle: "man", hair: "#1a1210", moustache: "#1a1210", top: "#f4f2ec", collar: "#ffffff", pants: "#2a2a34", shoe: "#1c1c22" },
  b: { key: "cB", build: "tall", skin: S2, hairStyle: "man", hair: "#3a2418", top: "#c46a8a", collar: "#ffe6ee", pants: "#2a2a34", shoe: "#1c1c22" },
  c: { key: "cC", build: "stout", skin: S5, hairStyle: "man", hair: "#14100e", top: "#e6d27a", collar: "#fffbe6", pants: "#3a3a44", shoe: "#2a1a10" },
  d: { key: "cD", build: "adult", skin: S3, hairStyle: "bob", hair: "#1a1210", earring: true, top: "#9a7ad8", collar: "#f6f0ff", skirt: "#2a2a40", pants: "#2a2a40", shoe: "#1c1c22" },
  e: { key: "cE", build: "slim", skin: S1, hairStyle: "man", hair: "#5a3a24", glasses: true, top: "#5a8ac8", collar: "#eef6ff", pants: "#2a2a34", shoe: "#1c1c22" },
};
// the three story candidates
export const C4 = withBib(CAND_BASE.calm, 4);
export const C7 = withBib(CAND_BASE.loud, 7);
export const C12 = withBib(CAND_BASE.shy, 12);
export const C7RED = { ...C7, key: C7.key + "Red", skin: "#e8826a" };      // red-faced shouting
export const GD_OTHERS = [withBib(CAND_BASE.a, 2), withBib(CAND_BASE.b, 9), withBib(CAND_BASE.c, 15), withBib(CAND_BASE.d, 18), withBib(CAND_BASE.e, 21)];
// station / travellers going home: same candidates in travel look (bag), no bib
export const TRAVEL = [
  { ...CAND_BASE.a, key: "tA", top: "#6a7a9a" }, { ...CAND_BASE.b, key: "tB", top: "#8a5a4a" }, { ...CAND_BASE.c, key: "tC", top: "#4a7a6a" },
  { ...CAND_BASE.e, key: "tE", top: "#9a8a5a" }, { ...CAND_BASE.shy, key: "tS", top: "#7a6a8a" }, { ...CAND_BASE.loud, key: "tL", top: "#5a6a7a" },
];
export const HERO_TRAVEL = { ...CAND_BASE.calm, key: "tHero", top: "#d8dce8", collar: "#ffffff" };
// --- board members
export const ASSESSOR = { key: "assessor", build: "stout", skin: S3, hairStyle: "man", hair: "#d8d6d0", moustache: "#e8e6e2", glasses2: true, top: "#5f6b3a", collar: "#7a8650", pants: "#4a5530", shoe: "#1c1c22", peakCap: "#4a5530", belt: "#3a2a1a" };
export const GTO = { key: "gto", build: "adult", skin: S4, hairStyle: "man", hair: "#1a1210", moustache: "#1a1210", top: "#5f6b3a", collar: "#7a8650", pants: "#4a5530", shoe: "#1c1c22", peakCap: "#7a1f2a", belt: "#3a2a1a" };
export const IO = { key: "io", build: "adult", skin: S3, hairStyle: "man", hair: "#2a2a2e", glasses2: true, top: "#2f3a52", suit: true, collar: "#f6f4ee", tie: "#8a2a2a", pants: "#2f3a52", shoe: "#141418" };

export const PRESIDENT = { key: "pres", build: "stout", skin: S3, hairStyle: "man", hair: "#e8e6e2", moustache: "#f0eee8", top: "#5f6b3a", collar: "#7a8650", pants: "#4a5530", shoe: "#1c1c22", peakCap: "#a8202a", belt: "#3a2a1a" };
export const PSYCH = { key: "psych", build: "adult", skin: S2, hairStyle: "bob", hair: "#2a1a14", glasses: true, earring: true, top: "#f2efe6", collar: "#ffffff", skirt: "#3a4a6a", pants: "#3a4a6a", shoe: "#1c1c22" };
export const TECHO = { key: "techo", build: "tall", skin: S4, hairStyle: "man", hair: "#1a1210", moustache: "#1a1210", top: "#4a6a9a", collar: "#6a8abf", pants: "#2a3a5a", shoe: "#1c1c22", peakCap: "#2a3a5a", belt: "#2a2430" };
export const MOTHER = { key: "mom", build: "stout", skin: S3, hairStyle: "bun", hair: "#1a1210", earring: true, top: "#c8402f", collar: "#e8c45a", skirt: "#b8302a", pants: "#b8302a", shoe: "#8a4a2a" };
export const FATHER = { key: "dad", build: "stout", skin: S4, hairStyle: "man", hair: "#9a9690", moustache: "#5a5650", glasses2: true, top: "#efe6cf", collar: "#f8f2e2", pants: "#d8ccb0", shoe: "#5a3a24" };
export const TITLE = "VOXTOON SSB CAST";
export const CAST = [
  { name: "CHEST NO. 4", role: "calm leader · screened in", looks: [L("GD · calm", C4, { expr: "smile", armR: { to: [430, 520], k: 1, front: true } }), L("TRAVEL", HERO_TRAVEL, { expr: "calm", armR: "bag" })] },
  { name: "CHEST NO. 7", role: "loudest · screened out", looks: [L("GD · shouting", C7RED, { expr: "angry", armR: "flail", armL: "up", mouth: "teeth" }), L("GD · calm", C7, { expr: "smug" })] },
  { name: "CHEST NO. 12", role: "scared silent · screened out", looks: [L("GD · scared", C12, { expr: "nervous", sweat: 1, headTilt: -8 })] },
  { name: "GD GROUP", role: "chest 2, 9, 15, 18, 21", looks: GD_OTHERS.map((o) => L("#" + o.bib, o, { expr: "think" })) },
  { name: "ASSESSOR", role: "board officer · writes", looks: [L("GD", ASSESSOR, { expr: "sarcastic", armR: { to: [400, 560], k: 1, front: true }, propR: "pen" })] },
  { name: "GTO / IO", role: "spare board members", looks: [L("GTO", GTO, { expr: "stern" }), L("IO", IO, { expr: "calm" })] },
];

