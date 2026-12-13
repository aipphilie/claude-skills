"""Run from this directory. Source files are UTF-8. Requires reportlab and DejaVu Sans."""
import json,os
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
for a,b in [('b','DejaVuSans-Bold'),('r','DejaVuSans')]:
 fm.registerFont(TTFont(a,str(Path(os.getenv('FONT_DIR','/usr/share/fonts/truetype/dejavu'))/(b+'.ttf'))))
fm.registerFont(TTFont('o','../../render/odin/kod/fonts/Oswald-Bold.ttf'))
sources={
'UNEP':'https://www.unep.org/news-and-stories/press-release/world-squanders-over-1-billion-meals-day-un-report',
'ЦБ':'https://www.cbr.ru/faq/dr/',
'ВОЗ':'https://www.who.int/groups/commission-on-social-connection/report',
'ВОЗ/МОТ':'https://www.who.int/news/item/17-05-2021-long-working-hours-increasing-deaths-from-heart-disease-and-stroke-who-ilo',
'NASA Венера':'https://science.nasa.gov/venus/facts/',
'NOIRLab':'https://noirlab.edu/public/news/noirlab2302/',
'NASA':'https://science.nasa.gov/solar-system/meteors-meteorites/geminids/',
'DarkSky':'https://darksky.org/resources/guides-and-how-tos/lighting-principles/',
'Schwab':'https://www.schwab.com/learn/story/beyond-4-rule-how-much-can-you-spend-retirement'}
def read(fn): return Path(fn).read_text(encoding='utf8')
items={}
for i,line in enumerate(read('turns.txt').splitlines(),1):
 level,hook,turn,move,end=line.split('|')
 name,orig=json.loads(read('short.json'))[str(i)]
 # Last beat of the short is replaced by a second question after the first payoff.
 body=[(a,b) for _,a,b in orig]
 final=body.pop()
 seq=[(hook,body[0][1])]+body[1:]+[final]
 times=[round(j*30/len(seq)) for j in range(len(seq))]+[30,39,53,63]
 cue='Две пачки к двум.|Вычитаем половину или четыре тысячи?|А сколько за дополнительный час?|Восемь раз по 25 минут.|Разница — десять смен.|На какой поездке билет проиграет?|Сколько стоит дорога в месяц?|Считаем только выпитый кофе.|Сколько при трёх процентах?|Вычитаем ремонт из запаса.|Какая часть платежей вернула долг?|Сколько осталось по всем договорам?|Вернётся ли ящик через месяц?|Проследи за конвертом до пятого числа.|Сколько месяцев до оплаты?|Сколько нужно второму на год?|Прибавь к работе дорогу.|А если убрать только шесть?|Проверь, чем вы пользуетесь.|Добавь один обязательный платёж.|Сколько обедов ты купил?|Сколько корзин можешь купить сейчас?|Кто окажется ровно посередине?|Сколько останется после расходов?|Сколько каждый откладывает теперь?|Как собрать 500 граммов дешевле?|А сколько теперь стоит час?'.split('|')[i-1]
 seq+=[(turn,'Дай зрителю выбрать до следующей склейки.'),(cue,move),(end,'Оставь итог читаемым. Верни предмет из начала.')]
 refs=['Schwab'] if i in (9,13,16) else []
 items[i]=(name,level,'0–5 с • «Не является индивидуальной инвестиционной рекомендацией»' if refs else 'Условный пример  /  Второй вопрос с 30-й секунды',times,seq,refs)
for i,part in enumerate(read('premieres.txt').strip().split('\n\n'),28):
 top,*body=part.splitlines(); name,level,ref,note=top.split('|')
 items[i]=(name,level,note,[0,4,11,19,27,35,43,51,60,68],[l.split('|') for l in body],[ref])
sky=json.loads(read('../../render/nebo/v1/story.json'))
items[33]=('Кто украл 150 звёзд?','Мечта','Декабрь • Геминиды. Числа описывают расчётный пример.',list(range(0,67,6)),[(' '.join(s[0].replace('|',' ') for s in sky[j:j+2]),sky[j][1]+' → '+sky[j+1][1]) for j in range(0,22,2)],['NOIRLab','NASA','DarkSky'])
assert len(items)==33
C=Canvas('Season-01.pdf',pagesize=(760,1100))
C.setTitle('Не тупи / 33 сценария на 63–68 секунд')
K='#121214';Y='#ffda00';W='#ffffff';G='#515158'
def box(x,y,w,h,b):
 C.setFillColor(b);C.rect(x,1100-y-h,w,h,fill=1,stroke=0)
