const c=document.querySelector('canvas').getContext('2d'),I='#151515',W='#ffffff',Y='#ffd60a',O='#ef4025',S='#dcdcdc',T='#545454',D='#262626',M='#f4b724',A=Math.PI,B=2*A;
const {sin,cos,abs,floor,sqrt}=Math;
const sat=x=>Math.max(0,Math.min(1,x)),r=(x,a,b)=>sat((x-a)/(b-a)),ease=x=>x*x*(3-2*x),e=(x,a,b)=>ease(r(x,a,b)),out=(x,a,b)=>1-(1-r(x,a,b))**3,acc=(x,a,b)=>r(x,a,b)**3;
function at(x,y,s,a,fn,sy=s){c.save();c.translate(x,y);c.rotate(a);c.scale(s,sy);fn();c.restore()}
function paint(bg,w=0,ink=I){if(bg){c.fillStyle=bg;c.fill()}if(w){c.strokeStyle=ink;c.lineWidth=w;c.stroke()}}
function rect(x,y,w,h,b,k=0,z=0,i=I){c.beginPath();c.roundRect(x,y,w,h,z);paint(b,k,i)}
function circ(x,y,d,b,k=0,i=I){c.beginPath();c.arc(x,y,d,0,B);paint(b,k,i)}
function line(p,w,b=I){c.beginPath();for(let i=0;i<p.length;i+=2)c.lineTo(p[i],p[i+1]);paint(null,w,b)}
function poly(p,b,w=0){c.beginPath();for(let i=0;i<p.length;i+=2)c.lineTo(p[i],p[i+1]);c.closePath();paint(b,w)}
function txt(t,x,y,size,b=I,max=1000){c.fillStyle=b;c.textAlign='center';c.textBaseline='middle';c.font=size+'px Os, "DejaVu Sans"';c.fillText(t,x,y,max)}
function grad(y,h,...cols){const g=c.createLinearGradient(0,y,0,y+h);cols.forEach((b,i)=>g.addColorStop(i/(cols.length-1),b));return g}
function bg(b){rect(-1800,-1600,4680,3920,b)}
function rays(x,y,t,b,n=28){at(x,y,1,t,()=>{for(let i=0;i<n;i++){c.rotate(B/n);poly([0,0,1850,-90,1850,90],b)}})}
function dash(x,y,d,n,l,w,b,a=0){at(x,y,1,a,()=>{for(let i=0;i<n;i++){line([0,-d,0,-d+l],w,b);c.rotate(B/n)}})}
function burst(x,y,t){if(t<=0||t>=1)return;c.save();c.globalAlpha=1-t;dash(x,y,38+t*138,11,50,10,Y,.14);circ(x,y,80*t,null,6,W);c.restore()}
function shadow(x,y,w){at(x,y,1,0,()=>circ(0,0,w,'#0003'),.1)}
function bolt(x,y,d=12){circ(x,y,d,S,4);line([x-d*.5,y+d*.5,x+d*.5,y-d*.5],4)}
function gear(x,y,d,n,a,b){
 at(x,y,1,a,()=>{
 for(let i=0;i<n;i++){c.rotate(B/n);rect(-d/n*1.6,-d-16,d/n*3.2,42,b,6,5)}
 circ(0,0,d,b,7);circ(0,0,d*.72,'#fafafa',6);
 for(let j=0;j<6;j++){c.rotate(B/6);line([0,0,0,d*.75],d*.18,b)}
 circ(0,0,d*.29,b,6);bolt(0,0,d*.13)
 })
}
const mix=(a,b,u)=>a+(b-a)*u;
function alpha(a,fn){c.save();c.globalAlpha*=sat(a);fn();c.restore()}
function clip(x,y,w,h,fn){c.save();rect(x,y,w,h);c.clip();fn();c.restore()}
function camera(x,y,z,fn,roll=0){at(540,360,z,roll,()=>{c.translate(-x,-y);fn()})}
function paper(t){
 bg(W);rays(540,360,t*.04,'#f2f2f2',28);
 for(let i=0;i<34;i++)for(let j=0;j<20;j++)circ(i*42-120+sin(t)*25,j*42,1.7,'#00000012')
}
function plate(x,y,s,w=440,col=Y){
 at(x,y,1,0,()=>{
 rect(-w/2+6,-53,w,132,I,6,15);rect(-w/2,-64,w,128,col,7,15);
 txt(s,0,-6,84,col===O?W:I,w-85);for(let z of [-1,1])bolt(z*(w/2-24),0,8)
 })
}
function note(x,y,k=1,a=0){
 at(x,y,k,a,()=>{
 rect(-143,-55,304,155,'#0002',0,10);
 rect(-150,-65,300,150,'#bababa',6,9);
 for(let j=1;j<=4;j++)line([-145,53+6*j,145,53+6*j],2,T);
 rect(-150,-82,300,144,'#fffae5',6,8);rect(-138,-71,276,121,null,3,5);
 for(let i=0;i<11;i++){c.beginPath();c.ellipse(32,-10,54+i*4,51,.1*i,0,B);paint(null,1.1,'#b2a778')}
 for(let j of [-1,1])for(let q of [-1,1])circ(j*123,-10+q*45,7,I);
 rect(-110,-80,47,163,Y,4);rect(-109,61,45,20,M,2);
 for(let j=0;j<6;j++)rect(-102+j*6,27,2,21,I);
 txt('₽',-87,-20,35);rect(-48,-47,165,73,'#fffae5',0,6);txt('2 500',34,-15,62)
 })
}
function ghost(x,y,w=1){
 at(x,y,w,0,()=>{c.save();c.setLineDash([17,11]);rect(-147,-79,294,158,'#ef402511',5,9,O);c.restore();txt('?',0,-6,89,O)})
}
function man(x,y,k,pose,u=0,rot=0){
 at(x,y,k,rot,()=>{
 let arm,leg,head=[0,-154];
 if(pose==='detect'){
 arm=[[-55,-69,-42,-23],[55,-64,108,-105+u]];leg=[[-32,57,-56,121],[44,56,42,121]];head=[17,-154+u*.14]
 }else if(pose==='jump'){
 arm=[[-83,-134,-126,-191+16*sin(u)],[69,-99,121,-143]];leg=[[-62,31,-121,11],[53,48,100,92+18*cos(u)]]
 }else if(pose==='brace'){
 arm=[[-74,-82,-126,-50],[64,-76,111,-54]];leg=[[-68,14,-44,67],[65,18,59,67]]
 }else if(pose==='catch'){
 arm=[[-70,-125,-81,-215+u],[70,-125,81,-215+u]];leg=[[-33,62,-55,125],[28,68,57,125]]
 }else{
 arm=[[-70,-66,-119,-102+u],[66,-67,109,-108+u]];leg=[[-20,65,-20,124],[20,65,21,124]]
 }
 for(let z=0;z<2;z++){line([z?12:-12,0,...leg[z]],27);line([0,-88,...arm[z]],20)}
 line([0,-5,0,-99],53);circ(...head,45,I);
 line([head[0]+5,head[1]+13,head[0]+19,head[1]+(pose==='jump'?18:13),head[0]+27,head[1]+10],4,W);
 if(pose==='detect'){
 at(head[0],head[1]-31,1,-.09,()=>{rect(-41,-37,78,43,Y,6,15);rect(-40,-13,82,16,I);rect(-63,-2,134,11,Y,6,4)});
 line([105,-101+u,174,-175+u],25);line([108,-104+u,166,-168+u],11,M)
 }
 })
}
function lens(x,y,t){
 at(x,y,1,0,()=>{
 c.save();c.beginPath();c.arc(0,0,88,0,B);c.clip();bg(W);note(-33,14,1.01);c.restore();
 circ(0,0,91,'#ffd60a12',16);circ(0,0,97,null,4,Y);
 c.beginPath();c.arc(0,0,68,3.55,4.52);paint(null,10,'#bfbfbf')
 })
}
function safe(t,amount){
 paper(t);shadow(658,638,440);
 rect(269,104,761,527,'#a8a8a8',9,42);rect(235,77,744,531,grad(77,531,W,S,'#bfbfbf'),9,42);
 rect(276,112,662,455,D,8,22);
 for(let i=0;i<2;i++)for(let j=0;j<2;j++){
 let x=447+320*i,y=238+205*j;
 rect(x-154,y-99,308,194,'#eee',4,13);
 rect(x-147,y-93,294,16,'#bbb',0,6);
 }
 for(let z of [0,1]){for(let y of [114,562])bolt(256+698*z,y,11);rect(957,152+263*z,49,114,S,6,12);rect(962,180+263*z,39,20,Y,4)}
 for(let i=0;i<19;i++)rect(335+i*30,582,17,7,I);
 for(let [x,y] of [[447,238],[447,443],[767,443]])note(x,y,.91);
 ghost(767,238,.91);
 if(amount)at(603,88,.78,0,()=>plate(0,0,amount,449))
}
function detect(t){
 const b=sin(t*5)*17,dx=out(t,0,.65),zoom=acc(t,2.1,2.6);
 const x=106+106*dx,y=473, lx=x+221,ly=y-232+b;
 camera(mix(540,lx,zoom),mix(360,ly,zoom),1+zoom*7,()=>{
 safe(t);shadow(x,613,108);
 man(x,y,1.03,'detect',b);lens(lx,ly,t);
 if(t<1.8){at(767,238,1+sin(t*9)*.055,0,()=>{dash(0,0,115,8,15,5,O,t)})}
 },-.012*zoom)
}
function rewind(t){
 let k=out(t,0,.61),u=e(t,.24,1.02);
 camera(mix(767,540,k),mix(238,360,k),1+4.4*(1-k),()=>{
 safe(t);for(let j=3;j>=0;j--){
 let v=Math.max(0,u-j*.054);alpha(j?.16:1,()=>note(767+130*(1-v),238-453*(1-v),.91,(1-v)*.58))
 }
 burst(767,238,(t-.93)*3);
 at(133,375,1,0,()=>{circ(0,0,79,I,5);for(let q of [-1,1])poly([q*21+16,-30,q*21-23,0,q*21+16,30],Y)});
 at(596,88,.82*out(t,.84,1.16),0,()=>plate(0,0,'10 000 ₽'));
 if(t<1.06)for(let i=0;i<8;i++)rect(0,(i*102+t*675)%720,1080,6,'#ffffffaa')
 })
}
function belt(t){
 const hit=e(t,.47,.63),bounce=hit-e(t,.75,.98),fall=acc(t,.68,1.42);
 paper(t);
 for(let i=0;i<2;i++){gear(236+596*i,629,97,16,t*(i?-1:1),S)}
 for(let j=0;j<2;j++){
 let x=280+520*j;
 at(x-246,488,1,j*1.52*e(t,.62,.94),()=>{
 rect(0,-19,494,69,T,6,10);for(let i=0;i<9;i++){circ(28+i*54,15,21,S,4);bolt(28+i*54,15,7)}
 })
 for(let q=0;q<2;q++){
 let x2=x-121+q*242;note(x2,402+j*(57*bounce+fall*(540+q*150)),.75,j*(q?-.45:.33)*fall)
 }}
 const y=-60+349*hit-420*acc(t,.74,1.32);
 rect(719,-500,160,590+y,grad(0,295,T,W,S),7,8);
 rect(558,y-74,484,150,I,7,20);rect(552,y-84,484,145,O,9,16);txt('−50%',794,y-18,109,W);
 burst(791,347,(t-.6)*3);
 const p=e(t,.18,.88);
 if(p<1)man(713-408*p,250-71*sin(A*p)+28*p,.74,'jump',t*12,-.12);
 else man(305,279,.91,'brace');
 for(let i=0;i<5;i++)line([92+i*47,546,116+i*47,546],9,M)
}
function left(t){
 paper(t);const v=out(t,0,.4);
 at(540,335,.9+v*.1,0,()=>{
 rect(-438,-147,888,317,I,9,24);rect(-444,-163,889,313,'#fafafa',8,24);
 for(let i=0;i<2;i++){
 let x=i*386-193;ghost(x,0,1.15);
 note(x,-433*(1-out(t,i*.12,.43+i*.12)),1.18,0);burst(x,92,(t-.39-i*.12)*3);
 }
 for(let z of [-1,1])bolt(416*z,-132,10)
 });
 at(540,106,1,0,()=>plate(0,0,'ОСТАЛОСЬ',376,W));
 at(540,582,out(t,.43,.72),0,()=>plate(0,0,'5 000 ₽',458));
}
function plus(t){
 paper(t);let y=148-313*(1-out(t,0,.44)),b=13*sin(t*7);
 for(let i=0;i<2;i++){
 let x=416+248*i;
 line([x,-90,x,y],7);for(let j=0;j<12;j++)rect(x-9,y-j*25,18,33,null,4,8)
 }
 at(540,y,1,.05*sin(6*t),()=>plate(0,0,'+50%',427));
 shadow(540,645,147);man(540,500,1.04,'catch',b);
 for(let j of [-1,1]){
 let x=540+j*315;
 ghost(x,346,.9);line([x,466,x,518],5,I);line([x-15,500,x,518,x+15,500],6);
 txt('2 500?',x,563,51)
 }
 for(let z of [-1,1]){let x=540+z*85;line([x-16,267+b,x-30,235+b],5,M);line([x+17,267+b,x+29,235+b],5,M)}
}
function scanner(t){
 paper(t);const k=e(t,.48,1.38),f=e(t,1.51,2.4),l=e(t,2.4,2.95);
 rect(89,68,902,565,S,9,37);rect(119,103,842,494,W,7,24);
 for(let x of [154,926])for(let y of [83,615])bolt(x,y,9);
 for(let j=0;j<=32;j++)line([156+j*24,146,156+j*24,146+(j%4===0?32:15)],4);
 rect(152,206,776,240,'#f1f1f1',4,9);
 for(let z of [-1,1])note(540+z*192,321,1.12);
 const sx=150+k*390;
 clip(150,198,sx-150,253,()=>{rect(150,198,390,253,'#ffd60a55');note(348,321,1.12)});
 line([sx,171,sx,466],14,I);line([sx,174,sx,461],7,Y);
 if(f>0){
 at(540,321,1,0,()=>{
 const w=384*abs(cos(f*A)),shade=sin(f*A);
 at(0,0,f<.5?1:-1,0,()=>{
 poly([0,-118,w,-118-56*shade,w,118+56*shade,0,118],f<.5?'#f7f7f7':Y,6);
 if(w>12)at(w/2,0,w/384,0,()=>{if(f<.5)note(0,0,1.1);else at(0,0,-1,0,()=>txt('50%',0,-4,109))},1);
 })
 })
 }
 if(l>0)note(348+192*l,321+18*sin(l*A),1.11+l*.46,-.08*l);
 rect(206,474,668,91,I,0,10);
 txt(t<1.45?'БАЗА  •  5 000 ₽':'ПОЛОВИНА  •  2 500 ₽',540,515,54,Y);
}
function landing(t){
 paper(t);const u=acc(t,0,.55),j=e(t,.53,.68)-e(t,.73,1.02);
 shadow(540,640,150);
 man(540,502+j*53,1,'catch',j*31);
 const y=-161+378*u+84*j;
 for(let a of [-1,1]){shadow(540+a*344,625,150);note(540+a*342,533+4*sin(6*t+a),.98)}
 note(540,y,.79,(1-u)*.25);
 burst(540,328,(t-.54)*3);
 for(let i of [-1,1])txt('+',540+205*i,439,84);
 if(t>.72)at(540,70,.85*out(t,.72,1.02),0,()=>plate(0,0,'+2 500 ₽'))
}
function reveal(t){
 paper(t);safe(t,'7 500 ₽');
 man(142,495,.88,'shrug',-11*sin(6*t));shadow(142,616,99);
 const h=e(t,.1,.4)-e(t,.4,.7);
 alpha(h*.33,()=>note(767,238,.91));
 at(767,238,out(t,.5,.75),-.1,()=>{rect(-133,-51,266,102,O,6,9);txt('−2 500',0,-6,63,W)});
}
function doubling(t){
 paper(t);

 for(let i=0;i<=1;i++){
 let y=166+i*361;
 rect(50,y-105,980,216,'#f9f9f9',7,18);
 for(let j=0;j<2;j++)note(195+j*228,y,.7);
 if(i===0){txt('5 000 ₽',785,y-7,86)}
 else for(let j=0;j<2;j++){
 let x=651+j*228;ghost(x,y,.7);
 let k=e(t,.42+j*.12,1.23+j*.12);
 if(k>0)note(195+228*j+456*k,y-77*sin(k*A),.7,-.14*sin(k*A))
 }
 }
 line([184,294,184,395],9);poly([160,373,208,373,184,404],I);
 at(540,346,.88,0,()=>plate(0,0,'+100%',369));
 if(t>1.17)at(540,644,.81*out(t,1.17,1.43),0,()=>plate(0,0,'10 000 ₽',456));
}
const shots=[[0,detect],[78,rewind],[132,belt],[191,left],[249,plus],[312,scanner],[405,landing],[463,reveal],[519,doubling],[591,detect]];
const words=[
 [0,'МИНУС 50%.',0],[34,'ПОТОМ ПЛЮС 50%.',1],[78,'СНОВА ПРИ СВОИХ?',2],
 [103,'БЫЛО 10 ТЫСЯЧ.',1],[132,'ПОЛОВИНУ ПОТЕРЯЛИ.',0],[191,'ОСТАЛОСЬ 5 ТЫСЯЧ.',1],
 [249,'ТЕПЕРЬ ПЛЮС 50%.',2],[283,'ВЕРНУТСЯ ОБЕ?',1],[312,'ПОЛОВИНА ОТ ЧЕГО?',2],
 [354,'ОТ ПЯТИ ТЫСЯЧ.',1],[405,'ВЕРНЁТСЯ ОДНА.',1],[463,'ИТОГО 7 500 ₽.',1],
 [519,'С ПЯТИ ДО ДЕСЯТИ?',3],[559,'НУЖНО ПЛЮС 100%.',2]];
