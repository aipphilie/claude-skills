function pack(x,y,k,a){
 at(x,y,k,a,()=>{
 shadow(0,122,128);rect(-32,-144,64,69,null,13,22);
 rect(-108,-76,216,184,'#b32c20',8,24);
 rect(-88,-115,176,242,'#ff5531',9,55);
 rect(-86,-54,172,49,'#ff8752',6,10);rect(-72,10,144,99,'#e6381d',7,20);
 line([-67,41,67,41],5);rect(34,39,12,25,Y,4,3);
 rect(-27,-88,54,30,milk,4,6);txt('7',0,-73,25);
 })
}
function chat(t){
 desktop(t);chathead();rect(135,2,663,126,'#f4f4ff');circ(206,65,46,Y,5);ball(206,65,37,t);
 txt('ДВОР',392,44,47);txt('12 участников',421,98,28,T)
}
function windowCall(t){
 bg('#bfd7f0');
 for(let i=0;i<15;i++)line([0,i*55,1080,i*55],4,'#a8c5e1');
 for(let x of [-570,216,1002]){
 rect(x,80,659,528,W,9);rect(x+27,109,604,468,blue,7);
 rect(x-24,580,700,44,W,8,7)
 }
 clip(245,110,599,468,()=>{
 for(let j=0;j<7;j++)rect(209+j*28-140*e(t,0,.4),90,30,550,j%2?M:Y,3);
 hero(508,822-126*out(t,.1,.56),2.15,'show',t);
 });
 for(let i=0;i<3;i++)at(663,355,1,-.42+.42*i,()=>line([74,0,105+37*abs(sin(t*11)),0],14,Y));
 bubbles(764,145,.76*out(t,.52,.78),612,'ЛЁХА, ВЫХОДИ!',Y,64)
}
function dacha(t){
 at(729,541,.61*out(t,0,.32),.1,()=>{
 rect(-288,-202,576,404,W,8,19);rect(-265,-180,530,360,'#a9e3ff');
 circ(164,-106,42,Y);rect(-265,50,530,130,'#94bf61');
 rect(-202,-67,265,186,honey,7);rect(-149,4,68,115,'#a24e27',5);
 poly([-245,-64,-73,-165,94,-64],red,7);
 hero(139,74,.81,'show',t);txt('ДАЧА',-21,75,31)
 })
}
function finalPhoto(t){
 at(540,361,.81+.05*t,-.09*(1-e(t,0,.5)),()=>{
 rect(-477,-330,954,660,W,9,15);clip(-448,-302,896,604,()=>at(-448,-302,.84,0,()=>{game(.51,true);pack(437,495,.52,0)}))
 })
}
function scene(f){
 const t=f/30;
 if(f<48)pitch(t);
 else if(f<101)calendar((f-48)/44);
 else if(f<231){
  phone(.34);
  rect(180,195,720,525,W);
  if(f>156)bubbles(540,380,out(f,156,165),635,'ПОГОНЯЕМ МЯЧ?',Y,47)
 }else if(f<291)phone(.34+(f-231)/42);
 else if(f<377){
  score(.8);rect(565,241,373,296,'#242543',6,11);
  txt('?',752,378,170+15*sin(8*t),Y)
 }else if(f<408)camera(655,379,1.3-.3*e(f,377,390),()=>score(t));
 else if(f<456)camera(530,339,1+acc(f,440,456),()=>photo((f-408)/30),.12*acc(f,440,456));
 else if(f<521)windowCall((f-456)/30);
 else if(f<588)game((f-521)/35);
 else if(f<652){
  game(1.05);pack(416,499-700*(1-out(f,588,602)),.93,.11*sin(t*4));
  for(let i=0;i<3;i++)line([366+i*53,342,350+i*68,303],11,Y)
 }else if(f<816){
  chat(t);bubbles(336,238,.73*out(f,652,661),402,'Я ЗА',ice);
  if(f>700)bubbles(398,385,.76*out(f,700,708),602,'СМОТРЯ КОГДА',ice);
  if(f>754)dacha((f-754)/30)
 }else if(f<960){
  chat(t);const q=f<906;
  bubbles(547,355,1,710,q?' ':'НУ, ТОГДА РЕШИМ ПОБЛИЖЕ',Y,45);
  if(q)for(let i=0;i<3;i++)circ(503+i*44,347+10*sin(t*11-i),12,I);
  if(!q)txt('Прочитали все 11',705,494,41,T)
 }else if(f<1005){calendar((f-960)/35);bubbles(515,382,out(f,966,974),678,'ПОБЛИЖЕ К ЧЕМУ?',Y,69)}
 else if(f<1181){bg(black);shelter((f-1005)*4.65/176)}
 else if(f<1280){
  pitch(.9);const q=e(f,1191,1240);
  alpha(.92*q,()=>rect(0,0,1080,720,I));
  at(540,360,.2+.8*q,0,()=>{circ(0,0,205,Y,7);hero(0,30,1,'hold',t,1,red);rect(-100,107,200,65,I,0,17);txt('ЛЁХА',0,137,45,W)})
 }else if(f<1361)compose((f-1280)/26);
 else if(f<1377)flight((f-1361)/14);
 else if(f<1515){
  chathead();bubbles(558,245,.87,688,'СУББОТА, 16:00?',Y,55);
  bubbles(360,433,out(f,1380,1390),377,'НЕ МОГУ.',ice);
  if(f>1432)for(let i=0;i<3;i++)circ(258+i*55,602+16*sin(t*10-i),15,T)
 }else if(f<1591){
  chathead();bubbles(472,254,.91,642,'ДАВАЙ В ПЯТЬ!',ice);
  if(f>1540){bubbles(489,468,.91*out(f,1540,1548),720,'И РЮКЗАК ЗАХВАТИ',ice,54);pack(793,560,.73*out(f,1543,1554),.23)}
 }else if(f<1659){game((f-1591)/34,true);pack(424,514,.55,0)}
 else if(f<1769){
  floorCafe(t);finalPhoto((f-1659)/30);
  if(f>1704)alpha(1-e(f,1705,1716),()=>bg(W))
 }else{
  chat(t);bubbles(540,347,out(f,1769,1777),724,'А ЧЁ ВЫ НАС НЕ ПОЗВАЛИ?',Y,52);
  for(let i=0;i<11;i++)thumb(231+i*61,552+11*sin(t*8+i),.64*out(f,1784+i,1790+i),0)
 }
}
film=function(f){
 c.lineCap=c.lineJoin='round';bg(black);
 clip(0,540,1080,720,()=>at(0,540,1,0,()=>{
  bg(W);scene(f);
  for(const n of [48,101,291,408,521,652,816,960,1005,1181,1280,1377,1591,1769,1824]){
   const d=f-n;if(abs(d)>=6)continue;
   if(n===652||n===1591)pack(540,360,7*(1-abs(d)/6)**2,d*.15);
   else if(n===1377)plane(540+d*211,360,10,.12);
   else ball(540,360,738*(1-abs(d)/6)**2,.2*d)
  }
 }));
 const u=e(f,994,1007)-e(f,1175,1187);
 alpha(1-e(f,989,997)+e(f,1185,1193),()=>{
 txt('КОГДА УЖЕ',540,382,70,W);txt('СЫГРАЕМ?',540,474,97,Y)
 });
 alpha(e(f,1003,1010)-e(f,1172,1180),()=>txt('ПОМОГАЕМ ПРИЮТУ',540,244,57,W));
 badge(u,f-797);
 const [s,a,b]=lines.findLast(x=>x[0]<=f);
 txt(a,540,1366,67,W,882);txt(b,540,1457+10*(1-out(f,s,s+4)),72,Y,884);
 if(!window.channelVoice)txt('ТЕСТОВЫЙ МАКЕТ',540,1630,32,'#999999')
}
