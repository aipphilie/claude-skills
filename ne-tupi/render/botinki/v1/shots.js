function intro(t){
 grid(t);let k=out(t,0,.4);
 for(let i=0;i<2;i++){
 let x=273+534*i,y=453+(i?-1:1)*31*sin(t*3);
 shadow(x,585,206);shoe(x,y+90*(1-k),1.25,-.13+.07*sin(3*t+i),i?Y:coral);
 title(i?'8 000 ₽':'3 000 ₽',x,117,76,377,i?Y:W,i?.075:-.075);
 }
 title('>',540,345,106,131,I,0,pop((t-.18)*3))
}
function winterMeter(t,num){
 grid(t);title('ПРИМЕР • СРОК СЛУЖБЫ',540,103,60,705,I,-.03);
 for(let j=0;j<2;j++){
 let y=297+238*j;
 shoe(181,y+23,.79,-.08,j?Y:coral);
 for(let i=0;i<4;i++){
 let x=417+160*i;rect(x-66,y-68,131,137,fog,4,19);
 if(j===0?i===0:i<num){
  const k=pop((t-(j?21.75+i*.44:20.17))*4);
  at(x,y,k,0,()=>{rect(-66,-68,131,137,j?Y:coral,6,19);snowflake(0,0,.83,t*.22,I)})
 }
 }
 }
}
function receipt(t){
 grid(t);const p=out(t,0,.45);
 at(552,-595+957*p,1,-.052,()=>{
 rect(-323,-337,660,685,'#0002',0,9);
 rect(-330,-349,660,686,W,7,9);txt('КАССОВЫЙ ЧЕК',0,-290,54);
 for(let j=0;j<4;j++){let y=-185+j*77;txt('ЗИМА '+(j+1),-163,y,42,T);txt('3 000 ₽',151,y,49);line([-275,y+41,275,y+41],2,S)}
 rect(-295,119,590,133,Y,5,14);txt('ИТОГО',-189,180,51);txt('12 000 ₽',108,179,86);
 for(let j=0;j<72;j++)rect(-250+7*j,272,2+j%5,38,I);
 })
}
function sole(t){
 winter(t);const q=e(t,10.8,11.38);let y=388-127*q;
 at(530,y,1.76,-.09-.12*q,()=>{
 line([-78,-106,-162,-410],91);
 shoe(0,0,1,0,coral,q)
 });
 burst(718,422,(t-11)*2.1);wind(t)
}
function cost(t){
 grid(t);
 const v=e(t,50.8,51.25);
 title('ЦЕНА ОДНОЙ ЗИМЫ',540,102,64,696,I,-.02);
 for(let i=0;i<2;i++){
 const y=275+i*236;
 at(540+(i?1-v:1-out(t,48.15,48.62))*1120,y,1,0,()=>{
 shoe(-382,22,.72,-.09,i?coral:Y);
 txt(i?'3 000 ÷ 1':'8 000 ÷ 2',-60,-3,66);
 const w=i?272:361;
 rect(124,-70,w,143,i?coral:Y,7,17);
 txt(i?'3 000 ₽':'4 000 ₽',124+w/2,-5,65)
 })
 }
}
function gap(t){
 grid(t);
 if(t<42.72){
  for(let j=0;j<2;j++){
   let x=103,y=106+218*j;
   txt(j?'СОСЕД':'ТЫ',221,y,43,T);
   rect(x,y+42,865,112,fog,5,10);
   let w=(j?565:865)*out(t,40.5+j*.16,41.18+j*.16);
   rect(x,y+42,w,112,j?Y:coral,5,10);
   if(w>321)txt(j?'8 000 ₽':'12 000 ₽',x+w-140,y+93,60)
  }
  title('РАЗНИЦА  4 000 ₽',540,605,66,680,W,.02,pop((t-41.65)*4));
 }else{
  title('ПОЧЕМУ ПЕРЕПЛАТИЛ?',540,94,58,555,I,.02);
  for(let j=0;j<8;j++){
   let x=126+j*118; if(j>2 && t<42.86+(j-3)*.125)continue;
   rect(x-48,224,99,185,j<3?Y:W,5,12,j<3?I:coral);
   at(x,315,1,-A/2,()=>txt('1 000',0,0,39,j<3?I:coral))
  }
  line([433,435,433,467,1000,467,1000,435],7,coral);
  title('НЕ ХВАТАЛО 5 000 ₽',540,586,65,737,coral,-.024,pop((t-43.43)*3.3))
 }
}
function savings(t){
 grid(t);let x=694;
 for(let j=0;j<6;j++){
 const u=out(t,61.64+j*.36,62.12+j*.36);
 if(u)bill(x+19*sin(j),-205+u*(780-40*j),.94,.08*sin(j))
 }
 hero(239,436,1.49,'show',t);
 for(let j=0;j<4;j++){
 let u=sat((t-61.63-j*.61)/.67);
 if(u>0&&u<1)coin(389+299*u,204+251*u-131*sin(A*u),.8,u*6)
 }
 title('ЗАПАС НА ОБУВЬ',685,104,48,456,Y,-.06);
 rect(440,318,509,341,'#c7d7ff70',8,44);
 rect(425,293,541,62,navy,6,16);rect(510,304,371,27,I,0,10);
 rect(473,417,449,161,W,6,22);shoe(695,525,.74,0,Y);
 line([462,392,462,495],10,W)
}
function treadmill(t){
 const ts=[25.2,26.2,27,27.8];let n=ts.filter(v=>t>=v).length;
 winter(t*1.6,n===3?1:0);walk(285+49*(t-24.4),637,.93,t,coral,n);
 if(n)title(['','3 000 ₽','6 000 ₽','9 000 ₽','12 000 ₽'][n],234,107,59,365,Y,-.04,pop((t-ts[n-1]+.05)*6));
 else title('4 ЗИМЫ',540,124,80,492);
 wind(t*3);
 for(let j=0;j<4;j++){
 let d=t-ts[j]+.09;
 if(abs(d)<.15)at(540-4750*d,365,1,-.12,()=>{
 rect(-214,-612,428,1224,paper,8);for(let z=-5;z<=5;z++)rect(-140,z*101,282,13,I)
 })
 }
}
function frame(t){
 if(t<2)camera(540,360,1+.034*sin(t*1.5),()=>intro(t));
 else if(t<7.3){
 const q=e(t,5.42,5.94);
 grid(t);
 at(-1080*q,0,1,0,()=>{
 for(let j=0;j<2;j++){
 let x=540+1080*j;
 shadow(x,585,357);shoe(x,475+11*sin(t*4),1.68,-.10+.08*sin(t*3),j?Y:coral);
 title(j?'8 000 ₽':'3 000 ₽',x,106,85,470,j?Y:W,.04)
 }
 });
 if(t>3.76&&t<5.64)title('НА 4 000 ₽ ДОРОЖЕ',540,596,70,743,coral,-.053,pop((t-3.76)*4))
 }else if(t<8.7){
 let q=acc(t,7.61,8.7);
 camera(540-96*q,359-87*q,1+41*q,()=>{grid(t);shoe(540,475,1.75,0,Y)},q*.6)
 }else if(t<10.5){
 winter(t);walk(170+350*(t-8.7),618,1.39,t,coral);wind(t);
 }else if(t<12.1){
 const zoom=acc(t,11.67,12.1);
 camera(585,382,1+zoom*4.4,()=>sole(t),-.13*zoom)
 }
 else if(t<13.5){
 grid(t);calendar(1.265);
 title('ЕЩЁ 7 ДНЕЙ',540,431,72,525,Y,-.1,pop((t-12.3)*4))
 }else if(t<15.4){
 grid(t);card(540,366+826*(1-out(t,13.43,13.98)),1.28+.07*sin(4*t),-.083);
 }else if(t<17.8){
 winter(t);
 let sh=7*sin(t*47);at(489+sh,480,1.67,.04,()=>{
 line([-137,-350,-71,-30],82);line([40,-351,72,-31],82);
 for(let j of [-1,1])at(j*88,j*10+12*sin(t*19+j),1,.1*j,()=>{
 path('M-42 -103 H38 V-28 L101 0 Q139 57 66 64 H-15 Q-58 64 -46 18 Z',milk,7);rect(-47,-105,90,25,coral,5,4);
 line([-38,-66,32,-66],8,cold);line([-37,-47,34,-47],8,cold);
 for(let i=0;i<3;i++)line([129+i*15,-14,136+i*13,-37],3,cold)
 })
 });wind(t);if(t>16.78)title('В НОСКАХ?!',540,139,74,504,Y,.05,pop((t-16.78)*5))
 }else if(t<19.7){
 grid(t);const q=e(t,18.1,19.1);
 rect(0,600,1080,25,I);hero(192+139*q,444,1.2,'hold',t);line([189+139*q,356,244+139*q,461,579-150*q,435],23);
 shoe(777-156*q,364-24*q,.98,-.14*q,coral);
 box(766-160*q,505-74*q,.96,0);
 title('3 000 ₽',765,101,70,339);
 }else if(t<24.4)winterMeter(t,Math.min(4,Math.max(0,1+floor((t-21.75)/.44))));
 else if(t<28.7)treadmill(t);
 else if(t<31.4){
 winter(t*1.4);walk(233+219*(t-28.7),640,1.12,t,Y);wind(t);
 title('ВСЕ 4 ЗИМЫ',540,103,64,530,Y,.03);
 }else if(t<33.8){
 grid(t);shadow(520,645,399);
 hero(205,480,1.23,'look',t);
 for(let j=0;j<4;j++){
 let u=out(t,31.43+j*.32,31.9+j*.32);
 box(635+23*sin(j*8),572-j*134-970*(1-u),.88,(1-u)*.3+.045*sin(j*7))
 }
 }else if(t<35.8)camera(540,360+167*e(t,34.34,35.27),1+.49*e(t,34.34,35.27),()=>receipt(t-33.8));
 else if(t<39.1){
 grid(t);hero(238,515,1.26,'look',t);hero(845,513,1.32,'show',t,-1,coral);
 bubbles(527,145,pop((t-35.8)*3),827,t<36.83?'…':'КУПИЛ БЫ НОРМАЛЬНЫЕ!',Y,59);
 shoe(527,586,.72,0,coral,.7);
 }else if(t<40.6){
 rays(540,328,t*.14,'#ffe690');hero(547,712,2.42,'count',t);
 title('ДА Я БЫ РАД!',540,111,77,631,Y,-.04)
 }else if(t<44.8)gap(t);
 else if(t<48.2){
 grid(t);let z=e(t,46.56,47.24);
 title(t<45.6?'НЕ ОШИБИСЬ!':'А ЕСЛИ 2 ЗИМЫ?',540,110,66,679,t<45.6?coral:Y,.04);
 shoe(525,492-z*41,1.55,-.08-.12*z,Y,z);burst(652,501,(t-46.58)*1.6);
 }else if(t<52.6)cost(t);
 else if(t<56.4){
 grid(t);let v=out(t,52.6,53.01);hero(169,473,1.22,'show',t);
 title('ЦЕНА',653,132,79,496,Y,0,v);
 line([363,254,369+563*v,254],12);
 title('ЧИСЛО ЗИМ',653,366,66,527,W,0,pop((t-53.91)*4));
 if(t>54.75)title('= ЦЕНА ЗА ЗИМУ',656,568,60,613,I,0,pop((t-54.75)*4))
 }else if(t<58.5){
 bg(grad(0,720,navy,'#5558a0','#fff2c2'));stars(t);circ(835,178,77,Y);glow(835,178,210,'#ffb73355');
 for(let j=0;j<6;j++){let x=24+j*180,y=638-72*j;box(x,y+52,.49,0,j===5?Y:W,'')}
 const p=(t-56.4)*2.23;
 hero(66+p*180,534-p*72-27*abs(sin(p*A)),.69,'run',t);
 }else if(t<61.6){
 grid(t);hero(242,465,1.22,'look',t);circ(387,290,15,S);circ(431,244,28,fog);
 at(696,275,pop((t-58.52)*3),0,()=>{
 circ(0,0,226,W,7);shoe(0,49,1.04,-.11,coral,.81);txt('?',130,-127,108,coral)
 });title('ЗА ЧТО ТЫ ПЕРЕПЛАТИЛ?',540,634,56,761,Y,-.02)
 }else if(t<64.8)savings(t);
 else if(t<67.4){
 winter(t);walk(166+(t-64.8)*280,640,1.13,t,Y);wind(t);title('ТЫ ВЫБИРАЕШЬ',540,97,65,596,Y,.03);
 }else if(t<68.9){
 grid(t);card(540,360,1.21,.06);
 let u=e(t,67.63,68.12);line([184,576,184+713*u,576-429*u],29,coral);
 }else{
 bg(Y);rays(540,360,t*.15,'#ffdf4c');hero(205,478,1.39,'show',t);title('НЕ ТУПИ',693,333,113,558,I,-.06,pop((t-68.85)*4));
 }
}
const switches=[2,7.3,10.5,12.1,13.5,15.4,17.8,19.7,24.4,28.7,31.4,33.8,35.8,39.1,40.6,42.73,44.8,48.2,52.6,56.4,58.5,61.6,64.8,67.4,68.9];
function wipe(t){
 switches.forEach((s,j)=>{
 let d=(t-s)*30;if(abs(d)>5)return;
 if([2,10.5,15.4,28.7,44.8,64.8].includes(s))shoe(540,548+260*d,4.7,.11,coral);
 else if([13.5,33.8,42.73,61.6].includes(s))bill(540+d*290,360,5.65,-.13);
 else if([7.3,19.7,39.1,52.6,58.5,68.9].includes(s)){
 const k=11.5*(1-abs(d)/5)**2;
 at(540,360,.16+.84*abs(cos(.49*d)),0,()=>coin(0,0,k,.07*d),1)
 }
 else box(540-293*d,410,5.3,-.08,j%2?Y:coral)
 })
}
function reel(t){
 c.lineCap=c.lineJoin='round';bg('#0c0c0c');
 clip(0,540,1080,720,()=>at(0,540,1,0,()=>{
 bg(W);frame(t);wipe(t);if(t>70)alpha(e(t,70,70.39),()=>intro(0))
 }));
 txt('ПОЧЕМУ БЕДНЫМ',540,381,74,W);txt('БЫТЬ ДОРОЖЕ?',540,475,92,Y);
 const [s,a,b]=lines.findLast(x=>+x[0]<=t);
 txt(a,540,1366,67,W,881);txt(b,540,1457+10*(1-out(t,+s,+s+.15)),72,Y,884)
}
