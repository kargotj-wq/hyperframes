import { chromium } from "/opt/node-tools/node_modules/playwright/index.mjs";
const DIR = "/home/user/hyperframes/videos/jim-tovuq/brand";
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 2200 }, deviceScaleFactor: 1 });
await p.goto("file://" + DIR + "/avatar.html");
for (const el of ["ig", "yt"]) await p.locator("#" + el).screenshot({ path: `${DIR}/avatar-${el}.png` });
await b.close();
console.log("ok");
