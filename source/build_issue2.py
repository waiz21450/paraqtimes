# ParaQ Times, issue 2. Usage: build_issue2.py OUT.html [PRIVATE.json]
# PRIVATE.json (never commit it): {"birthdays":[["Name apay","who ..."]],"events":[["Monday","event","get ready"]]}
import re,json,base64,io,os,sys,math
from PIL import Image
import numpy as np
S=os.path.dirname(os.path.abspath(__file__))+'/'
priv=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
lib=open(S+'pageflip.html').read();eng=open(S+'engine.js').read();one=open(S+'build_issue1.py').read()
b64=lambda b,m:f'data:image/{m};base64,'+base64.b64encode(b).decode()
names={'cover':'i2_cover','road':'i2_road','handle':'i2_handle','earphone':'i2_earphone','chairs':'i2_chairs','guitar':'i2_guitar','desk':'i2_desk','frame':'birthday_frame','night':'back','phone':'i2_phone'}
def photo(n):
    im=Image.open(S+f'img/{n}.jpg').convert('RGB');w=820
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    f=io.BytesIO();im.save(f,'JPEG',quality=70,optimize=True,progressive=True);return b64(f.getvalue(),'jpeg')
imgcss=''.join(f'.im-{k}{{background-image:url({photo(n)})}}\n' for k,n in names.items())
rng=np.random.default_rng(3);nz=rng.normal(0,1,(120,120));a=np.zeros((120,120,4),'uint8');a[...,0]=90;a[...,1]=70;a[...,2]=30;a[...,3]=np.clip(np.abs(nz)*5,0,16)
f=io.BytesIO();Image.fromarray(a,'RGBA').save(f,'PNG');grain=b64(f.getvalue(),'png')
logo=b64(open(S+'img/logo_s.png','rb').read(),'png')
g=lambda w,d:f'<button class="g" data-d="{d}">{w}</button>'
up=lambda t:f'<div class="box"><h3>Level up</h3>{t}</div>'
im=lambda n,alt:f'<figure class="bleed"><div class="ph im-{n}" role="img" aria-label="{alt}"></div></figure>'
q=lambda t,s='':f'<p class="q">{t}{f" <small>{s}</small>" if s else ""}</p>'
P=[]
def pg(cls,html,sec='',bg=''):P.append((cls,html,sec,bg))
def full(img,title,text,sec,cls=''):pg('full '+cls,f'<div class="low"><h1>{title}</h1>{text}</div>',sec,img)
M='Main story';O='Our school';R='Real-life story';K='Speak up';D='The debate';E='How it started';U='Next stop: university';Y='Olympiad';W='Next week at school';G='Games';B='Birthdays'

pg('cover',f'<img class="logo" src="{logo}" alt="ParaQ Times, Bilim-Innovation Lyceum. Read, learn, discover."><div class="strip"><span>Issue 2</span><span>Start again</span><span>In English</span></div><div class="hero im-cover" role="img" aria-label="A small green plant on a windowsill, with snow outside"><div class="low"><h1>Is your plan still alive?</h1><p>Plus: the door handle that lasted half a day, two scanwords, and a birthday surprise</p><button class="b" data-go="1">Open the newspaper</button></div></div>')
pg('','<h1>In this issue</h1><nav id="toc" aria-label="Contents"></nav>')

full('road','One week later: is your plan still alive?','<p class="lead">In issue 1, you made a small plan. How is it doing? Be honest. We won\'t tell anyone.</p>',M)
pg('','<h2>The day the plan met the weather</h2><p class="cap">Day one is easy. You write your plan in your best handwriting. Maybe you even use a ruler. On day two you still feel like a hero.</p><p>Then comes day four. It\'s dark, it\'s cold, and your bed is the best place in Kazakhstan. So you miss a day.</p><p>That isn\'t the problem. The problem is the little voice that comes next: "Well, it\'s '+g('ruined','completely spoiled')+' now. I\'ll try again next year."</p><p>Next year? Really? If you drop your phone, you don\'t throw it on the floor a second time because it has already fallen once.</p><p class="pull">You didn\'t fail. You missed a day.</p>',M)
pg('','<h2>The repair kit</h2><p>A broken plan is like a flat tyre. You don\'t need a new car.</p><ol><li><b>Don\'t go back to day one.</b> The good days still count.</li><li><b>Find the stone.</b> What stopped you? Too tired? Too busy? Too boring?</li><li><b>Make it smaller.</b> Ten pages were too many? Read two.</li><li><b>Say when.</b> "Soon" isn\'t a time. "Tonight, after dinner" is.</li></ol><div class="how"><h3>Say it out loud</h3><p class="hand">I missed … because …<br>Next time, I\'ll …</p></div><p class="tip"><b>Fell in love with a different plan?</b> That\'s fine too. Changing your plan isn\'t the same as '+g('giving up','stopping because something is too hard')+'.</p>',M)
pg('navy','<h2>The plan doctor</h2><p>How is your plan today? Tap one answer.</p><div class="opts" id="doc"><button data-v="well">Alive and well</button><button data-v="ill">A little ill</button><button data-v="lost">What plan?</button></div><p id="docF" class="lead" aria-live="polite"></p><h2>Talk about it</h2><ul><li>What is harder: to start, or to start again?</li><li>Who helps you when you want to stop?</li><li>Is it better to have one plan or five?</li></ul>',M)

