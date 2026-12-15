const {min,max,round}=Math, ice='#d7edff',slate='#344568',sky='#77c7fa',pink2='#fc9197',mint='#27c0b9', gold='#ffa71e',red='#ff4a39',plum='#8371c6',ink='#101521';
function oval(x,y,w,h,b,k=0,color=I){c.beginPath();c.ellipse(x,y,w,h,0,0,B);paint(b,k,color)}
function arc(x,y,rad,a,b,col,k){c.beginPath();c.arc(x,y,rad,a,b);paint(null,k,col)}
function path(d,b,k=0,col=I){const p=new Path2D(d);if(b){c.fillStyle=b;c.fill(p)}if(k){c.lineWidth=k;c.strokeStyle=col;c.stroke(p)}}
function note(t,x,y,size=38,b=Y,w=260){rect(x-w/2,y-size*.8,w,size*1.65,b,4,12);txt(t,x,y-2,size,I,w-22)}
function ring(x,y,r1,t){dash(x,y,r1,48,8,3,slate,t);dash(x,y,r1,8,24,7,I,-t);arc(x,y,max(.01,r1-16),t,t+1.3,red,7)}
function cloud(x,y,s){at(x,y,s,0,()=>{path('M-140 24Q-151 -35 -88 -30C-71 -111 39 -103 53 -51Q119 -67 120 -7Q156 -6 157 24Z',W,3,'#aacbe3');line([-90,38,-46,38],3,'#aacbe3')})}
function air(t,spd=120){bg(grad(-70,770,'#b1e2ff','#ffffff','#fff'));for(let i=0;i<11;i++){let s=.34+i*.074;cloud(1400-((i*547+5000+spd*t*s)%1700),60+i*61,s)}}
function grid(t){bg(grad(0,720,W,'#e6f4ff'));for(let i=-16;i<24;i++){let x=i*56-t*30%56;line([x,-500,x,1300],1.3,'#c7def2');line([-500,i*56,1600,i*56],1.3,'#c7def2')}}
function wind(t,n=26){for(let i=0;i<n;i++){let x=1300-((t*1620+i*333.2+10000)%1720),y=i*257%728;line([x,y,x+62+i*8,y],3+i%5,i%3?'#ffffffb0':'#1c355444')}}
function impact(t,x=540,y=360){at(x,y,1,t*.11,()=>{for(let i=0;i<42;i++){c.rotate(B/42);poly([235+i*97%245,0,1200,-38,1200,12],i%3?'#18213b44':'#fff9')}})}
function cap(x,y,s,rot=0){at(x,y,s,rot,()=>{path('M-67 4L-91 -36Q-5 -100 87 -40L62 11Z',slate,6);rect(-64,-14,131,28,I,4,5);line([-59,-8,59,-8],6,Y);oval(30,17,69,11,I);poly([-32,-38,0,-31,30,-38,17,-22,-18,-22],Y);circ(0,-32,12,Y,3)})}
function tire(x,y,s,t){at(x,y,s,t*7,()=>{circ(0,0,44,I);circ(0,0,32,'#475069',2);circ(0,0,23,W,4);dash(0,0,18,8,5,4,I);circ(0,0,8,Y,3)})}
function pigeon(x,y,s,t,flap=0,gear=0,pilot=false,peck=0){
 at(x,y,s,.09*sin(t*4)+peck,()=>{
 for(let j of [-1,1]){let g=gear;at(17*j,55,1,.25*j*(1-g),()=>{
 line([0,0,0,47+g*35],15,I);line([0,0,0,47+g*35],8,g>.2?S:gold);if(g<.7){line([-9,47,24,46,34,52],11,I);line([-9,47,24,46,34,52],5,gold)}if(g>.01)tire(0,82*g,g*.9,t)})}
 poly([-61,17,-166,-10,-190,22,-71,62],slate,6);line([-155,15,-97,31],4,ice)
 path('M-133 24Q-65 -43 21 -49L32 -114Q90 -121 104 -58C127 -18 98 88 16 83Q-58 85 -133 24Z',grad(-96,165,slate,mint,plum,'#cedafa'),7);
 at(-22,2,1,1.08*flap,()=>{path('M35 3C10 -47 -68 0 -138 3Q-65 76 8 43Q43 30 35 3Z','#8599bd',6);line([-91,9,-62,36],9,slate);line([-64,4,-35,39],10,slate);line([-25,7,3,3],6,ice)})
 at(65+7*sin(10*t),-97+5*cos(10*t),1,-peck*.35,()=>{
 oval(0,0,61,60,'#56688c',7);arc(-5,3,49,3.8,4.7,ice,5)
 poly([49,-5,98,15,51,21],gold,5);poly([47,19,87,18,52,30+flap*10],red,4)
 circ(21,-8,30,gold,5);circ(22,-8,23,W,3);circ(29+sin(t*3)*6,-8,13,I);circ(33,-14,5,W)
 if(sin(t*3.1)>.978)rect(-6,-29,55,41,slate,4,17);
 if(pilot)cap(-6,-48,.85,-.06)
 });line([26,-39,38,-34],5,ice);line([47,-33,58,-32],5,ice)
 })}
