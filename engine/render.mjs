// Playwright frame renderer.
//   node render.mjs frames "0-1253"        -> frames/f0000.jpg ...  (RESUME=1 skips existing files)
//   node render.mjs stills/a "5,40,90"     -> stills/a/f0005.jpg ...
//   node render.mjs page charsheet.html out.png   -> screenshot of a test page (waits for window.done)
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

if (!process.env.PLAYWRIGHT_BROWSERS_PATH && fs.existsSync("D:\\voxtoon-shorts\\.ms-playwright")) {
  process.env.PLAYWRIGHT_BROWSERS_PATH = "D:\\voxtoon-shorts\\.ms-playwright";
}
const { chromium } = await import("playwright");

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, "web");
const MIME = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg" };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p === "/") p = "/index.html";
  const f = path.join(ROOT, p);
  if (!f.startsWith(ROOT) || !fs.existsSync(f)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { "content-type": MIME[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const port = server.address().port;

const [, , outArg, spec, extra] = process.argv;
const browser = await chromium.launch({
  args: process.env.CHROME_ARGS ? process.env.CHROME_ARGS.split(" ") : process.env.GPU ? [process.platform === "darwin" ? "--use-angle=metal" : process.platform === "win32" ? "--use-angle=d3d11" : "--use-angle=gl", "--ignore-gpu-blocklist", "--enable-gpu", "--disable-gpu-sandbox"] : ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--disable-gpu-sandbox"],
});
// FORMAT: format.json {"w":2560,"h":1440} switches the frame size (default 9:16 1440x2560)
const FMT = fs.existsSync(path.join(HERE, "format.json")) ? JSON.parse(fs.readFileSync(path.join(HERE, "format.json"), "utf8")) : { w: 1440, h: 2560 };
const page = await browser.newPage({ viewport: { width: FMT.w, height: FMT.h }, deviceScaleFactor: 1 });
await page.addInitScript((f) => { window.FMT = f; }, FMT);
page.on("console", (m) => { if (m.type() === "error" || m.type() === "warning") console.error("[page]", m.text()); });
if (process.env.GLINFO) page.on("load", async () => {}), console.log("GL:", await (async () => { const p2 = await browser.newPage(); const r = await p2.evaluate(() => { const c = document.createElement("canvas").getContext("webgl2"); const e = c && c.getExtension("WEBGL_debug_renderer_info"); return c ? c.getParameter(e.UNMASKED_RENDERER_WEBGL) : "no webgl2"; }); await p2.close(); return r; })());
page.on("pageerror", (e) => { console.error("[pageerror]", e.stack || e.message); process.exit(1); });
if (process.env.CLASSIC) await page.addInitScript(() => { window.CLASSIC = 1; });

if (outArg === "page") {
  await page.setViewportSize({ width: 2400, height: Number(process.env.PAGEH || 2200) });
  await page.goto(`http://127.0.0.1:${port}/${spec}`);
  await page.waitForFunction("window.done === true", null, { timeout: 120000 });
  await page.locator("canvas").first().screenshot({ path: extra });
  console.log("wrote", extra);
} else {
  const parse = (s) => s.split(",").flatMap((t) => { const m = t.match(/^(\d+)-(\d+)$/); if (!m) return [Number(t)]; const a = []; for (let i = +m[1]; i <= +m[2]; i++) a.push(i); return a; });
  const frames = parse(spec);
  fs.mkdirSync(outArg, { recursive: true });
  await page.goto(`http://127.0.0.1:${port}/index.html`);
  const tl = Date.now();
  await page.waitForFunction("window.ready === true", null, { timeout: 300000 });
  console.log(`world ready in ${((Date.now() - tl) / 1000).toFixed(1)} s`);
  const t0 = Date.now();
  let n = 0;
  for (const f of frames) {
    const file = path.join(outArg, `f${String(f).padStart(4, "0")}.jpg`);
    if (process.env.RESUME && fs.existsSync(file) && fs.statSync(file).size > 1000) continue;
    const url = await page.evaluate((f) => window.renderFrame(f), f);
    fs.writeFileSync(file, Buffer.from(url.split(",")[1], "base64"));
    n++;
    if (n % 10 === 0 || n <= 3 || frames.length < 40) console.log(`frame ${f} done (${n} rendered, ${((Date.now() - t0) / n / 1000).toFixed(2)} s/frame)`);
  }
  console.log(`DONE ${n} frames in ${((Date.now() - t0) / 1000).toFixed(1)} s`);
}
await browser.close();
server.close();