pg('half',im('handle','A new metal handle on an old classroom door')+'<h1>The Door Handle That Lasted Half a Day</h1><p class="lead">We touch it every day. We only notice it when it\'s broken.</p><p>Somebody at our school ordered a new door handle for a classroom. It wasn\'t easy to get. They waited two or three weeks, and at last it was ready.</p>',O)
pg('','<p>"It didn\'t last a day, not even half a day," one member of our staff wrote.</p><p><b>Read that again. Weeks of waiting. Half a day.</b></p><p>The message wasn\'t only about one classroom, and it wasn\'t only about a door handle. It was about people. "We worked all summer without a holiday," it said. "It\'s very sad that for some people it meant nothing."</p><p>While we were resting, somebody was getting our school ready for us. The men who do the repairs feel hurt too. "We do the work, and nobody '+g('values','thinks that something is important')+' it," they say.</p>',O)
pg('','<p>Most of us don\'t want to break anything. It happens in small ways. We pull a handle too hard because we\'re late. We kick a door because our hands are full. We swing on a chair. We draw on a desk because the lesson is long.</p><p>So let\'s start small too. Turn the handle gently. Open the door with your hand, not your foot. Keep four chair legs on the floor. If something breaks, tell a teacher the same day, even if it was you.</p><p>And if you meet the person who fixed your classroom, say two words. They\'re free, and they last longer than half a day.</p><p class="hand">Thank you.</p>',O)

pg('half',im('earphone','A small black in-ear device on an open notebook')+'<p class="kick">A true story from a teacher. The name has been changed.</p><h1>They Weren\'t Headphones</h1><p>I had just started at a new school. My class was friendly, and in one lesson I saw how friendly.</p>',R)
pg('','<p>I asked Daniyar a question. He spoke with a '+g('stutter','when a person repeats sounds and it is hard to speak smoothly')+', so his answer took time. Nobody laughed. Nobody finished his sentence for him. They simply waited.</p><p>After the lesson, I asked him to stay. "Would you like to write your answers instead?"</p><p>"No, sir," he said. "Please keep asking me. It helps me a lot." So I learned to wait too.</p><p>In December, I visited his family. His mother told me they had been to many doctors.</p><p>"But there are good devices now, aren\'t there?" I asked. I still '+g('regret','feel sorry about something you did')+' that question.</p>',R)
pg('','<p>"We bought one," she said. "It helped. But at school, a teacher thought it was a pair of headphones and pulled it off him. He never used it again."</p><p>I felt as if somebody had poured cold water over me.</p><p>We have a saying in Kazakh: <i lang="kk">артық қылам деп, тыртық қылу</i>. You try to make something better, and you leave a '+g('scar','a mark that stays on the skin after a cut')+'.</p><p>That teacher didn\'t want to hurt anyone. They just didn\'t ask.</p><div class="box"><h3>Talk about it</h3><p>When did you judge somebody too quickly? What could the teacher have said instead?</p></div>',R)

pg('half',im('phone','An early smartphone and a bunch of keys on a stage')+'<h1>The Phone That Almost Didn\'t Work</h1><p class="lead">Twenty years ago this week, a man on a stage took a phone out of his pocket. Phones have never been the same.</p><p>The man was Steve Jobs, and the phone was the first iPhone.</p>',E)
pg('','<p class="cap">It was 9 January 2007. Jobs told the audience that Apple had three new products: an iPod, a phone, and something for the internet. Then came the surprise. It wasn\'t three things. It was one.</p><p>The funny part? It didn\'t start as a phone. Jobs first wanted a '+g('tablet','a flat computer with a screen that you touch')+', a glass screen you could type on. When he saw how well it worked, he put the tablet away and said: let\'s build a phone.</p><p>On the big day, the phone was far from ready. It lost calls. It '+g('froze','stopped working and didn&#39;t move')+'. It switched itself off. So the engineers found a "golden path", a list of steps in the right order. One wrong step, and it could stop in front of everybody.</p>',E)
pg('','<p>Jobs followed the path, and it worked.</p><p>The next day, he had a new problem. The plastic screen had '+g('scratches','thin lines that something sharp leaves')+', perhaps from his keys. "We need glass," he said. There were less than six months left. They did it.</p><p>So what made it so cool? It had one big screen and almost no buttons. You touched it, and it understood you.</p><p>But it wasn\'t perfect. The first iPhone had <b>no App Store</b>. That came a year later.</p><p class="pull">Great ideas don\'t start perfect. They start.</p><p><b>Talk about it:</b> What would you change about your phone?</p>',E)
src=lambda n,t,u:f'<li><b>{n}</b> <a href="{u}" target="_blank" rel="noopener">{t}</a></li>'
pg('src','<h2>Where did we find this?</h2><p>We weren\'t there in 2007, so we read about it. These are our '+g('sources','the places where information comes from')+':</p><ol>'+src('The big day:','Apple, press release, 2007','https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone.html')+src('The pocket:','TechCrunch, 2017','https://techcrunch.com/2017/01/09/celebrate-the-iphones-10th-birthday-by-watching-the-gleeful-original-announcement/')+src('The tablet:','Engadget, 2010','https://www.engadget.com/2010-06-01-steve-jobs-at-d-iphone-os-started-on-a-tablet.html')+src('The golden path:','MacRumors, 2013','https://www.macrumors.com/2013/10/04/former-apple-engineer-gives-behind-the-scenes-look-at-the-original-iphone-introduction/')+src('The glass:','Tom\'s Guide, 2019','https://www.tomsguide.com/news/how-steve-jobs-changed-the-original-iphone-from-plastic-to-glass')+src('The App Store:','Fox News','https://www.foxnews.com/lifestyle/this-day-history-june-29-2007-first-iphone-sale')+'</ol><div class="how"><h3>Now you</h3><p>Did you use a website or a book for your homework? Write <b>who, what and when</b>:</p><p class="hand">Engadget, "Steve Jobs: iPhone OS \'started on a tablet\'", 1 June 2010</p></div>',E)

