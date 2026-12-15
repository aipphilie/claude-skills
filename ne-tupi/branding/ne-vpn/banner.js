// Canvas helpers from ne-tupi/render/vstrecha/v2/film.js
function brand(u,n){
 const s=.60+.54*u+.042*sin(A*r(n,7,18));
 at(540,mix(245,397,u),s,0,()=>{
  rect(-300,-83,600,166,'#1e1e1e',3,42,'#565656');
  c.save();circ(-210,0,69,W);c.clip();c.drawImage(logo,-279,-69,138,138);c.restore();
  txt('NE VPN',77,-37,69,Y);
  c.save();c.textAlign='center';c.textBaseline='middle';c.fillStyle=W;
  c.font='bold 46px "DejaVu Sans"';c.fillText('@vpnnetupi_bot',77,37,390);c.restore()
 })
}
