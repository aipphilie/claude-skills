// Coordinates in the unscaled scene. All animation is seekable.
const Contact = (() => {
  function ramp(t,a,b){
    const u=Math.max(0,Math.min(1,(t-a)/(b-a)));
    return u*u*(3-2*u);
  }
  function pin(parent,target,px,py){
    const dot=document.createElement('span');
    dot.style.cssText='position:absolute;width:0;height:0;pointer-events:none;left:'+px+'%;top:'+py+'%';
    target.append(dot);
    return ()=>{
      const r=parent.getBoundingClientRect(), p=dot.getBoundingClientRect();
      return [(p.x-r.x)*parent.offsetWidth/r.width,(p.y-r.y)*parent.offsetHeight/r.height];
    };
  }
  function draw(c,{x,y,h,reach,goal,nod=0,effort=0,shrug=0,smile=0}){
    const ink='#121212';
    function line(w,pts,color=ink){
      c.beginPath(); c.lineWidth=w; c.strokeStyle=color;
      pts.forEach(([a,b],i)=>i?c.lineTo(a,b):c.moveTo(a,b));c.stroke();
    }
    function oval(a,b,w,v,color){
      c.beginPath();c.ellipse(a,b,w,v,0,0,Math.PI*2);c.fillStyle=color;c.fill();
    }
    c.save();c.lineJoin=c.lineCap='round';
    oval(x,y,0.155*h,0.019*h,'#23160035');
    const bend=reach*.095+effort*.055;
    const hip=[x-bend*h*.32,y-h*(.39-.052*effort)];
    const sx=x-h*bend, sy=hip[1]-h*(.282-bend*.18);
    for(const side of [-1,1]){
      const foot=x+side*h*.059;
      line(h*.076,[[hip[0]+side*h*.038,hip[1]],[foot-h*(.012+effort*.065),y-h*.215],[foot,y-h*.039]]);
    }
    line(h*.15,[hip,[sx,sy-h*.014]]);
    line(h*.052,[[sx+h*.043,sy],[sx+h*.132,sy+h*(.174-.13*shrug)],[sx+h*(.166+.068*effort+.08*shrug),sy+h*(.308-.322*shrug-.072*reach)]]);
    const ax=sx-.045*h, ay=sy, u=ax-h*(.092+.15*shrug), v=ay+h*(.316-.33*shrug);
    const dx=goal[0]-u,dy=goal[1]-v;
    const hx=u+dx*reach, hy=v+dy*reach-40*reach*(1-reach);
    const k=Math.min(1,.43*h/Math.max(1,Math.hypot(hx-ax,hy-ay)));
    const tx=ax+(hx-ax)*k,ty=ay+(hy-ay)*k;
    line(h*.055,[[ax,ay],[(ax+tx)/2-h*.022,(ay+ty)/2+h*(.032+.055*shrug)],[tx,ty]]);
    const headX=sx-h*(bend*.36+.015*nod),headY=sy-h*(.21-.023*nod);
    oval(headX,headY,h*.121,h*.121,ink);
    line(h*.009,[[headX-.067*h,headY+.036*h],[headX-.037*h,headY+h*(.036+.016*smile)],[headX-.004*h,headY+.035*h]],'#fff');
    c.restore();
    return {hand:[tx,ty],error:Math.hypot(tx-goal[0],ty-goal[1])};
  }
  return {draw,pin,ramp};
})();
if(typeof module!=='undefined')module.exports=Contact;