pg('half',im('chairs','Two empty chairs and two cups of tea in a library')+'<h1>So, what do you think?</h1><p class="lead">A small question. It often gets a small answer: "I don\'t know."</p><p>You do know! Start with three words.</p><p class="tip"><b>The magic word is "because".</b> Give a reason, and people will remember your answer.</p>',K)
pg('snug','<h2>Say what you think</h2>'+q('I think … because …')+q('If you ask me, …','with friends')+q('In my opinion, …','good for an essay')+q('As far as I know, …','when you aren\'t 100% sure')+'<h2>Ask somebody else</h2>'+q('What do you think about …?')+q('How do you feel about …?')+q('Do you agree?')+'<h2>Show that you\'re listening</h2>'+q('Good point!')+q('I\'ve never thought about it that way.')+q('Really? Why do you think so?')+'',K)
pg('','<h2>Your move</h2><p id="spQ" class="lead"></p><div class="opts" id="spO"></div><p class="fb" id="spF" aria-live="polite"></p><button class="b" id="spN" hidden>Next</button>',K)

pg('half',im('guitar','A guitar, a football and a chessboard in the corner of a room')+'<h1>Is it OK to quit?</h1><p class="lead">The guitar has been in the corner since October. Every day it looks at you.</p><p>You started with big dreams. Now it\'s boring, or hard, or both. Do you keep going, or do you let it go? Two sides, one guitar.</p>',D)
pg('snug','<h2>Yes, let it go</h2><p><b>Your time is real.</b> An hour with something you hate is an hour without something you love. How will you find your thing if you never leave the wrong one?</p><h2>No, give it time</h2><p><b>Everything is hard in the middle.</b> The start is fun, and the end is great. The middle is just work. If you always leave there, you\'ll only ever know beginnings.</p><h2>And you?</h2><div class="opts" id="vote"><button data-v="yes">It\'s OK to quit</button><button data-v="no">Keep going</button><button data-v="mid">It depends</button></div><p id="voteF" class="fb y" aria-live="polite"></p>',D)

full('desk','The essay that only you can write','<p class="lead">A motivation letter says why you want the course. A personal essay shows who you are. Same person, different job. Don\'t tell your whole life. Choose ten minutes of it.</p>',U)
pg('snug','<h2>Take one small moment</h2><dl class="steps"><dt>The moment</dt><dd>Where are you? What can you see or hear?</dd><dt>The problem</dt><dd>What went wrong, or what surprised you?</dd><dt>The change</dt><dd>What do you do differently now?</dd></dl><h2>Too big or just right?</h2><ul class="fix"><li><s>My life and my dreams</s><b>The day I burned the family dinner</b></li><li><s>Sport taught me a lot.</s><b>I was the goalkeeper. We lost 9–0.</b></li></ul>'+up('<p>Tell a friend your moment in one minute. Which part did they ask about? <b>Start your essay there.</b></p>'),U)

pg('navy oly','<p class="kick">6, 7 and 8 January</p><h1>Good luck, Olympians!</h1><p class="lead">Students from our lyceum are taking part in the regional Olympiad.</p><p>It takes '+g('courage','when you are afraid but you do it anyway')+' to open the paper and see a question you\'ve never seen before. So breathe, read it twice, and show them what you can do. We\'re already proud of you.</p><div class="luck"><h3>Six ways to wish someone luck</h3><p>Good luck! &nbsp; Best of luck!<br>You\'ve got this! &nbsp; Fingers crossed!<br>Break a leg! <small>(nobody gets hurt)</small><br>Knock \'em dead! <small>(only to a friend)</small></p></div><p class="hint">Whatever the results, come back and tell us the hardest question. We\'ll share the news in the next issue.</p>',Y)

ev=priv.get('events')
rows=''.join(f'<tr><th>{d}</th><td>{e}</td><td>{r}</td></tr>' for d,e,r in ev) if ev else ''.join(f'<tr><th>{d}</th><td class="wait">coming soon</td><td class="wait">…</td></tr>' for d in 'Monday Tuesday Wednesday Thursday Friday Saturday'.split())
pg('','<h1>Next week at school</h1><p class="lead">11–16 January</p><p>One big thing starts this week, and another one is coming. Look, plan, get ready.</p><table class="wk"><thead><tr><th>When</th><th>What\'s on</th><th>Get ready</th></tr></thead><tbody>'+rows+'</tbody></table><p class="tip"><b>Word of the week: deadline.</b> The last day or time to finish something. "The deadline is Friday" means Friday, not Saturday morning.</p>',W)

scan=lambda k,t:pg('blue scan',f'<h2>{t}</h2><div class="sw" id="g{k}"></div><p class="clue">Tap any square and type.</p>',G)
scan('a','Scanword 1');scan('b','Scanword 2')
pg('snug','<h2>Four friends, four plans</h2><p>Four different plans. Who does what?</p><ol class="cl"><li>Syrym\'s plan isn\'t cooking or reading.</li><li>Aruzhan is afraid of the cooker, and she hasn\'t got a guitar.</li><li>When the runner comes home, Ermek and Aruzhan are still asleep.</li><li>Aigerim does her plan at home.</li><li>Ermek isn\'t interested in music.</li></ol><div id="lg"></div><div class="row"><button class="b" id="lgB">Check</button><button class="b alt" id="lgH">Hint</button></div><p class="fb" id="lgF" aria-live="polite"></p>',G)

# the answer to the mystery of issue 1 and a new mystery: both come from PRIVATE.json until the issue is out
my=priv.get('mystery') or []
for h in my: pg('snug',h,G)