function plane(x,y,s,t,rot=0,gear=0,bird=true){
 at(x,y,s,rot,()=>{
 poly([-102,-43,-250,-188,-163,-188,86,-57],ice,7)
 poly([-382,-20,-457,-178,-373,-173,-229,-25],Y,7);line([-404,-148,-351,-89],10,I)
 path('M-443 -21Q-415 -52 -289 -52L254 -62Q324 -65 362 -26Q451 8 401 44Q353 71 120 67L-234 58Q-412 28 -443 -21Z',grad(-57,130,W,W,'#a8c8ed'),8)
 line([-371,4,288,6],12,Y);rect(-286,-39,34,82,null,4,9);rect(206,-43,36,86,null,4,9)
 for(let i=0;i<12;i++){let u=-237+i*37;rect(u,-33,20,28,slate,3,8);line([u+4,-24,u+10,-29],3,ice)}
 if(gear>0)for(let i of [-65,256]){line([i,57,i+9*gear,53+76*gear],12,slate);tire(i,60+71*gear,.68*gear,t)}
 poly([65,20,-173,178,-265,171,-87,17],W,7);line([-191,142,-108,75],5,slate)
 rect(-41,64,134,77,'#ffe04c',6,32);oval(76,102,32,38,slate,5);at(76,102,.72,t*11,()=>{dash(0,0,31,9,24,6,W);circ(0,0,9,I)},.83)
 txt('NT • 240',-174,26,23)
 if(bird){circ(338,-19,50,slate,7);circ(356,-29,31,gold,5);circ(357,-30,23,W);circ(366,-31,14,I);circ(371,-36,5,W);poly([385,-8,461,18,386,27],gold,6);poly([386,28,444,20,384,44],red,5)}
 else poly([288,-45,321,-45,369,-19,278,-17],slate,4)
 })}
