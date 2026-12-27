// Posts today's finished 3D story to the main Instagram profile through TrialReel Pilot, at the time in POST_AT (India).
// The reel waits in its GitHub release, goes into TR pilot's "main" story queue shortly before, and is published from there on the minute,
// so TR pilot's own timer is not needed. If publishing fails, the reel stays in that queue and TR pilot's 14:00 story slot is the second chance.
// After that it goes to YouTube Shorts too (rd, 25 Dec 2026).
// Safe to run again at any time: a reel that is already in TR pilot is found by its title and never sent twice.
// usage: node tools/story_post.mjs <story name> <folder with NAME.mp4, caption.txt> <title> <cover address>   -> last line: POSTED <instagram address>
// env: TRPILOT_URL, TRPILOT_PASSWORD (only if the password lock is on), POST_AT (default 13:00), DRY=1 (nothing is sent)
import fs from "node:fs";
const [name, dir, title, cover] = process.argv.slice(2), BASE = (process.env.TRPILOT_URL || "https://trpilot.vercel.app").replace(/\/$/, ""), dry = process.env.DRY === "1";
const sleep = (s) => new Promise((r) => setTimeout(r, s * 1000));
const [h, m] = (process.env.POST_AT || "13:00").split(":").map(Number), day = 86400000, ist = 19800000;
const at = Math.floor((Date.now() + ist) / day) * day - ist + (h * 60 + m) * 60000, early = (at - Date.now()) / 1000 - 30 * 60;
if (!dry && early > 0 && early < 4 * 3600) { console.log("waiting", Math.round(early / 60), "minutes, the reel goes into TR pilot half an hour before", process.env.POST_AT || "13:00"); await sleep(early); }
let cookie = "";
const call = async (p, body, method) => {
  const r = await fetch(BASE + p, { method: method || (body ? "POST" : "GET"), headers: { "Content-Type": "application/json", ...(cookie ? { cookie } : {}) }, body: body ? JSON.stringify(body) : undefined, signal: AbortSignal.timeout(280000) });
  const sc = r.headers.getSetCookie?.() || []; if (sc.length) cookie = sc.map((c) => c.split(";")[0]).join("; ");
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`${p} HTTP ${r.status}: ${j.error || JSON.stringify(j).slice(0, 200)}`);
  return j;
};
const again = async (what, f, n = 4) => { for (let i = 1; ; i++) try { return await f(); } catch (e) { console.log(`${what}: ${e.message}`); if (i >= n) throw e; await sleep(20 * i); } };
const auth = await again("sign in", () => call("/api/auth"));
if (auth.protectedMode && !auth.authenticated) { if (!process.env.TRPILOT_PASSWORD) throw new Error("TR pilot is password-locked: add the repository secret TRPILOT_PASSWORD"); await call("/api/auth", { password: process.env.TRPILOT_PASSWORD }); }
const find = async () => (await again("list", () => call("/api/reels"))).reels.find((r) => r.title === title);

let reel = await find();
if (!reel && dry) { console.log("dry run: would send", name, fs.statSync(`${dir}/${name}.mp4`).size, "bytes,", title, cover); process.exit(0); }
if (!reel) {
  const file = `${dir}/${name}.mp4`, size = fs.statSync(file).size;
  const up = await again("upload", async () => {
    const sign = await call("/api/storage/sign", { fileName: `${name}.mp4`, contentType: "video/mp4" }), blob = new Blob([fs.readFileSync(file)], { type: "video/mp4" });
    if (sign.method !== "POST") { const r = await fetch(sign.uploadUrl, { method: "PUT", headers: sign.headers, body: blob }); if (!r.ok) throw new Error(`storage HTTP ${r.status}`); return { sign, url: sign.publicUrl, key: sign.storageKey }; }
    const fd = new FormData(); for (const [k, v] of Object.entries(sign.fields ?? {})) fd.append(k, v); fd.append("file", blob, `${name}.mp4`);
    const r = await fetch(sign.uploadUrl, { method: "POST", body: fd }), g = await r.json().catch(() => ({})); if (!r.ok) throw new Error(`storage HTTP ${r.status}: ${g.error?.message || ""}`);
    return { sign, url: g.secure_url || g.publicUrl || sign.publicUrl, key: g.public_id || g.storageKey || sign.storageKey };
  });
  await call("/api/reels", { title, videoUrl: up.url, destination: "main", caption: fs.readFileSync(`${dir}/caption.txt`, "utf8").trim(), coverUrl: cover, storageProvider: up.sign.provider, storageKey: up.key, fileName: `${name}.mp4`, fileSizeBytes: size });
  reel = await find(); if (!reel) throw new Error("the reel did not appear in TR pilot");
  console.log("in TR pilot:", reel.id, reel.status, reel.destination);
}
if (dry) { console.log("already in TR pilot:", reel.status); process.exit(0); }

const left = (at - Date.now()) / 1000;
if (left > 0 && left < 4 * 3600) { console.log("waiting", Math.round(left / 60), "minutes for", process.env.POST_AT || "13:00"); await sleep(left); }
const live = (r) => r?.status === "published_to_id", busy = (r) => r?.status === "publishing_to_id";
for (let k = 1; k <= 4; k++) {
  reel = await find(); if (live(reel)) break;
  if (!busy(reel)) try { await call(`/api/reels/${reel.id}/publish`, undefined, "POST"); } catch (e) { console.log(`publish, try ${k}: ${e.message}`); }      // a time-out can still have worked: the status below decides
  for (let i = 0; i < 20; i++) { await sleep(20); reel = await find(); if (live(reel) || !busy(reel)) break; }
  if (live(reel)) break;
  if (busy(reel)) { console.log("Instagram is still working on it; not sending it a second time"); break; }
}
if (!live(reel) && !busy(reel)) throw new Error("not published: " + (reel?.errorMessage || reel?.status));
// YouTube Shorts: TR pilot has the channel; ask it once the reel is on Instagram. A YouTube problem never fails the Instagram post.
if (process.env.YOUTUBE !== "off") try {
  const on = (r) => ["live", "uploading", "processing"].includes(r?.youtubeStatus);
  await sleep(60); reel = (await find()) || reel;      // TR pilot may already be sending it by itself
  for (let k = 1; k <= 4 && !on(reel); k++) {
    try { await call("/api/youtube/upload", { reelId: reel.id }); } catch (e) { console.log(`YouTube, try ${k}: ${e.message}`); }      // a time-out can still have worked: the status decides
    await sleep(45); reel = (await find()) || reel; if (!on(reel) && k < 4) await sleep(240);
  }
  console.log("YOUTUBE", reel.youtubeUrl || reel.youtubeStatus || "FAILED", reel.youtubeError || "");
  if (!on(reel)) console.log(`::warning::${name} is on Instagram but not on YouTube: ${reel.youtubeError || "no answer"}`);
} catch (e) { console.log("::warning::YouTube step: " + e.message); }
console.log("POSTED", reel.publishedPermalink || BASE);