function film(f){
 c.lineCap=c.lineJoin='round';bg('#0c0c0c');c.save();c.translate(0,540);rect(0,0,1080,720);c.clip();bg(W);
 const [s,draw]=shots.findLast(a=>a[0]<=f), t=(f-s)/30;
 const z=s===0||s===78||s===591?1:1+.018*t;
 const bump=s===132?14*(1-r(t,.63,.94))*sin(t*84)*(t>.63):0;
 camera(540,360+bump,z,()=>draw(s===591?(f-600)/30:t));
 if(f>48&&f<63){alpha(sin(A*(f-46)/21),()=>{for(let a of [-1,1])poly([562+a*57,260,562+a*57,459,434+a*57,360],'#111111a6',6)})}
 for(let frame of [132,191,312,405,591]){
 let d=f-frame;if(abs(d)>6)continue;
 if(frame===191||frame===405){
 const v=(d+6)/12;
 note(540,(frame===191?1:-1)*d*173+360,5.55,.085*sin(v*A))
 }else if(frame===312){
 let w=abs(d)*106;
 for(let z of [-1,1])at(540+z*w,0,z,0,()=>{rect(0,-50,610,850,S,10);rect(12,-50,18,840,Y,5);for(let i=0;i<6;i++)bolt(66,72+i*119)},1)
 }else{
 let y=360+d*172;
 at(540,y,1,-.06,()=>{rect(-720,-444,1440,888,frame===132?O:Y,11);dash(0,0,340,36,37,8,I);circ(0,0,282,W,12);txt(frame===132?'−50%':'?',0,-21,205)})
 }
 }
 c.restore();
 txt('КУДА ДЕЛИСЬ',540,387,75,W);
 txt('2 500 ₽?',540,476,106,Y);
 // A discarded pair crosses the lower matte on the way out.
 if(f>=159&&f<172){
 clip(0,1260,1080,85,()=>alpha(1-e(f,166,171),()=>{
   at(540,900,z,0,()=>{c.translate(-540,-900);for(let q=0;q<2;q++){
    let drop=acc(t,.68,1.42);
    note(679+q*242,942+drop*(540+q*150),.75,(q?-.45:.33)*drop)
   }})
 }))
 }
 const [start,label,hi]=words.findLast(a=>f>=a[0]);
 const tokens=label.split(' ');c.font='74px Os';const widths=tokens.map(a=>c.measureText(a).width);
 const full=widths.reduce((p,v)=>p+v+17,-17);
 at(540,1391+10*(1-out(f,start,start+4)),Math.min(1,930/full),0,()=>{
 let x=-full/2;
 tokens.forEach((v,i)=>{txt(v,x+widths[i]/2,0,74,i===hi||(label==='ИТОГО 7 500 ₽.'&&i===2)?Y:W);x+=widths[i]+17})
 })
}
