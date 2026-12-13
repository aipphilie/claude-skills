const fs = require("node:fs");
const path = require("node:path");
const store = (tag="?", extra="") => '<div class="store hero"><b>СВОБОДА</b><div class="glass"></div><div class="tag '+extra+'">'+tag+'</div></div>';
const actor = (role, extra="") => '<div class="actor '+extra+'"><i class="pose-'+role+'"></i></div>';
const basket = (extra="") => '<div class="basket hero '+extra+'"><b>РАСХОДЫ</b><div class="groceries"><i></i><i></i><i></i></div></div>';
const till = '<div class="till hero"><div>50 000 ₽</div><section>'+ '<i></i>'.repeat(9) +'</section></div>';
const receipt = (label, amount, extra="") => '<div class="receipt hero '+extra+'"><b>'+label+'</b><strong>'+amount+'</strong><small>В МЕСЯЦ</small></div>';
const bill = (label, amount) => '<div class="pricetag hero"><b>'+label+'</b><strong>'+amount+'</strong></div>';
const coins = '<div class="coins"><i></i><i></i><i></i></div>';
// Durations are in frames at 30 fps. Caption groups persist through the cuts.
const check = '<div class="papercheck hero"><b>КАССОВЫЙ ЧЕК</b><strong>50 000 ₽</strong><small>РАСХОДЫ ЗА МЕСЯЦ</small><i class="fold"></i></div>';
const seal = '<div class="vault hero">' + '<i class="bolt"></i>'.repeat(4)+'<div class="wheel"><i class="goldtick"></i><i class="glint"></i></div></div>';
const ring = '<div class="ring hero"><div><b>4%</b><small>В ГОД</small></div></div>';
const box = '<div class="box hero"><i></i><b>−10 000 ₽</b><small>В МЕСЯЦ</small></div>';
const changingTag = '<div class="oldprice"><small>БЫЛО</small><strong>15 МЛН ₽</strong></div><div class="newprice"><small>СТАЛО</small><strong>12 МЛН ₽</strong></div>';
const plan = [
 [37,"door","street","СКОЛЬКО НУЖНО|ЧТОБЫ",store()+actor("walk","walk")],
 [33,"portal","street","БОЛЬШЕ НЕ РАБОТАТЬ?",'<div class="briefcase hero"><b>РАБОТА</b></div><div class="desk"></div>'],
 [33,"push","paper","ДЕЛО|НЕ В ЗАРПЛАТЕ.",receipt("ЗАРПЛАТА","<s>150 000 ₽</s>","pay")],
 [37,"body","market","СМОТРИ НА РАСХОДЫ.",basket("center")],
 [40,"zoom","market","ДОПУСТИМ,|ТЫ ТРАТИШЬ",till+check+'<div class="belt"><i></i><i></i><i></i></div>'],
 [43,"receiptMatch","market","50 ТЫСЯЧ|В МЕСЯЦ.",check],
 [43,"paperUnfold","paper","ПРИКИНЕМ|ЗА ГОД.",'<div class="calendar hero"><b>12 МЕСЯЦЕВ</b><section>'+'<i></i>'.repeat(12)+'</section></div>'],
 [41,"calendarTotal","paper","600 ТЫСЯЧ|В ГОД.",bill("ГОДОВЫЕ РАСХОДЫ","600 000 ₽")+coins],
 [37,"billGate","vault","ЕСЛИ СНИМАТЬ",seal+coins],
 [24,"safeClose","vault","ОКОЛО 4%",seal],
 [40,"wheelGate","vault","КАПИТАЛА|В ГОД…",ring],
 [35,"spin","paper","РАСХОДЫ ЗА МЕСЯЦ|УМНОЖЬ НА 300.",'<div class="formula hero"><strong>50 000</strong><b>× 300</b></div><div class="calculator"><i></i></div>'],
 [48,"stamp","paper","ПОЛУЧАЕТСЯ|15 МИЛЛИОНОВ.",bill("ОРИЕНТИР","15 000 000 ₽")+coins],
 [41,"match","street","ЭТО ОРИЕНТИР.",store('<small>ОРИЕНТИР</small><strong>15 МЛН ₽</strong>',"wide hung")],
 [42,"door","market","А ЕСЛИ|ТЫ ТРАТИШЬ",basket("center")+box],
 [40,"crateWipe","street","НА 10 ТЫСЯЧ|МЕНЬШЕ?",store(changingTag,"wide flip-tag")],
 [32,"priceClose","street","ЦЕЛЬ БЛИЖЕ|НА 3 МИЛЛИОНА.",store('<small>НОВАЯ ЦЕЛЬ</small><strong>12 МЛН ₽</strong>',"wide")+ '<div class="sticker">−3 МЛН</div>'],
 [44,"drop","paper","ПОСЧИТАЙ|СВОЮ ЦИФРУ.",'<div class="finalbill hero"><b>МОИ РАСХОДЫ / МЕС.</b><strong><span class="written">40 000</span> × 300</strong><div class="line"><i></i></div></div><div class="pencil"></div>'],
 [34,"hangBack","street","А У ТЕБЯ|КАКАЯ ЦИФРА?",store('<small>МОЯ ЦЕЛЬ</small><strong>12 МЛН ₽</strong>',"wide hung")]
];
let frame=0;
const shots=plan.map(([count,transition,location,caption,art])=>{
 const entry={start:frame,count,transition,location,caption,art};
 frame+=count;
 return entry;
});
const escape = (text) => text.replace(/&/g,"&amp;").replace(/</g,"&lt;");
const backdrops = {
 street:'<div class="skyline"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="fixtures"><i></i><i></i><i></i></div>',
 market:'<div class="shelves"></div><div class="fixtures"><i></i><i></i><i></i></div>',
 vault:'<div class="steel"></div><div class="fixtures"><i></i><i></i><i></i></div>',
 paper:'<div class="dotfield"></div>'
};
const shotMarkup=shots.map(({location,art},i)=>'<div id="shot-'+i+'" class="shot loc-'+location+'"><div class="world"><div class="far">'+backdrops[location]+'</div><div class="near"></div><div class="props">'+art+'</div></div></div>').join("\n");
const captionMarkup=shots.map(({caption},i)=>'<div class="caption" id="cap-'+i+'">'+caption.split("|").map((group,j)=>'<div class="words caption-'+j+'">'+group.split(/\s+/).map(w=>'<span>'+escape(w)+'</span>').join("")+'</div>').join("")+'</div>').join("\n");
const base=fs.readFileSync(path.join(__dirname,"base.css"),"utf8");
const style=`
.headline{padding-top:0;font-size:70px;line-height:1.04}.headline em{font-size:88px;font-style:normal;color:#ffd60a}
.layout{padding-top:350px}.headline{height:190px}
.shot{visibility:hidden;background:transparent}.world,.far{position:absolute;inset:0}.world{transform-origin:50% 50%}.far{inset:-110px;background:#faf9f6}.near{inset:480px -150px -160px;opacity:.63}.loc-paper .near{opacity:.36}
.skyline{position:absolute;inset:170px 0 170px;display:flex;align-items:end;gap:14px;padding:0 12px}.skyline i{height:55%;flex:1;background:repeating-linear-gradient(0deg,#e5ddd0 0 28px,#f3eee6 29px 42px);border:4px solid #ddd4c6;border-radius:4px 4px 0 0}.skyline i:nth-child(3n){height:80%}.skyline i:nth-child(3n + 1){height:63%}.skyline i:nth-child(5n){height:91%}.fixtures{position:absolute;inset:220px 0 180px;display:flex;justify-content:space-around;opacity:.30}.fixtures i{width:7px;background:#b9ad9e;position:relative}.fixtures i:before{content:"";position:absolute;width:55px;left:-24px;top:-9px;height:7px;border-radius:20px;background:#b9ad9e}
.shelves{position:absolute;inset:160px 0 170px;background:repeating-linear-gradient(0deg,#f9f4e9 0 88px,#dbd0c0 90px 102px,#fff9ec 104px 120px);border:14px solid #e4dccf}.dotfield{position:absolute;inset:0;background:radial-gradient(circle,#ded7cb 2px,transparent 3px);background-size:49px 49px}.steel{position:absolute;inset:110px 0 180px;background:repeating-linear-gradient(90deg,#ebebe5 0 160px,#d6dbd5 162px 170px)}
.props>*{filter:drop-shadow(12px 19px 13px #32261e34)}
.actor{--actor-width:168px;position:absolute;left:79px;top:254px;width:var(--actor-width);height:calc(var(--actor-width) * 505 / 252);z-index:5;pointer-events:none}.actor i{position:absolute;inset:0;background-repeat:no-repeat;background-size:1600% 100%}

.actor{height:calc(var(--actor-width) * 505 / 296)}
.pose-walk{background-image:url("actor-walk.png")}
#shot-7 .pricetag{left:76px;width:710px}#shot-7 .pricetag strong{font-size:104px}#shot-7 .coins{left:625px}
#shot-8 .vault{left:228px}#shot-8 .coins{left:483px}
.actor.walk{left:92px}
.captions{margin-top:76px;height:123px}.caption{display:block}.words{position:absolute;inset:0;display:flex;justify-content:center;align-items:flex-start;gap:22px;visibility:hidden}.words span{font-size:74px;padding:0;color:#faf9f6;background:none;line-height:1.05;-webkit-text-stroke:3px #0c0c0c;paint-order:stroke fill;display:inline-block;white-space:nowrap;letter-spacing:-.02em}
.store{z-index:1}.store .tag.wide{width:350px;font-size:62px;padding:22px 10px}.tag.wide small{font-size:24px;display:block;margin-bottom:8px}.tag.wide strong{white-space:nowrap}
.briefcase{left:241px;top:255px;width:519px;height:283px;border-radius:37px;background:linear-gradient(167deg,#54443c 49%,#312822 51%);border:8px solid #171717;display:grid;place-items:center}.briefcase:before{content:"";position:absolute;top:-100px;left:155px;width:190px;height:105px;border:21px solid #211b17;border-radius:38px}.briefcase b{padding:10px 24px;border:5px solid #171717;background:#ffd60a;font-size:52px}.desk{width:770px;height:35px;background:#9c7355;border:7px solid #30251d;left:126px;top:546px;border-radius:6px;z-index:-1}
.receipt small{font-size:29px}.pay{left:185px;width:440px}.pay strong{font-size:72px}
.basket.center{left:343px;top:336px}.basket.center .groceries i:nth-child(2){height:166px}.till{left:256px;top:126px;width:565px;height:448px;border:8px solid #171717;border-radius:37px;background:#3e4444;z-index:1;padding:30px 41px;box-shadow:inset 0 -18px #2b3030}.till>div{background:#d9ecbf;border:8px solid #171717;border-radius:14px;text-align:right;padding:10px;font-size:81px}.till section{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:22px}.till i{height:52px;background:#eae5da;border:4px solid #171717;border-radius:8px;box-shadow:0 5px #171717}.till i:last-child{background:#ffd60a}.belt{left:-36px;top:590px;width:1152px;height:113px;background:repeating-linear-gradient(100deg,#474d4d 0 29px,#333 30px 50px);transform:rotate(-5deg);border:8px solid #171717}.belt i{position:absolute;top:-80px;left:72px;width:73px;height:82px;background:#d67c58;border:5px solid #171717;border-radius:10px}.belt i:nth-child(2){left:155px;background:#c7d692;top:-68px}.belt i:nth-child(3){left:920px;background:#9abac1;top:-82px}
.calendar{left:211px;top:103px;width:638px;height:493px;border:7px solid #171717;border-radius:20px;background:#fffdf6;overflow:hidden}.calendar b{display:block;background:#ffd60a;font-size:61px;text-align:center;padding:11px;border-bottom:7px solid #171717}.calendar section{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:17px}.calendar i{height:91px;background:#eae2d2;border:3px solid #171717;border-radius:7px}.calendar i:after{content:"✓";font-size:60px;display:grid;place-items:center;color:#171717}
.vault{left:259px;top:94px;width:562px;height:500px;background:repeating-linear-gradient(140deg,#aeb3a9 0 68px,#b8beb3 70px 130px);border:13px solid #252b2a;border-radius:50px;box-shadow:inset 0 0 0 18px #858f87}.vault b{position:absolute;left:184px;top:192px;color:#ffd60a;text-shadow:4px 5px #171717;font-size:81px;line-height:1}.wheel{position:absolute;width:241px;height:241px;top:111px;left:148px;border:17px solid #171717;border-radius:50%;background:conic-gradient(#2c3130 0 5%,transparent 5% 30%,#2c3130 30% 39%,transparent 39% 63%,#2c3130 63% 73%,transparent 73% 96%,#2c3130 96%)}
.ring{left:317px;top:124px;width:446px;height:446px;background:conic-gradient(#ffd60a 0 4%,#b5bdb4 4% 100%);border:8px solid #171717;border-radius:50%;display:grid;place-items:center}.ring div{width:327px;height:327px;background:#faf9f6;border:6px solid #171717;border-radius:50%;display:grid;place-content:center;text-align:center}.ring b{font-size:138px;line-height:.96}.ring small{font-size:38px}
.minus.peel{top:114px;left:336px;z-index:3}.sticker{left:731px;top:474px;padding:14px 22px;background:#ffd60a;border:6px solid #171717;font-weight:900;font-size:62px;transform:rotate(-13deg);z-index:4}.finalbill .line{position:relative}.line i{position:absolute;width:100%;height:4px;background:#ffd60a;transform-origin:left}
.cutfx{position:absolute;inset:0;z-index:24;pointer-events:none;visibility:hidden}.panel{position:absolute;top:0;width:50%;height:100%;background:repeating-linear-gradient(90deg,#242424 0 36px,#393939 37px 39px);border:10px solid #171717;border-right:13px solid #ffd60a}.panel.right{right:0;border-left:13px solid #ffd60a;border-right:10px solid #171717}.panel.left{left:0}
.wiper{position:absolute;left:245px;top:-225px;width:640px;height:1300px;pointer-events:none;filter:blur(4px)}.wiper i{position:absolute;inset:0;background:url("actor-walk.png") 66.6666667% 0 no-repeat;background-size:1600% 100%}.wiper:after{content:"";position:absolute;left:201px;top:10%;width:250px;height:70%;border-radius:130px;background:#141414;z-index:-1}
.cutline{position:absolute;inset:-110px;background:linear-gradient(105deg,transparent 33%,#ffd60a95 46%,#faf9f6 51%,transparent 65%);opacity:0}
.grain{opacity:.16;background-image:radial-gradient(circle at 1px 1px,#211a0d4f .7px,transparent 1px);background-size:5px 7px}
`;
const extras=`
.papercheck{left:330px;top:211px;z-index:5;width:408px;min-height:290px;background:#fffcf0;border:5px solid #171717;display:grid;place-items:center;align-content:center;gap:12px;transform-origin:50% 20%;box-shadow:inset 0 0 0 9px #eee6d4;clip-path:polygon(0 0,100% 0,100% 96%,96% 100%,92% 96%,88% 100%,84% 96%,80% 100%,76% 96%,72% 100%,68% 96%,64% 100%,60% 96%,56% 100%,52% 96%,48% 100%,44% 96%,40% 100%,36% 96%,32% 100%,28% 96%,24% 100%,20% 96%,16% 100%,12% 96%,8% 100%,4% 96%,0 100%)}
.papercheck b{font-size:35px}.papercheck strong{font-size:77px;line-height:1;background:#ffd60a;padding:3px 14px}.papercheck small{font-size:23px}.fold{position:absolute;right:0;bottom:0;width:90px;height:90px;background:linear-gradient(135deg,#e1d3b6 0 49%,#fffdf4 50%);transform-origin:bottom right;clip-path:polygon(100% 0,100% 100%,0 100%)}
#shot-4 .papercheck{top:405px;left:532px;width:365px;min-height:247px;z-index:3;transform:rotate(-8deg)}
#shot-4 .papercheck strong{font-size:59px}
#shot-7 .pricetag{left:76px;width:710px}#shot-7 .pricetag strong{font-size:104px}
#shot-8 .vault,#shot-9 .vault{left:258px;top:93px;width:562px;height:502px}
.wheel{box-sizing:border-box;left:150px;top:120px;width:245px;height:245px;border-color:#171717;box-shadow:0 12px 0 #4e554f,inset 0 0 0 8px #4e554f;overflow:hidden}
.goldtick{position:absolute;top:-18px;left:calc(50% - 13px);width:26px;height:45px;background:#ffd60a;transform-origin:13px 123px;transform:rotate(7deg);z-index:2}
.glint{position:absolute;inset:-25%;background:linear-gradient(105deg,transparent 41%,#fff8cecf 50%,transparent 59%);opacity:0}
#shot-10 .ring{left:317px;top:125px;width:446px;height:446px;transform-origin:center}
#shot-10 .ring div{position:relative}#shot-10 .ring div:before{content:"";position:absolute;left:50%;top:-19px;width:5px;height:15px;background:#ffd60a}
#shot-11 .formula strong{white-space:nowrap}#shot-12 .pricetag{width:874px}
.store .tag.hung,.store .tag.flip-tag{transform-origin:20px 19px}
.store .tag.flip-tag{height:143px}.oldprice,.newprice{position:absolute;inset:19px 10px 12px}.newprice{opacity:0}.newprice strong{background:#ffdf28}
.box{width:311px;height:230px;left:354px;top:180px;padding:49px 12px 14px;border:7px solid #171717;background:linear-gradient(165deg,#e1b273 0 27%,#c68f52 28% 100%);box-shadow:inset 9px 0 #dfad71;z-index:4;text-align:center;transform-origin:50% 47%;line-height:1}
.box i{position:absolute;top:0;left:137px;width:31px;height:48px;background:#fce5b2;box-shadow:inset 3px 0 #a97447}
.box b{display:block;background:#ffd60a;font-size:61px;padding:9px 0;border:4px solid #171717}.box small{font-size:24px}
#shot-15 .tag strong,#shot-16 .tag strong,#shot-18 .tag strong{font-size:60px}
#shot-17 .finalbill strong{font-size:85px}.written{display:inline-block;clip-path:inset(0 100% 0 0)}
.impact{position:absolute;inset:0;pointer-events:none;z-index:23;opacity:0;background:radial-gradient(ellipse at center,#ffe68160,transparent 67%)}
.hit{position:absolute;width:136px;height:136px;pointer-events:none;z-index:23;opacity:0;border:4px solid #ffdc2f;border-radius:50%;box-shadow:0 0 16px #fce09c60}
`;
const filters='<svg width="0" height="0" aria-hidden="true" style="position:absolute"><defs><filter id="horizontal-smear" x="-25%" y="-15%" width="150%" height="130%" color-interpolation-filters="sRGB"><feGaussianBlur id="smear-x" stdDeviation="0 0"/></filter><filter id="vertical-smear" x="-15%" y="-25%" width="130%" height="150%" color-interpolation-filters="sRGB"><feGaussianBlur id="smear-y" stdDeviation="0 0"/></filter></defs></svg>';
const timeline=["timeline.js","../../montage/contact.js","motion.js"].map(f=>fs.readFileSync(path.join(__dirname,f),"utf8")).join("\n");
const localData=shots.map(({start,count,transition,caption})=>({start,count,transition,groups:caption.split("|").length}));
const bundled = fs.readFileSync(process.env.GSAP_FILE || require.resolve('gsap/dist/gsap.min.js'),'utf8');
const font = fs.readFileSync(path.join(__dirname,'../../odin/kod/fonts/Oswald-Bold.ttf')).toString('base64');
const actorURL = 'data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'actor-walk.png')).toString('base64');
const html='<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>Сколько стоит твоя свобода — v5</title><style>'+base+style+extras+fs.readFileSync(path.join(__dirname,'film.css'),'utf8')+'</style></head><body>'+
 filters+'<main id="svoboda" class="root" data-composition-id="svoboda" data-start="0" data-duration="'+(frame/30)+'" data-width="1080" data-height="1920"><div class="layout"><div class="headline">СКОЛЬКО СТОИТ<br><em>ТВОЯ СВОБОДА?</em></div><div class="window">'+shotMarkup+
 '<div class="cutfx"><div class="panel left"></div><div class="panel right"></div><div class="wiper"><i></i></div><div class="cutline"></div></div><div class="grain"></div><div class="impact"></div><div class="hit"></div></div><div class="captions">'+captionMarkup+'</div></div></main>'+
 '<script src="gsap.min.js"></script><script>const shots='+JSON.stringify(localData)+';\n'+timeline+'</script></body></html>';
fs.writeFileSync(path.join(__dirname ,"index.html"),html
  .replace('<script src="gsap.min.js"></script>',()=>'<script>'+bundled+'</script>')
  .replaceAll('actor-walk.png',actorURL)
  .replace('<style>',()=>'<style>@font-face{font-family:Oswald;src:url(data:font/ttf;base64,'+font+') format("truetype");font-weight:700 900}'));
fs.writeFileSync(path.join(__dirname,"length"),String(frame));
