const fs=require('node:fs'),{chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM,args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
 const page=await browser.newPage();
 const font=fs.readFileSync('../../odin/kod/fonts/Oswald-Bold.ttf').toString('base64');
 await page.setContent('<style>@font-face{font-family:Os;src:url(data:font/ttf;base64,'+font+')}</style><canvas width="1080" height="1920"></canvas>');
 await page.evaluate(()=>document.fonts.load('60px Os'));
 await page.evaluate(rows=>window.story=rows,JSON.parse(fs.readFileSync('../v2/story.json')));
 await page.addScriptTag({path:'../v2/film.js'});
 const icon=fs.readFileSync('../../../branding/ne-vpn/avatar-A-shchit.png').toString('base64');
 await page.evaluate(async src=>{window.logo=new Image();logo.src='data:image/png;base64,'+src;await logo.decode()},icon);
 await page.addScriptTag({path:'../v4/shelter.js'});
 await page.addScriptTag({path:'../v6/popup.js'});
 await page.evaluate(rows=>window.lines=rows,JSON.parse(fs.readFileSync('lines.json')));
 await page.addScriptTag({path:'long.js'});
 const timing=process.env.CHANNEL==='1'?JSON.parse(fs.readFileSync('timing.json')):null;
 if(timing)await page.evaluate(()=>window.channelVoice=true);
 const dir=process.env.OUT||(timing?'final-frames':'frames');fs.mkdirSync(dir,{recursive:true});
 const list=process.argv.length>2?process.argv.slice(2).map(Number):Array.from({length:timing?timing.at(-1)[1]:1824},(_,i)=>i);
 for(const f of list){
 let source=f;
 if(timing){
 const i=timing.findLastIndex(row=>row[1]<=f);
 const [a,b]=timing[i],[x,y]=timing[i+1];
 source=a+(f-b)*(x-a)/(y-b);
 }
 const data=await page.evaluate(n=>{
 const capture=()=>document.querySelector('canvas').toDataURL('image/jpeg',.946).split(',')[1];
 film(n);
 return capture();
 },source);
 fs.writeFileSync(dir+'/'+String(f).padStart(4,'0')+'.jpg',Buffer.from(data,'base64'));
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