bd=priv.get('birthdays') or [['Name apay','who …'],['Name agay','who …']]
orn='<svg class="orn" viewBox="0 0 130 12" aria-hidden="true"><path d="M0 6H50M80 6H130" stroke="currentColor"/><path d="M65 1l5 5-5 5-5-5z" fill="currentColor"/></svg>'
pet=''.join(f'<i class="pt" style="left:{(i*37%14) if i%2 else 84+i*29%14}%;width:{9+i*5%8}px;height:{7+i*4%6}px;background:{["#f4a6a0","#f7c6bd","#fbe3cf","#e98a86"][i%4]};--x:{i*17%30-15}px;--r:{200+i*97%400}deg;animation-duration:{9+i*3%8}s;animation-delay:-{i*2.3%9:.1f}s"></i>' for i in range(12))
pg('bday','<div class="card"><h1>Happy<br>Birthday!</h1><p class="say">We congratulate these people, who had birthdays this week:</p>'+orn+'<ul>'+''.join(f'<li>{n}<small>{t}</small></li>' for n,t in bd)+'</ul>'+orn+'<p class="wish">Good health, warm words and happy days to you all!</p></div>'+pet,B)
pg('full sky backp','<div class="low"><h1>Last page. Not the end.</h1><p class="lead">Missed a day this week? Start again tonight. See you in issue 3.</p><button class="b" data-go="0">Back to the front page</button><p class="hint">ParaQ Times, Bilim-Innovation Lyceum. The photographs are AI-generated images made with Canva. They don\'t show real people or our school.</p></div>','','night')
N=len(P);assert N==30+len(my) and N%2==0,N

secs={}
for i,(c,h,x,b) in enumerate(P):
    if x: secs.setdefault(x,[]).append(i)
T={}
for k,v in secs.items():
    w=len(re.sub(r'<[^>]+>',' ',' '.join(P[i][1] for i in v)).split());T[k]=f'{max(1,math.ceil(w/100))} min read';print(f'{k}: page {v[0]+1}, {w} words, {T[k]}')
T[K]='5 min, with speaking';T[G]='15 min play'
first={v[0]:T[k] for k,v in secs.items()}
clock='<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 5.5V10l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
def page(i,c,h,x,b):
    bare=i in(0,N-1) or 'bday' in c
    hd='' if bare else f'<div class="hd"><span>{x or "ParaQ Times"}</span><span class="time">{clock+first[i] if i in first else "ParaQ Times" if x else "Issue 2"}</span></div>'
    return f'<div class="page"><section class="in {c}" aria-label="Page {i+1}">{f"<div class=bg><div class=im-{b}></div></div>" if b else ""}{hd}<div class="c">{h}</div>{"" if bare else f"<div class=fo>{i+1}</div>"}</section></div>\n'
