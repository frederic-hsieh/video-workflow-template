// Capture web pages for a research board, with cookie/consent banners hidden by CSS (never accepted).
// Usage: node capture_pages.mjs <pages.json> <out-dir>
//   pages.json: [["01-short-name", "https://..."], ...]  → <out-dir>/01-short-name.png (1440x900)
// Never solve a CAPTCHA or
// bot check: if a page shows one, report it and fall back to a plain capture or skip the page.
import fs from "node:fs";
import { createRequire } from "node:module";
// Playwright is resolved from the folder you run this in (npm i playwright there) or from PLAYWRIGHT_DIR.
const require = createRequire((process.env.PLAYWRIGHT_DIR || process.cwd()) + "/package.json");
const { chromium } = require("playwright");
const [, , list, OUT] = process.argv;
const pages = JSON.parse(fs.readFileSync(list, "utf8"));
const css = `[id*="cookie" i],[class*="cookie" i],[id*="consent" i],[class*="consent" i],[id*="onetrust" i],[class*="onetrust" i],
[id*="hs-eu" i],[id*="hs-banner" i],[class*="privacy-banner" i],[aria-label*="cookie" i],[aria-label*="consent" i],
[role="dialog"][aria-modal="true"]{display:none !important}`;
const browser = await chromium.launch({ channel: "chrome", headless: true });
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
for (const [name, url] of pages) {
  const p = await ctx.newPage();
  try {
    await p.goto(url, { waitUntil: "domcontentloaded", timeout: 45000 });
    await p.waitForTimeout(4000);
    await p.addStyleTag({ content: css });
    await p.evaluate(() => {
      for (const el of document.querySelectorAll("body *")) {
        const s = getComputedStyle(el);
        if ((s.position === "fixed" || s.position === "sticky") && /cookie|personal data|privacy/i.test(el.innerText || "") && el.innerText.length < 600) el.style.display = "none";
      }
    });
    await p.waitForTimeout(500);
    const bot = /verify you are human|security verification|are you a robot/i.test(await p.innerText("body").catch(() => ""));
    await p.screenshot({ path: `${OUT}/${name}.png` });
    console.log(bot ? "BOT-CHECK" : "ok", name);
  } catch (e) { console.log("FAIL", name, e.message.split("\n")[0]); }
  await p.close();
}
await browser.close();
