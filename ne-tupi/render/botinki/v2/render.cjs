const fs=require('node:fs'),{chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM,args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
 const page=await browser.newPage();
 const font=fs.readFileSync('../../odin/kod/fonts/Oswald-Bold.ttf').toString('base64');
 await page.setContent('<style>@font-face{font-family:Os;src:url(data:font/ttf;base64,'+font+')}</style><canvas width="1080" height="1920"></canvas>');
 await page.evaluate(()=>document.fonts.load('60px Os'));
 await page.evaluate(rows=>window.lines=rows,fs.readFileSync('captions.txt','utf8').trim().split('\n').map(s=>s.split('|')));
 for(const path of ['../../vstrecha/v2/film.js','../v1/boots.js','../v1/shots.js','seven.js','cover.js'])await page.addScriptTag({path});
 fs.mkdirSync('frames',{recursive:true});
 const list=process.argv.length>2?process.argv.slice(2):Array.from({length:2532},(_,i)=>String(i));
 for(const f of list){
 const data=await page.evaluate(n=>{
 const cover=isNaN(+n);if(cover)poster(n);else seven(+n/30);
 return document.querySelector('canvas').toDataURL(cover?'image/png':'image/jpeg',.957).split(',')[1];
 },f);
 fs.writeFileSync(isNaN(+f)?'Seven-'+f+'.png':'frames/'+f.padStart(4,'0')+'.jpg',Buffer.from(data,'base64'));
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