function guy(x,y,s,t,mode=0,arm=0,angle=0){
 at(x,y,s,angle,()=>{
 // raised arms, shirt and legs
 for(let j of [-1,1]){line([j*19,110,j*51,163,j*47,217,j*68,217],23);if(mode===2)line([j*47,219,j*68,219],8,red)}
 rect(-51,16,102,123,mode===2?'#ffbf90':mode===3?plum:W,7,26)
 if(mode===2){rect(-56,101,112,54,sky,6,12);line([-14,128,0,141,14,128],4,W);circ(0,86,3,I)}
 else if(mode===3){for(let j of [-1,1])circ(20*j,89,6,W)}
 else{poly([-12,24,10,24,15,95,0,113,-14,95],Y,4);for(let j of [-1,1])line([28*j,27,51*j,35],13,I)}
 for(let j of [-1,1]){let v=arm*(j==1?1:.73);let ax=j*(98-14*v),ay=83-136*v;line([j*42,44,j*75,85-39*v,ax,ay],19);circ(ax,ay,13,I)}
 at(0,0,1,.06*sin(t*5),()=>{
 if(mode===3){circ(-48,-66,40,S,6);oval(-6,-34,81,75,S,6)}
 circ(0,-24,67,I);if(mode===3){for(let j of [-1,1])circ(j*30,-27,23,null,5,Y);line([-7,-27,7,-27],5,Y)}
 for(let j of [-1,1])oval(j*29,-26,7,11+4*sin(6*t),W)
 if(mode===1){for(let j of [-1,1])at(j*17,4,1,j*.29,()=>oval(0,0,24,9,'#b48358'));cap(0,-81,1+arm*.2,-.12)}
 else if(mode===2){line([-69,-46,66,-46],8,red);for(let j of [-1,1])rect(j*32-25,-53,51,27,sky,4,9)}
 else if(mode===3)arc(0,-6,19,.3,2.7,pink2,6)
 else oval(0,9,13,6+abs(sin(t*15))*9,W)
 })
 })}
function nest(t){air(t,35);for(let j=0;j<2;j++)at(380+270*j,622,1,j?.14:-.16,()=>{line([-630,140,590,-19],96,I);line([-630,140,590,-19],80,'#b26f4c');for(let i=0;i<8;i++)oval(-401+i*102,50+35*sin(i),44,19,mint,5)})
 oval(540,480,306,96,'#865038',9);for(let i=0;i<42;i++){let a=i*2.39;at(540+245*cos(a),493+62*sin(a),1,.38*sin(i),()=>rect(-77,-8,154,16,i%2?gold:'#cb8851',4,8))}}
function bread(x,y,s,a){at(x,y,s,a,()=>{rect(-120,-39,240,78,grad(-38,84,'#ffeac5','#ffbd5b','#cc6b28'),6,40);for(let k=-2;k<3;k++)arc(k*38-14,-12,24,-.9,.85,'#ad5528',6)})}
function crumb(t,x,y,n){for(let i=0;i<n;i++){let f=(t*1.1+i*.265)%1;rect(x+f*(120+i*92%360),y-290*f+590*f*f,12+i%7,14,gold,3,3)}}
function runway(t){air(t,12);rect(-600,350,2400,810,'#abe3b2');for(let i=-3;i<7;i++){rect(i*240,300,222,72,ice,4);for(let j=0;j<6;j++)rect(i*240+10+35*j,320,26,30,slate)}
 rect(149,208,50,147,W,6);poly([127,230,102,172,244,172,221,230],slate,6);line([171,169,171,97],5);circ(171,96,10,red)
 poly([432,360,659,360,1490,800,-380,800],slate,5)
 for(let i=0;i<10;i++){let z=((i+t*5)%10)/10;rect(540-34*z,362+420*z*z,1+68*z,2+45*z,W);for(let j of [-1,1])circ(540+j*(124+826*z*z),360+420*z*z,4+12*z,Y,2)}}
