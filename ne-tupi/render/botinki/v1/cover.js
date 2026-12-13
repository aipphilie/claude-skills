function poster(key){
 const a=key==='A';c.lineCap=c.lineJoin='round';bg('#fffefa');
 for(let i=0;i<1080;i+=42)for(let j=0;j<1920;j+=42)circ(i,j,2.4,'#eeeae1');
 txt(a?'БЕДНЫМ':'3 000 ₽',540,435,183,I,931);
 title(a?'ДОРОЖЕ?':'ДОРОЖЕ 8 000?',540,666,a?151:117,a?795:930,Y,-.048);
 line([63,1501,1015,1501],8,S);
 if(a){
 shadow(534,1496,394);hero(258,1269,1.71,'look',0);
 for(let j=0;j<4;j++)box(705+14*sin(j*9),1420-150*j,.95,.044*sin(j*6),j===3?Y:W);
 for(let j=-1;j<2;j++)at(394,976,1,-.4+.49*j,()=>line([18,0,68,0],14,coral));
 }else{
 hero(169,1298,1.5,'look',2);shoe(696,1304,1.87,-.17,coral,.7);
 burst(883,1296,.35);
 }
}
