window.__timelines = window.__timelines || {};
const tl = gsap.timeline({paused:true, defaults:{immediateRender:false}});
const $ = selector => document.querySelector(selector);
const on = {visibility:"visible"};
const off = {visibility:"hidden"};
const blur = "blur(9px)";
const noBlur = "blur(0px)";
const clipFull = "inset(0% 0% 0% 0%)";

function smear(target, at, duration, vertical=false, amount=23) {
  const filter = vertical ? "vertical" : "horizontal";
  const selector = vertical ? "#smear-y" : "#smear-x";
  const deviation = vertical ? "0 "+amount : amount+" 0";
  tl.set(target,{filter:"url(#"+filter+"-smear)"},at);
  tl.fromTo(selector,{attr:{stdDeviation:deviation}},
    {attr:{stdDeviation:"0 0"},duration,ease:"power2.out"},at);
  tl.set(target,{filter:"none"},at+duration);
}

function impact(x,y,at) {
  const hit=$(".hit");
  tl.fromTo(hit,{x:x-68,y:y-68,scale:.32,opacity:.68},{scale:1.55,opacity:0,duration:.23,ease:"power2.out"},at);
  tl.fromTo(".impact",{opacity:.44},{opacity:0,duration:.21,ease:"power2.out"},at);
}

function sweep(entry, exit, at, direction, vertical=false) {
  const axis = vertical ? "y" : "x";
  const distance = vertical ? 720 : 1080;
  tl.fromTo(entry,{[axis]:direction*distance},{[axis]:0,duration:.28,ease:"power3.out"},at);
  tl.to(exit,{[axis]:-direction*distance,duration:.28,ease:"power3.out"},at);
  smear([entry,exit],at,.27,vertical);
}

