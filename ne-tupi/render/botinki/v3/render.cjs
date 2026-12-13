const fs=require('node:fs'),{chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM,args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
 const page=await browser.newPage();
 const font=fs.readFileSync('../../odin/kod/fonts/Oswald-Bold.ttf').toString('base64');
 await page.setContent('<style>@font-face{font-family:Os;src:url(data:font/ttf;base64,'+font+')}</style><canvas width="1080" height="1920"></canvas>');
 await page.evaluate(()=>document.fonts.load('60px Os'));
 await page.evaluate(rows=>window.lines=rows,fs.readFileSync('../v2/captions.txt','utf8').trim().split('\n').map(s=>s.split('|')));
 for(const path of ['../../vstrecha/v2/film.js','../v1/boots.js','../v1/shots.js','../v2/seven.js','../../vstrecha/v4/shelter.js','sponsor.js'])await page.addScriptTag({path});
 const icon=fs.readFileSync('../../../branding/ne-vpn/avatar-A-shchit.png').toString('base64');
 await page.evaluate(async src=>{window.logo=new Image();logo.src='data:image/png;base64,'+src;await logo.decode()},icon);
 fs.mkdirSync('frames',{recursive:true});
 const list=process.argv.length>2?process.argv.slice(2):Array.from({length:2694},(_,i)=>String(i));
 for(const f of list){
 const data=await page.evaluate(n=>{
 branded(+n);
 return document.querySelector('canvas').toDataURL('image/jpeg',.957).split(',')[1];
 },f);
 fs.writeFileSync('frames/'+f.padStart(4,'0')+'.jpg',Buffer.from(data,'base64'));
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
