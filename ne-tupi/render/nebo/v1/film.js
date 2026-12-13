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
function grid(t){
 bg(W);
 for(let i=0;i<30;i++){const x=i*53-120+t*9%53;line([x,0,x,740],1.2,'#eaeaea')}
 for(let i=0;i<14;i++)line([0,i*53,1100,i*53],1.2,'#eee')
}
function sky(t,q=0){
 bg(grad(-40,690,'#090d2b',blue,violet,pink,amber));alpha(q,()=>bg(grad(0,585,'#525781','#ffa45d','#fff8db')));
 stars(t,1-q); glow(545,557,631,'#ffb46949')
}
function town(t,q=0,base=606){
 for(let z=0;z<3;z++){
 const w=104+z*28;
 for(let j=-2;j<13;j++){
 let n=j+floor(t*(12+z*27)/w),x=j*w-(t*(12+z*27))%w,y=base-140+z*75+sin(n*45.9+z)*71;
 let b=['#73689a','#383866','#181b39'][z];
 rect(x,y,w-6,500,b);
 rect(x+12,y-19,32,21,b);line([x+w*.64,y,x+w*.64,y-49],4,b);
 if((j+z)%3===0)line([x+w*.64-12,y-40,x+w*.64+12,y-40],3,b);
 for(let k=0;k<4;k++)for(let r=0;r<5;r++)rect(x+10+k*(w-19)/4,y+12+32*r,14,18,cos(n*89+k*67+r*33)>.77-q*1.41?'#ffde82':'#ffffff21')
 }}
}
function badge(x,y,s,w=320,fill=Y,sz=64){
 at(x,y,1,0,()=>{
 rect(-w/2+6,-47,w,106,I,4,14);rect(-w/2,-55,w,106,fill,6,14);txt(s,0,-6,sz,I,w-29)
 })
}
// Local origin at the pelvis. The scarf trails the hero's movement.
function hero(x,y,k,pose,t,dir=1){
 at(x,y,k*dir,0,()=>{

 let a=[[-35,-43,-51,-7],[43,-50,60,-11]],l=[[-16,64,-20,125],[16,64,20,125]],h=[0,-153],m=0;
 const s=sin(t*12);
 if(pose==='run'){a=[[-61*s,-47,21-95*s,-94-40*s],[61*s,-47,24+95*s,-93+40*s]];l=[1,-1].map(d=>[d*44*s+19,50-d*16*s,d*83*s-14,113-34*abs(s)-50*Math.max(0,d*cos(t*12))]);h=[27,-155]}
 if(pose==='look'){h=[-9,-150];a[1]=[62,-107,28,-172];m=1}
 if(pose==='show'){a[1]=[57,-115,102,-158+8*sin(t*4)];h=[8,-155]}
 if(pose==='pull'){a=[[-22,-121,43,-163],[61,-123,43,-199]];l=[[-28,55,-55,119],[44,64,73,118]];h=[-21,-145]}
 if(pose==='sit'){l=[[60,3,118,49],[68,-18,124,3]];a=[[-41,-50,-67,19],[70,-90,26,-142]];h=[-30,-147];m=1}
 if(pose==='count'){a=[[-65,-111,-43,-179],[67,-114,39,-171]];m=1}
 if(pose==='hold'){a=[[-56,-59,-91,-84],[45,-47,94,-82]]}
 for(let j=0;j<2;j++){line([j?12:-12,0,...l[j]],31,'#fff7dd');line([0,-85,...a[j]],23,'#fff7dd')}
 c.shadowBlur=0;line([0,2,h[0]*.55,-98],58,'#fff7dd');circ(...h,46,'#fff7dd');
 for(let j=0;j<2;j++){line([j?12:-12,0,...l[j]],27);line([0,-85,...a[j]],19)}
 c.shadowBlur=0;line([0,2,h[0]*.55,-98],54);circ(...h,43,I);
 if(pose!=='run')line([h[0]+4,h[1]+10-m*15,h[0]+15,h[1]+12-m*14,h[0]+26,h[1]+8-m*17],4,W);
 const u=sin(t*5)*11;
 poly([-17,-121,-67,-110+u,-112,-120+u,-99,-95+u,-110,-85+u,-62,-81+u,-17,-92],Y,4);
 rect(-38,-121,75,25,Y,4,9);rect(6,-117,8,17,O)
 },k)
}
function roof(t,kid=true){
 sky(t,.13);town(t*.52,.24,636);rect(-300,574,1700,181,I);rect(-300,574,1700,32,W,6);
 for(let i=-1;i<13;i++)rect(i*121,623,110,39,'#27272f',0,4)
 glow(672,165,144,'#ffbd4ad9');star(672,165,36+6*sin(5*t),Y);
 line([380,410,294,569],14);line([380,410,470,569],14);line([380,410,394,571],10);
 at(394,365,1,-.54,()=>{
 rect(-104,-20,230,41,'#999',6,7);rect(-73,-39,231,80,W,8,11);rect(100,-43,61,86,Y,6,7);
 rect(153,-46,24,92,D,6,6);rect(-136,-27,46,54,I,5,6);
 for(let i=0;i<4;i++)line([50+i*9,-37,50+i*9,37],3,I)
 });
 hero(198,473,.71,t>3?'show':'look',t);
 if(kid)hero(750,513,.43,'show',t,-1)
}
function chart(x,y,k,v,t){
 at(x,y,k,0,()=>{
 rect(-281,-192,590,422,'#0003',0,26);rect(-292,-203,584,406,W,8,23);
 rect(-266,-178,532,354,navy,5,14);
 at(-256,-161,.47,0,()=>stars(t,v,W,1.98),.65);
 for(let a of [-1,1])for(let b of [-1,1])bolt(277*a,185*b,7)
 })
}
function tag(t,x,y,n){at(x,y,1+.07*sin(8*t)*(1-e(t,0,.7)),0,()=>badge(0,0,n,270,Y,72))}
function magnify(x,y,k){
 at(x,y,k,0,()=>{
 line([103,103,248,248],49,I);line([117,118,220,221],28,Y);
 circ(0,0,158,blue,16);circ(0,0,148,null,4,W);
 glow(0,0,145,'#ffd055cc');star(0,0,75,Y);
 c.beginPath();c.arc(0,0,119,3.37,4.59);paint(null,11,'#ffffffaa')
 })
}
function cloud(x,y,k){
 at(x,y,k,0,()=>{
 const p=new Path2D('M -258 82 C -360 82 -337 -94 -217 -73 C -213 -218 35 -256 77 -119 C 167 -148 214 -86 207 -46 C 340 -98 378 86 264 86 Z');
 c.fillStyle=W;c.fill(p);c.strokeStyle=I;c.lineWidth=7;c.stroke(p);
 line([-255,58,209,58],12,S)
 })
}
function first(i,t){
 if(i===0){roof(t);for(let n=0;n<3;n++)alpha(1-e(t,.14+n*.14,.8+n*.14),()=>star(516+142*n,100+46*(n%2),20,W))}
 if(i===1){
 grid(t);at(540,335,1.37,-.34*(1-out(t,0,.68))-.035,()=>chart(0,0,1,1,t));
 tag(t,543,614,'250');at(838-125*e(t,.22,1.58),440-120*sin(t),1,-.84,()=>{rect(0,-18,457,36,Y,6);poly([0,-18,0,18,-49,0],'#ffce94',5)})
 }
 if(i===2){
 let u=e(t,.12,2.4),k=.41+u*.58;sky(t,u);town(0,u);rect(-100,600,1300,140,W,6);
 rect(158,109,73,494,W,7,9);for(let n=0;n<24;n++)rect(206-n%4*5,139+19*n,24+n%4*5,4,I);
 hero(350,599-k*138,k,'look',t);line([224,599-k*327,447,599-k*327],7,O);
 badge(683,356,'≈ '+Math.round(250-150*u),322,W,75);badge(685,483,Math.round(18*u)+' / 18',285,Y,52)
 }
 if(i===3){
 sky(t,1);town(0,.91);
 const x=out(t,0,.7)*986-1000;
 at(x,0,1,0,()=>{
 rect(35,42,970,421,'#ffffff29',5,9,W);
 pts.slice(100).forEach(([a,b])=>circ(56+a*.87,34+b*.85,5,null,2,W))
 });badge(540,338,'−150',337,Y,89)
 }
 if(i===4){
 sky(t,.83);town(0,.5);rect(-20,595,1130,180,W,5);
 const y=248-550*acc(t,.48,1.72),x=402+76*e(t,.25,.64);
 cloud(x,y,1.2);if(t<1.6)line([x,y+86,772,361],7,I);hero(738,492,.8,t<1.6?'pull':'look',t)
 }
 if(i===5){grid(t);chart(464,329,1.38,.35,t);let a=320+224*out(t,0,1.16),b=343+18*sin(t*4);magnify(a,b,1.01);hero(a+302,b+299,.68,'hold',t,-1)}
}
function lab(i,t){
 const time=t+3*(i-6),u=e(time,3.3,5.1),q=e(time,6.12,6.66);
 grid(time);shadow(520,645,414);
 rect(125,77,847,552,I,7,48);rect(109,62,847,554,S,9,47);
 for(let a of [143,923])for(let b of [105,583])bolt(a,b);
 rect(160,105,748,342,I,8,22);
 clip(170,115,728,321,()=>{
 rect(170,115,728,321,blue);rect(170,115,728*u*(1-.5*q),321,'#fffae8');
 if(i===8)line([918-384*q,114,918-384*q,448],4,O);
 if(i===8){circ(536-190*q,273,21,W);circ(536+171*q,273,21,W)}
 else{circ(536,273,23,W)}
 });
 if(i===8){badge(530,528,'КОНТРАСТ',459,Y,62)}
 else{
 line([245,527,819,527],17,I);dash(220,525,29,8,8,4,I);
 circ(212,525,9,I);circ(855,525,22,Y,5);dash(855,525,41,12,8,4,I);
 const x=268+509*u;rect(x-43,478,86,96,Y,7,19);for(let n=-1;n<=1;n++)line([x+14*n,505,x+14*n,550],4);
 at(x,528,1,0,()=>{line([0,256,17,94,0,0],49,I);rect(-21,32,55,33,Y,6,9)})
 }
}
function lamp(x,y,k,cover,t){
 at(x,y,k,0,()=>{
 rect(-21,60,42,480,grad(60,480,S,T),8,8);
 rect(-58,462,116,94,D,8,11);rect(-39,411,78,79,Y,6,8);bolt(0,445);
 rect(-47,51,94,56,T,6,9);
 if(cover<.97)alpha(1-cover,()=>{glow(0,0,396,'#ffd56ebf');dash(0,0,157,24,44,6,Y,t*.11)});
 circ(0,0,76,'#fff6b8',8);star(0,0,42,Y);
 const yy=-338*(1-cover);
 if(cover>0)at(0,yy,1,0,()=>{poly([-153,30,-61,-108,61,-108,153,30],D,7);rect(-165,13,330,32,Y,7,6);bolt(0,-39);line([-52,-85,-103,-11],8,S)});
 },k)
}
function beam(x,y,radius,ang,spread,op){
 at(x,y,1,ang,()=>{
 const f=grad(0,radius,'#ffe85cc9','#ffe87502');alpha(op,()=>poly([0,0,-radius*spread,radius,radius*spread,radius],f))
 })
}
function pathRay(nodes,t){
 let n=(nodes.length-1)*sat(t),path=[...nodes[0]];
 for(let j=1;j<=n;j++)path.push(...nodes[j]);
 let a=floor(n),k=n-a;if(a<nodes.length-1)path.push(mix(nodes[a][0],nodes[a+1][0],k),mix(nodes[a][1],nodes[a+1][1],k));
 line(path,9,Y);circ(...path.slice(-2),12,W,4,M)
}
function street(i,t){
 let u=i===17?e(t,.34,1.42):i===18?1:0;
 sky(t,.19);town(t*.39,.29,654);rect(-400,604,1850,350,snow,6);
 for(let j=-5;j<10;j++)line([j*152,608,j*221-98,729],4,S);
 const x=i===9?540:308,y=i===9?249:203;
 beam(x,y,610,0,.7,1);beam(x,y,551,A,.69,1-u);
 lamp(x,y,i===9?1.06:.74,u,t);
 if(i===10){
 pathRay([[305,192],[548,104],[713,24]],r(t,0,.84));
 pathRay([[326,215],[590,605],[825,269],[998,81]],r(t,1,2.38));burst(590,605,(t-1.44)*2)
 }
 if(i===17){
 const v=out(t,0,.8);hero(612+99*v,492,.8,t<1.6?'show':'look',t,-1);burst(310,203,(t-1.33)*2)
 }
 if(i===18){
 let k=e(t,.2,2.9);
 poly([399,719,882,719,566,478,526,478],Y,6);
 for(let n=0;n<6;n++){const q=(n/6+t*.43)%1;rect(544+q*59,488+222*q*q,4+12*q,8+9*q,W)}
 hero(654-102*k,568-110*k+8*sin(t*24),.83-.64*k,'run',t,-1)
 }
}
function scatter(t){
 let k=e(t,1,2.68);
 sky(t,k);
 for(let i=0;i<24;i++){
 let x=i*157%1070+19*sin(t*1.6+i),y=100+i*91%448;
 circ(x,y,10+6*cos(i), '#ffffff6a',2,W)
 }
 const v=out(t,0,.7);
 pathRay([[147,768],[336,525],[540,319]],v);
 for(let j=0;j<7;j++){
 let a=B*j/7;
 pathRay([[540,319],[540+400*cos(a),319+400*sin(a)]],e(t,.56+j*.055,1.65+j*.055))
 }
 glow(540,319,66+225*k,'#ffea8bce');circ(540,319,22,W,6)
}
function wash(t){
 let q=e(t,.15,2.4);sky(t,0);
 clip(-200,-50,q*1510,960,()=>sky(t,1));town(t*.28,q,608);
 line([q*1510-200,0,q*1510-200,720],7,Y);
 hero(182,544,.6,'look',t);rect(0,627,1080,180,W,6)
}
function count(t){
 grid(t);hero(538,502,1.06,'count',t);
 shadow(538,650,179);
 for(let j=0;j<9;j++){
 const a=-A+.35+j*.31,d=345+19*sin(t*4+j);
 at(535+d*cos(a),427+d*sin(a),out(t,j*.09,.36+j*.09),.18*sin(t*2+j),()=>{
 circ(0,0,43,I,4);txt(j===8?'?':j+1,0,-3,52,Y)
 })
 }
 at(540,1020-520*e(t,1.36,2.09),1,-.17,()=>{
 rect(-660,-73,1320,145,Y,8,9);for(let j=-36;j<=36;j++)line([j*18,-72,j*18,j%5?-45:-19],5,I);txt('КТО СЧИТАЛ?',0,28,44)
 })
}
function maps(t){
 grid(t);for(let i=0;i<3;i++){
 const x=[221,538,861][i],k=out(t,i*.25,.5+i*.25);
 at(x,245-540*(1-k)+72*abs(i-1),.59, .25*(i-1),()=>chart(0,0,1,[.04,.21,1][i],t));
 }
 let v=e(t,.86,1.3);
 at(532,503,1,0,()=>{
 line([0,200,0,68],44,I);rect(-31,91,62,27,Y,6);
 circ(0,0,122,W,10);clip(-110,-90,220,180,()=>chart(0,0,.32,.21,t));
 if(v>.2)line([77,34,112,65,161,-26],17,Y)
 })
}
function globe(t){
 bg(grad(0,745,navy,blue,violet));stars(t);
 at(540,348,1,0,()=>{
 at(0,0,1,-.24,()=>{
 circ(0,0,279,blue,7,W);
 c.save();c.beginPath();c.arc(0,0,275,0,B);c.clip();
 for(let j=-4;j<=4;j++){let y=j*59,w=sqrt(279**2-y*y);line([-w,y,w,y],2,'#ffffff66')}
 for(let j=0;j<12;j++){c.beginPath();c.ellipse(0,0,abs(279*sin(j*A/12+t*.3)),279,0,0,B);paint(null,2,'#ffffff66')}
 for(let i=0;i<190;i++){let a=i*6.166-t*.52,b=sin(i*158)*1.25;if(cos(a)<0)continue;
 let x=273*sin(a)*cos(b),y=273*sin(b);circ(x,y,3+i%5,i%3?Y:W)}
 c.restore()});
 for(let j=0;j<5;j++){let a=j*B/5+t*.38;at(372*cos(a),220*sin(a),.18,.4*sin(a),()=>chart(0,0,1,.28,t))}
 badge(0,-11,'50 000+',445,Y,95);txt('GLOBE AT NIGHT',0,107,40,W)
 })
}
function compare(t){
 grid(t);for(let z of [-1,1]){
 let x=540+z*245;chart(x,311,.81,z<0?1:0,t);
 badge(x,518,z<0?'250':'≈ 100',261,z<0?Y:W,66)
 }
 txt('ПРИМЕР  •  18 ЛЕТ',540,89,55);
 txt('KYBA ET AL.  /  SCIENCE 2023',540,640,30,T)
}
function hill(t,k){
 sky(t,.16*(1-k));glow(537,385,490,'#ad76ff5c');
 for(let j=0;j<3;j++){
 c.beginPath();c.moveTo(-200,900);
 for(let i=-200;i<=1360;i+=32)c.lineTo(i,478+66*j+37*sin(i*.009+j)+20*cos(i*.021+1.5*j));
 c.lineTo(1400,900);paint(['#7464ac','#383268','#171a37'][j])
 }
 for(let z of [-1,1])for(let n=0;n<11;n++){
 let x=540+z*(260+n*32),h=91+79*cos(n*758);
 for(let j=0;j<3;j++)poly([x-33,596+j*29,x+33,596+j*29,x,583+j*29-h],navy)
 }
 circ(540,1190,652,snow,6);hero(465,533,.73,'sit',t);hero(666,548,.47,'sit',t,-1)
}
function meteor(x,y,k){
 at(x,y,k,-.53,()=>{
 const g=c.createLinearGradient(0,0,531,0);g.addColorStop(0,Y);g.addColorStop(1,'#ffce5000');
 poly([0,-6,523,-1,569,3,0,5],g);glow(0,0,49,'#ffb33fcc');star(0,0,20,W)
 })
}
function end(i,t){
 hill(t,i===19?e(t,0,2):1);
 if(i===19){
 let k=out(t,0,2.5);
 at(540,248,1,0,()=>{
 circ(0,0,158,navy,6,W);dash(0,0,147,60,9,3,W);dash(0,0,146,12,22,6,Y);
 at(0,0,1,A*k,()=>line([0,10,0,-102],9,Y));circ(0,0,11,W);
 badge(0,121,Math.floor(k*30)+' МИН',264,Y,52)
 })
 }else{
 for(let j=0;j<6;j++){
 const u=r(t,j*.42,j*.42+.85);if(u>0&&u<1)alpha(sin(u*A)**.5,()=>meteor(920-j*75-681*u,41+j*24+333*u,.65+j*.1))
 }}
}
function scene(i,t){
 if(i<6)first(i,t);
 else if(i<9)lab(i,t);
 else if([9,10,17,18].includes(i))street(i,t);
 else if(i===11)scatter(t);
 else if(i===12)wash(t);
 else if(i===13)count(t);
 else if(i===14)maps(t);
 else if(i===15)globe(t);
 else if(i===16)compare(t);
 else if(i<21)end(i,t);
 else {roof(t<2.32?t+3:t-3);let k=e(t,0,1.66);if(t<2.32)at(297+346*k,477-32*k,.24*(1-e(t,1.88,2.32)),.35-k*.66,()=>chart(0,0,1,1,t))}
}
const joins=[0,5,8,11,15,19];
function film(n){
 c.lineJoin=c.lineCap='round';bg('#0c0c0c');
 let i=floor(n/90),f=n%90,t=f/30;
 c.save();c.translate(0,540);rect(0,0,1080,720);c.clip();bg(W);
 const steady=[6,7,8].includes(i),zo=joins.includes(i)?acc(f,78,90):0;
 const push=1+.046*t/3+.046*e(t,1.29,1.58);
 const anchor={0:[672,165],5:[544,348],8:[707,273],11:[540,319],15:[540,340],19:[540,248]}[i]||[540,360];
 const z=steady?1:push+.19*(1-out(t,0,.32));
 camera(mix(540,anchor[0],zo),mix(360,anchor[1],zo),z+zo*3.1,()=>scene(i,t),i===5?zo*.23:0);
 if(i===8&&f>=78)glow(707,273,710*zo,'#fffae8ff');
 const nearest=Math.round(n/90),d=n-nearest*90;
 if(abs(d)<=6){
 if([1,6,9,12,16,20].includes(nearest)){
 const rad=790*(1-abs(d)/6)**2;if(rad>0)star(540,360,rad*2.7,Y),circ(540,360,rad,W)
 }else if([2,4,13,15,17,19].includes(nearest)){
 at(540+d*211,360,1,-.12,()=>{
 rect(-678,-540,1356,1080,I);rect(-590,-540,48,1080,Y);rect(595,-540,20,1080,W);
 for(let y=-400;y<=400;y+=95)rect(-489,y,68,31,T,0,6)
 })
 }else if([5,10,14,18,21].includes(nearest)){
 at(540,360+d*157,1,-.12,()=>{rect(-900,-460,1800,920,Y,8);star(0,0,219,I);star(0,0,89,W)})
 }}
 c.restore();
 if(i===20&&t<1.46)alpha(sin(A*t/1.46),()=>meteor(920-880*t,497+486*t,.74));
 txt('КТО УКРАЛ',540,382,70,W);txt('150 ЗВЁЗД?',540,471,103,Y);
 const rows=story[i][0].split('|'),focus=f<43?0:1;
 rows.forEach((v,j)=>{let color=focus===j?Y:W;txt(v,540,1348+88*j+6*(1-out(f,j*43,j*43+4)),69,color,864)});
}