function transition(kind, shot, prev, at) {
  const now=shot.querySelector(".world"), before=prev.querySelector(".world");
  const outgoing=prev.querySelector(".hero"), incoming=shot.querySelector(".hero");
  const clear=at+.32;
  const fx=$(".cutfx"), line=$(".cutline");
  tl.set(shot,on,at);
  tl.set(prev,off,clear);
  switch(kind) {
    case "door":
      tl.set(fx,on,at-.14);
      tl.fromTo(".panel.left",{x:-550},{x:0,duration:.14,ease:"power3.in"},at-.14);
      tl.fromTo(".panel.right",{x:550},{x:0,duration:.14,ease:"power3.in"},at-.14);
      tl.to(".panel.left",{x:-550,duration:.25,ease:"power3.out"},at);
      tl.to(".panel.right",{x:550,duration:.25,ease:"power3.out"},at);
      tl.set(fx,off,at+.26);
      break;
    case "body":
      tl.set(fx,on,at-.15);
      tl.fromTo(".wiper",{x:-1000},{x:1000,duration:.36,ease:"power1.inOut"},at-.15);
      tl.fromTo(shot,{clipPath:"inset(0% 100% 0% 0%)"},{clipPath:clipFull,duration:.18,ease:"power1.out"},at);
      tl.set(fx,off,at+.22);
      break;
    case "push":
    case "whip":
      sweep(now,before,at,kind==="push"?-1:1);
      if(kind==="push") tl.fromTo(incoming,{rotation:-21},{rotation:-11,duration:.36,ease:"back.out(1.7)"},at+.1);
      break;
    case "feed":
    case "drop":
    case "pull":
      sweep(now,before,at,kind==="drop"?-1:1,true);
      if(kind==="pull") tl.to(outgoing,{y:-840,rotation:26,duration:.24,ease:"power2.in"},at-.11);
      break;
    case "swipe":
      tl.fromTo(shot,{clipPath:"inset(0% 0% 100% 0%)"},{clipPath:clipFull,duration:.23,ease:"power3.out"},at);
      tl.to(outgoing,{y:240,rotation:-14,filter:blur,duration:.23,ease:"power2.in"},at-.08);
      break;
    case "receiptMatch":
      tl.to(before,{scale:1.56,transformOrigin:"66% 70%",duration:.19,ease:"power2.in"},at-.14);
      tl.fromTo(now,{scale:1.26,x:160,y:170,opacity:.32},{scale:1,x:0,y:0,opacity:1,duration:.23,ease:"power3.out"},at);
      smear(now,at,.21,true,15);
      break;
    case "paperUnfold": {
      tl.to(outgoing,{scale:1.80,y:135,rotation:-7,duration:.28,ease:"power2.in"},at-.20);
      tl.fromTo(shot,{clipPath:"inset(0% 19% 73% 19%)"},{clipPath:clipFull,duration:.28,ease:"power2.out"},at);
      tl.fromTo(incoming,{scaleY:.31,y:-65},{scaleY:1,y:0,duration:.27,ease:"power3.out"},at);
      smear(incoming,at,.16,true,12);
      break;
    }
    case "calendarTotal":
      tl.to(before,{scale:1.67,transformOrigin:"72% 68%",duration:.22,ease:"power3.in"},at-.17);
      tl.fromTo(now,{scale:1.12,opacity:.35},{scale:1,opacity:1,duration:.19,ease:"power3.out"},at);
      impact(800,490,at);
      break;
    case "safeClose": {
      tl.set(now,{scale:1.58,transformOrigin:"50% 49%"},at);
      break;
    }
    case "crateWipe": {
      const crate=prev.querySelector(".box");
      tl.to(crate,{x:27,y:42,scale:5.3,rotation:-8,duration:.34,ease:"power3.in"},at-.29);
      tl.fromTo(shot,{clipPath:"inset(0% 0% 0% 100%)"},{clipPath:clipFull,duration:.24,ease:"power2.inOut"},at);
      smear(crate,at-.075,.18,false,20);
      break;
    }
    case "priceClose":
      tl.fromTo(now,{scale:1.35,transformOrigin:"69% 52%",opacity:.35},{scale:1,opacity:1,duration:.22,ease:"power3.out"},at);
      break;
    case "hangBack":
      tl.to(before,{scale:1.41,transformOrigin:"69% 48%",duration:.2,ease:"power2.in"},at-.14);
      tl.fromTo(now,{scale:1.25,transformOrigin:"69% 50%",opacity:.36},{scale:1,opacity:1,duration:.34,ease:"power3.out"},at);
      break;
    case "stamp":
      tl.to(outgoing,{scale:1.55,filter:blur,duration:.14,ease:"power3.in"},at-.14);
      tl.fromTo(now,{scale:1.20,opacity:.38},{scale:1,opacity:1,duration:.17,ease:"power3.out"},at);
      tl.fromTo(incoming,{scale:1.65,rotation:5},{scale:1,rotation:-4,duration:.28,ease:"back.out(2)"},at+.04);
      break;
    case "match":
      tl.to(outgoing,{scale:.53,x:170,y:-33,duration:.2,ease:"power2.in"},at-.16);
      tl.fromTo(now,{scale:1.30,filter:blur,opacity:.48},{scale:1,filter:noBlur,opacity:1,duration:.24,ease:"power3.out"},at);
      break;
    case "billGate": {
      tl.to(outgoing,{x:-215,rotation:-9,duration:.19,ease:"power2.in"},at-.145);
      tl.to(before,{scale:2.06,transformOrigin:"33% 48%",filter:blur,duration:.23,ease:"power3.in"},at-.14);
      tl.fromTo(now,{scale:1.27,rotation:5,filter:blur,opacity:.12},
        {scale:1,rotation:0,filter:noBlur,opacity:1,duration:.27,ease:"power3.out"},at);
      break;
    }
    case "wheelGate": {
      const lever=prev.querySelector(".wheel");
      const glint=lever.querySelector(".glint");
      const sourceCenter="50% 49%";
      tl.to(lever,{rotation:0,duration:.42,ease:"power2.inOut"},at-.64);
      tl.fromTo(glint,{x:-90,opacity:.45},{x:120,opacity:0,duration:.21,ease:"power2.out"},at-.22);
      tl.to(before,{scale:2.60,transformOrigin:sourceCenter,duration:.19,ease:"power3.in"},at-.19);
      tl.fromTo(shot,{clipPath:"circle(0% at 50% 49%)"},{clipPath:"circle(75% at 50% 49%)",duration:.14,ease:"power2.out"},at);
      tl.fromTo(now,{scale:1.43,transformOrigin:sourceCenter},
        {scale:1,duration:.31,ease:"power3.out"},at);
      tl.to(prev.querySelectorAll(".bolt"),{x:n=>n<2?52:-52,duration:.15,ease:"power2.in"},at-.24);
      tl.fromTo(shot.querySelector(".ring b"),{scale:.62},{scale:1,duration:.27,ease:"back.out(2)"},at+.035);
      break;
    }
    case "spin":
    case "wheel":
      tl.to(before,{scale:1.58,rotation:kind==="spin"?-17:13,filter:blur,duration:.18,ease:"power2.in"},at-.16);
      tl.fromTo(now,{scale:1.30,rotation:kind==="spin"?17:-13,filter:blur,opacity:.68},
        {scale:1,rotation:0,filter:noBlur,opacity:1,duration:.25,ease:"power3.out"},at);
      break;
    default: {
      const anchor=kind==="portal"?"69% 45%":"50% 50%";
      tl.to(before,{scale:kind==="portal"?2.45:1.65,transformOrigin:anchor,filter:blur,duration:.19,ease:"power3.in"},at-.17);
      tl.fromTo(now,{scale:1.23,filter:blur,opacity:.58},
        {scale:1,filter:noBlur,opacity:1,duration:.24,ease:"power3.out"},at);
    }
  }
  if (["whip","feed","stamp","portal"].includes(kind)) {
    tl.set(fx,on,at-.08);
    tl.set([".panel.left",".panel.right",".wiper"],off,at-.08);
    tl.fromTo(line,{x:-820,opacity:.22},{x:830,opacity:.02,duration:.20,ease:"power2.out"},at-.08);
    tl.set(fx,off,at+.14);
    tl.set([".panel.left",".panel.right",".wiper"],on,at+.14);
  }
  if (kind==="door") tl.set(".wiper",off,at-.14).set(".wiper",on,at+.26);
  if (kind==="body") tl.set([".panel.left",".panel.right"],off,at-.15).set([".panel.left",".panel.right"],on,at+.22);
}

