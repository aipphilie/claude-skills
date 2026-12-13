const startAd=825, lengthAd=162;
function brand(u,n){
 const s=.60+.54*u+.042*sin(A*r(n,7,18));
 at(540,mix(253,417,u),s,0,()=>{
  rect(-300,-83,600,166,'#1e1e1e',3,42,'#565656');
  c.save();circ(-210,0,69,W);c.clip();c.drawImage(logo,-279,-69,138,138);c.restore();
  txt('NE VPN',-25,-40,63,Y);
  rect(78,-63,191,51,Y,0,11);txt('РЕКЛАМА',173,-40,36);
  c.save();c.textAlign='left';c.textBaseline='middle';c.fillStyle=W;
  c.font='bold 46px "DejaVu Sans"';c.fillText('@vpnnetupi_bot',-116,35,391);c.restore()
 })
}
function branded(f){
 const n=f-startAd,active=n>=0&&n<lengthAd;
 let t=(f-(n>=lengthAd?lengthAd:0))/30;
 if(n>=162&&n<180)t=27.8+(n-162)/60;
 if(!active)seven(t);
 else{
  c.lineCap=c.lineJoin='round';bg('#0c0c0c');
  const q=n/(lengthAd-1);
  clip(0,540,1080,720,()=>at(0,540,1,0,()=>{
   camera(540,360,1+.055*q,()=>shelter(q*4.64));
  }));
  alpha(e(n,6,14)-e(n,149,157),()=>txt('ПОМОГАЕМ ПРИЮТУ',540,248,62,W));
  const [a,b]=n<59?['КСТАТИ, У НАС ЕСТЬ','СВОЙ VPN.']:n<107?['50% ДОХОДА','ОТ ВАШИХ ПОДПИСОК']:['МЫ ОТПРАВЛЯЕМ В ПРИЮТ','ДЛЯ ЖИВОТНЫХ.'];
  txt(a,540,1366,67,W,881);txt(b,540,1457,72,Y,884)
 }
 if(!active)rect(0,190,1080,141,'#0c0c0c');
 const u=e(n,0,11)-e(n,151,162);
 const step=active?2:chapter.filter(a=>a<=t).length;
 for(let j=0;j<7;j++){
  const x=324+72*j;
  if(j<6)line([x,151,x+72,151],5,j<step-1?Y:'#303037');
  circ(x,151,23,j<step?Y:'#303037');txt(String(j+1),x,150,26,j<step?I:W)
 }
 brand(u,n);
 if(abs(n)<6)clip(0,540,1080,720,()=>coin(540,900,11.8*(1-abs(n)/6)**2,.18*n));
 if(n>=162&&n<167)clip(0,540,1080,720,()=>ball(540,900,730*(1-e(n,162,167)),.1*n))
}