body=''.join(page(i,*p) for i,p in enumerate(P))
toc=[('road','Is your plan still alive?',M),('handle','The door handle',O),('earphone','They weren\'t headphones',R),('phone','The phone that almost didn\'t work',E),('chairs','So, what do you think?',K),('guitar','Is it OK to quit?',D),('desk','Your personal essay',U),('cover','Good luck, Olympians!',Y),('night','Next week at school',W),('guitar','Scanwords and a puzzle',G),('frame','Happy birthday!',B)]
toc=[[a,b,c,secs[c][0]+1,T[c]] for a,b,c in toc]
css=re.search(r"css='''(.*?)'''",one,flags=re.S)[1].replace('GRAIN',grain)+imgcss+'''
#toc button{grid-template-columns:40px minmax(0,1fr) auto;min-height:42px;padding:1px 0;gap:11px;line-height:1.12}#toc i{width:40px!important;height:35px!important}
.hero.im-cover{background-position:50% 24%!important}#vote button{padding-top:8px;padding-bottom:8px;min-height:42px}
.src ol{font-size:15.5px;line-height:1.35}.src li{margin-bottom:5px}.src a{color:inherit;text-decoration:underline;text-underline-offset:3px;text-decoration-color:var(--gold)}
.oly .kick{color:#f3d796}.oly h1{font-size:40px}.luck{background:rgba(255,255,255,.09);border:1px solid var(--gold);padding:12px 15px;margin:14px 0}.luck h3{color:#f3d796}.luck p{margin:0;line-height:1.6}
.wk{margin:12px 0}.wk .wait{opacity:.55;font-style:italic}.wk tbody th{width:98px}
.scan .c{padding:50px 0 20px}.scan h2{padding:0 15px;font-size:23px;margin-bottom:6px}.scan .clue{margin:8px 15px 0;font-size:14.5px;text-align:center}
.sw{--c:50px;--h:46px;display:grid;grid-template-columns:repeat(7,var(--c));grid-auto-rows:var(--h);justify-content:center;font-family:"Source Sans 3",system-ui,sans-serif}
.sw button{position:relative;padding:0;margin:0 0 -1px -1px;border:1px solid var(--navy);border-radius:0;background-color:#fff;color:var(--ink);cursor:pointer;overflow:hidden;font:700 calc(var(--c)*.5)/1 "Source Sans 3",system-ui,sans-serif;-webkit-tap-highlight-color:transparent}
.sw .h{background-color:#cfdcee;color:#04234b;display:flex;flex-direction:column}.sw .h span{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:600;line-height:1.02;letter-spacing:-.01em;padding:0 1px;width:100%}.sw .h span+span{border-top:1px solid #7f95b5}
.sw .h .on,.sw .h.pic.on{box-shadow:inset 0 0 0 calc(var(--c)*.06) #c8860d;background-color:#f7dc9a}
.sw .w{background-color:#fdf0c8}.sw .cur{background-color:#efc04d}.sw .bad{background-color:#f7dad3}.sw .ok{background-color:#d5ecd9}.sw .ok.cur{background-color:#a9d8b3}
.sw svg{position:absolute;width:calc(var(--c)*.2);height:calc(var(--c)*.2);fill:none;stroke:#b06f00;stroke-width:2.4;stroke-linejoin:round;stroke-linecap:round}
#play{position:fixed;left:0;top:0;width:100%;height:100%;z-index:50;background:#dce4f0;display:flex;flex-direction:column}#play[hidden]{display:none}
#play .bar{flex:none;display:grid;grid-template-columns:auto 1fr auto;gap:10px;align-items:center;min-height:60px;padding:7px 10px;background:var(--navy);color:#fff}#play .bar p{margin:0;font:600 17px/1.25 "Source Serif 4",Georgia,serif;text-align:center}#play .bar small{display:block;font:400 13.5px/1.3 "Source Sans 3",sans-serif;opacity:.85}
#play .bar button{min-height:44px;padding:0 13px;border:1px solid #e2bd70;border-radius:4px;background:none;color:#fff;font:600 15px "Source Sans 3",sans-serif;cursor:pointer}#play .bar .done{background:#e2bd70;color:#04234b}
#play .area{flex:1;min-height:0;overflow:auto;padding:10px 0 24px;overscroll-behavior:contain}
#play .kbd{flex:none;position:relative;height:54px;margin:0 12px 14px;border-radius:5px;background:var(--navy);color:#fff;display:flex;align-items:center;justify-content:center;font:600 18px "Source Sans 3",system-ui,sans-serif;overflow:hidden}
#play .kbd.up{height:1px;margin:0;opacity:0}#play .kbd input{position:absolute;inset:0;width:100%;height:100%;padding:0;border:0;opacity:.01;font-size:16px;text-align:center;cursor:pointer}@media(hover:hover) and (pointer:fine){#play .kbd{height:1px;margin:0;opacity:0}}
.cl li{margin-bottom:4px}.lgr{display:grid;grid-template-columns:62px repeat(4,1fr);gap:4px;align-items:center;margin-bottom:5px;font-size:15px}.lgr button{height:36px;padding:0;border:1px solid var(--navy);border-radius:3px;background:#fff;color:var(--ink);font:600 13.5px "Source Sans 3",system-ui,sans-serif;cursor:pointer}.lgr [aria-pressed=true]{background:var(--navy);color:#fff}#lg+.row{margin-top:8px}
.bday{background:#f3e6d0;color:#4a2a1c;text-align:center;line-height:1.4}.bday::before{content:"";position:absolute;inset:0;background:var(--fr) 50%/cover}.bday .c{padding:0;overflow:hidden}
.card{position:absolute;z-index:2;left:51px;top:48%;width:278px;transform:translateY(-50%)}
.card h1{position:relative;font:italic 800 40px/1.02 "Playfair Display",Georgia,serif;color:#8c1230;margin:0 0 9px;padding-left:36px}.card h1::before{content:"";position:absolute;z-index:-1;inset:-6px -14px -8px 34px;background:radial-gradient(closest-side,#efdcc0 70%,transparent)}
.say{margin:0 auto 7px;max-width:220px;font-size:14.5px;line-height:1.35}.orn{display:block;width:130px;margin:0 auto;color:#b98a34}
.card ul{list-style:none;margin:5px 0 6px;padding:0}.card li{font:700 20px/1.15 "Playfair Display",Georgia,serif;color:#04234b;padding:3px 0;margin:0}.card li small{display:block;font:italic 400 14px/1.2 "Source Serif 4",Georgia,serif;color:#7a4a1e}
.wish{margin:7px 0 0 -4px;width:196px;font-style:italic;font-size:15px;line-height:1.35}
.pt{position:absolute;top:-24px;border-radius:70% 0 70% 30%;opacity:.9;pointer-events:none;animation:fall linear infinite}@keyframes fall{to{transform:translate(var(--x),680px) rotate(var(--r))}}@media(prefers-reduced-motion:reduce){.pt{display:none}}
'''
css=css.replace('var(--fr)','url('+photo('birthday_frame')+')').replace(re.search(r'\.im-frame\{.*?\}\n',css)[0],'.im-frame{background:linear-gradient(135deg,#e98a86,#f3d796)}\n')
hint=dict(l.rstrip('\n').split('|') for l in open(S+'issue2/words.txt') if '|' in l)
PH={'BALL':('guitar','66% 74%','480%'),'DOOR':('handle','22% 48%','270%'),'GUITAR':('guitar','36% 45%','190%'),'PLANT':('cover','50% 27%','170%'),'CHAIR':('chairs','6% 80%','260%'),'CHESS':('guitar','86% 32%','420%')}
scans={}
for k in 'ab':
    d=json.load(open(S+f'issue2/scan_{k}.json'));px,py,pw,ph=d['pic'];d['photo']=next(PH[w[0]] for w in d['words'] if w[4:]==[px,py])
    # check: no empty square, every hint square has a hint, every run of letters is a word
    G={}
    for w in d['words']:
        for i,c in enumerate(w[0]):
            q=(w[1]+(0 if w[3] else i),w[2]+(i if w[3] else 0));assert G.setdefault(q,c)==c
    H={tuple(w[4:]) for w in d['words']}|{(px+a,py+b) for a in range(pw) for b in range(ph)}
    assert not H&set(G) and len(H)+len(G)==d['cols']*d['rows'];assert len({w[0] for w in d['words']})==len(d['words'])
    d['words']=[w+[hint[w[0]]] for w in d['words']];scans[k]=d;print('scanword',k,len(d['words']),'words, 0 empty squares')