function moveProps(shot, i, start, duration) {
  const to = (selector, fromVars, toVars, offset=.03) => {
    const target=shot.querySelector(selector);
    if(target) tl.fromTo(target,fromVars,toVars,start+offset);
  };
  const sign=i%2 ? -1 : 1;
  to(".far",{x:-24*sign,scale:1.0},{x:31*sign,scale:1.075,duration,ease:"none"});
  to(".near",{x:-74*sign},{x:72*sign,duration,ease:"none"});
  if(i===9||i===10) tl.set(shot.querySelector(".props"),{scale:1.015,x:0},start);
  else to(".props",{scale:i===8?1.13:1.015,x:-14*sign},{scale:i===8?1.015:1.10,x:i===8?0:18*sign,duration,ease:"none"});
  const sprite=shot.querySelector(".actor i");
  if(sprite) {
    const push=sprite.classList.contains("pose-push");
    const middle=[5,7,9,13,14,15,18].includes(i);
    const offset=push && middle ? Math.max(.07,duration-.76) : .03;
    const actionTime=push && middle ? .46 : Math.min(duration-.08, .88);
    tl.fromTo(sprite,{backgroundPosition:"0% 0%"},{backgroundPosition:"100% 0%",duration:actionTime,ease:"steps(15)"},start+offset);
  }
  to(".actor.walk",{x:-195,y:22},{x:21,y:0,duration:.82,ease:"power2.out"},0);
  if(![13,15,18].includes(i)) to(".tag",{rotation:-28,scale:.76},{rotation:-9,scale:1,duration:.54,ease:"back.out(2)"},.09);
  to(".briefcase",{y:-62,rotation:9},{y:0,rotation:0,duration:.34,ease:"back.out(2)"},.10);
  to(".belt",{x:-94},{x:83,duration:.85,ease:"none"},.04);
  to(".till", {rotation:6,scale:1.14},{rotation:0,scale:1,duration:.45,ease:"back.out(1.4)"},.06);
  to(".receipt.picked",{y:-140,rotation:12},{y:0,rotation:-5,duration:.42,ease:"power3.out"},.05);
  Array.from(shot.querySelectorAll(".calendar i")).forEach((item,k)=>{
    tl.fromTo(item,{backgroundColor:"#eae2d2",scale:.88},{backgroundColor:"#ffd60a",scale:1,duration:.13,ease:"back.out(2)"},start+.13+k*.043);
  });
  Array.from(shot.querySelectorAll(".coins i")).forEach((item,k)=>{
    tl.fromTo(item,{y:-190-15*k,rotation:-35},{y:0,rotation:0,duration:.52,ease:"bounce.out"},start+.11+k*.06);
  });
  Array.from(shot.querySelectorAll(".groceries i")).forEach((item,k)=>{
    tl.fromTo(item,{y:87,scale:.8},{y:0,scale:1,duration:.46,ease:"back.out(1.4)"},start+.10+k*.075);
  });
  if(i===8) to(".wheel",{rotation:-8},{rotation:-32,duration:.48,ease:"power2.inOut"},.53);
  if(i===4) {
    to(".papercheck",{y:-239,rotation:-11,scaleY:.53},{y:0,rotation:-8,scaleY:1,duration:.58,ease:"power2.out"},.47);
  }
  if(i===5) {
    to(".fold",{scale:.43,rotation:0},{scale:1.11,rotation:-16,duration:.27,ease:"power2.out"},.74);
  }
  if(i===9) {
    tl.set(shot.querySelector(".wheel"),{rotation:-32},start);
  }
  if(i===13 || i===18) {
    to(".hung",{rotation:-16,y:-32,scale:.97},{rotation:-9,y:0,scale:1,duration:.56,ease:"elastic.out(1,.55)"},.32);
  }
  if(i===14) {
    to(".basket",{scaleY:1,transformOrigin:"50% 100%"},{scaleY:.92,yoyo:true,repeat:1,duration:.14,ease:"power2.inOut"},.61);
    to(".box",{y:141,rotation:2},{y:-34,rotation:-5,duration:.46,ease:"power3.out"},.73);
  }
  if(i===15) {
    const tag=shot.querySelector(".flip-tag");
    tl.to(tag,{scaleY:.11,rotation:-19,duration:.14,ease:"power2.in"},start+.48);
    tl.set(shot.querySelector(".oldprice"),{opacity:0},start+.62);
    tl.set(shot.querySelector(".newprice"),{opacity:1},start+.62);
    tl.to(tag,{scaleY:1,rotation:-9,duration:.30,ease:"back.out(2)"},start+.62);
    impact(717,323,start+.71);
  }
  if(i===16) to(".tag",{rotation:-14},{rotation:-9,duration:.53,ease:"elastic.out(1,.55)"},.04);
  to(".formula b",{scale:.65,rotation:-20},{scale:1,rotation:0,duration:.41,ease:"back.out(2.2)"},.13);
  to(".minus",{y:-145,rotation:14},{y:0,rotation:-6,duration:.43,ease:"back.out(1.5)"},.09);
  to(".sticker",{scale:1.72,rotation:-30},{scale:1,rotation:-13,duration:.33,ease:"back.out(2.1)"},.19);
  to(".pencil",{x:-410,y:48},{x:30,y:-20,duration:.82,ease:"power2.inOut"},.21);
  to(".written",{clipPath:"inset(0 100% 0 0)"},{clipPath:"inset(0 0% 0 0)",duration:.65,ease:"power1.inOut"},.28);
  to(".line i",{scaleX:0},{scaleX:1,duration:.78,ease:"power2.inOut"},.26);
}

