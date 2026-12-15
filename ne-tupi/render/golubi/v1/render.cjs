const fs=require('node:fs'),{chromium}=require('playwright'),{once}=require('events');
(async()=>{
 const browser=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']})
 try{
 const p=await browser.newPage()
 const data=file=>fs.readFileSync(file).toString('base64')
 await p.setContent('<style>@font-face{font-family:Os;src:url(data:font/ttf;base64,'+data('../../odin/kod/fonts/Oswald-Bold.ttf')+')}</style><canvas width="1080" height="1920"></canvas>')
 await p.evaluate(async ([rows,img])=>{await document.fonts.load('60px Os');window.lines=rows;window.logo=new Image();logo.src='data:image/png;base64,'+img;await logo.decode()},[fs.readFileSync('cues.txt','utf8').trim().split('\n').map(l=>l.split('|')),data('../../../branding/ne-vpn/avatar-A-shchit.png')])
 await p.addScriptTag({content:fs.readFileSync('../../vstrecha/v2/film.js','utf8').split('function glow(')[0]+fs.readFileSync('../../botinki/v3/sponsor.js','utf8').split('function brand(')[1].split('\n}')[0].replace(/^/,'function brand(')+'\n}\n'+fs.readFileSync('film.js','utf8')})
 const ad=process.argv[2]==='ad',test=process.argv.slice(3).map(Number)
 const list=test.length?test:Array.from({length:1860},(_,i)=>i/30)
 for(let t of list){
 let jpeg=Buffer.from(await p.evaluate(([t,ad])=>{draw(Math.round(t*30),ad);return document.querySelector('canvas').toDataURL('image/jpeg',.965).split(',')[1]},[t,ad]),'base64')
 if(test.length)fs.writeFileSync('/tmp/g'+t+'.jpg',jpeg)
 else if(!process.stdout.write(jpeg))await once(process.stdout,'drain')
 }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
