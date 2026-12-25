import re,json,base64
src=open('../src/i2.html',encoding='utf8').read(); L=src.split('\n')
S=[i for i,l in enumerate(L) if l.startswith('<div class="page">')]; assert len(S)==30 and S[-1]-S[0]==29
clk=re.search(r'<svg viewBox="0 0 20 20".*?</svg>',L[S[2]]).group(0); logo=re.search(r'class="logo" src="([^"]+)"',L[S[0]]).group(1)
hrefs=re.findall(r'<a (href="[^"]+" target="_blank" rel="noopener")>',L[S[15]]); assert len(hrefs)==6
out=[]
for m in re.finditer(r'^#(\d+)\|([^|\n]*)\|([^|\n]*)\|([^\n]*)\n(.*?)(?=^#\d|\Z)',open('pages.txt',encoding='utf8').read(),re.S|re.M):
    n,sec,cls,tm,body=int(m[1]),m[2],m[3],m[4],m[5].strip()
    if sec=='BDAY':
        p=L[S[28]]
        a=[('Page 29','29-бет'),('Happy<br>Birthday!','Туған<br>күніңізбен!'),('We congratulate these people, who had birthdays this week:','Осы аптада туған күнін атап өткен жандарды құттықтаймыз:'),
        ('Venera apay<small>who looks after our health','Венера апай<small>денсаулығымызды күтеді'),('Asem apay<small>who keeps our school clean','Әсем апай<small>мектебімізді таза ұстайды'),('Gulzinat apay<small>who helps us love Kazakh','Гүлзинат апай<small>қазақ тілін сүйгізеді'),('Amankul apay<small>who makes our school shine','Аманкүл апай<small>мектебімізді жарқыратады'),('Birzhan agay<small>who makes computers easy','Біржан ағай<small>компьютерді тілге келтіреді'),('Good health, warm words and happy days to you all!','Ғұмырыңыз ұзақ, шайыңыз ыстық, көңіліңіз көктем болсын!')]
        for x,y in a: assert p.count(x)==1,x; p=p.replace(x,y)
        out.append(p); continue
    bg=''
    if body.startswith('@') and not body.startswith('@@'): k,body=body[1:].split('\n',1); bg=f'<div class=bg><div class=im-{k}></div></div>'
    if n==16:
        it=iter(hrefs); body=re.sub('<a>',lambda _:'<a '+next(it)+'>',body)
    tm=clk+tm[1:] if tm.startswith('T') else tm
    hd=f'<div class="hd"><span>{sec}</span><span class="time">{tm}</span></div>' if sec else ''
    fo=f'<div class=fo>{n}</div>' if n not in(1,30) else ''
    out.append(f'<div class="page"><section class="in {cls}" aria-label="{n}-бет">{bg}{hd}<div class="c">{body.replace("@@LOGO@@",logo)}</div>{fo}</section></div>')
assert len(out)==30
for n,(a,b) in enumerate(zip(L[S[0]:S[-1]+1],out),1):
    f=lambda s:(re.findall(r' id="([^"]+)"',s),re.findall(r'class="in ([^"]*)"',s),re.findall(r'im-\w+',s),s.count('<button data-v'),s.count('data-go'))
    assert f(a)==f(b),(n,f(a),f(b))
L[S[0]:S[-1]+1]=out; t='\n'.join(L)
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
def line(a,new):
    global t
    i=t.index(a); assert t.count(a)==1,a; j=t.index('\n',i); t=t[:i]+new+t[j:]
def block(a,b,new):
    global t
    i=t.index(a); assert t.count(a)==1,a; j=t.index(b,i); t=t[:i]+new+t[j:]
r('<html lang="en">','<html lang="kk">'); t=re.sub(r'<title>.*?</title>','<title>ParaQ Times қазақша, 2-сан</title>',t)
t=re.sub(r'(<meta name="claude:search" content=")[^"]*','\\1ParaQ Times газетінің қазақша нұсқасы. 2-сан, Қайта баста: жоспар, мектеп мүлкі, мұғалім айтқан оқиға, алғашқы iPhone, пікір айту, пікірталас, жеке эссе, екі сканворд және логикалық жұмбақ.',t)
t=re.sub(r'<meta property="og:(url|image|image:width|image:height)"[^>]*>\n','',t); t=re.sub(r'<meta name="twitter:card"[^>]*>\n','',t)
t=re.sub(r'(og:title" content=")[^"]*','\\1ParaQ Times, 2-сан: Қайта баста',t); t=re.sub(r'(og:description" content=")[^"]*','\\1Bilim-Innovation Lyceum мектебінің газеті, қазақша нұсқасы.',t)
t=t.replace('family=Playfair+Display:','family=Noto+Serif+Display:').replace('"Playfair Display"','"Noto Serif Display"')
r('</style>\n</head>',open('extra.css',encoding='utf8').read()+'</style>\n</head>')
img='data:image/jpeg;base64,'+base64.b64encode(open('dombra820.jpg','rb').read()).decode()
t,k=re.subn(r'\.im-guitar\{background-image:url\([^)]+\)',lambda _:'.im-guitar{background-image:url('+img+')',t); assert k==1
P=dict(re.findall(r'//@(\w+)\n(.*?)(?=\n//@|\Z)',open('text.js',encoding='utf8').read(),re.S))
line('const pages=[',P['pages']); line("pick(0,'docF'",P['doc']); line("pick(0,'voteF'",P['vote'])
block('const sp=[','\nlet si=0',P['sp']); r("si<3?'Next':'Start again'","si<3?'Келесі':'Қайта баста'")
r("'paraq2'","'paraq2-kk'",2)
# scanwords
H=dict(l.strip().split('|') for l in open('words.txt',encoding='utf8') if '|' in l)
H.update({'АСА':'Өте, тым','АҒА':'Үлкен ер адам','ОҚУ':'Мектептегі басты іс','АНА':'Шеше','ОРТА':'Шеті емес','ТОҒАЙ':'Өзен бойы орманы','СУ':'💧','АЛ':'…, баста-йық!','АПА':'Үлкен қарын-дас емес, …'})
H.update({'АЛ':'Берсе, …!','АПА':'Аға мен …','АСЫҚ':'🐑 сүйегімен ойын','АТАУ':'Ат, есім','СЫНАҚ':'Емтихан','ТЕРІ':'Дене қабығы','БАС':'🗣️','УЫҚ':'Киіз үй бөлігі','ЛАҚ':'🐐 баласы','ТАЛ':'Су бойы ағашы','АҚЫЛ':'… – тозбас тон'})
def scan(f,i,photo):
    d=json.load(open(f))[i]; px,py=d['pic'][:2]
    for w in d['words']: w[6]='' if (w[4],w[5])==(px,py) else H[w[0]]
    assert sum(w[6]=='' for w in d['words'])==1
    # every letter belongs to a word, words agree, every square is used
    g={}
    for w,x,y,dr,hx,hy,h in d['words']:
        for q,c in enumerate(w):
            p=(x+(0 if dr else q),y+(q if dr else 0)); assert g.setdefault(p,c)==c
    hs={(w[4],w[5]) for w in d['words']}|{(px+a,py+b) for a in(0,1) for b in(0,1)}
    assert not hs&set(g) and len(hs)+len(g)==70,(len(hs),len(g))
    d['photo']=photo; return d
sc={'a':scan('b2.json',0,['guitar','98% 100%','270%']),'b':scan('d2.json',0,['guitar','41% 63%','520%'])}
wa,wb=[{w[0] for w in sc[q]['words']} for q in 'ab']; assert not wa&wb,wa&wb
line('const scans=','const scans='+json.dumps(sc,ensure_ascii=False)+';')
r("/[a-z]/i.test(t)","/\\p{L}/u.test(t)")
r("'Hint: a photo'","'Кеңес: сурет'"); r("'empty square'","'бос торкөз'")
r("'All '+d.words.length+' words! You did it. 🎉'","'Барлық '+d.words.length+' сөзді таптың! Жарайсың! 🎉'")
r("'Look at the photo'","'Суретке қара'"); r("(w[3]?'down ↓':'across →')+', '+w[0].length+' letters. '+g.done()+' of '+d.words.length+' done'","(w[3]?'төмен ↓':'оңға →')+', '+w[0].length+' әріп. Табылғаны: '+g.done()+'/'+d.words.length")
r("toUpperCase();if(/[A-Z]/.test(c))","toLocaleUpperCase('kk');if(/[А-ЯЁӘҒҚҢӨҰҮҺІ]/.test(c))"); r("'Please change your keyboard to English (ABC).'","'Пернетақтаны қазақшаға ауыстыр.'")
# logic puzzle
line("const who={","const who={'Аружан':'оқу','Ермек':'ас','Айгерім':'домбыра','Сырым':'жүгіру'},plans=['жүгіру','оқу','ас','домбыра'];")
r("'Choose a plan for everybody first.'","'Алдымен төртеуіне де жоспар таңда.'"); r("'Exactly! You\\'d make a good detective.'","'Дәл таптың! Сенен мықты тергеуші шығады.'"); r("ok+' of 4 correct. Read the clues again.'","'Дұрысы: '+ok+'/4. Деректерді қайта оқы.'")
i=t.index("const hs=["); j=t.index("let hi=0",i); t=t[:i]+P['hs'].strip()+t[j:]
r("'Hint '+(hi+1)+': '","(hi+1)+'-кеңес: '")
r("'Front page'","'Мұқаба'"); r("`${i+1}–${i+2} of ${N}`:`${i+1} of ${N}`","`${i+1}–${i+2} / ${N}`:`${i+1} / ${N}`")
r('aria-label="Turn pages"','aria-label="Парақтау"'); r('aria-label="Previous page"','aria-label="Алдыңғы бет"'); r('aria-label="Next page"','aria-label="Келесі бет"'); r('</svg>Contents</button>','</svg>Мазмұны</button>')
r('aria-label="Scanword"','aria-label="Сканворд"'); r('<button class="done" type="button">Done</button>','<button class="done" type="button">Дайын</button>'); r('<button class="help" type="button">Help</button>','<button class="help" type="button">Көмек</button>'); r('⌨️ Keyboard','⌨️ Пернетақта'); r('aria-label="Type a letter"','aria-label="Әріп жаз"')
open('index.html','w',encoding='utf8').write(t); print('ok',len(t))
