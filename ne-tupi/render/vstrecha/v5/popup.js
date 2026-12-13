// Storyboard preview. Reuse the v2 football cut and v4 shelter illustration.
const bot='@vpnnetupi_bot', black='#0c0c0c';
function badge(u,f){
 const bump=.055*sin(A*r(f,207,218));
 at(mix(266,540,u),mix(260,417,u),.69+.45*u+bump,0,()=>{
  rect(-300,-83,600,166,'#1e1e1e',3,42,'#565656');
  c.save();circ(-210,0,69,W);c.clip();c.drawImage(logo,-279,-69,138,138);c.restore();
  c.save();c.textAlign='left';c.textBaseline='middle';
  c.font='65px Os';c.fillStyle=Y;c.fillText('NE VPN',-116,-39);
  c.font='bold 46px "DejaVu Sans"';c.fillStyle=W;c.fillText(bot,-116,35,391);
  c.restore();
  for(let j=0;j<4;j++)rect(184+j*20,-28-9*j,12,15+9*j,j<2+Math.round(2*u)?Y:'#595959',0,4)
 })
}
function popup(f){
 const p=e(f,204,217),t=r(f,211,362)*4.65;
 const width=630+450*p,height=718*p+2;
 const cx=345+195*p,cy=385+515*p;
 c.save();
 rect(cx-width/2,cy-height/2,width,height,null,0,Math.min(height/2,38*(1-p)));
 c.clip();
 at(cx-width/2,cy-width/3,width/1080,0,()=>camera(540,360,1+.012*t,()=>shelter(t)));
 c.restore()
}
film=function(f){
 const u=e(f,197,210)-e(f,357,369);
 if(f<217)original(f<148?f:Math.min(260,f+54));
 else if(f<362)bg(black);
 else if(f<431)original(266+Math.floor((f-362)*100/69));
 else if(f<498)original(401+Math.floor((f-431)*87/67));
 else original(488+Math.floor((f-498)*112/102));
 rect(0,0,1080,540,black);
 alpha(1-e(f,197,204)+e(f,365,372),()=>{
  txt('КОГДА УЖЕ',540,382,70,W);txt('СЫГРАЕМ?',540,474,97,Y)
 });
 if(f>=197&&f<362){
  rect(0,1260,1080,290,"rgba(12,12,12,"+e(f,198,204)+")");
  rect(0,540,1080,720,'rgba(12,12,12,'+e(f,198,215)+')');
  if(f>204)popup(f);
  alpha(e(f,204,211)-e(f,357,362),()=>{
   txt('КСТАТИ, У НАС ЕСТЬ СВОЙ VPN',540,248,56,W);
   txt('50% ДОХОДА',540,1335,90,Y);
   txt('ОТ ВАШИХ ПОДПИСОК',540,1428,61,W);
   txt('ОТПРАВЛЯЕМ В ПРИЮТ',540,1507,61,W)
  })
 }
 if(f>=362&&f<369)ball(540,900,740*(1-e(f,362,369)),.17*f);
 badge(u,f);
 txt('ТЕСТОВЫЙ МАКЕТ',540,1630,32,'#999999')
}
