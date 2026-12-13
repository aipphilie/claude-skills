const fs=require('node:fs'),{chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM,args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
 const page=await browser.newPage();
 const font=fs.readFileSync('../../odin/kod/fonts/Oswald-Bold.ttf').toString('base64');
 await page.setContent('<style>@font-face{font-family:Os;src:url(data:font/ttf;base64,'+font+')}</style><canvas width="1080" height="1920"></canvas>');
 await page.evaluate(()=>document.fonts.load('60px Os'));
 await page.addScriptTag({path:'../v2/film.js'});
 await page.addScriptTag({path:'cover.js'});
 for(const key of ['A','B']){
 const data=await page.evaluate(k=>{drawCover(k);return document.querySelector('canvas').toDataURL().split(',')[1]},key);
 fs.writeFileSync('Dvor-'+key+'.png',Buffer.from(data,'base64'));
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
