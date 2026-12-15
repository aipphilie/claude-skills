const fs=require('node:fs'),{once}=require('events')
const {createCanvas,Path2D,loadImage,GlobalFonts}=require(process.env.CANVAS||process.env.HOME+'/.agents/skills/directing-stickman-videos/node_modules/@napi-rs/canvas')
GlobalFonts.registerFromPath('../../odin/kod/fonts/Oswald-Bold.ttf','Os')
const canvas=createCanvas(1080,1920),document={querySelector:()=>canvas}
const lines=fs.readFileSync('cues.txt','utf8').trim().split('\n').map(l=>l.split('|'))
const src=fs.readFileSync('../../vstrecha/v2/film.js','utf8').split('function glow(')[0]+fs.readFileSync('../../botinki/v3/sponsor.js','utf8').split('function brand(')[1].split('\n}')[0].replace(/^/,'function brand(')+'\n}\n'+fs.readFileSync('film.js','utf8')
;(async()=>{
 const logo=await loadImage('../../../branding/ne-vpn/avatar-A-shchit.png')
 if(process.argv[2]==='poster'){eval(src+fs.readFileSync('poster.js','utf8')+';poster()');fs.writeFileSync('Cover.png',canvas.toBuffer('image/png'));return}
 const drawFrame=eval(src+'\ndraw')
 const ad=process.argv[2]==='ad',test=process.argv.slice(3).map(Number)
 for(let n of test.length?test.map(t=>Math.round(t*30)):Array.from({length:1860},(_,i)=>i)){
  drawFrame(n,ad)
  if(test.length)fs.writeFileSync('/tmp/gn'+n+'.jpg',canvas.toBuffer('image/jpeg',96))
  else if(!process.stdout.write(canvas.toBuffer('image/jpeg',96)))await once(process.stdout,'drain')
 }
})().catch(err=>{console.error(err);process.exitCode=1})