function cockpit(t,u){
 air(t,780);wind(t);for(let j of [-1,1]){line([540+j*220,-50,540+j*460,620],46,slate);line([540+j*220,-50,540+j*460,620],11,ice)}
 rect(-600,-240,2200,320,slate,8,36);for(let i=0;i<17;i++)rect(22+i*66,25,40,19,i%3?mint:red,4,5)
 rect(316,159,444,511,slate,9,90);rect(349,174,382,458,'#546a85',5,66)
 at(540,370,1.7,-.06*sin(4*t),()=>{
 rect(-50,0,100,150,W,6,14);poly([-16,20,9,20,19,89,1,118,-19,89],Y,5)
 for(let j of [-1,1]){line([j*41,35,j*87,99,j*102,40+13*sin(9*t)],22);line([j*29,23,j*53,30],14,slate)}
 circ(0,-29,78,I);for(let j of [-1,1]){oval(j*29,-28,13,16,W);circ(j*30+6*sin(5*t),-26,7,I);at(19*j,9,1,.29*j,()=>oval(0,0,26,10,'#c2864a'));rect(j*83-11,-48,23,56,Y,5,9)}
 line([82,-8,71,21,39,28],5);rect(28,20,22,12,slate,3,7)
 if(u>.02)pigeon(-16,-99-44*u,.38*u,t,.38*sin(23*t),0,true)
 cap(-1,-93-126*u,1.05,-.06-.22*u)
 })
 rect(-600,563,2200,400,'#22314b',8,44)
 for(let j=0;j<6;j++){let x=74+j*185;circ(x,648,64,I,4,slate);dash(x,648,53,24,7,3,W);at(x,648,1,t*3+j,()=>line([0,5,0,-41],6,red));circ(x,648,8,Y)}
 rect(360,549,360,144,I,6,18);txt('И. ИВАНОВИЧ',540,593,39,W);txt('КВС   /   БОРТ 240',540,648,30,mint)
}
function caseDraw(t,v,op){at(540+v,459+sin(62*t)*6*op,1,.035*sin(t*53)*op,()=>{
 for(let j of [-1,1])tire(j*168,125,.52,t);rect(-79,-180,158,97,null,16,19);rect(-240,-135,480,250,grad(-130,250,Y,'#ffb808'),9,38)
 for(let j=-4;j<=4;j++)rect(j*47-8,-115,15,199,'#ffbd13',3,8,'#be7925')
 rect(-238,-36,476,35,I,3);for(let i=-13;i<14;i++)line([i*17,-28,i*17,-10],7,S)
 for(let j of [-1,1])rect(j*172-20,-134,40,245,slate,5,9)
 at(25,36,1,-.12,()=>note('AAQ   ✈   23',0,0,40,W,223))
 rect(-224+431*op,-38,37,43,W,6,7)
 })}
function mobile(t,y,z,theta,w){at(540,y,z,theta,()=>{
 for(let j of [-1,1])at(j*89,0,j*w,j*.2,()=>poly([0,-51,178,-130-118*sin(t*29),133,12,0,79],ice,9),w)
 rect(-115,-208,230,416,'#384568',9,34);rect(-103,-196,206,392,grad(-190,380,'#d7f0ff','#7ebafb'),6,26);rect(-44,-186,88,17,I,0,12)
 if(t<56.38){txt('18:07',0,-112,49);rect(-75,-51,150,149,t>55.68?gold:W,5,35);at(0,17,.15,-.7,()=>plane(0,0,1,t,0,0,false))}
 else{txt('МАМА',0,-125,45);guy(0,-16,.62,t,3);circ(-51,145,27,red,4);circ(51,145,27,mint,4);arc(51,143,12,0,2.7,W,5);arc(-51,145,12,3,6,W,5)}
 if(w>.02)poly([-31,206,0,206+58*w,30,206],gold,5)
 })}
