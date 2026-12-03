const { chromium } = require('playwright');
const { spawn } = require('node:child_process');
const { once } = require('node:events');
const path = require('node:path');

async function main() {
  const [three, output] = process.argv.slice(2);
  if (!three || !output) throw new Error('Usage: node render.cjs three.module.js output.mp4');
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_BIN || '/usr/bin/chromium',
    args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']
  });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
    await page.route('http://render.netupi.test/**', route => {
      const module = new URL(route.request().url()).pathname === '/three.module.js';
      return route.fulfill({
        path: path.resolve(module ? three : path.join(__dirname, 'kassa.html')),
        contentType: module ? 'text/javascript' : 'text/html'
      });
    });
    await page.goto('http://render.netupi.test/');
    await page.waitForFunction(() => typeof window.renderAt === 'function');
    const ffmpeg = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '24',
      '-vcodec', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17',
      '-pix_fmt', 'yuv420p', '-movflags', '+faststart', output], { stdio: ['pipe', 'inherit', 'inherit'] });
    const exit = once(ffmpeg, 'exit');
    try {
      for (let i = 0; i < 108; i++) {
        const encoded = await page.evaluate(t => {
          window.renderAt(t);
          return document.querySelector('canvas').toDataURL('image/jpeg', .96).split(',')[1];
        }, i / 24);
        if (!ffmpeg.stdin.write(Buffer.from(encoded, 'base64'))) await once(ffmpeg.stdin, 'drain');
      }
    } finally {
      ffmpeg.stdin.end();
    }
    const [code] = await exit;
    if (code !== 0) throw new Error(`FFmpeg exited with status ${code}`);
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
