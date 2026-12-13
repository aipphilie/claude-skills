function poster(key){
 const a=key==='A';c.lineCap=c.lineJoin='round';bg('#fffefa');
 for(let i=0;i<1080;i+=42)for(let j=0;j<1920;j+=42)circ(i,j,2.4,'#eeeae1');
 txt(a?'БЕДНЫМ':'7 ЛОВУШЕК',540,437,a?185:162,I,937);
 title(a?'ДОРОЖЕ?':'ЭКОНОМИИ',540,667,a?147:140,a?780:919,Y,-.047);
 line([63,1501,1015,1501],8,S);
 if(a){
 shadow(534,1496,394);hero(250,1267,1.72,'look',0);
 for(let j=0;j<3;j++)box(702+14*sin(j*9),1420-141*j,.89,.044*sin(j*6),j===2?Y:W);
 detergent(659,934,.83,.03);shoe(841,1033,.83,.08,coral);coin(527,951,.98,-.1);
 }else{
 hero(529,1190,1.18,'count',0);
 for(let i=0;i<7;i++){let a=1.56+i*B/7;icon(i,0,539+400*cos(a),1154+265*sin(a),.71)}
 }
}