assert not {w[0] for w in scans['a']['words']}&{w[0] for w in scans['b']['words']}
js='''
{
const $=i=>document.getElementById(i);
const pages='''+json.dumps(toc,ensure_ascii=False)+''';
let S={doc:'',vote:'',scan:{a:{},b:{}},lg:{}};
try{Object.assign(S,JSON.parse(localStorage.getItem('paraq2')||'{}'))}catch(e){}
const save=()=>{try{localStorage.setItem('paraq2',JSON.stringify(S))}catch(e){}};
$('toc').innerHTML=pages.map(p=>`<button data-go="${p[3]-1}"><i class="im-${p[0]}" aria-hidden="true"></i><span><b>${p[1]}</b><small>${p[2]}, <strong>${p[4]}</strong></small></span><em>${p[3]}</em></button>`).join('');
const fb=(id,ok,t)=>{const e=$(id);e.className='fb '+(ok?'y':'n');e.textContent=t};
const ask=(box,fbId,list,done)=>{box.innerHTML='';list.forEach(o=>{const b=document.createElement('button');b.textContent=o[0];b.onclick=()=>{b.className=o[1]?'right':'wrong';fb(fbId,o[1],o[2]);if(o[1])done?.()};box.append(b)})};
/* one tap, one answer */
const pick=(box,out,key,texts)=>{const show=()=>{box=$(key);box.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v==S[key]));$(out).textContent=texts[S[key]]||''};$(key).onclick=e=>{const v=e.target.dataset.v;if(v){S[key]=v;save();show()}};show()};
pick(0,'docF','doc',{well:'Excellent! Doctor\\'s orders: keep it small, and tell somebody about it today.',ill:'Nothing serious. Cut it in half and take it once a day, after dinner.',lost:'It happens! Choose one tiny thing and do it before you go to bed tonight.'});
pick(0,'voteF','vote',{yes:'Now the hard part: give the best reason to keep going.',no:'Now the hard part: give the best reason to stop.',mid:'Depends on what? Finish it: "Quit if …, but keep going if …"'});
/* speaking */
const sp=[['Your friend shows you a new haircut. You aren\\'t sure about it. He asks: "What do you think?"',[['It is bad.',0,'Honest, but it hurts. You can be honest and kind.'],['It\\'s different! I need a minute to get used to it.',1,'Honest and kind. That isn\\'t easy.'],['In my opinion, hair is important.',0,'That\\'s from an essay. He asked about his hair!']]],
['You\\'re almost sure that the library closes at five. Somebody asks you.',[['As far as I know, it closes at five.',1,'Perfect. You help, and you show that you aren\\'t 100% sure.'],['If you ask me, it closes at five.',0,'This one is for opinions. Closing time is a fact.'],['Good point!',0,'It was a question, not a point.']]],
['Everybody has given an opinion except one quiet classmate.',[['You never say anything.',0,'Now they will say even less.'],['Do you agree? Yes or no? Quickly!',0,'Too much pressure. Leave them some space.'],['How do you feel about it? I\\'d like to hear your idea.',1,'An open question and a warm voice. That works.']]],
['A classmate says something new, and you like it.',[['I\\'ve never thought about it that way.',1,'One of the nicest things you can say to someone.'],['As far as I know, yes.',0,'This is for facts that you aren\\'t sure about.'],['Really? No.',0,'That closes the door.']]]];
let si=0;const showSp=()=>{$('spQ').textContent=sp[si][0];$('spF').textContent='';$('spN').hidden=true;ask($('spO'),'spF',sp[si][1],()=>{$('spN').hidden=false;$('spN').textContent=si<3?'Next':'Start again'})};
$('spN').onclick=()=>{si=(si+1)%4;showSp()};showSp();
/* scanwords: hints are inside the squares; a tap opens a big view and the device's own keyboard */
const scans='''+json.dumps(scans,ensure_ascii=False)+''';
const play=$('play'),pin=play.querySelector('input'),parea=play.querySelector('.area'),pclue=play.querySelector('.bar p'),cx=document.createElement('canvas').getContext('2d');let P=null;
const fitText=(t,w,h)=>{for(let f=/[a-z]/i.test(t)?15:Math.min(26,h*.62);f>6;f-=.25){cx.font='600 '+f+'px "Source Sans 3",sans-serif';let n=1,x=0,ok=true;for(const q of t.split(' ')){const m=cx.measureText(q+' ').width,b=cx.measureText(q).width;if(b>w){ok=false;break}if(x+b>w){n++;x=0}x+=m}if(ok&&n*f*1.06<=h)return f}return 6};
const arrow={r:['M1 1l7 4-7 4z','left:1px;top:42%'],d:['M1 1h8L5 8z','left:42%;top:1px'],ur:['M2 0v6h6M6 3l3 3-3 3','left:2px;top:1px'],dr:['M2 10V4h6M6 1l3 3-3 3','left:2px;bottom:1px'],ld:['M0 2h6v6M3 6l3 3 3-3','left:1px;top:2px'],rd:['M10 2H4v6M1 6l3 3 3-3','right:1px;top:2px']};
const games=Object.fromEntries(Object.entries(scans).map(([k,d])=>{const st=S.scan[k]||(S.scan[k]={}),cell={},hints={},views=[];const g={d,wi:0,pos:0,st};
const at=(w,i)=>(w[1]+(w[3]?0:i))+','+(w[2]+(w[3]?i:0)),good=w=>[...w[0]].every((c,i)=>st[at(w,i)]==c),full=w=>[...w[0]].every((c,i)=>st[at(w,i)]),locked=p=>cell[p].some(q=>good(d.words[q[0]]));
d.words.forEach((w,n)=>{(hints[w[4]+','+w[5]]??=[]).push(n);for(let i=0;i<w[0].length;i++)(cell[at(w,i)]??=[]).push([n,i])});Object.values(hints).forEach(h=>h.sort((a,b)=>d.words[a][3]-d.words[b][3]));
const [px,py,pw,ph]=d.pic;
const build=box=>{const v={c:{},h:{}};for(let y=0;y<d.rows;y++)for(let x=0;x<d.cols;x++){const p=x+','+y,inPic=x>=px&&x<px+pw&&y>=py&&y<py+ph;if(inPic&&(x!=px||y!=py))continue;const b=document.createElement('button');b.type='button';b.tabIndex=-1;b.dataset.p=p;b.style.gridArea=`${y+1}/${x+1}/span ${inPic?ph:1}/span ${inPic?pw:1}`;
if(cell[p]){b.innerHTML='<b></b>'+cell[p].filter(q=>!q[1]).map(q=>{const w=d.words[q[0]],hp=w[4]==px&&w[5]==py,l=hp?(x>=px+pw?'l':y>=py+ph?'u':y<py?'b':'e'):w[4]<x?'l':w[5]<y?'u':w[5]>y?'b':'e',a=arrow[w[3]?(l=='u'?'d':l=='l'?'ld':'rd'):(l=='l'?'r':l=='u'?'ur':'dr')];return `<svg viewBox="0 0 10 10" style="${a[1]}"><path d="${a[0]}"/></svg>`}).join('');v.c[p]=b}
else{b.className='h';b.dataset.h=1;if(inPic){b.classList.add('pic','im-'+d.photo[0]);b.style.backgroundPosition=d.photo[1];b.style.backgroundSize=d.photo[2];b.setAttribute('aria-label','Hint: a photo')}else hints[p].forEach(n=>{const t=d.words[n][6],e=document.createElement('span');e.textContent=t;e.style.fontSize=`calc(var(--c)*${(fitText(t,46,(hints[p].length>1?21.5:43))/50).toFixed(3)})`;b.append(e)});v.h[p]=b}
box.append(b)}views.push(v)};
g.done=()=>d.words.filter(good).length;
g.draw=()=>{const w=d.words[g.wi],on=P==g;views.forEach((v,vi)=>{Object.entries(v.c).forEach(([p,b])=>{b.className=locked(p)?'ok':cell[p].some(q=>full(d.words[q[0]]))?'bad':'';b.firstChild.textContent=st[p]||'';b.setAttribute('aria-label',st[p]||'empty square')});
Object.entries(v.h).forEach(([p,b])=>{const n=(hints[p]||[]).indexOf(g.wi);if(b.classList.contains('pic'))b.classList.toggle('on',on&&n>=0);else[...b.children].forEach((e,i)=>e.classList.toggle('on',on&&i==n))});
if(on&&vi){[...w[0]].forEach((_,i)=>v.c[at(w,i)].classList.add('w'));v.c[at(w,g.pos)].classList.add('cur')}});
if(on){const all=g.done()==d.words.length;pclue.innerHTML='';const s=document.createElement('small');if(all){pclue.textContent='All '+d.words.length+' words! You did it. 🎉'}else{pclue.textContent=w[4]==px&&w[5]==py?'Look at the photo':w[6];s.textContent=(w[3]?'down ↓':'across →')+', '+w[0].length+' letters. '+g.done()+' of '+d.words.length+' done'}pclue.append(s)}save()};
g.tap=(p,half)=>{if(cell[p]){const c=cell[p],i=c.findIndex(q=>q[0]==g.wi&&q[1]==g.pos),n=P==g&&i>=0?c[(i+1)%c.length]:c.find(q=>q[0]==g.wi)||c[0];g.wi=n[0];g.pos=n[1]}else{const h=hints[p];g.wi=h.length>1&&half?h[1]:h[0];g.pos=0}};
g.next=()=>{const j=d.words.findIndex(q=>!good(q));if(j<0)return;let t=g.wi;do t=(t+1)%d.words.length;while(good(d.words[t]));g.wi=t;g.pos=0};
g.type=c=>{const w=d.words[g.wi],p=at(w,g.pos);if(!locked(p))st[p]=c;if(good(w))g.next();else if(g.pos<w[0].length-1)g.pos++;g.draw();g.see()};
g.back=()=>{const w=d.words[g.wi];let p=at(w,g.pos);if(st[p]&&!locked(p))delete st[p];else if(g.pos){g.pos--;p=at(w,g.pos);if(!locked(p))delete st[p]}g.draw();g.see()};
g.move=(dx,dy)=>{const w=d.words[g.wi];let[x,y]=at(w,g.pos).split(',').map(Number);do{x+=dx;y+=dy}while(x>=0&&y>=0&&x<d.cols&&y<d.rows&&!cell[x+','+y]);const c=cell[x+','+y];if(c){const n=c.find(q=>d.words[q[0]][3]==(dy?1:0))||c[0];g.wi=n[0];g.pos=n[1];g.draw();g.see()}};
g.help=()=>{const w=d.words[g.wi],p=at(w,g.pos);if(good(w))return;st[p]='';g.type(w[0][g.pos])};
g.see=()=>{const w=d.words[g.wi],v=views[1],r=parea.getBoundingClientRect(),b=[v.c[at(w,0)],v.c[at(w,g.pos)],v.c[at(w,w[0].length-1)],v.h[w[4]+','+w[5]]].map(e=>e.getBoundingClientRect()),cu=b[1],t=Math.min(...b.map(q=>q.top)),m=Math.max(...b.map(q=>q.bottom));let go=0;if(t<r.top+4)go=t-r.top-8;else if(m>r.bottom-4)go=Math.min(m-r.bottom+8,t-r.top-8);if(cu.bottom+go*-1>r.bottom)go=cu.bottom-r.bottom+8;if(go)parea.scrollTop+=go};
g.build=build;g.box=document.createElement('div');g.box.className='sw';document.fonts.ready.then(()=>{build($('g'+k));build(g.box);g.draw()});return[k,g]}));
/* the Keyboard button is the typing field itself, so a tap on it always opens the device's keyboard; it hides while the keyboard is open */
const kbd=play.querySelector('.kbd');let tallest=0;const keys=()=>{const same=pin.isConnected&&document.activeElement==pin;if(same&&!kbd.classList.contains('up')&&matchMedia('(pointer:coarse)').matches)pin.blur();pin.focus({preventScroll:true})};
const vv=window.visualViewport,sizePlay=()=>{if(!P)return;const h=vv?vv.height:innerHeight;tallest=Math.max(tallest,h);kbd.classList.toggle('up',h<tallest-120);play.style.top=(vv?vv.offsetTop:0)+'px';play.style.height=h+'px';const c=Math.min(58,Math.floor((innerWidth-10)/7));P.box.style.setProperty('--c',c+'px');P.box.style.setProperty('--h',Math.round(c*.92)+'px');P.see()};
const halfOf=(e,b)=>{const r=b.getBoundingClientRect();return e.clientY>r.top+r.height/2};
const reset=()=>{pin.value='  ';try{pin.setSelectionRange(2,2)}catch(e){}};
Object.entries(games).forEach(([k,g])=>{$('g'+k).onclick=e=>{const b=e.target.closest('button');if(!b)return;g.tap(b.dataset.p,halfOf(e,b));P=g;parea.replaceChildren(g.box);play.hidden=false;tallest=Math.max(innerHeight,vv?vv.height:0);reset();keys();sizePlay();g.draw();g.see()};
g.box.onclick=e=>{const b=e.target.closest('button');keys();if(!b)return;g.tap(b.dataset.p,halfOf(e,b));g.draw();g.see()};g.box.addEventListener('mousedown',e=>e.preventDefault())});
const shut=()=>{const g=P;P=null;play.hidden=true;pin.blur();if(g)g.draw();setTimeout(()=>dispatchEvent(new Event('resize')),350)};
play.querySelector('.done').onclick=shut;play.querySelector('.help').onclick=()=>{keys();P?.help()};
pin.addEventListener('input',e=>{if(!P)return;const v=pin.value,x=v.trim();if(v.length<2&&!x)P.back();else if(x){const c=x[x.length-1].toUpperCase();if(/[A-Z]/.test(c))P.type(c);else if(/\\p{L}/u.test(c)){pclue.textContent='Please change your keyboard to English (ABC).'}}reset()});
pin.addEventListener('keydown',e=>{if(!P)return;const m={ArrowRight:[1,0],ArrowLeft:[-1,0],ArrowDown:[0,1],ArrowUp:[0,-1]}[e.key];if(m){e.preventDefault();e.stopPropagation();P.move(...m)}else if(e.key=='Escape')shut();else if(e.key=='Enter'||e.key=='Tab'){e.preventDefault();P.next();P.draw();P.see()}});
if(vv){vv.addEventListener('resize',sizePlay);vv.addEventListener('scroll',sizePlay)}addEventListener('resize',sizePlay);
/* logic puzzle: one solution only */
const who={Aruzhan:'reading',Ermek:'cooking',Aigerim:'guitar',Syrym:'running'},plans=['running','reading','cooking','guitar'];
const drawLg=()=>{$('lg').innerHTML=Object.keys(who).map(n=>`<div class="lgr"><b>${n}</b>${plans.map(p=>`<button data-n="${n}" data-p="${p}" aria-pressed="${S.lg[n]==p}">${p}</button>`).join('')}</div>`).join('')};
$('lg').onclick=e=>{const d=e.target.dataset;if(!d.p)return;Object.keys(S.lg).forEach(n=>{if(S.lg[n]==d.p)delete S.lg[n]});S.lg[d.n]=d.p;save();drawLg();$('lgF').textContent=''};
$('lgB').onclick=()=>{const n=Object.keys(S.lg).length,ok=Object.keys(who).filter(k=>S.lg[k]==who[k]).length;fb('lgF',ok==4,n<4?'Choose a plan for everybody first.':ok==4?'Exactly! You\\'d make a good detective.':ok+' of 4 correct. Read the clues again.')};
const hs=['Clue 3 says that two people are not the runner. Now look at clue 2.','So Aruzhan can only be reading. Who can cook? Check clues 1 and 5.','Ermek cooks. Now clue 4 tells you about Aigerim.'];let hi=0;$('lgH').onclick=()=>{$('lgF').className='fb';$('lgF').textContent='Hint '+(hi+1)+': '+hs[hi];hi=(hi+1)%3};drawLg();
'''+eng[eng.index('/* the book:'):]
def r(a,b):
    global js
    assert js.count(a)==1,(a,js.count(a));js=js.replace(a,b)
