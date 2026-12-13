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
const mix=(a,b,u)=>a+(b-a)*u;
function alpha(a,fn){c.save();c.globalAlpha*=sat(a);fn();c.restore()}
function clip(x,y,w,h,fn){c.save();rect(x,y,w,h);c.clip();fn();c.restore()}
function camera(x,y,z,fn,roll=0){at(540,360,z,roll,()=>{c.translate(-x,-y);fn()})}
const navy='#101533',blue='#272867',violet='#6652ba',pink='#fb7489',amber='#ffad39',snow='#f4f3fc';
let seed=714;const rnd=()=>((seed=seed*16807%2147483647)/2147483647)
const pts=Array.from({length:250},(_,i)=>[21+rnd()*1030,28+rnd()*454,.8+2*rnd(),rnd()*6]);
function glow(x,y,w,b){
 const g=c.createRadialGradient(x,y,0,x,y,w);g.addColorStop(0,b);g.addColorStop(1,b.slice(0,7)+'00');circ(x,y,w,g)
}
function star(x,y,h,b=W){
 c.beginPath();for(let j=0;j<8;j++){const v=j%2?h*.25:h;c.lineTo(x+sin(j*A/4)*v,y+cos(j*A/4)*v)}c.closePath();paint(b)
}
function stars(t,v=1,ink=W,sz=1){
 pts.forEach(([x,y,d,p],i)=>{
 const a=i<100?1:sat(v*2-(i-100)/150);
 if(a<=0)return;
 c.globalAlpha=a*(.8+.19*sin(p+2*t));
 if(i%11===1)star(x,y,d*3.1*sz,ink);else circ(x,y,d*sz,ink)
 });c.globalAlpha=1
}
// Local origin at the pelvis. The scarf trails the hero's movement.
function hero(x,y,k,pose,t,dir=1,color=Y){
 at(x,y,k*dir,0,()=>{

 let a=[[-35,-43,-51,-7],[43,-50,60,-11]],l=[[-16,64,-20,125],[16,64,20,125]],h=[0,-153],m=0;
 const s=sin(t*12);
 if(pose==='run'){a=[[-61*s,-47,21-95*s,-94-40*s],[61*s,-47,24+95*s,-93+40*s]];l=[1,-1].map(d=>[d*44*s+19,50-d*16*s,d*83*s-14,113-34*abs(s)-50*Math.max(0,d*cos(t*12))]);h=[27,-155]}
 if(pose==='look'){h=[-9,-150];a[1]=[62,-107,28,-172];m=1}
 if(pose==='show'){a[1]=[57,-115,102,-158+8*sin(t*4)];h=[8,-155]}
 if(pose==='pull'){a=[[-22,-121,43,-163],[61,-123,43,-199]];l=[[-28,55,-55,119],[44,64,73,118]];h=[-21,-145]}
 if(pose==='sit'){l=[[60,3,118,49],[68,-18,124,3]];a=[[-41,-50,-67,19],[70,-90,26,-142]];h=[-30,-147];m=1}
 if(pose==='count'){a=[[-65,-111,-43,-179],[67,-114,39,-171]];m=1}
 if(pose==='toast'){a=[[-40,-44,-51,1],[58,-52,97,-88-24*(e(t,.81,1.08)-e(t,1.29,1.67))]];m=1}
 if(pose==='hold'){a=[[-56,-59,-91,-84],[45,-47,94,-82]]}
 for(let j=0;j<2;j++){line([j?12:-12,0,...l[j]],31,'#fff7dd');line([0,-85,...a[j]],23,'#fff7dd')}
 c.shadowBlur=0;line([0,2,h[0]*.55,-98],58,'#fff7dd');circ(...h,46,'#fff7dd');
 for(let j=0;j<2;j++){line([j?12:-12,0,...l[j]],27);line([0,-85,...a[j]],19)}
 c.shadowBlur=0;line([0,2,h[0]*.55,-98],54);circ(...h,43,I);
 if(pose!=='run')line([h[0]+4,h[1]+10-m*15,h[0]+15,h[1]+12-m*14,h[0]+26,h[1]+8-m*17],4,W);
 const u=sin(t*5)*11;
 poly([-17,-121,-67,-110+u,-112,-120+u,-99,-95+u,-110,-85+u,-62,-81+u,-17,-92],color,4);
 rect(-38,-121,75,25,color,4,9);rect(6,-117,8,17,W)
 },k)
}
const red='#ff5366',milk='#fff8e9',ice='#dedffb',plum='#443884';
function thumb(x,y,k,rot=0){
 at(x,y,k,rot,()=>{
 rect(-55,-5,24,51,'#4381ff',5,5);
 const a=new Path2D('M-28 37 L-28 -4 Q-5 -24 -6 -38 C-7 -61 19 -56 17 -31 L14 -13 H42 Q58 -12 52 4 L42 39 Q39 48 19 46 Z');
 c.fillStyle=Y;c.fill(a);c.lineWidth=5;c.strokeStyle=I;c.stroke(a);
 for(let j=0;j<3;j++)line([30-j*3,3+j*13,49-j*3,3+j*13],3)
 circ(-43,33,3,W)
 })
}
function ball(x,y,d,a=0){
 at(x,y,d/100,a,()=>{
 circ(0,0,100,W,8);c.save();c.beginPath();c.arc(0,0,98,0,B);c.clip();
 for(let n=0;n<5;n++){
  c.rotate(B/5);
  line([0,-38,0,-74],5);poly([0,-70,-34,-92,-25,-130,25,-130,34,-92],I);
  line([33,-92,69,-74],5)
 }
 poly([0,-39,38,-12,24,33,-24,33,-38,-12],I);
 c.restore()
 })
}
function bubbles(x,y,k,w,s,col=W,f=62){
 at(x,y,k,0,()=>{
 rect(-w/2+6,-62,w,142,I,5,38);rect(-w/2,-71,w,142,col,6,38);
 poly([-w*.32,68,-w*.38,102,-w*.19,68],col,5);rect(-w*.324,58,w*.15,14,col);
 txt(s,0,-5,f,I,w-55)
 })
}
function floorCafe(t){
 bg(milk);at(540,360,1,-.28,()=>{for(let i=-6;i<7;i++)for(let j=-5;j<6;j++)if((i+j)%2===0)rect(i*140,j*140,140,140,'#efeadf')})
}
function pitch(t){
 bg('#d9def0');
 rect(39,26,1002,668,I,8,15);
 for(let n=0;n<10;n++)rect(60+n*96,44,96,632,n%2?'#4765cd':'#3e5abd');
 rect(92,75,896,570,null,6,0,W);line([540,75,540,645],5,W);circ(540,360,144,null,6,W);
 for(let z of [-1,1])at(540+448*z,360,-z,0,()=>{
 rect(0,-173,158,346,null,5,0,W);rect(0,-85,74,170,null,5,0,W);
 for(let j=-3;j<=3;j++)line([-55,j*25,-4,j*25],4,W);
 rect(-58,-86,54,172,null,6,0,W);
 for(let j=0;j<6;j++){
 const x=[55,166,166,259,346,346][j],y=[0,-149,149,0,-195,195][j];
 const k=out(t,0,.7);
 circ(x+(1-k)*120,y,36,z===1?Y:W,5);at(x+(1-k)*120,y-2,-z,0,()=>txt(String(j+1),0,0,39),1)
 }
 },1);
 ball(540,360,89+40*(1-out(t,0,.72)),t*3)
}
function phone(t){
 bg(grad(0,750,ice,W));
 for(let j=0;j<8;j++)thumb(46+(j%2)*971+43*sin(j),900-(t*343+j*183)%1110,.43+.14*j,.23*sin(t+j));
 at(540,365,1,-.085*(1-out(t,0,.34)),()=>{
 rect(-389,-441,812,925,T,8,66);rect(-392,-459,785,932,I,8,67);rect(-365,-424,730,878,W,5,45);
 rect(-363,-418,726,248,ice);line([-363,-170,363,-170],4,I);
 circ(-263,-250,52,Y,5);for(let z of [-1,1]){circ(-263+z*16,-263,12,I);rect(-277+z*16,-249,28,21,I,0,9)}
 txt('ДВОР',-88,-275,49);txt('12 участников',-62,-215,32,T);
 bubbles(6,-15,out(t,0,.28),633,'ПОГОНЯЕМ МЯЧ?',Y,48);
 for(let j=0;j<11;j++){
 let u=out(t,.25+j*.065,.56+j*.065);
 if(u)thumb(-240+j%6*94,164+108*floor(j/6)+90*(1-u),.81*u+.14*sin(A*u),.1*sin(t*4+j))
 }
 })
}
function score(t){
 bg(W);rays(540,344,t*.07,'#e6ecff');
 for(let i=0;i<2;i++)rect(245+i*535,444,59,362,T,7,9);
 rect(89,101,913,548,I,8,32);rect(78,86,914,544,navy,9,29);
 for(let i=0;i<2;i++){
 const x=318+434*i;
 rect(x-186,249,372,288,'#242543',6,12);
 txt(i?'ИГРЫ':'ЛАЙКИ',x,170,70,W);
 txt(i?'0':String(Math.round(11*out(t,0,.64))),x,378,229,i?'#ff6348':Y);
 rect(x-185,391,370,6,'#0007')
 }
 for(let j=0;j<33;j++)circ(119+j*26,585,7,j%4===(floor(t*8)%4)?W:Y)
}
function calendar(t){
 floorCafe(t);
 at(540,356,1,.043*cos(4*t),()=>{
 rect(-335,-249,695,544,I,6,24);
 const months=['ЯНВАРЬ','ФЕВРАЛЬ','МАРТ','АПРЕЛЬ','МАЙ','ИЮНЬ','ИЮЛЬ','АВГУСТ','СЕНТЯБРЬ','ОКТЯБРЬ','НОЯБРЬ','ДЕКАБРЬ'];
 function page(j){
 rect(-342,-270,685,535,W,7,21);rect(-340,-267,680,138,red,6,17);txt(months[j],0,-198,68,W);
 for(let n=0;n<28;n++)rect(-287+n%7*85,-88+81*floor(n/7),65,57,n%7>4?'#ffe0de':snow,3,6);
 }
 const n=Math.min(11,t*8.15);page(Math.min(11,floor(n)+1));
 if(n<11)at(0,-260,1,0,()=>{c.translate(0,260);page(floor(n))},Math.max(.038,1-e(n%1,.3,1)));
 for(let z of [-1,1])rect(219*z-20,-313,40,107,I,4,20);
 if(t>1.3)at(0,71,out(t,1.3,1.52),-.09,()=>badge(0,0,'0 ИГР',456,Y,77))
 })
}
function badge(x,y,s,w,col=Y,f=52){
 rect(x-w/2+7,y-50,w,122,I,6,16);rect(x-w/2,y-61,w,122,col,6,16);txt(s,x,y-5,f,I,w-34)
}
// The old photograph and the December match share the same camera axis.
function player(x,y,dir,phase,col){
 let kick=sin(A*sat(phase)),wind=sin(A*sat(phase*2));
 at(x,y,dir,0,()=>{
 line([-7,-125,-27,-69,-38,-12],27);line([-49,-11,-19,-11],20);
 let foot=26+74*kick-34*wind;
 line([7,-125,42+25*kick,-78,foot,-14-21*kick-33*wind],27);
 line([foot,-14-21*kick-33*wind,foot+18,-14-21*kick-33*wind],19);
 line([0,-132,-16*kick,-218],59);
 line([0,-211,-56,-178-40*kick,-91,-146-58*kick],20);
 line([6,-210,64,-174+28*kick,94,-206+59*kick],20);
 circ(-12*kick,-278,44,I);line([4-12*kick,-264,18-12*kick,-261,27-12*kick,-265],4,W);
 rect(-39-10*kick,-237,76,23,col,4,7);
 poly([-30,-234,-86,-235+10*kick,-104,-210,-66,-216,-32,-210],col,4);
 at(-7*kick,-170,dir,0,()=>txt(dir>0?'7':'9',0,0,36,W),1)
 },1)
}
function game(t,winter=false){
 bg(winter?grad(0,620,navy,blue,'#588cfa'):grad(0,460,'#70bcff','#f4faff'));
 if(winter)stars(t);else{
 for(let j=0;j<4;j++)rect(j*301-100+42*t,93+j%2*79,247,26,W,0,13)
 }
 for(let j=-1;j<10;j++){
 const x=j*135-46*t,y=163+87*sin(j*77);
 rect(x,y,131,352,winter?'#343e74':'#c3d3ee',3,0,T);
 for(let k=0;k<4;k++)for(let n=0;n<6;n++)rect(x+15+27*k,y+18+n*37,16,24,winter&&sin(j*3+k*n)>.1?Y:'#ffffff9c')
 }
 rect(-42,413,1260,420,winter?'#5175db':'#6987d5');
 for(let j=-14;j<=26;j++){
  const x=j*58;line([x,255,x+160,416],2,'#16183a66');line([x,255,x-160,416],2,'#16183a66')
 }
 for(let j=0;j<10;j++)line([j*135,242,j*135,437],9,I);
 line([-60,253,1190,253],7,I);line([-60,431,1190,431],9,W);
 for(let x of [115,961]){
 line([x,422,x,72],14,D);rect(x-81,47,162,72,I,4,9);
 for(let i=0;i<6;i++)circ(x-56+i%3*56,67+floor(i/3)*33,12,winter?W:S);
 if(winter)glow(x,82,184,'#fffbbeba')
 }
 for(let j=0;j<13;j++)line([364+j*29,281,364+j*29,438],3,W);
 for(let j=0;j<6;j++)line([364,287+27*j,712,287+27*j],3,W);
 line([361,442,361,277,716,277,716,442],21,I);line([361,442,361,277,716,277,716,442],13,W);
 line([540,440,540,804],7,W);at(540,581,1,0,()=>circ(0,0,239,null,14,W),.36);
 shadow(196,581,117);shadow(876,581,117);
 player(196,579,1,(t-.08)/.47,Y);player(876,579,-1,(t-1.09)/.47,'#ff6337');
 const u=r(t,.315,1.321),v=r(t,1.321,2.77);
 const x=t<1.321?326+428*u:754-293*v;
 const y=542-106*abs(sin(u*A*1.5))*(1-u)-201*sin(v*2.9);
 const d=38+820*v**5;
 shadow(x,585,48+12*v);
 ball(x,y,d,t*5.2);
 burst(320,530,(t-.315)*4);burst(754,530,(t-1.32)*4);
 if(winter)snowing(t)
}
function memory(t){game(t,false)}
function photo(t){
 floorCafe(t);let k=out(t,0,.59);
 at(530,339+761*(1-k),.63,-.12-.69*(1-k),()=>{
 rect(-561,-387,1152,890,'#0003',0,16);rect(-579,-398,1152,890,W,8,7);
 clip(-540,-360,1080,720,()=>{c.translate(-540,-360);memory(0.315)});
 txt('НАШ ДВОР   •   2012',0,415,55)
 })
}
function desktop(t){
 bg(snow);
 for(let i=0;i<34;i++)for(let j=0;j<20;j++)circ(i*41-99+t*9,j*41,2,'#0002')
}
function chathead(){
 rect(82,-95,916,912,D,6,56);rect(113,-48,854,836,W,7,30);
 rect(115,-2,850,142,'#f4f4ff');line([115,141,965,141],4,S);
 circ(215,64,53,ice,4);clip(168,14,94,97,()=>hero(215,97,.37,'hold',0,1,red));
 txt('ЛЁХА',412,65,57);
 for(let j=0;j<3;j++)circ(858+j*20,64,5,I)
}
function compose(t){
 desktop(t);chathead();let q=out(t,.02,.46);
 at(535,296,q,0,()=>{
 rect(-362,-109,724,224,Y,6,37);
 txt('ЛЁХ, МЯЧ У ТЕБЯ?',0,-47,63);
 txt('СУББОТА, 16:00. ВО ДВОР?',0,44,53)
 });
 const x=807,y=554,h=e(t,2.7,2.95)-e(t,2.96,3.2);
 rect(183,490,524,124,snow,4,50);txt('Сообщение',396,547,49,T);
 circ(x,y,82-14*h,violet,7);
 at(x,y,.44,0,()=>plane(0,0,1,0));
 line([1092,829,922,718,935-123*e(t,1.96,2.91),791-211*e(t,1.96,2.91)],77,I);
 burst(x,y,(t-2.85)*3)
}
function plane(x,y,k,rot){
 at(x,y,k,rot,()=>{
 poly([-146,-74,156,-3,-111,85,-69,0],W,6);
 poly([-69,0,156,-3,-16,91],ice,5);
 poly([-70,0,-15,91,-19,33],violet,5)
 })
}
function town(t){
 for(let layer=0;layer<3;layer++){
 const w=104+layer*34,s=t*(95+228*layer);
 for(let j=-1;j<12;j++){
 let n=j+floor(s/w),x=j*w-s%w,y=452+layer*78+sin(n*1.7+layer)*88,b=['#9982bd','#544c93','#282756'][layer];
 rect(x,y,w-6,485,b);rect(x+14,y-28,34,32,b);line([x+75,y,x+75,y-59],4,b);
 rect(x-4,y-5,w,13,snow,0,7);
 for(let k=0;k<4;k++)for(let r=0;r<6;r++)rect(x+9+k*(w-18)/4,y+29+36*r,16,19,cos(n*89+k*67+r*33)>.12?'#ffe08b':'#ffffff21')
 }}
}
function snowing(t){
 for(let i=0;i<83;i++){let x=i*157%1160-44+38*sin(i+t*2),y=(i*93+t*(83+i%5*20))%810-55;circ(x,y,1.8+i%4,'#ffffffcd')}
}
function flight(t){
 bg(grad(0,690,navy,blue,'#5988f0',ice));stars(t);town(t);snowing(t);
 const x=-126+1414*t*.88,y=400-223*sin(t*3);
 for(let j=1;j<=6;j++)line([x-191-j*88,400-223*sin(t*3-.4-j*.19),x-258-j*88,400-223*sin(t*3-.54-j*.19)],6,'#fff9');
 plane(x,y,1+.29*sin(A*t),-.47*cos(t*3));
 for(let j=0;j<3;j++)rect(1531+j*961-t*2811,-20,68,800,'#141633c8')
}
function answer(t){
 desktop(t);chathead();
 const s=e(t,1.09,1.39);
 bubbles(575,258-20*s,.88,696,'СУББОТА, 16:00?',Y,54);
 bubbles(398,467-s*50,out(t,.01,.28),467,'НЕ МОГУ.',ice,69);
 if(t>.5&&t<1.53)at(286,612,.95,0,()=>{
 rect(-97,-53,194,88,snow,4,39);
 for(let n=0;n<3;n++)circ(-42+42*n,-8-13*sin(11*t-n*1.1),11,T)
 });
 if(t>=1.53)bubbles(448,603,out(t,1.53,1.78),685,'ДАВАЙ В ПЯТЬ!',ice,74)
}
function match(t){game(t,true)}
const cuts=[0,45,102,148,202,236,266,366,401,488];
function film(f){
 c.lineCap=c.lineJoin='round';bg('#0c0c0c');
 const i=cuts.findLastIndex(a=>a<=f),t=(f-cuts[i])/30;
 c.save();c.translate(0,540);rect(0,0,1080,720);c.clip();bg(W);
 const z=[1,4,6,9].includes(i)?1+.048*t:1;
 if(i===9){match(t);if(f>592)alpha(e(f,592,600),()=>pitch(0))}
 else if(i===4){
 const u=acc(f,226,236);camera(530,339,1+u*.88,()=>photo(t),.12*u)
 }else if(i===0){
 camera(540,360,1+4*acc(f,36,45),()=>pitch(t))
 }else if(i===5){
 camera(540,360,1+.1*t,()=>memory(t+.315))
 }else if(i===6){
 const q=acc(f,356,366);camera(540+q*267,360+194*q,1+2.7*q,()=>compose(t))

 }else camera(540,360,z,()=>[pitch,phone,score,calendar,photo,memory,compose,flight,answer,match,pitch][i](t));
 for(let n of [45,102,148,202,266,401,488]){
 let d=f-n;if(abs(d)>5)continue;
 if(n===102||n===488){ball(540,360,711*(1-abs(d)/5)**2,.3*d)}
 else if(n===45)ball(540,360,725*(1-abs(d)/5)**2,.27*d);
 else if(n===401)plane(540+234*d,360,9,.13);
 else at(540,360+184*d,1,-.12,()=>{rect(-800,-443,1600,886,n===148?red:W,9);for(let x=-700;x<780;x+=85)rect(x,-410,32,55,I,0,9)})
 }
 c.restore();
 txt('КОГДА УЖЕ',540,382,74,W);txt('СЫГРАЕМ?',540,474,97,Y);
 const [s,label,h]=story.findLast(a=>a[0]<=f),words=label.split(' ');
 c.font='70px Os';let w=words.map(a=>c.measureText(a).width),len=w.reduce((x,v)=>x+v+17,-17);
 at(533,1384+11*(1-out(f,s,s+4)),Math.min(1,858/len),0,()=>{
 let x=-len/2;words.forEach((v,j)=>{txt(v,x+w[j]/2,0,70,h===j?Y:W);x+=w[j]+17})
 });
}
