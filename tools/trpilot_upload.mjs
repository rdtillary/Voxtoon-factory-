// Upload a finished reel to TrialReel Pilot exactly like its "Batch Upload Studio" button does:
//   1. POST /api/storage/sign  -> upload target   2. upload the MP4 there   3. POST /api/reels (lands in the Trial Pool)
// usage: node tools/trpilot_upload.mjs <mp4> "<title>" [--dry-run]
// env: TRPILOT_URL (default https://trpilot.vercel.app), TRPILOT_PASSWORD (only if TR pilot's password lock is on),
//      TRPILOT_BUCKET (optional Series Bucket id; empty = General Trial Pool),
//      TRPILOT_CAPTION_FILE (the reel's caption.txt, sent as its caption), TRPILOT_TYPE (info/drama/test/myth/story/promo/comedy),
//      TRPILOT_DEST (default "trial")
import fs from "node:fs";
import path from "node:path";

const [file, title = "", flag] = process.argv.slice(2);
const BASE = (process.env.TRPILOT_URL || "https://trpilot.vercel.app").replace(/\/$/, "");
const dry = flag === "--dry-run";
let cookie = "";
const call = async (p, body) => {
  const r = await fetch(BASE + p, { method: body ? "POST" : "GET", headers: { "Content-Type": "application/json", ...(cookie ? { cookie } : {}) }, body: body ? JSON.stringify(body) : undefined });
  const sc = r.headers.getSetCookie?.() || []; if (sc.length) cookie = sc.map((c) => c.split(";")[0]).join("; ");
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`${p} HTTP ${r.status}: ${j.error || JSON.stringify(j).slice(0, 200)}`);
  return j;
};

const auth = await call("/api/auth");
if (auth.protectedMode && !auth.authenticated) {
  if (!process.env.TRPILOT_PASSWORD) throw new Error("TR pilot is password-locked: add the repo secret TRPILOT_PASSWORD");
  await call("/api/auth", { password: process.env.TRPILOT_PASSWORD });
}
const capFile = process.env.TRPILOT_CAPTION_FILE;
const cap = capFile && fs.existsSync(capFile) ? fs.readFileSync(capFile, "utf8").trim() : "";
const name = path.basename(file), size = fs.statSync(file).size;
const sign = await call("/api/storage/sign", { fileName: name, contentType: "video/mp4" });
console.log("upload target:", sign.provider, sign.method || "PUT");
if (dry) { console.log("dry run: stopping before the upload"); process.exit(0); }

const blob = new Blob([fs.readFileSync(file)], { type: "video/mp4" });
let videoUrl = sign.publicUrl || "", storageKey = sign.storageKey;
if (sign.method === "POST") {
  const fd = new FormData();
  for (const [k, v] of Object.entries(sign.fields ?? {})) fd.append(k, v);
  fd.append("file", blob, name);
  const r = await fetch(sign.uploadUrl, { method: "POST", body: fd }), g = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error("storage upload failed: " + (g.error?.message || g.error || r.status));
  videoUrl = g.secure_url || g.publicUrl || videoUrl; storageKey = g.public_id || g.storageKey || storageKey;
} else {
  const r = await fetch(sign.uploadUrl, { method: "PUT", headers: sign.headers, body: blob });
  if (!r.ok) throw new Error(`direct upload failed (HTTP ${r.status})`);
}
const reel = await call("/api/reels", { title: title.trim() || "Untitled Reel", videoUrl, storageProvider: sign.provider, storageKey, fileName: name, fileSizeBytes: size, bucketId: process.env.TRPILOT_BUCKET || null,
  destination: process.env.TRPILOT_DEST || "trial",
  ...(process.env.TRPILOT_TYPE ? { type: process.env.TRPILOT_TYPE } : {}),
  ...(cap ? { caption: cap } : {}) });
console.log("TR pilot: added", JSON.stringify(reel).slice(0, 300));
