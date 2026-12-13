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
function city(t){
 bg(W);
 circ(790,237,155,Y);dash(790,237,195,34,26,4,M,t*.05);
 for(let j=0;j<2;j++)for(let i=-4;i<14;i++){
 const x=i*140-(t*(j?320:95)%140),y=230+j*148+sin((i+floor(t*(j?320:95)/140))*4.7+j)*94;
 rect(x,y,136,720,j?'#cdcdcd':'#ececec');line([x+24,y+5,x+24,y-38],4,j?'#cdcdcd':'#ececec');
 for(let a=0;a<3;a++)for(let k=0;k<6;k++)rect(x+13+a*39,y+20+k*43,24,28,(a+k+i)%5?'#ffffffba':Y);
 }
 rect(-500,625,2100,180,T,7);
 for(let i=-1;i<9;i++)line([i*170-t*550%170,662,i*170+108-t*550%170,662],10,W);
}
function caseAt(x,y,angle){at(x,y,1,angle,()=>{rect(-20,0,40,25,null,9,7);rect(-61,13,122,83,'#494949',7,10);rect(-60,16,120,40,M,6,8);rect(-10,47,20,24,Y,4,3)})}
// Limb joints in local space. Origin at pelvis.
function actor(x,y,s,ang,pose,t){
 at(x,y,s,ang,()=>{
 let arms,legs,head=[0,-155],mood=0;
 if(pose==='run'){
 let q=sin(t),v=cos(t);
 arms=[[-61*q,-52+18*v,-104*q+24,-93-31*q],[61*q,-52-18*v,104*q+24,-93+31*q]];
 legs=[-1,1].map(z=>[z*50*q+26,55-z*19*q,z*92*q-17,119-44*Math.max(0,z*v)-28*abs(q)]);
 head=[12,-154];caseAt(arms[1][2],arms[1][3],q*.65);
 }else if(pose==='fly'){arms=[[-78,-136,-135,-165],[68,-149,96,-204]];legs=[[-58,37,-126,26],[71,18,117,68]];mood=1}
 else if(pose==='drop'){arms=[[-68,-149,-76,-222],[68,-149,94,-210]];legs=[[-44,72,-50,135],[42,68,55,135]]}
 else if(pose==='land'){arms=[[-64,-61,-116,-39],[72,-59,120,-42]];legs=[[-73,19,-46,66],[80,21,47,66]];head=[19,-149]}
 else if(pose==='rest'){
 const mix=(a,b)=>a.map((v,i)=>v+(b[i]-v)*t);
 arms=[mix([-78,-136,-135,-165],[-63,-119,-26,-170]),mix([68,-149,96,-204],[62,-126,18,-164])];
 legs=[mix([-58,37,-126,26],[-15,72,-55,126]),mix([71,18,117,68],[33,52,4,133])];mood=1}
 else{arms=[[-72,-103,-105,-158],[60,-99,99,-151]];legs=[[-44,59,-39,127],[52,59,42,127]]}
 for(let j=0;j<2;j++){line([j?12:-12,-2,...legs[j]],27);line([0,-88,...arms[j]],20)}
 line([0,0,0,-96],54);circ(...head,45,I);
 const [hx,hy]=head;line([hx+1,hy+12,hx+14,hy+12+6*mood,hx+26,hy+10],4,W)
 })
}
function clockFace(t){
 circ(0,0,281,I,7);circ(0,-8,272,M,6);circ(0,-13,258,Y,5);circ(0,-10,235,W,10);
 at(0,-10,1,0,()=>{
 dash(0,0,215,60,10,3,I);dash(0,0,216,12,24,9,I);
 for(let j=1;j<=12;j++)txt(j,162*sin(B*j/12),-162*cos(B*j/12),42);
 at(0,0,1,3.66+t*.18,()=>line([0,13,0,-103],19));
 at(0,0,1,(t-.54)*B,()=>line([0,32,0,-177],8,O));
 circ(0,0,16,O,6);
 })
}
function alarm(t){
 bg(W);rays(540,365,.09*t,'#edededaa',22);
 rect(-600,630,2400,400,'#f4f4f4',5);shadow(540,646,250);for(let i=-9;i<10;i++)line([540+i*115,632,540+i*145,735],2,'#ddd');
 const j=t<1?sin(75*t)*.065:0;
 at(540,363,.92,j,()=>{
 for(let z of [-1,1])at(0,0,z,0,()=>{
 line([119,200,168,292],31);line([120,-166,182,-255],14);
 at(185,-232,1,.62,()=>{circ(0,-64,16,I);c.beginPath();c.arc(0,0,96,A,B);c.closePath();paint(Y,8);rect(-106,-9,212,22,M,7,8);line([-63,-43,-35,-66],9,W)});
 line([281,-236,340,-280],12);line([303,-192,372,-197],12);
 },1);
 line([0,-235,50*sin(45*t),-342],12);rect(50*sin(45*t)-39,-350,78,39,O,7,8);
 clockFace(t);rect(-82,53,164,64,I,0,9);txt('ПН  7:00',0,84,43,Y)
 })
}
function race(t){
 city(t);shadow(540,640,325);
 at(540,348,1,-t*1.83,()=>{circ(0,0,294,'#ffffffdc',19);circ(0,0,277,null,12,Y);dash(0,0,265,60,17,5,I);dash(0,0,266,12,34,11,I);for(let j=1;j<=12;j++)txt(j,210*sin(B*j/12),-210*cos(B*j/12),44,T)});
 const k=acc(t,1.19,1.86);
 for(let n=0;n<6;n++){let x=398-(t*560+71*n)%318;line([x,334+40*n,x+69,334+40*n],7,W)}
 if(k<.055){
 const a=t*16.5,v=sin(a);
 actor(540,464+22*abs(v)+6*cos(a*2),1.09,.17,'run',a);
 }
 else actor(540+473*k,450-419*sin(k*2.1),1.12+k*.62,.4*k,'fly',t);
 for(let i=0;i<3;i++){let x=i*620-(t*1300)%1860;if(x>235&&x<855)continue;rect(x,0,43,720,'#272727bc')}
}
function register(t,second){
 bg(W);rays(540,500,-t*.04,'#efefef');
 for(let i=0;i<9;i++){let x=i*148-70;line([x,0,x,720],3,'#00000010');bolt(x,75)}
 let press=e(t,.39,.51)-e(t,.6,.88);
 rect(-120,540,1320,330,S,12,48);rect(-60,593,1200,140,T,9,16);
 for(let i=-1;i<2;i++){
 const x=540+i*402,y=447+(i?36:92*press);
 rect(x-123,y,246,140,I,7,20);rect(x-165,y-52,330,104,i?T:M,10,25);rect(x-165,y-69,330,90,i?S:Y,9,24);
 txt(i?(i===-1?'×':'='):second?'−10 000':'₽',x,y-28,i?71:second?67:73)
 }
 for(let x=0;x<=1080;x+=28)line([x,622,x-14,692],9,D);

 const y=378+92*press;
 if(t<.414)actor(540-425*(1-r(t,0,.41)),y-119-500*(1-r(t,0,.41)**2),.89,-.33*(1-r(t,0,.41)),'drop',t);
 else if(t<.66)actor(540,y-57,.89,.01,'land',t);
 else actor(540,y-113-390*acc(t,.72,1.06),.89,0,'up',t);
 burst(540,y,(t-.4)*3);
}
function receipt(t){
 bg(W);rect(66,-80,948,805,'#eee',8,41);rect(95,-40,890,721,'#fafafa',4,32);
 for(let i of [120,960])for(let y of [50,640])bolt(i,y);
 rect(146,46,788,75,D,8,23);rect(169,63,742,37,I,0,20);
 let y=-550*(1-out(t,0,.43))-820*acc(t,1.55,1.87);
 c.save();rect(0,81,1080,1400);c.clip();
 at(540,y,1,0,()=>{
 rect(-334,0,698,641,'#0004');
 rect(-346,-90,692,693,W,4);for(let j=0;j<23;j++)poly([-346+j*30,601,-331+j*30,619,-316+j*30,601],W);
 txt('КАССОВЫЙ ЧЕК',0,162,52);for(let j=0;j<24;j++)rect(-292+j*25,214,15,4,I);
 rect(-312,249,624,151,Y);txt('50 000 ₽',0,317,121,I,580);txt('РАСХОДЫ ЗА МЕСЯЦ',0,449,43);
 for(let i=-53;i<54;i++)rect(i*5,515,1+(i*i%7)*.53,50,I);
 });c.restore();
 for(let i=0;i<5;i++)rect(450+i*43,25,24,12,i<floor(t*10)?M:D,0,5)
}
function year(t){
 bg(W);rays(540,380,-.09*t,'#eeeeee',18);
 const m=['ЯНВ','ФЕВ','МАР','АПР','МАЙ','ИЮН','ИЮЛ','АВГ','СЕН','ОКТ','НОЯ','ДЕК'];
 for(let i=0;i<12;i++){
 let x=186+i%4*236,y=144+~~(i/4)*214,u=out(t,i*.056,i*.056+.25);
 at(x,y-930*(1-u),1,(1-u)*.5,()=>{
 rect(-99,-77,210,175,I,0,13);rect(-103,-89,206,170,W,6,12);rect(-103,-89,206,53,O,6,8);txt(m[i],0,-64,35,W);
 for(let j of [-71,71])rect(j-6,-105,12,34,I,0,6);
 txt('50 000',0,18,47);line([-82,56,82,56],4,M)
 })
 }
 let k=out(t,.79,1.12);
 if(k)at(540,366,k+sin(k*A)*.18,-.085+(1-k)*.23,()=>{
 rect(-409,-124,844,276,I,8,15);rect(-421,-142,842,275,Y,10,12);
 txt('600 000 ₽',0,-41,132);txt('ЗА ГОД',0,80,51);for(let j of [-375,375])bolt(j,0,15)
 })
}
function gear(x,y,d,n,a,b){
 at(x,y,1,a,()=>{
 for(let i=0;i<n;i++){c.rotate(B/n);rect(-d/n*1.6,-d-16,d/n*3.2,42,b,6,5)}
 circ(0,0,d,b,7);circ(0,0,d*.72,'#fafafa',6);
 for(let j=0;j<6;j++){c.rotate(B/6);line([0,0,0,d*.75],d*.18,b)}
 circ(0,0,d*.29,b,6);bolt(0,0,d*.13)
 })
}
function steel(t){
 bg(W);
 for(let i=-1;i<5;i++){let x=i*322+65;rect(x,0,311,720,'#fdfdfd',2,0,'#ddd');for(let y of [35,680])bolt(x+40,y)}
 for(let z of [-1,1]){
 gear(540+z*420,135,165,24,z*t*.9,S);
 gear(540+z*464,435,122,18,-z*t*1.2,M);
 gear(540+z*346,662,114,17,z*t*1.25,S);
 }
}
function dial(t){
 steel(t);
 let a=-2.2*(1-out(t,0,.85))+.21*sin(t*13)*(1-e(t,.7,1.31));
 at(540,360,1,0,()=>{
 circ(6,12,342,I);circ(0,0,338,grad(-343,696,W,S,T),10);circ(0,0,313,T,7);
 for(let j=0;j<12;j++)bolt(299*sin(j*B/12),299*cos(j*B/12),9);
 circ(0,0,277,W,9);
 at(0,0,1,a,()=>{
 dash(0,0,262,100,17,4,I);dash(0,0,260,20,34,9,I);
 circ(0,0,206,D,9);circ(0,0,175,I,4,S);
 c.beginPath();c.moveTo(0,0);c.arc(0,0,271,-A/2,-A/2+B*.04);c.closePath();paint(Y,4);
 circ(0,0,171,I)
 });
 poly([-20,-316,20,-316,0,-277],O,4);
 txt('4%',0,-28,164,Y);txt('В ПЕРВЫЙ ГОД',0,92,33,W);
 });
 for(let i of [-1,1])for(let j of [-1,1]){
 let x=540+i*(342+out(t,1.73,2.05)*240);
 rect(x-84,315+j*132,168,90,grad(315+j*132,90,S,W,T),9,12);bolt(x,360+j*132)
 }
}
function money(x,y,s,a){
 at(x,y,s,a,()=>{
 rect(-107,-44,214,96,T,6,4);for(let i=0;i<4;i++)rect(-107,-54+i*6,214,89,S,3);
 rect(-97,-28,194,72,null,3,2,T);circ(0,8,30,T);txt('₽',0,6,39,W);
 for(let z of [-1,1])circ(72*z,7,11,Y,3);
 rect(28,-37,33,89,W,4);
 })
}
function vault(t){
 bg(W);rays(540,360,.09*t,'#f1f1f1');
 for(let i=0;i<3;i++)rect(26+i*44,16+i*42,1028-88*i,688-i*84,null,10,50,'#22222220');
 for(let i=-1;i<=7;i++)for(let j=0;j<4;j++)money(i*176+22,720-j*49+50*sin(i*4)+480*(1-out(t,0,.68)),.89,sin(i*82)*.06);
 for(let i=0;i<15;i++){let u=(i*.371+t*.5)%1;let x=90+(i*691%918);money(x,u*1010-120,.43+.27*sin(i),u*6+i)}
 let k=out(t,.08,.57);
 at(540,328,k+sin(k*A)*.15,0,()=>{
 rect(-419,-138,857,299,I,8,19);rect(-430,-156,860,295,Y,10,18);txt('15 000 000 ₽',0,-37,128,I,795);txt('ОРИЕНТИР',0,81,47);for(let z of [-1,1])bolt(z*374,78)
 });
 for(let z of [-1,1])at(540+z*590*e(t,-.06,.5),360,z,0,()=>{
 rect(0,-410,620,820,grad(-390,780,S,T,D),13,13);rect(26,-311,460,622,null,10,25,D);
 for(let y=-260;y<=260;y+=130)bolt(59,y,17);
 c.save();rect(0,-390,560,780);c.clip();circ(0,0,272,S,14);circ(0,0,236,D,8);dash(0,0,219,60,27,6,W);circ(0,0,154,I,8);c.restore()
 },1);
}
function jump(t){
 bg(W);rays(540,435,.07*t,'#efefef');
 let down=e(t,.53,.68),k=down-e(t,.94,1.2),y=380+k*78;
 for(let i of [-1,1]){
 let x=540+278*i;
 for(let j=0;j<7;j++){let h=(645-y)/7;line([x-63,y+j*h,x+63,y+j*h+h*.5,x-63,y+j*h+h],18);line([x-63,y+j*h-4,x+63,y+j*h+h*.5-4],5,S)}
 }
 rect(0,653,1080,130,T,10);for(let i=0;i<12;i++)bolt(i*94+23,684)
 rect(143,y-54,794,208,I,9,23);rect(132,y-82,800,212,down>.55?Y:W,10,18);
 txt(down<.55?'50 000 ₽':'40 000 ₽',532,y-16,111);txt('В МЕСЯЦ',532,y+80,46);
 if(t<.54)actor(410+130*r(t,0,.54),y-176-409*(1-(t/.54)**2),.7,0,'drop',t);
 else if(t<1.01)actor(540,y-129,.7,.04,'land',t);
 else if(t<1.36)actor(540,y-171-550*acc(t,1.01,1.36),.7,-.25,'up',t);
 else at(553,171,out(t,1.36,1.58),-.1,()=>{
 rect(-274,-78,548,156,O,9,13);txt('−10 000 ₽',0,-6,92,W)
 });
 burst(423,y-96,(t-.55)*3);burst(663,y-96,(t-.56)*3)
}
function counter(t){
 steel(t);
 rect(47,92,986,550,I,10,37);rect(36,68,1008,542,'#eee',10,37);rect(80,120,920,439,W,8,18);
 for(let x of [66,1014])for(let y of [103,574])bolt(x,y);
 txt('ЦЕЛЬ',540,171,54,I);
 const u=out(t,.19,1.1);
 for(let i=0;i<2;i++){
 let x=151+i*178;
 c.save();rect(x,233,160,236,grad(233,236,'#bcbcbc',W,W,'#c8c8c8'),7,14);c.clip();
 for(let j=0;j<4;j++)txt(i?5-j:j? '':'1',x+80,340+(j-(i?3*u:0))*243,193);
 rect(x,349,163,4,'#0006');c.restore()
 }
 txt('МЛН ₽',728,346,119,I,393);
 if(t>.87)at(540,555,out(t,.87,1.13),-.065,()=>{
 rect(-330,-70,660,140,Y,9,15);txt('НА 3 МЛН МЕНЬШЕ',0,-6,69)
 });
}
function palm(x,y,z,t){
 at(x,y,z,0,()=>{
 c.beginPath();c.moveTo(-42,20);c.quadraticCurveTo(87,-320,4,-569);c.lineTo(31,-589);c.quadraticCurveTo(127,-323,42,20);paint('#989898',9);
 for(let i=0;i<10;i++){let v=i/10;line([v*(1-v)*204-31+v*33,-v*565,37+v*(1-v)*130,-v*565-14],7)}
 for(let j=-3;j<=3;j++)at(15,-553,j<0?-1:1,abs(j)*.42*(j<0?1:-1)+.04*sin(t*3+j),()=>{
 c.beginPath();c.moveTo(0,0);c.quadraticCurveTo(165,-168,339,105);c.quadraticCurveTo(179,15,0,0);paint(j%2?T:'#bdbdbd',7);
 for(let h=1;h<7;h++)line([h*43,h*h*3-24*h+48,h*43-12,h*h*2],4,D)
 },1);
 for(let j=-1;j<=1;j++)circ(j*35+6,-547+abs(j)*20,22,'#555555',6)
 },1)
}
function rest(t){
 bg(W);
 circ(540,229,177,Y);dash(540,229,207,44,16,5,M,t*.03);
 for(let i=0;i<4;i++){let x=(i*377+t*46)%1450-133;rect(x,110+i%3*69,165,15,'#ececec',0,12);rect(x+52,86+i%3*69,72,40,'#ececec',0,25)}
 for(let i=0;i<3;i++){let x=282+i*56+51*t,y=191+31*sin(i);line([x-20,y-7*sin(t*7+i),x,y+8,x+20,y-7*sin(t*7+i)],5)}
 line([-200,385,1420,385],6,T);rect(-250,385,1630,400,grad(385,320,'#dedede','#f6f6f6',W));
 for(let i=0;i<68;i++){let x=(i*871+t*39)%1320-90;line([x,403+(i*37%231),x+25+sin(i+t*3)*20,403+(i*37%231)],4,'#c2c2c299')}
 poly([-100,616,200,564,533,652,959,564,1200,600,1350,960,-200,960],W);
 palm(80,711,1,t);palm(1000,711,-1,t+.4);
 const bob=8*sin(3*t)+62*Math.exp(-4*Math.max(0,t-.44))*sin(Math.max(0,t-.44)*13);
 const fall=r(t,.01,.46);

 at(450+90*fall,-187+681*fall*fall+bob,.98,-1.18*fall+.027*sin(3*t),()=>{actor(0,0,1,0,'rest',e(t,.35,.61));if(t>.54){line([-34,-160,17,-183,40,-174],13);line([12,-182,18,-164],5)}});
 c.beginPath();c.moveTo(132,302);c.quadraticCurveTo(529,779+bob*2,948,302);c.quadraticCurveTo(546,965+bob*2,132,302);paint(O,9);
 c.beginPath();c.moveTo(146,321);c.quadraticCurveTo(535,864+bob*2,934,321);paint(null,12,Y);
 for(let x of [143,937]){circ(x,318,13,W,5);line([x-23,306,x+22,295],9,W)}
 // The same alarm clock returns on the sand.
 if(t<2.8)at(814,596,.29,-.2,()=>{line([-116,210,-153,287],38);line([116,210,153,287],38);for(let z of [-1,1])circ(z*175,-213,81,M,13);clockFace(.54)});
}
const cuts=[0,36,91,123,179,239,310,375,441,507,600];
const draw=[alarm,race,register,receipt,year,dial,vault,jump,counter,rest];
const caps=[
[0,'В ПОНЕДЕЛЬНИК',1],[30,'СНОВА НА РАБОТУ?',2],[76,'КАК ВЫЙТИ ИЗ КОЛЕСА?',3],
[123,'ТРАТИШЬ 50 ТЫСЯЧ',1],[158,'В МЕСЯЦ?',1],[190,'ЭТО 600 ТЫСЯЧ',1],[222,'В ГОД.',1],
[248,'ЕСЛИ СНЯТЬ 4%',2],[283,'В ПЕРВЫЙ ГОД,',1],[319,'НУЖНО 15 МИЛЛИОНОВ.',1],
[375,'А ЕСЛИ ТРАТИТЬ',2],[406,'НА 10 ТЫСЯЧ МЕНЬШЕ?',1],[452,'ЦЕЛЬ — 12 МИЛЛИОНОВ.',2],
[507,'А СКОЛЬКО СТОИТ',2],[551,'ТВОЙ ПОНЕДЕЛЬНИК?',1]];
// Fixed ink texture stays on the print, independently of camera movement.
const paper=document.createElement('canvas');paper.width=paper.height=240;
const p=paper.getContext('2d');let seed=242;
for(let i=0;i<10800;i++){seed=seed*16807%2147483647;p.fillStyle=i%2?'#0000000b':'#ffffff13';p.fillRect(seed%240,floor(seed/240)%240,1.4,1.4)}
const pat=c.createPattern(paper,'repeat');
function scene(i,f){
 let t=(f-cuts[i])/30,n=cuts[i+1]-f;
 let z=1+.045*t,rot=0,x=0,y=0;
 if(i===0)z=1+.21*acc(f,26,36);
 if(i===1){z=1+.07*(1-out(t,0,.32));x=-130*acc(t,1.55,1.85);y=74*acc(t,1.55,1.85);z+=.36*acc(t,1.55,1.85)}
 if(i===2||i===7){let kick=Math.exp(-Math.max(0,t-.53)*10)*(t>.53);y=kick*26*sin(t*64);z=1.03+.14*kick}
 if(i===3)y=110*(1-out(t,0,.21));
 if(i===4){z+=2.4*acc(f,230,239);rot=.085*acc(f,230,239)}
 if(i===5)z=1+.68*(1-out(t,0,.41))+.17*acc(f,300,310);
 if(i===6)z=1+.37*(1-out(t,0,.23));
 if(i===8)z+=.24*acc(f,497,507);
 if(i===9)z=1+.3*(1-out(t,0,.67))+.015*t;
 at(540+x,360+y,z,rot,()=>{c.translate(-540,-360);draw[i](t)})
}
function film(f){
 c.lineCap=c.lineJoin='round';bg('#0c0c0c');
 let i=cuts.findLastIndex(x=>x<=f),n=cuts[i+1]-f;
 c.save();c.translate(0,540);rect(0,0,1080,720);c.clip();
 scene(i,f);
 // Occlusion wipes from the train, the paper roll and a banknote.
 for(const [event,col,tilt] of [[123,W,.12],[375,S,.25],[441,Y,-.12]]){
 const d=f-event;
 if(abs(d)>5)continue;
 const u=(d+5)/10;

 if(event===375)at(540+(u-.5)*3900,360,9.8,tilt,()=>money(0,0,1,0));
 else at(540,360+(u-.5)*2450,1,tilt,()=>{rect(-940,-490,1880,980,col,10);for(let j=-1;j<=1;j++)line([-850,390+23*j,850,390+23*j],6,col===I?Y:I)})
 }
 // The train passes between the wheel and the cash register.
 if(abs(f-91)<6){
 const x=540-(f-91)*295;
 at(x,360,1,.084,()=>{
 rect(-710,-580,1420,1100,T,10,31);
 for(let j=-1;j<=1;j++){
 rect(433*j-191,-281,382,409,I,9,44);
 rect(433*j-167,-253,334,346,grad(-253,346,S,D),4,32);
 poly([433*j-120,-245,433*j+23,-245,433*j-87,78,433*j-148,78],'#fffa');
 }
 rect(-704,188,1408,98,Y,7);rect(-704,314,1408,32,M,5)
 })
 }
 // A spinning toothed aperture picks up the last yellow sheet.
 if(abs(f-239)<8){
 const d=abs(f-239),rad=1020*(d/8)**2;
 at(540,360,1,f*.14,()=>{
 circ(0,0,rad+88,null,155,I);
 circ(0,0,rad+63,null,85,Y);
 dash(0,0,rad+123,44,38,13,T);
 if(d<2)circ(0,0,34,I)
 })
 }
 // Carry the brass disc through the cut, then leave it in the sky.
 if(f>=497&&f<=518){
 let q=f<507?acc(f,497,507):1-out(f,507,518);
 let y=f<507?537-183*q:229+125*q;
 let d=f<507?810*q:177+633*q;
 if(d>2){
 circ(540,y,d,Y);
 if(f<515){circ(540,y,d*.89,null,Math.min(12,d*.055),M);dash(540,y,d*.83,40,d*.09,Math.min(8,d*.035),M,f*.083)}
 }
 }
 if(f>=591){
 const d=e(f,591,600);
 if(f>595){c.save();c.globalAlpha=e(f,595,600);bg(W);rays(540,365,0,'#edededaa',22);rect(-600,630,2400,400,'#f4f4f4',5);shadow(540,646,250);for(let i=-9;i<10;i++)line([540+i*115,632,540+i*145,735],2,'#ddd');c.restore()}
 at(826-286*d,608-245*d,.304+.616*d,-.2+.2*d,()=>{
 for(let z of [-1,1])at(0,0,z,0,()=>{
 line([119,200,168,292],31);line([120,-166,182,-255],14);
 at(185,-232,1,.62,()=>{circ(0,-64,16,I);c.beginPath();c.arc(0,0,96,A,B);c.closePath();paint(Y,8);rect(-106,-9,212,22,M,7,8);line([-63,-43,-35,-66],9,W)})
 },1);
 clockFace(.54+.46*d);if(d>.5){rect(-82,53,164,64,I,0,9);txt('ПН  7:00',0,84,43,Y)}
 });
 }
 rect(0,0,1080,720,pat);c.restore();
 titles(f,false);
}
function titles(f,light){
 if(light){
 rect(0,0,1080,540,W);rect(0,1260,1080,660,W);
 at(540,434,1,-.027,()=>rect(-232,-55,464,110,Y,0,5));
 }
 txt('СКОЛЬКО СТОИТ',540,light?354:394,70,light?I:W);txt('СВОБОДА?',540,light?442:482,99,light?I:Y);
 let [start,str,hi]=caps.findLast(a=>f>=a[0]);
 let words=str.split(' ');c.font='73px Os';const widths=words.map(w=>c.measureText(w).width);
 const len=widths.reduce((a,b)=>a+b+17,-17),size=Math.min(1,925/len);
 at(540,1395+11*(1-out(f,start,start+4)),size,0,()=>{
 let left=-len/2;words.forEach((w,j)=>{if(light&&j===hi)rect(left-7,-47,widths[j]+14,87,Y,0,5);txt(w,left+widths[j]/2,0,73,light?I:j===hi?Y:W);left+=widths[j]+17})
 });
}
