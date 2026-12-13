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
function heart(x,y,k,rot=0,col=red){
 at(x,y,k,rot,()=>{
 c.beginPath();c.moveTo(0,49);c.bezierCurveTo(-17,34,-66,6,-52,-31);c.bezierCurveTo(-45,-52,-14,-56,0,-31);c.bezierCurveTo(14,-56,45,-52,52,-31);c.bezierCurveTo(66,6,17,34,0,49);paint(col,4);line([-38,-21,-32,-29,-24,-31],7,W)
 })
}
function cup(x,y,k,rot=0,col=Y){
 at(x,y,k,rot,()=>{
 poly([-41,-48,41,-48,29,60,-29,60],W,5);
 poly([-39,-21,39,-21,35,29,-35,29],col,4);
 rect(-49,-59,98,17,I,4,6);rect(-42,-71,84,15,I,3,7);
 line([-13,2,-3,13,16,-7],6,I);
 })
}
function above(x,y,k,t){
 at(x,y,k,t,()=>{
 circ(4,11,71,'#0002');circ(0,0,69,W,4);rect(21,-12,45,24,W,5,8);circ(0,0,49,W,5);circ(0,0,40,'#70382c');circ(0,0,34,'#41211c');heart(0,1,.46,0,'#ffecbe')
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
function banquet(t){
 floorCafe(t);
 const q=out(t,0,.81);
 camera(540,360,1.14-.25*q,()=>{
 for(let j=0;j<12;j++){
 let a=j*B/12,z=310+126*(1-out(t,j*.025,.45+j*.025));
 at(540+z*sin(a),360-z*cos(a),1,a,()=>{
 rect(-54,-61,115,125,'#0002',0,30);rect(-58,-69,116,140,j?W:Y,6,28);rect(-59,-76,118,29,j?S:M,6,12)
 if(!j){rect(-52,-29,104,75,I,5,25);rect(-55,-20,110,24,Y,3,5);circ(0,-29,43,I)}
 })
 }
 circ(548,373,268,'#0002');circ(540,360,269,'#f1bc64',8);circ(540,360,249,W,4);
 for(let j=0;j<12;j++){
 let a=j*B/12;at(540+189*sin(a),360-189*cos(a),.77,a,()=>{
 circ(0,0,46,milk,4);circ(0,0,33,null,3,S);line([55,-30,55,26],5);rect(50,-34,11,26,I,0,4)
 })
 }
 above(540,182,.76,.1);
 at(540,363,1,-.12*sin(16*t)*e(t,.45,.6),()=>{
 rect(-69,-118,138,236,I,5,23);rect(-59,-108,118,216,Y,0,18);rect(-28,-107,56,11,I,0,6);heart(0,-29,.62);txt('12',0,46,59)
 })
 },.15*(1-q))
}
function phone(t){
 bg(grad(0,750,ice,W));
 for(let j=0;j<8;j++)heart(46+(j%2)*971+43*sin(j),900-(t*343+j*183)%1110,.43+.14*j,.23*sin(t+j));
 at(540,365,1,-.085*(1-out(t,0,.34)),()=>{
 rect(-389,-441,812,925,T,8,66);rect(-392,-459,785,932,I,8,67);rect(-365,-424,730,878,W,5,45);
 rect(-363,-418,726,248,ice);line([-363,-170,363,-170],4,I);
 circ(-263,-250,52,Y,5);for(let z of [-1,1]){circ(-263+z*16,-263,12,I);rect(-277+z*16,-249,28,21,I,0,9)}
 txt('НАШИ',-88,-275,49);txt('12 участников',-62,-215,32,T);
 bubbles(6,-15,out(t,0,.28),633,'НАДО БЫ ВСТРЕТИТЬСЯ!',Y,48);
 for(let j=0;j<11;j++){
 let u=out(t,.25+j*.065,.56+j*.065);
 if(u)heart(-240+j%6*94,164+108*floor(j/6)+90*(1-u),.81*u+.14*sin(A*u),.1*sin(t*4+j))
 }
 })
}
function balloons(t){
 bg(grad(0,720,'#c7c7fe',W,milk));
 for(let i=0;i<5;i++){let x=i*289-75;rect(x,224+99*sin(i),184,22,W,0,16)}
 const v=acc(t,.78,1.6);
 for(let j=0;j<5;j++){
 const x=75+j*233,y=568-861*v*(1+j*.05)-52*sin(j*4+t*3),dx=22*sin(t*4+j);
 for(let z of [-1,1]){
 line([x+z*42,y-57,x+dx+z*48,y-313],4,I);heart(x+dx+z*48,y-346+z*30,.94,.13*sin(j+t))
 }
 at(x,y,.91,.15*sin(t*5+j),()=>{
 for(let z of [-1,1])line([z*56,-7,z*74,109],13);
 rect(-65,-154,130,133,W,7,23);rect(-82,-33,164,45,amber,7,12)
 })
 }
 bubbles(544,323,out(t,.08,.42),410,'КОГДА?',Y,78)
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
 if(t>1.3)at(0,71,out(t,1.3,1.52),-.09,()=>badge(0,0,'0 ВСТРЕЧ',456,Y,77))
 })
}
function badge(x,y,s,w,col=Y,f=52){
 rect(x-w/2+7,y-50,w,122,I,6,16);rect(x-w/2,y-61,w,122,col,6,16);txt(s,x,y-5,f,I,w-34)
}
function pier(t){
 bg(grad(0,720,'#9891ff','#ffb3a5','#ffdc78'));
 circ(561,329,176,'#ffef9d');glow(564,334,300,'#ffd36688');
 for(let i=0;i<4;i++){let x=(i*345+t*51)%1400-200;rect(x,86+i*41,210,17,'#ffffffaa',0,10)}
 for(let j=0;j<3;j++){let x=160+j*55+t*17,y=185+24*cos(j*2);line([x-21,y-9*sin(t*5+j),x,y+9,x+21,y-9*sin(t*5+j)],5)}
 rect(-30,393,1200,400,grad(393,318,'#df9fbd','#8281d9',blue));
 for(let j=0;j<87;j++){let x=(j*133+t*24)%1150-10;line([x,401+j*67%280,x+41+14*sin(j+t*4),401+j*67%280],5,abs(x-543)<137?'#ffe695':'#ffffff77')}
 rect(204,527,682,42,'#87452b',7,8);for(let x=208;x<880;x+=86){rect(x,519,82,43,'#ffcb83',5,4);bolt(x+19,542,6)}
 for(let x of [248,805])rect(x,565,45,205,'#8e5532',6);
 hero(399,496,.89,'sit',t);hero(675,496,.89,'sit',t+.32,-1,red);
 cup(295,476,.61);cup(787,476,.61,0,red)
}
function photo(t){
 floorCafe(t);let k=out(t,0,.59);
 at(530,339+761*(1-k),.63,-.12-.69*(1-k),()=>{
 rect(-561,-387,1152,890,'#0003',0,16);rect(-579,-398,1152,890,W,8,7);
 clip(-540,-360,1080,720,()=>{c.translate(-540,-360);pier(t)});
 txt('ЛЁХА И Я   •   ИЮЛЬ',0,415,55)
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
 txt('КОФЕ У МОСТА?',0,-47,63);
 txt('В СУББОТУ В 16:00?',0,44,62)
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
 bg(grad(0,690,blue,violet,pink,amber));stars(t);town(t);snowing(t);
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
 if(t>=1.53)bubbles(531,603,out(t,1.53,1.78),685,'А В ПЯТЬ?',pink,74)
}
function bridge(t){
 bg(grad(0,630,navy,violet,pink,amber));stars(t);
 glow(540,361,372,'#ffb74fa1');circ(540,329,139,'#ffe9ae');town(t*.34);
 for(let z of [-1,1]){
 let x=540+z*381;
 line([x,647,x,131],19,I);rect(x-25,529,50,123,D,7,6);
 rect(x-63,100,126,37,D,6,8);poly([x-54,138,x+54,138,x+30,243,x-30,243],Y,6);glow(x,188,153,'#ffcb539c');line([x,85,x,54],13);
 }
 for(let x=-90;x<1150;x+=84)line([x,479,x,640],9,I);
 rect(-80,471,1280,17,W,6,5);rect(-90,601,1300,186,snow,7);
 for(let j=-1;j<10;j++)line([j*138,608,j*178-140,747],3,'#cccde7');
 let u=out(t,0,.94);
 for(let z of [-1,1]){
 let x=540+z*(499-360*u);
 shadow(x,603,93);
 let col=z<0?Y:red;
 if(t<.68)hero(x,518+10*sin(t*23),.82,'run',t,-z,col);
 else{
 hero(x,481,.88,'toast',t,-z,col);
 const dx=e(t,.81,1.08)-e(t,1.29,1.67);
 const cx=x-z*(88+11*dx),cy=398-25*dx;
 cup(cx,cy,.82,.16*z*dx,col);
 for(let a=0;a<2;a++){
 c.beginPath();c.moveTo(cx+15*a,cy-69);c.quadraticCurveTo(cx-16+22*sin(a+t*4),cy-100,cx+15*a,cy-120);paint(null,5,'#fff9')
 }
 }}
 burst(540,376,(t-1.05)*3.2);
 if(t>1.08)heart(540,284-79*out(t,1.08,1.97),.81*out(t,1.08,1.38),.1*sin(t*5));
 snowing(t)
}
function cups(t){
 floorCafe(t);circ(540,360,485,'#f3bf77',9);circ(540,360,442,W,6);
 let k=e(t,.01,.43)-e(t,.62,.91);
 above(318+81*k,360,1.82,.35);above(762-81*k,360,1.82,3.49);
 burst(540,355,(t-.4)*3);
}
const cuts=[0,45,102,148,202,236,266,366,401,488,568];
function film(f){
 c.lineCap=c.lineJoin='round';bg('#0c0c0c');
 const i=cuts.findLastIndex(a=>a<=f),t=(f-cuts[i])/30;
 c.save();c.translate(0,540);rect(0,0,1080,720);c.clip();bg(W);
 const z=[1,4,6,9].includes(i)?1+.048*t:1;
 if(i===4){
 const u=acc(f,226,236);camera(530,339,1+u*.88,()=>photo(t),.12*u)
 }else if(i===0){
 camera(540,360,1+4*acc(f,36,45),()=>banquet(t))
 }else if(i===5){
 camera(540,360,1+.1*t,()=>pier(t+1.14))
 }else if(i===6){
 const q=acc(f,356,366);camera(540+q*267,360+194*q,1+2.7*q,()=>compose(t))
 }else if(i===10){
 const q=e(f,590,600);camera(540,360,1-.42*q,()=>cups(t));alpha(q,()=>banquet(0))
 }else camera(540,360,z,()=>[banquet,phone,balloons,calendar,photo,pier,compose,flight,answer,bridge,cups][i](t));
 for(let n of [45,102,148,202,266,401,488,568]){
 let d=f-n;if(abs(d)>5)continue;
 if(n===102||n===488){heart(541,333,17*(1-abs(d)/5)**2,.09)}
 else if(n===568||n===45){circ(540,360,698*(1-abs(d)/5)**2,n===568?milk:Y)}
 else if(n===401)plane(540+234*d,360,9,.13);
 else at(540,360+184*d,1,-.12,()=>{rect(-800,-443,1600,886,n===148?red:W,9);for(let x=-700;x<780;x+=85)rect(x,-410,32,55,I,0,9)})
 }
 c.restore();
 if(i===2&&t>.91){
 clip(0,510,1080,30,()=>{for(let j=1;j<4;j++){
 const x=75+j*233,y=568-861*acc(t,.78,1.6)*(1+j*.05)-52*sin(j*4+t*3),dx=22*sin(t*4+j);
 for(let a of [-1,1])heart(x+dx+a*48,540+y-346+a*30,.94,.13*sin(j+t))
 }})
 }
 txt('НАДО БЫ',540,382,74,W);txt('ВСТРЕТИТЬСЯ',540,474,97,Y);
 const [s,label,h]=story.findLast(a=>a[0]<=f),words=label.split(' ');
 c.font='70px Os';let w=words.map(a=>c.measureText(a).width),len=w.reduce((x,v)=>x+v+17,-17);
 at(533,1384+11*(1-out(f,s,s+4)),Math.min(1,858/len),0,()=>{
 let x=-len/2;words.forEach((v,j)=>{txt(v,x+w[j]/2,0,70,h===j?Y:W);x+=w[j]+17})
 });
}
