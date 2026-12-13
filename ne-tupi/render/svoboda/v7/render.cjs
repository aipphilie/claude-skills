const fs=require('node:fs'),{chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM,args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
 const page=await browser.newPage();
 const font=fs.readFileSync('../../odin/kod/fonts/Oswald-Bold.ttf').toString('base64');
 await page.setContent('<style>@font-face{font-family:Os;src:url(data:font/ttf;base64,'+font+')}</style><canvas width="1080" height="1920"></canvas>');
 await page.evaluate(()=>document.fonts.load('60px Os'));
 await page.addScriptTag({path:'film.js'});
 const dir=process.env.OUT||'frames';fs.mkdirSync(dir,{recursive:true});
 const list=process.argv.length>2?process.argv.slice(2).map(Number):Array.from({length:600},(_,i)=>i);
 for(const f of list){
 const data=await page.evaluate(n=>{
 const capture=()=>document.querySelector('canvas').toDataURL('image/jpeg',.965).split(',')[1];
 film(n);
 const bars=capture();
 titles(n,true);
 return [bars,capture()];
 },f);
 data.forEach((frame,i)=>fs.writeFileSync(dir+'/'+(i?'white':'bars')+String(f).padStart(4,'0')+'.jpg',Buffer.from(frame,'base64')));
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