function scene(t,ad){
 if(t<2.3){
 air(t,450);impact(t);wind(t)
 let u=out(t,0,.38),v=e(t,.85,1.44)
 plane(576,340,.24+.85*v,t,-.19+.14*v,.72,true)
 pigeon(430-297*v,386+26*sin(t*9),(.6+u*1.1)*(1-.69*v),t,.7*sin(t*18),0,true)
 if(t<.27){let h=1-out(t,0,.27);mobile(t,419*h-82,.55*h,1.87+h*5,.75)}if(t>.85)note('КЛАСС: АВИАЦИЯ',540,630,43,Y,383)
 }else if(t<5.45){
 let u=t-2.3,f=acc(u,1.02,2.46);camera(540,396-236*f,1+.12*u,()=>{nest(t);pigeon(407,363,.86,t,.4*sin(11*t));pigeon(630,382,.52,t,.9,0,true)})
 plane(617+70*sin(4*u),294+144*sin(3*u)+420*f,.23+1.14*f,t,.18+.89*f,1,false)
 if(u>2.32){impact(t);for(let i=0;i<11;i++)at(540,413,1,i*B/11,()=>line([1,0,92,16,117,-2,283+i*42,18],6,slate));at(92,775,1,-1.34+2.35*e(u,2.4,3.04),()=>{rect(-12,-737,24,742,I);rect(-22,-956,44,602,slate,7,9)})}
 }else if(t<9.1){
 grid(t);let g=out(t,7.08,7.72),z=1+1.22*e(t,7.06,7.86)
 camera(540,350+157*e(t,7,7.86),z,()=>{ring(540,352,269,t*.16);shadow(520,589,215);pigeon(522,376,1.46,t,.3+.15*sin(t*7),g)})
 note(t<7?'03 МЕС.':'06 МЕС.',161,97,51,Y,238)
 if(t<7){line([746,316,876,186,1001,186],5);txt('КЛЮВ',936,152,42);txt('1 ШТ.',929,232,34,slate)}
 else {note('ШАССИ',884,603,46,W,245);burst(580,565,r(t,7.42,8.03))}
 }else if(t<11.73){
 air(t,760);wind(t);plane(-570+out(t,9.1,9.82)*1108,393+43*sin(t*5),.99,t,-.15,1-e(t,9.32,10))
 note('12 МЕС.   /   АНТАЛЬЯ',541,94,49,Y,509)
 if(t>10.9)note('ОДИН.',540,643,52,W,218)
 }else if(t<13.6||t>=35&&t<40.27){
 if(t>=35&&[36.85,38.52,39.76].some(p=>t>p-.40&&t<p-.05)){
 let v=[36.85,38.52,39.76].find(p=>t>p-.4&&t<p-.05),h=e(t,v-.4,v-.05)
 runway(t);plane(363,228+125*h,1.18,t,.09+.48*h,1);bread(811,619,.88,-.22);impact(t);return}
 let b=t<13.6?0:max(...[36.85,38.52,39.76].map(q=>Math.exp(-((t-q)**2)/.024)))
 bg(ice);at(0,71*b,1,0,()=>{
 for(let j=-1;j<6;j++){let x=70+j*252-(t*88)%252;rect(x-94,42,188,270,slate,8,94);rect(x-77,58,154,234,sky,4,72);cloud(x,192,.46)}
 for(let j=-1;j<5;j++){let x=123+j*259;rect(x-136,356,195,510,slate,6,68);guy(x,389+26*sin(5*t+j)+52*b,1.18,t+j,j==1?3:0,t<13.6?.7*sin(t*17+j):.34,-.14+.92*b);rect(x-165,480,65,278,sky,7,32)}
 });if(t<13.6)note('ПАССАЖИРОВ   '+min(240,round(240*out(t,11.73,12.6))),540,119,63,Y,623)
 else{let k=[36.85,38.52,39.76].filter(x=>t>=x-.11).length;note('ПОСАДКА   × '+k,540,121,63,Y,468);if(b>.14)impact(t)}
 }else if(t<21.55){
 let u=out(t,ad?17.87:18.65,19.28)
 camera(540,350-185*u,1+.09*sin((t-13.6)*2)+.29*u,()=>cockpit(t,u),.025*sin(6*t))
 if(t>15.51&&t<(ad?17.87:18.62))note(ad?(t<16.14?'NE VPN':'И. И.'):t<16.76?'КОМАНДИР':'А ИМ КТО?',195,493,38,Y,305)
 }else if(t<24.72){
 runway(t);camera(540,340,1+.21*(t-21.55),()=>{guy(540,301,1.5,t,0,.05)
 for(let j of [-1,1]){at(540+j*(38+82*abs(sin(t*11))),416,1,.37*j,()=>{rect(-47,-69,94,139,Y,7,34);for(let k=-1;k<=1;k++)rect(23*k-10,-97,20,76,Y,4,14)})}
 if(abs(sin(t*11))<.39)dash(540,380,145,14,55,9,red)})
 }else if(t<29.2){
 runway(t);let u=out(t,24.72,25.39)
 plane(851,212,.45,t,.02,.71);guy(350,265,1.78,t,3,.6+.49*cos(t*9));bread(587,372-115*cos(t*9),1.08,-.24+.17*sin(t*9));crumb(t,672,352-112*cos(t*9),25)
 note('БАТОН   × '+(1+floor(2*e(t,26.6,27.7))),807,615,46,Y,351);if(u<1)impact(t)
 }else if(t<35){
 runway(t);let q=e(t,31.7,33.25);camera(625,302,1+.75*e(t,29.3,31.5)-.75*q,()=>{let bite=abs(sin(t*9))*e(t,33,33.6);plane(316+152*q,279+46*sin(t*4)+93*bite,1.02,t,.03+.09*sin(t*5)+.33*q+.24*bite,1);bread(862,606,1.05-.43*bite,-.1);if(bite>.8)burst(842,586,(bite-.8)*5);if(t>31)ring(892,606,117,t*4)})
 if(t>33.25){impact(t);note('ТЯГА К ХЛЕБУ   100%',540,87,46,red,518)}
 }else if(t<44.55){
 air(t,90);wind(t);plane(508,225,.93,t,-.15,0,false)
 let u=acc(t,42.4,44.2);oval(433,310+353*u,83*u,106*u,W,6)
 if(t>42.4)ring(433,310+353*u,132,t*2)
 note('РЕДКИЕ КАДРЫ',234,67,36,Y,360);circ(451,68,13,sin(8*t)>0?red:W,4)
 }else if(t<50){
 grid(t);rect(-420,557,1900,350,slate,7);for(let i=-2;i<12;i++)tire(111*i+t*255%111,646,1.02,t)
 let u=out(t,47.43,48.22);caseDraw(t,-830*(1-out(t,44.55,45.21)),r(t,46.26,47.5))
 if(u>0){rect(285,330,510,109,I,6,48);guy(540,595-355*u,1.19,t,2,.75+.2*sin(t*7),.08);rect(293,401,494,169,Y,8,38);note('АНАПА',540,480,53,W,237);burst(540,247,r(t,47.58,48.16))}
 }else if(t<61.03){
 bg('#fff8e6');rect(577,41,433,467,W,7,10);clip(594,63,397,425,()=>{air(t,56);cloud(751,226,.7)});line([792,59,792,486],11,slate);line([588,289,997,289],12,slate)
 rect(-50,537,1400,320,'#e1aa6d',7);for(let i=0;i<6;i++)line([-14,568+41*i,1220,568+41*i],3,'#b97b52')
 let q=e(t,53.64,54.46),w=e(t,55.78,56.5),f=acc(t,59.15,61.03)
 guy(220-320*q,295,1.87,t,0,.3+.43*sin(t*6),.12)
 bread(253,613,.73,.11);for(let i=0;i<21;i++)circ(337+i*18,612+sin(i*7)*38,5+i%6,gold,2)
 at(252*(1-q)+312*f,-132*f,1,0,()=>mobile(t,370+68*(1-q)+w*42*sin(t*17)-147*f,.69+.57*q-.51*w-.59*f,.14*sin(t*5)+w*.32*sin(13*t)+f*1.32,w))
 if(t>60.64){for(let i=0;i<19;i++)at(820,236,1,i*2.39,()=>poly([33,0,186+246*(t-60.64),-38,110,24],ice,3))}
 }else{nest(t);mobile(t,538*out(t,61.03,61.66)-122,.6,(t-61)*6,.86);burst(540,451,r(t,61.47,61.96))}
}
const cuts=[[2.3,1,872,267],[5.45,2],[7,3],[9.1,1,560,562],[11.73,1,668,348],[13.6,2],[16.76,3],[18.75,3],[21.55,1,583,178],[24.72,2],[27.13,3],[29.2,1,620,322],[31.68,3],[33.25,3],[35,2],[40.27,1,540,121],[44.55,1,433,609],[47.6,3],[50,2],[54.04,3],[56.42,3],[61.03,1,823,225]];
function trans(t,ad){
 let cut=cuts.find(k=>abs(k[0]-t)<.259)
 if(!cut){scene(t,ad);return}
 let [time,kind,x,y]=cut,d=t-time,a=1-abs(d)/.26,z=a*a*a
 if(kind===1){
 camera(mix(540,d<0?x:540,z),mix(360,d<0?y:360,z),1+(d<0?4.7:1.04)*z,()=>scene(t,ad),-.27*z)
 alpha(z*.92,()=>{impact(t);circ(540,360,760*z,ink);ring(540,360,470*z,t*8)})
 }else if(kind===2){scene(t,ad);let dx=540+5000*d;at(dx,360,1,-.28,()=>{rect(-504,-1060,995,2120,I);rect(-444,-1040,868,2080,Y);for(let i=-5;i<=5;i++)poly([-180,i*163,-13,i*163-49,184,i*163,184,i*163+68,-13,i*163+15,-180,i*163+68],I)})}
 else{camera(540,360,1+z*.135,()=>scene(t,ad),.033*z);alpha(.3*z,()=>impact(t))}
}
const cards=[[0,'ГОЛУБИ — ДЕТЁНЫШИ','САМОЛЁТОВ?!'],[5.45,'ЭВОЛЮЦИЯ','ГОЛУБЯ'],[11.73,'240 ЧЕЛОВЕК','НА БОРТУ'],[13.6,'КТО СИДИТ','ЗА ШТУРВАЛОМ?'],[20.35,'ЗАЧЕМ МЫ','ХЛОПАЕМ?'],[24.72,'БАБКА НА','ВЗЛЁТНОЙ ПОЛОСЕ'],[29.2,'НЕ СМОТРИ','НА ХЛЕБ!'],[35,'ПОСАДКА','С ТРЁХ ПОПЫТОК'],[40.27,'КАК РОЖДАЮТСЯ','САМОЛЁТЫ?'],[44.55,'БАГАЖ','ШЕВЕЛИТСЯ'],[50,'И ТУТ Я','ВСПОМНИЛ…'],[54.04,'ЗАЧЕМ Я ВКЛЮЧИЛ','АВИАРЕЖИМ?!']]
function draw(n,ad){
 let t=n/30;c.lineJoin=c.lineCap='round';bg('#08090c')
 let [tm,title,sub]=cards.filter(v=>t>=v[0]).pop(),k=1-out(t,tm,tm+.32)
 let u=ad?e(t,13.43,13.9)-e(t,21.11,21.55):0
 if(ad)brand(u,n-409)
 else{rect(368,217,344,60,'#181b22',2,30,'#373d46');circ(406,247,9,red);txt('НЕ ТУПИ   /   АБСУРД 01',553,245,27,W)}
 alpha(1-u,()=>{txt(title,540,360,79+6*k,W,910);txt(sub,540,463,95+7*k,Y,910)})
 clip(0,600,1080,720,()=>at(0,600,1,0,()=>trans(t,ad)))
 if(ad&&t>=13.6&&t<21.55)txt('РЕКЛАМА',532,1558,32,W,290)
 let row=lines.filter((v,i)=>(ad&&t>=13.6&&t<21.55?i>=30:i<30)&&t>=+v[0]).pop(),dt=t-row[0],parts=row[2].toUpperCase().split('/'),pop=1+.09*sin(A*r(dt,0,.19))
 if(!(t>23.98&&t<24.72||t>47.39&&t<48.14||t>57.19&&t<57.46||t>61.68)){
 parts.forEach((s,i)=>txt(s,532,parts.length===1?1457:1414+i*86,70*pop,i===parts.length-1?Y:W,910))}
 rect(235,1591,610,6,'#32343b',0,3);rect(235,1591,610*t/62,6,Y,0,3);at(235+610*t/62,1594,.043,0,()=>plane(0,0,1,t,0,0,false))
}
