// Alternate test cut. Loaded after the original v2 canvas scene.
const handle='@vpnnetupi_bot';
const baseFilm=film, basePlane=plane;
function sponsor(f){
 const a=e(f,300,307)-e(f,393,400);
 if(a<=0)return;
 alpha(a,()=>{
  rect(0,296,1080,244,'#0c0c0c');
  at(540,422+16*(1-a),.94+.06*a,0,()=>{
   rect(-305,-91,610,182,'#1c1c1c',3,35,'#454545');
   clipIcon();
   txt('NE VPN',-23,-39,64,Y);
   rect(85,-59,188,47,Y,0,12);
   txt('РЕКЛАМА',179,-37,32,I);
   c.font='bold 45px "DejaVu Sans"';c.textAlign='left';c.textBaseline='middle';
   c.fillStyle=W;c.fillText(handle,-118,38,395);
   rect(-267,83,534*r(f,300,400),5,Y,0,2);
  })
 })
}
function clipIcon(){
 c.save();circ(-210,-2,72,W);c.clip();c.drawImage(logo,-282,-74,144,144);c.restore();
}
flight=function(t){
 bg(grad(0,690,navy,blue,'#5988f0',ice));stars(t);town(t);snowing(t);
 for(let j=0;j<3;j++)rect(1531+j*961-t*2811,-20,68,800,'#141633c8');
 const x=-126+1414*t*.88,y=400-223*sin(t*3),k=1+.29*sin(A*t),rot=-.47*cos(t*3);
 const u=t;
  const ax=x-86*k*cos(rot),ay=y-86*k*sin(rot);
  const bx=ax-482,by=ay+132+48*sin(6*u);
  line([ax,ay,bx+340,by-65,bx+340,by+65,ax],4,W);
  at(bx,by,1,-.05*cos(6*u),()=>{
   poly([-332,-80,-86,-80,-86,80,-332,80,-279,0],M,7);
   poly([-158,-64,340,-64,340,64,-158,64,-117,0],Y,7);
   txt('NE VPN',92,-3,94);
   for(let j=0;j<3;j++)line([-368-j*52,-52,-407-j*52,52],18,Y)
  })
 basePlane(x,y,k,rot)
}
film=function(f){
 baseFilm(f);
 if(f>=395&&f<=404){
  clip(0,540,1080,720,()=>at(540+(f-400)*299,900,1,-.14,()=>{
   rect(-660,-590,1320,1180,Y,14);
   for(let j=0;j<3;j++)rect(-610+j*72,-610,40,1220,I);
  }))
 }
 sponsor(f)
}
