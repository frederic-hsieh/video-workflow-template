// Screenshot a preview HTML at reduced scale. Usage: node render_preview.mjs <in.html> <out.png> <width> <height>
// Needs Playwright.
import { createRequire } from "node:module";
// Playwright is resolved from the folder you run this in (npm i playwright there) or from PLAYWRIGHT_DIR.
const require = createRequire((process.env.PLAYWRIGHT_DIR || process.cwd()) + "/package.json");
const { chromium } = require("playwright");
const [, , inp, out, w, h] = process.argv;
const b = await chromium.launch({ channel: "chrome" });
const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 0.6 });
await p.goto("file://" + inp); await p.waitForTimeout(1500);
await p.screenshot({ path: out }); await b.close();