r("d.hidden=false}else","d.hidden=false;const low=w.getBoundingClientRect().bottom>innerHeight*.6;d.style.top=low?'14px':'auto';d.style.bottom=low?'auto':'68px'}else")
r("i==0?'Cover'","i==0?'Front page'")
head=one[one.index("html=f'''")+9:one.index("<style>{css}")]
head=re.sub(r'<meta name="claude:search".*?>\n','<meta name="claude:search" content="ParaQ Times is the page-turning English newspaper of Bilim-Innovation Lyceum. Issue 2, Start again: a story about plans, caring for the school, a true teacher story, how the iPhone started (with sources), opinion phrases, a debate, the personal essay, scanwords and a logic puzzle.">\n',head)
head=head.replace('Issue 1: Who am I?','Issue 2: Start again').replace('Playfair+Display:ital,wght@0,700;0,800;1,700&','Playfair+Display:ital,wght@0,700;0,800;1,700;1,800&')
foot=one[one.index('<body>\n<svg'):one.index("</body></html>'''")]
foot=foot.replace('<body>','<body>\n<div id="play" role="dialog" aria-label="Scanword" hidden><div class="bar"><button class="done" type="button">Done</button><p aria-live="polite"></p><button class="help" type="button">Help</button></div><div class="area"></div><div class="kbd"><span aria-hidden="true">⌨️ Keyboard</span><input type="text" inputmode="text" autocomplete="off" autocorrect="off" autocapitalize="characters" spellcheck="false" enterkeyhint="next" aria-label="Type a letter"></div></div>',1)
html=head+'<style>'+css+'</style>\n</head>\n'+foot.replace('{body}',body).replace('{lib}',lib).replace('{js}',js)+'</body></html>'
assert 'Issue 1' not in html
# the address of this issue; the Telegram preview needs its own link and cover. SITE=main builds it for the main address
if os.environ.get('SITE')!='main':
    b='https://waiz21450.github.io/paraqtimes/';assert html.count('content="'+b)==2;html=html.replace('content="'+b,'content="'+b+'issue-2/')
open(sys.argv[1],'w').write(html);print(len(html)//1024,'KB')
