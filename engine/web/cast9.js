// "Scrap Wood" cast: every character reads differently in silhouette (hat / build / colour) and in detail (glasses, tie, beard...).
const S1 = "#f7e6d6", S2 = "#efcfae", S3 = "#d9a77c", S4 = "#b47a52", S5 = "#8a5a3c";
// Hero: the carpenter. Mustard beanie, short beard, red plaid flannel, leather apron, pencil behind ear.
export const HERO = { key: "hero", top: "#c23a34", plaid: "rgba(40,10,20,0.32)", pants: "#6a5a44", shoe: "#5a3a24", skin: S2, hairStyle: "man", hair: "#4a2e1e", beard: "#5a3624", beanie: "#e0a43a", pom: "#f2d27a", apron: "#8a5634", pencil: true, collar: "#e8ddc8" };
// Mom: mustard trench coat look (yellow), shades on her head, red bag, bob hair.
export const MOM = { key: "mom", top: "#f0c23e", skirt: "#2f5f8a", shoe: "#7a2a2a", skin: S3, hairStyle: "bob", hair: "#2a1a14", shadesUp: true, scarf: "#e86a8a", earring: true, belt: "#a8862a" };
// Boy: red ball cap, blue-white striped tee, denim overalls, freckles.
export const BOY = { key: "boy", build: "kid", top: "#f4f6fa", stripes: "#3a6ab8", pants: "#4a78b8", overalls: "#4a78b8", shoe: "#e8463a", skin: S3, hairStyle: "man", hair: "#2a1a14", ballCap: "#d8342f", capLogo: "#fbf6e2", freckles: true };
// Landlord: top hat, monocle, white moustache, stout, black suit, red bow tie, cane.
export const LANDLORD = { key: "landlord", build: "stout", top: "#23222c", suit: true, collar: "#f6f4ee", pants: "#2c2b36", shoe: "#141418", skin: S1, hairStyle: "man", hair: "#e8e6e2", moustache: "#f2f0ea", topHat: "#1c1b22", hatBand: "#b8282f", monocle: true, bowtie: "#c42a34", pocketSq: "#c42a34" };
// Factory boss: yellow hard hat, grey suit, blue tie, rectangular glasses, clipboard.
export const BOSS = { key: "boss", build: "big", top: "#6a7282", suit: true, collar: "#eef2f6", tie: "#2f5fb0", pants: "#4a505c", shoe: "#1c1c22", skin: S4, hairStyle: "man", hair: "#1a1210", hardhat: "#f2c42e", glasses2: true, moustache: "#1a1210" };
// Office guy (the ending): white shirt, red tie, specs, lanyard, side part.
export const OFFICE = { key: "office", build: "slim", top: "#eef2f8", collar: "#ffffff", tie: "#c9273f", pants: "#2f3648", shoe: "#1c1c22", skin: S2, hairStyle: "man", hair: "#2a1a14", glasses2: true, lanyard: "#2f5fb0", belt: "#2a2430" };
// Market + street extras
export const HIPSTER = { key: "hip", build: "tall", top: "#3f7a5a", plaid: "rgba(20,30,20,0.25)", pants: "#2a2a34", shoe: "#8a5a34", skin: S1, hairStyle: "man", hair: "#7a4a24", beard: "#7a4a24", beanie: "#3a3a48", pom: "#3a3a48", glasses: true };
export const NURSE = { key: "nurse", top: "#4ab0b0", vneck: "#3a9696", pants: "#4ab0b0", shoe: "#f4f4f4", skin: S5, hairStyle: "bun", hair: "#1a1210", lanyard: "#e8463a" };
export const GRANNY = { key: "granny", build: "granny", top: "#b06fa8", skirt: "#5a4a7a", shoe: "#4a3a3a", skin: S1, hairStyle: "bun", hair: "#e6e4e0", sunHat: "#e8d29a", ribbon: "#d8485f", glasses: true, scarf: "#f2d27a" };
export const WORKER = { key: "worker", build: "big", top: "#5a7aa8", vest: "#f08a24", pants: "#3a4a6a", shoe: "#5a3a24", skin: S4, hairStyle: "man", hair: "#1a1210", hardhat: "#f6f2ea", beard: "#2a1a14" };
export const JOGGER = { key: "jog", build: "slim", top: "#e8463a", pants: "#2a2a34", shoe: "#f4f4f4", skin: S3, hairStyle: "bun", hair: "#c98a3a", headband: "#f4f4f4" };
export const POSTMAN = { key: "post", top: "#3a5a8a", collar: "#dfe6f0", pants: "#3a4a6a", shoe: "#1c1c22", skin: S4, hairStyle: "man", hair: "#1a1210", peakCap: "#2f4a74", moustache: "#2a1a14" };
export const TEEN = { key: "teen", build: "slim", top: "#9a5ad8", pants: "#3a5a8a", shoe: "#f4f4f4", skin: S2, hairStyle: "bob", hair: "#d86a3a", headset: true };
export const SUIT = { key: "suit", build: "tall", top: "#2f3a52", suit: true, collar: "#f6f4ee", tie: "#e8b83a", pants: "#2f3a52", shoe: "#141418", skin: S5, hairStyle: "man", hair: "#1a1210", hat: "#4a4a58" };
export const CHEF = { key: "chef", build: "stout", top: "#f6f4ee", apron: "#e8e4dc", pants: "#2a2a34", shoe: "#1c1c22", skin: S3, hairStyle: "man", hair: "#1a1210", moustache: "#1a1210", bowtie: "#e8463a" };
export const EXTRAS = [HIPSTER, NURSE, GRANNY, WORKER, JOGGER, POSTMAN, TEEN, SUIT, CHEF];
