// Alternate charity cut. All original football scenes stay in v2.
const original=film, honey='#e99842',cream='#fff4dc',teal='#217889';
function oval(x,y,w,h,b,k=0,a=0){
 c.beginPath();c.ellipse(x,y,w,h,a,0,B);paint(b,k)
}
function paw(x,y,k,a,b=I){
 at(x,y,k,a,()=>{
 for(let j of [-1,1]){
 oval(j*36,-5,11,16,b,0,j*.48);oval(j*14,-27,12,17,b,0,j*.17);
 circ(j*13,23,17,b)
 }
 oval(0,14,20,19,b)
 })
}
function dog(t){
 const run=e(t,.64,1.66),jump=e(t,3.54,4.52),lift=sin(A*jump);
 const x=915+375*(1-run)-130*jump;
 const y=561-abs(sin(t*13))*24*(1-run)-156*lift;
 const nod=e(t,1.9,2.4)-e(t,2.77,3.25);
 shadow(x-18,569,174-49*lift);
 at(x,y,1+.32*jump,0,()=>{
 const wag=sin(15*t);
 at(78,-109,1,.48*wag,()=>{
 line([0,0,49,-29,66,-79],42);line([0,0,49,-29,66,-79],28,honey);
 line([61,-66,66,-79],28,cream)
 });
 for(let i=0;i<4;i++){
 let xx=(i<2?-60:64)+(i%2?24:-26),dx=33*sin(t*16+i*A)*(1-run)-67*jump*(i<2);
 line([xx,-91,xx+dx,-25],48);line([xx,-91,xx+dx,-25],34,i%2?honey:'#b8692b');
 oval(xx+dx-7,-16,28,17,cream,6)
 }
 oval(0,-110,111,68,honey,8);
 oval(-69,-108,47,63,cream);
 line([-73,-129,-99-89*nod,-172+49*nod],82);line([-73,-129,-99-89*nod,-172+49*nod],68,honey)
 at(-92-132*nod,-191+64*nod+5*sin(6*t),1,-.12-.48*nod+.25*jump,()=>{
 rect(-72,47,135,36,teal,7,14);circ(-39,83,17,Y,5);
 oval(-71,-15,41,71,'#874125',7,.48);
 oval(-9,-12,96,88,honey,8);
 oval(-42,-16,35,81,cream,0,-.16);
 oval(65,-3,40,78,'#914325',8,-.35-.13*wag-.74*lift);
 oval(-70,36,69,41,cream,6);
 oval(-125,15,23,16,I);circ(-132,10,5,W);
 for(let xx of [-79,-12]){
 if(abs(t-2.22)<.14)line([xx-9,-14,xx+8,-16],6);
 else{oval(xx,-17,11,15,I);circ(xx-3,-22,4,W)}
 }
 if(t>2.9)oval(-62,73,14,19,red,4);
 line([-97,52,-76,60,-53,56,-43,46],6);
 })
 })
}
function shelter(t){
 bg(grad(0,700,'#fffdf9','#ffe7ab'));
 for(let j=0;j<12;j++){
 let x=j*103-33;
 poly([x,505,x,271,x+42,228,x+84,271,x+84,505],'#ffe5ac',3)
 }
 rect(0,468,1080,290,'#ffd484');line([0,468,1080,468],7);
 rect(647,174,378,302,'#f29a56',8,14);
 rect(716,221,238,255,'#944e31',8,[118,118,0,0]);
 poly([586,180,836,24,1081,180,1052,214,836,84,616,214],teal,8);
 rect(725,125,223,72,W,7,13);txt('ПРИЮТ',836,158,49);
 for(let j=0;j<6;j++)oval(115+j*172,658-32*(j%2),38,6,'#edb75d');
 const bend=e(t,.32,1.29)-e(t,1.66,2.31),walk=1-out(t,0,.73);
 const hx=238-416*walk,hy=364+77*bend;
 shadow(hx,563,141);
 for(let d of [-1,1]){
 const foot=hx+d*(89+36*walk*sin(12*t));
 line([hx,hy,hx+d*(53+54*bend),hy+65,foot,548],39);
 line([foot-10,548,foot+38,548],29)
 }
 const bx=431-416*walk+121*bend+30*(e(t,1.3,1.72)),by=316+213*sat(bend+e(t,1.4,1.65));
 const shoulder=hx+118*bend;
 line([hx,hy,shoulder,hy-118+42*bend],78);
 circ(shoulder+21,hy-219+46*bend,69,I);
 line([shoulder+35,hy-202+46*bend,shoulder+53,hy-197+46*bend,shoulder+72,hy-204+46*bend],6,W);
 poly([shoulder-32,hy-144+40*bend,shoulder-175,hy-108,shoulder-143,hy-91,shoulder-168,hy-65,shoulder-25,hy-104+40*bend],Y,6);
 rect(shoulder-50,hy-161+45*bend,115,39,Y,6,12);
 const release=e(t,1.42,2.16);
 for(let d of [1,-1]){
 let hand=mix(bx+d*92,hx+d*111,release),yy=mix(by-16,hy-8,release)-116*release*(d===1)*e(t,2.55,3.2);
 line([shoulder,hy-103+40*bend,mix(shoulder,hand,.53),yy+21,hand,yy],30)
 }
 dog(t);
 shadow(bx,576,153);
 poly([bx-101,by-34,bx+101,by-34,bx+124,by+37,bx-124,by+37],teal,8);
 for(let j=-4;j<=4;j++)circ(bx+j*18,by-53+abs(j)*4+6*sin(9*j),16,'#a85b25',5);
 rect(bx-116,by-46,232,25,'#4eafbd',6,11);paw(bx,by+7,.52,0,W);
 const u=e(t,2.96,3.8),z=acc(t,3.85,4.68);
 ball(1160-567*u-53*z,587-114*abs(sin(u*2*A))*(1-u)-227*z,61+703*z,-u*8-z*3);
 if(t>3.32&&t<3.86)burst(652,531,(t-3.32)*1.85)
}
film=function(f){
 if(f<210)original(f<148?f:f+54);
 else if(f<350){
 const t=(f-210)/30;bg('#0c0c0c');
 clip(0,540,1080,720,()=>at(0,540,1,0,()=>camera(540,360,1+.012*t,()=>shelter(t))));
 txt('50% ДОХОДА',540,366,104,Y);
 txt('ОТ ПОДПИСОК НА БОТА',540,470,63,W);
 txt('НАПРАВЛЯЕМ В ПРИЮТЫ',540,1366,67,W);
 txt('ДЛЯ ЖИВОТНЫХ',540,1450,68,Y)
 }else if(f<424)original(266+Math.floor((f-350)*100/74));
 else if(f<496)original(401+Math.floor((f-424)*87/72));
 else original(488+Math.floor((f-496)*112/104));
 if(f<210||f>=350){
 const q=f<210?e(f,201,210):0;
 paw(126+q*414,410+q*188,.94+q*30,-.24+.24*q,Y)
 }
 if(f>=210&&f<218)paw(540,598,31*(1-e(f,210,218)),0,Y);
 if(f>=350&&f<357)ball(540,900,740*(1-e(f,350,357)),.17*f)
}