def txt(x,y,s,n=16,b=K,f='r',w=680):
 n=min(n,n*w/max(1,fm.stringWidth(s,f,n)));assert n>=11,(n,s)
 C.setFillColor(b);C.setFont(f,n);C.drawString(x,1100-y,s)
def wrap(s,n,f,w=598):
 a=[];p=''
 for x in s.split():
  q=(p+' '+x).strip()
  if fm.stringWidth(q,f,n)>w:a.append(p);p=x
  else:p=q
 return a+[p]
def link(x,y,w,h,id):C.linkRect('',str(id),(x,1100-y-h,x+w,1100-y),relative=0,thickness=0)
def head(i,title,k):
 C.bookmarkPage(str(i));C.addOutlineEntry(title,str(i))
 box(0,0,760,138,K);txt(34,40,'НЕ ТУПИ   /   '+k,16,Y,'b')
 txt(34,106,title,44,W,'o')
 if i:txt(561,40,'К СОДЕРЖАНИЮ',16,W,'b');link(550,6,202,52,0)
head(0,'33 истории по 63–68 секунд','СЕЗОН 01   /   13 ДЕКАБРЯ 2026')
txt(34,177,'ПРЕМЬЕРЫ    /    НАЖМИ НА НАЗВАНИЕ',16,G,'b')
for i in list(range(28,34))+list(range(1,28)):
 title,lev,_,_,_,_=items[i]
 if i>=28:x=34;y=198+(i-28)*42
 else:x=34+352*((i-1)//14);y=507+(i-1)%14*35
 box(x,y,34,26,Y);txt(x+4,y+19,'%02d'%i,15,K,'b')
 txt(x+46,y+20,title,17,K,'b',475 if i>=28 else 287)
 if i>=28:txt(x+540,y+20,lev,16,G,'b')
 link(x,y,683 if i>=28 else 334,30,i)
txt(34,485,'ВТОРОЙ ПОВОРОТ    /    НОВЫЕ ВЕРСИИ 27 КОРОТКИХ СЮЖЕТОВ',16,G,'b')
txt(34,1030,'Жирным — текст для зрителя. Серым — действие или указание для монтажа.',16)
txt(34,1061,'Длинную реплику дели на титры по 3–6 слов. Время дано в секундах.',16)
C.showPage()
for i in list(range(28,34))+list(range(1,28)):
 title,lev,note,ts,rows,refs=items[i]
 assert len(ts)==len(rows)+1 and 60<=ts[-1]<=90
 head(i,title,'%02d    /    %s    /    %d СЕК'%(i,lev.upper(),ts[-1]))
 txt(34,176,note,16,G,'b')
 groups=[]
 for (a,b) in rows:
  groups.append([(v,18,K,'b') for v in wrap(a,18,'b')]+[(v,16,G,'r') for v in wrap(b,16,'r')])
 step=min(22,(809-6*len(groups))/sum(map(len,groups)))
 gap=(809-step*sum(map(len,groups)))/len(groups)
 assert step>=18,(i,gap)
 y=211
 for j,group in enumerate(groups):
  box(34,y-2,77,27,Y);txt(40,y+18,'%02d–%02d'%(ts[j],ts[j+1]),16,K,'b',67)
  for v,n,b,f in group:txt(127,y+16,v,n,b,f,599);y+=step
  y+=gap;box(34,y-gap/2-3,692,.7,'#dddddd')
 if refs:
  txt(34,1065,'Проверить факты',14,G,'b')
  for j,ref in enumerate(refs):
   x=210+146*j;txt(x,1065,ref+' ↗',15,K,'b');C.linkURL(sources[ref],(x,20,x+140,60))
 else:txt(34,1065,'БЕЛАЯ СЦЕНА    /    ЧЁРНЫЕ ПОЛЯ    /    ЖЁЛТЫЙ АКЦЕНТ',13,G,'b')
 txt(677,1065,'%02d'%i,17,K,'b');C.showPage()
C.save()