function captions(shot, start, duration) {
  const groups=Array.from(shot.querySelectorAll(".words"));
  const slots=groups.length>1 ? [.51,.49] : [1];
  let at=start;
  groups.forEach((group,i)=>{
    const length=duration*slots[i];
    const words=Array.from(group.querySelectorAll("span"));
    const total=words.reduce((acc,w)=>acc+w.textContent.length,0);
    if(total>18) group.style.gap="15px";
    if(total>20) words.forEach(word=>word.style.fontSize="62px");
    tl.set(group,on,at);
    tl.fromTo(group,{y:17},{y:0,duration:.15,ease:"power3.out"},at);
    let elapsed=0;
    const weights=words.map(word=>Math.max(3, word.textContent.length));
    const sum=weights.reduce((a,b)=>a+b,0);
    words.forEach((word,index)=>{
      const wordStart=at+elapsed;
      const wordLength=length*weights[index]/sum;
      tl.set(word,{color:"#FFD60A"},wordStart);
      tl.fromTo(word,{scale:1.15},{scale:1,duration:Math.min(.15,wordLength),ease:"power3.out"},wordStart);
      if(index+1<words.length) tl.set(word,{color:"#FAF9F6"},wordStart+wordLength);
      elapsed+=wordLength;
    });
    if(at+length<shots.at(-1).start/30+shots.at(-1).count/30-.001) tl.set(group,off,at+length);
    at+=length;
  });
}
tl.set([".panel.left",".panel.right"],{x:"-130%"},0);
tl.set(".panel.right",{x:"130%"},0);
tl.set(".wiper",{x:-1200},0);
shots.forEach(({start,count,transition:kind},index)=>{
  const at=start/30,duration=count/30;
  const shot=$("#shot-"+index);
  if(index>0) transition(kind,shot,$("#shot-"+(index-1)),at);
  else {
    tl.set(shot,on,0);
    tl.fromTo(shot.querySelector(".world"),{scale:1.17},{scale:1,duration:.46,ease:"power3.out"},0);
  }
  moveProps(shot,index,at,duration);
  captions($("#cap-"+index),at,duration);
});
window.__timelines.svoboda=tl;
if(new URLSearchParams(location.search).has("play")) tl.play(0);
