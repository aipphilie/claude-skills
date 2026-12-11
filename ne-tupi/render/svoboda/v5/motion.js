// index, prop, grip in %, feet X/Y, height, reach start/contact/release
const blocking=[
 [1,'.briefcase',100,50,864,603,303,.16,.39,.61],
 [2,'.pay',100,50,833,591,350,.08,.42,.73],
 [3,'.basket',100,30,880,598,335,.05,.37,.95],
 [5,'.papercheck',99,84,856,603,348,.33,.78,1.56],
 [6,'.calendar',100,54,927,601,322,.06,.34,.94],
 [7,'.pricetag',100,55,919,602,347,.48,.87,1.27],
 [8,'.wheel',93,50,780,607,371,.12,.5,2.4],
 [9,'.wheel',93,50,780,607,371,.12,.5,2.4],
 [13,'.tag',100,65,903,610,367,.02,.32,.61],
 [14,'.box',100,66,836,610,370,.31,.69,1.1],
 [15,'.tag',100,65,903,610,367,.1,.47,.72],
 [18,'.tag',100,65,903,610,367,.03,.32,.55]
];
const R=Contact.ramp;
const actors=blocking.map(([i,selector,px,py,x,y,h,a,b,d])=>{
  const root=$('#shot-'+i+' .props'), canvas=document.createElement('canvas');
  canvas.width=1080;canvas.height=720;root.append(canvas);
  const ctx=canvas.getContext('2d'),get=Contact.pin(root,root.querySelector(selector),px,py);
  return time=>{
    const local=time-shots[i].start/30;
    if(local<0||local>shots[i].count/30+.33)return;
    const t=i===9?time-shots[8].start/30:local;
    const goal=get(),reach=R(t,a,b)*(1-R(t,d,d+.28));
    const effort= i===14?R(t,.4,.73)*(1-R(t,.73,1.06)):
      i===7?R(t,.91,1.21):i===5?R(t,.55,.82):.25*reach;
    ctx.clearRect(0,0,1080,720);
    const pose=Contact.draw(ctx,{x,y,h,reach,goal,effort,shrug:i===1?Math.sin(Math.min(1,t)*Math.PI):0,
      nod:.43*Math.sin(t*6)+R(t,b,b+.1)-R(t,b+.1,b+.34),smile:i>=13?R(t,d,d+.2):0});
    if(reach>.999 && pose.error>7 && local<shots[i].count/30-.17) console.warn('reach',i,t,pose.error);
    // Short radial marks at the point of force, clear of the number.
    const phase=(t-b)/.19;
    if(phase>=0&&phase<1&&i!==1&&i!==3&&i!==6){
      ctx.save();ctx.translate(...pose.hand);ctx.globalAlpha=1-phase;
      ctx.strokeStyle='#e99c00';ctx.lineWidth=5;ctx.lineCap='round';
      for(let j=0;j<3;j++){
        ctx.rotate(-.57);ctx.beginPath();ctx.moveTo(19+phase*30,0);ctx.lineTo(36+phase*28,0);ctx.stroke();
      }
      ctx.restore();
    }
  };
});
tl.eventCallback('onUpdate',()=>actors.forEach(paint=>paint(tl.time())));
