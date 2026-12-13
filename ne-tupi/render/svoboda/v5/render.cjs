const { chromium } = require("playwright");
const path = require("node:path");
const fs = require("node:fs");
const html=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
for(const dir of ['frames','fixed']) fs.mkdirSync(path.join(__dirname,dir),{recursive:true});
const fps = 30;
const frameCount = Number(fs.readFileSync(path.join(__dirname,"length"),"utf8"));
(async () => {
  const browser = await chromium.launch({executablePath:process.env.CHROMIUM, args:["--no-sandbox","--disable-dev-shm-usage","--disable-crash-reporter","--disable-breakpad","--disable-crashpad-for-testing"]});
  try {
    await Promise.all(Array.from({length:4},async (_,worker) => {
      const page = await browser.newPage({viewport:{width:1080,height:1920}});
      page.on("pageerror", error => console.error("Page error:", error.message));
      page.on("console", message => { if (message.type() !== "debug") console.error(message.text()); });
      await page.setContent(html, {waitUntil:"load"});
      await page.evaluate(() => document.fonts.ready);
      console.log(worker, await page.evaluate(() => [typeof window.gsap, Object.keys(window.__timelines || {}), document.querySelectorAll("script").length]));
      await page.waitForFunction(() => Boolean(window.__timelines?.svoboda), null, {timeout:8000});
      const cuts = [...html.slice(html.lastIndexOf("const shots=")).matchAll(/"start":(\d+)/g)].slice(1).flatMap(([,frame])=>Array.from({length:11},(_,n)=>Number(frame)+n));
      const checks = [18, 53, 86, 121, 160, 201, 244, 286, 325, 356, 388, 425, 467, 511, 553, 594, 630, 668, 707, 183, 226, 347, 371, 577];
      const frames = process.argv.includes("--cuts") ? cuts.filter((_,i)=>i%4===worker) : process.argv.includes("--check") ? checks.filter((_,i)=>i%4===worker) : Array.from({length:frameCount},(_,i)=>i).filter(i=>i%4===worker);
      for (const frame of frames) {
        await page.evaluate(time => { window.__timelines.svoboda.totalTime(time, false); }, frame/fps);
        await page.screenshot({timeout:15000, path:path.join(__dirname,process.argv.includes("--cuts")?"fixed":"frames",String(frame).padStart(4,"0")+".jpg"),type:"jpeg",quality:94});
      }
    }));
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });