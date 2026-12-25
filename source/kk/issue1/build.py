import re,json
src=open('src/root-.html',encoding='utf8').read()
L=src.split('\n')
S=[i for i,l in enumerate(L) if l.startswith('<div class="page">')]
assert len(S)==44 and S[-1]-S[0]==43
clk=re.search(r'<svg viewBox="0 0 20 20".*?</svg>',L[S[3]]).group(0)
logo=re.search(r'class="logo" src="([^"]+)"',L[S[0]]).group(1)
kk=open('pages_kk.html',encoding='utf8').read().strip().replace('@@CLK@@',clk).replace('@@LOGO@@',logo).split('\n')
assert len(kk)==44
# structure must match the original page by page
for a,b in zip(L[S[0]:S[-1]+1],kk):
    ids=lambda s:(re.findall(r' id="([^"]+)"',s),re.findall(r'class="(in[^"]*)"',s),re.findall(r'im-\w+',s),s.count('class="g"'),s.count('<p'),s.count('<li'),s.count('<button'))
    assert ids(a)==ids(b),(ids(a),ids(b))
L[S[0]:S[-1]+1]=kk
t='\n'.join(L)
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
r('<html lang="en">','<html lang="kk">')
t=re.sub(r'<title>.*?</title>','<title>ParaQ Times қазақша</title>',t)
t=re.sub(r'(<meta name="claude:search" content=")[^"]*','\\1ParaQ Times газетінің қазақша нұсқасы. 1-сан, Мен кіммін: жаңажылдық жоспар, басты тақырып, достық туралы кеңес, сөйлеу тіркестері, пікірталас, «Ғажайып» (Wonder) кітабы мен фильмі, мотивациялық хат және ойындар.',t)
t=re.sub(r'<meta property="og:(url|image|image:width|image:height)"[^>]*>\n','',t)
t=re.sub(r'<meta name="twitter:card"[^>]*>\n','',t)
t=re.sub(r'(og:title" content=")[^"]*','\\1ParaQ Times, 1-сан: Мен кіммін?',t)
t=re.sub(r'(og:description" content=")[^"]*','\\1Bilim-Innovation Lyceum мектебінің газеті, қазақша нұсқасы.',t)
r('family=Playfair+Display:ital,wght@0,700;0,800;1,700','family=Noto+Serif+Display:ital,wght@0,700;0,800;1,700')
t=t.replace('"Playfair Display"','"Noto Serif Display"')
r('</style>\n</head>',open('extra.css',encoding='utf8').read()+'</style>\n</head>')
r('aria-label="Turn pages"','aria-label="Беттерді аудару"');r('aria-label="Previous page"','aria-label="Алдыңғы бет"');r('aria-label="Next page"','aria-label="Келесі бет"')
r('</svg>Contents</button>','</svg>Мазмұны</button>')
r("'paraq1'","'paraq1-kk'",2)
def line(start,new):
    global t
    ls=t.split('\n'); k=[i for i,l in enumerate(ls) if l.startswith(start)]
    assert len(k)==1,(start,len(k)); ls[k[0]]=new; t='\n'.join(ls)
def block(a,b,new):
    global t
    i=t.index(a); assert t.count(a)==1; j=t.index(b,i); t=t[:i]+new+t[j:]
js=open('text_kk.js',encoding='utf8').read()
P=dict(re.findall(r'//@(\w+)\n(.*?)(?=\n//@|\Z)',js,re.S))
line('const pages=[',P['pages']); line('const mins=',P['mins']); line('const score=',P['score'])
block('const talk=[','\nlet ti=0',P['talk'])
r("ti<2?'Next situation':'Start again'","ti<2?'Келесі жағдай':'Қайта баста'")
line("ask($('adm')",P['adm'])
block('const sp=[','\nlet si=0',P['sp'])
r("si<3?'Next':'Start again'","si<3?'Келесі':'Қайта баста'")
block('const tp=[','let tn=-1',P['tp'])
r("'Start the clock'","'Уақытты баста'"); r("$('timeB').textContent='Stop'","$('timeB').textContent='Тоқтат'"); r("'Done!';stopT('Again')","'Болды!';stopT('Қайтадан')")
line('const voteT=',P['vote'])
r("n+(n==1?' word':' words')","n+' сөз'"); r("'. Perfect!'","'. Тамаша!'"); r("'. Cut '+(n-6)+'.'","'. '+(n-6)+' сөзді қысқарт.'")
r("'Write something first.'","'Алдымен бірдеңе жаз.'"); r("'Copied!':'Press and hold your text to copy it.'","'Көшірілді!':'Көшіру үшін мәтінді басып тұр.'")
line('const sus=',P['sus']); line('const why=',P['why'])
r('<b>${s[0]}</b>"${s[1]}"','<b>${s[0]}</b>«${s[1]}»'); r("ok=n=='Aigerim'","ok=n=='Айгерім'")
r("'Correct! It was Aigerim. Then Aruzhan, Ermek and Aigerim are all lying, and only Syrym is telling the truth.'","'Дұрыс! Тортты Айгерім алды. Сонда Аружан, Ермек және Айгерім өтірік айтып тұр, тек Сырымның сөзі шын.'")
block('const hs=[','let hi=0',P['hs']); r("'Hint '+(hi+1)+' of 3: '","(hi+1)+'-кеңес (барлығы 3): '")
line('const lads=',P['lads'])
r('<span>Start here</span>','<span>Осы жерден баста</span>'); r('<span>You did it!</span>','<span>Жеттің!</span>'); r('data-l="${i}">Check<','data-l="${i}">Тексер<'); r('aria-label="Clue: ${w[1]}"','aria-label="Кеңес: ${w[1]}"'); r('maxlength="4"','maxlength="3"')
r("fb('lf'+i,r==3,r==3?'Perfect! You climbed the ladder.':r+' of 3 correct. Change only one letter from the word above.');if(r==3)","const m=lads[i][1].length;fb('lf'+i,r==m,r==m?'Тамаша! Баспалдақтың басына шықтың.':m+' сөздің '+r+'-'+(r==3?'і':r==0?'і':'і')+' дұрыс. Жоғарыдағы сөздің бір ғана әрпін ауыстыр.');if(r==m)")
r("m+' сөздің '+r+'-'+(r==3?'і':r==0?'і':'і')+' дұрыс.","'Дұрыс жауап: '+r+'/'+m+'.")
r(".value.trim().toLowerCase()==w[0]",".value.trim().toLocaleLowerCase('kk')==w[0]")
line('const chat=[[',P['chat'])
r("""w.replace(/[.,?!"]/g,'')}""","""w.replace(/[.,?!«»]/g,'')}"""); r("f&&m[2].includes(w)","f&&m[2].includes(w.replace(/[.,?!«»]/g,''))")
r("'All six found! Now the chat is perfect. The project is not.':n+' of 6 found.'","'Алтауын да таптың! Чат мінсіз болды. Жоба әлі дайын емес.':'Табылғаны: '+n+'/6.'"); r("' Turn the page for more.'","' Қалғаны келесі бетте.'")
r("""'"'+d.w+'" is fine. Try again.'""","""'«'+d.w+'» деген сөз дұрыс. Қайта байқап көр.'""")
block('const T={start:','\nconst tale=',P['tale'])
r("'Ending: '+n[2]","'Соңы: '+n[2]"); r("'You have found '+S.ends.length+' of 5 endings.'","'Табылған соңы: '+S.ends.length+'/5.'"); r("'Play again'","'Қайта ойна'")
r("'Front page'","'Мұқаба'"); r("`${i+1}–${i+2} of ${N}`:`${i+1} of ${N}`","`${i+1}–${i+2} / ${N}`:`${i+1} / ${N}`")
open('index.html','w',encoding='utf8').write(t); print('ok',len(t))
