const coral='#ff633f', cold='#5978de',fog='#e3e7f2', paper='#fffcf4', coal='#1a1b24';
const pop=x=>1-Math.pow(1-sat(x),3)*cos(5*sat(x));
function oval(x,y,w,h,b,k=0,a=0){c.beginPath();c.ellipse(x,y,w,h,a,0,B);paint(b,k)}
function title(s,x,y,size,w,col=Y,a=0,k=1){
 if(k<=0)return;at(x,y,k,a,()=>{rect(-w/2+7,-size*.76+9,w,size*1.52,I,0,17);rect(-w/2,-size*.76,w,size*1.52,col,6,17);txt(s,0,-3,size,col===I?W:I,w-36)})
}
function path(d,col,w=6,ink=I){let p=new Path2D(d);if(col){c.fillStyle=col;c.fill(p)}if(w){c.lineWidth=w;c.strokeStyle=ink;c.stroke(p)}}
function shoe(x,y,k,a,col=Y,split=0){
 at(x,y,k,a,()=>{
 const side=col===Y?'#e7a326':col===coral?'#cc3426':'#91a0b7';
 rect(-153,-174,44,78,null,11,15);
 path('M-144 -155 L-24 -155 L6 -91 Q31 -53 89 -52 Q167 -54 166 4 L156 25 L-150 25 Q-163 -19 -148 -56Z',col,8);
 path('M-150 -63 L-104 -67 Q-82 -6 -37 11 L-148 16Z',side,5);
 path('M77 -50 Q90 -8 75 13 L163 9 Q175 -56 77 -50Z',side,5);
 rect(-156,-174,138,39,coal,7,12);rect(-142,-164,108,8,'#565867',0,4);
 c.save();c.setLineDash([6,7]);line([-120,-121,-124,-84,-89,-80,-66,-44,-43,-36,54,-34,63,-7],3,'#493724');c.restore();
 for(let i=0;i<4;i++){let u=-55+i*17,v=-113+i*24;
 circ(u,v,10,W,5);line([u,v,u+45,v-16],10);line([u,v,u+42,v-16],4,W)}
 circ(-89,-103,17,side,3);star(-89,-103,13,I);
 at(-145,10,1,.41*split,()=>{
 path('M-6 -4 L215 -4 Q266 -4 307 -20 L318 5 L306 28 L9 32Z',W,7);
 rect(-3,18,318,24,coal,6,8);for(let n=0;n<10;n++)rect(1+n*32,35,23,17,I,0,3);
 for(let n=0;n<6;n++)line([10+n*34,6,21+n*34,6],3,T)
 });
 if(split>.35){for(let j=0;j<3;j++)at(62,34,1,.42+j*.46,()=>line([20,0,60*split,0],8,coral))}
 })
}
function coin(x,y,k,a=0){
 at(x,y,k,a,()=>{circ(6,7,62,M,6);circ(0,0,62,Y,6);circ(0,0,47,null,3,'#c18516');txt('₽',1,-3,66);star(-37,-34,13,W)})
}
function box(x,y,k,a,col=coral,label='3 000 ₽'){
 at(x,y,k,a,()=>{
 rect(-177,-50,354,128,col,7,6);poly([-177,-50,-131,-91,222,-91,177,-50],W,6);
 poly([177,-50,222,-91,222,39,177,78],'#d2a67b',7);
 rect(-188,-61,374,34,col,7,6);poly([-187,-61,-138,-99,228,-99,185,-61],paper,6);poly([185,-61,228,-99,228,-67,185,-27],col,6);
 rect(-158,-10,190,69,W,4,6);txt(label,-63,20,43,I,176);
 for(let n=0;n<14;n++)rect(47+n*6,1,1+n%4,44,I);
 circ(149,17,15,I);line([-165,-44,-35,-44],4,W)
 })
}
function wind(t){
 for(let i=0;i<62;i++){let x=(i*349+3000-t*(85+i%4*51))%1240;if(x<0)x+=1240;let y=(i*237+t*(93+i%5*37))%800;circ(x-75,y-40,2+i%5,W)}
}
function winter(t,night=0){
 bg(grad(0,600,...(night?['#1b2056','#785ebe','#ffb278']:['#b9dafe','#ffffff','#fff2c2'])));
 circ(835,138,85,night?milk:Y);glow(835,138,183,'#ffec9566');
 for(let n=0;n<2;n++){
 for(let j=0;j<10;j++){
 const pos=t*(38+118*n),x=j*153-pos%153-153,y=201+80*n+87*cos((j+floor(pos/153))*21);
 rect(x,y,149,421,night?(n?'#323966':'#635fa0'):(n?'#a2bbd4':'#c6daed'));
 rect(x-3,y-9,155,15,W,0,7);rect(x+15,y-42,31,34,'#7c8fa9');
 for(let z=0;z<20;z++)rect(x+14+32*(z%4),y+18+49*floor(z/4),17,28,night?(sin(z*33+j)>0?Y:'#191938'):'#ecf5ff')
 }}
 rect(-30,491,1150,400,'#d7e4f4');rect(-40,488,1160,52,W);
 for(let j=0;j<10;j++)rect((j*321+12000-t*320)%1260-140,570+j%4*34,113,8,W,0,6);
}
function walk(x,floorY,k,t,col=Y,load=0){
 let q=t*8,h=abs(sin(q)),b=-175-14*h;
 at(x,floorY,k,0,()=>{
 shadow(0,0,164);
 for(let i of [-1,1]){
 let x1=i*77*cos(q),y1=-28-54*Math.max(0,i*sin(q));
 line([i*16,b,x1*.52+27,b+68,x1,y1-20],31);
 shoe(x1+11,y1,.34,-.24*Math.max(0,i*sin(q)),col)
 }
 line([0,b,14,b-100],62);circ(23,b-174,53,I);line([36,b-162,47,b-158+load*9,58,b-163],5,W);
 poly([-7,b-130,-140,b-124+10*sin(q),-111,b-97,-148,b-71,-9,b-91],col,6);
 rect(-33,b-136,90,35,col,5,9);rect(21,b-130,10,24,W);
 for(let i of [-1,1]){
 if(load)line([13,b-90,68,b-25,158+i*48,b-42],24);
 else line([12,b-91,10+i*43*cos(q),b-46,23+i*88*cos(q),b-21-26*abs(cos(q))],24)
 }
 if(load)for(let j=0;j<load;j++)box(164+sin(q+j)*4,b-90-86*j,.54,.028*sin(q+j))
 })
}
function bill(x,y,k,a,amount='1 000'){
 at(x,y,k,a,()=>{
 rect(-162,-78,324,156,'#cbd6ff',6,11);rect(-147,-64,294,128,null,3,7,cold);
 for(let i=0;i<12;i++)oval(0,0,122,47,null,2,.22*sin(i));
 rect(-115,-39,230,78,W,3,13);txt(amount+' ₽',0,-2,52,I,220);
 for(let j of [-1,1])circ(j*131,0,8,cold)
 })
}
function card(x,y,k,a,money='3 000 ₽'){
 at(x,y,k,a,()=>{
 rect(-320,-182,648,381,I,0,39);rect(-324,-190,648,379,navy,8,39);
 clip(-315,-177,630,350,()=>{for(let j=0;j<20;j++)oval(319,-161,96+j*16,90+j*14,null,4,.34)});
 txt('ДОСТУПНО',-157,-118,37,W);txt(money,-41,-3,97,Y,453);
 for(let i=0;i<4;i++)circ(-245+26*i,118,7,W);txt('2048',-75,116,39,W);
 rect(174,65,101,77,M,4,13);rect(197,86,55,34,Y,3,5);
 for(let j=0;j<3;j++)line([175,83+20*j,198,83+20*j],3)
 })
}
function grid(t){
 bg('#fbfbff');for(let i=-1;i<19;i++){line([i*64+t*16%64,0,i*64+t*16%64,720],2,fog);line([0,i*64,1080,i*64],2,fog)}
}
function snowflake(x,y,k,a=0,col=cold){
 at(x,y,k,a,()=>{for(let i=0;i<6;i++){c.rotate(B/6);line([0,0,0,51],8,col);line([-10,32,0,43,10,32],5,col)}})
}
