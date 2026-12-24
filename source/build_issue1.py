import re,json,base64,io,os
from PIL import Image
import numpy as np
S=os.path.dirname(os.path.abspath(__file__))+'/'
lib=open(S+'pageflip.html').read()
js=open(S+'engine.js').read()
def r(a,b,n=1):
    global js
    assert js.count(a)==n,(a[:70],js.count(a)); js=js.replace(a,b)
b64=lambda b,m:f'data:image/{m};base64,'+base64.b64encode(b).decode()
names=['cover','phone','friends','mic','coins','helmet','letter','cake','night','back','plan','snowman']
def photo(n):
    p=S+f'img/{n}.jpg'
    im=Image.open(p).convert('RGB');w=820
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    f=io.BytesIO();im.save(f,'JPEG',quality=68,optimize=True,progressive=True);return b64(f.getvalue(),'jpeg')
imgcss=''.join(f'.im-{n}{{background-image:url({photo(n)})}}\n' for n in names)
rng=np.random.default_rng(3);nz=rng.normal(0,1,(120,120));g=np.zeros((120,120,4),'uint8');g[...,0]=90;g[...,1]=70;g[...,2]=30;g[...,3]=np.clip(np.abs(nz)*5,0,16)
f=io.BytesIO();Image.fromarray(g,'RGBA').save(f,'PNG');grain=b64(f.getvalue(),'png')
logo=b64(open(S+'img/logo_s.png','rb').read(),'png')
g=lambda w,d:f'<button class="g" data-d="{d}">{w}</button>'
up=lambda t:f'<div class="box"><h3>Level up</h3>{t}</div>'
im=lambda n,cap='',c='':f'<figure class="{c}"><div class="ph im-{n}" role="img" aria-label="{cap or n}"></div>'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
P=[]
def pg(cls,html,sec='',bg=''):P.append((cls,html,sec,bg))
def full(img,title,text,sec,cls=''):pg('full '+cls,f'<div class="low"><h1>{title}</h1>{text}</div>',sec,img)
pg('cover',f'<img class="logo" src="{logo}" alt="ParaQ Times, Bilim-Innovation Lyceum. Read, learn, discover."><div class="strip"><span>Issue 1</span><span>Who am I?</span><span>In English</span></div><div class="hero im-cover" role="img" aria-label="A switched-off phone and a cup of tea by a window, with snowy mountains at sunrise"><div class="low"><h1>Who are you when your phone is off?</h1><p>Plus: a New Year plan that works, the letter that opens doors, and one missing cake</p><button class="b" data-go="1">Open the newspaper</button></div></div>')
pg('','<h1>In this issue</h1><nav id="toc" aria-label="Contents"></nav>')
pg('',f'<h1>Turn the page</h1><p class="cap">In Kazakh, <i lang="kk">парақ</i> means a page. We liked that. A page is a small thing, but when you turn it, something new can happen.</p><p>So here is our first one. We wrote it for people who are learning English and have better things to do than read boring texts. That\'s you, right?</p><p>The question of this issue is short: <b>who am I?</b> No, we don\'t know the answer either. But we found some good places to look.</p><p class="hand">See you on the next page,<br>the ParaQ Times team</p><div class="how"><h3>How it works</h3><p>Swipe to turn the page. Tap a {g("marked word","a word like this one, with an explanation")} to see what it means. Lost? Tap <b>Contents</b>.</p></div>')
pg('half',im('plan','','bleed')+'<h1>Make a plan you\'ll really keep</h1><p class="lead">It\'s January. You want to read more, sleep more and learn English. All of it. By Monday.</p><p>Good luck! Big plans are easy to write and easy to forget. Small ones look boring, but they work.</p>','New Year')
pg('','<h2>Four small steps</h2><ol><li><b>Choose one thing.</b> Not seven. One.</li><li><b>Make it tiny.</b> "I\'ll learn English" is a dream. "I\'ll learn three words after dinner" is a plan.</li><li><b>Put it next to a '+g('habit','something you do again and again')+' you already have.</b> Brush your teeth, then read one page.</li><li><b>Missed a day?</b> Start again tomorrow. One bad day isn\'t the end of a good plan.</li></ol><div class="how"><h3>Say your plan out loud</h3><p class="hand">After breakfast, I will…<br>Before bed, I will…</p></div><p class="tip"><b>Tell one friend.</b> In issue 2, we\'ll ask you how it\'s going.</p>','New Year')
full('phone','Who are you when your phone is off?','<p class="lead">It\'s 9 a.m. Your phone just died, and the '+g('charger','a thing that gives your phone power')+' is at home. No messages. No music. Nothing. So… now what?</p>','Cover story')
pg('','<h2>Twenty photos, one post</h2><p class="cap">Be honest. How many photos did you take before you posted the last one? Five? Twenty? We pick the best one and hide the rest. Nobody sees the bad hair, the bad mark or the bad day.</p><p>Is that lying? Not really. You also dress up for a party. You talk one way to your friends and another way to your grandmother. We all have more than one '+g('side','a part of your character that people can see')+'.</p><p>But sometimes it goes too far. You\'re standing in a beautiful place, and you only see it through a screen. You love your picture… until it gets three likes. Then you hate it. It\'s the same picture!</p><p class="pull">We don\'t post our lives. We edit them.</p>','Cover story')
pg('navy','<h2>Look at the black screen</h2><p>Switch your phone off and look at it. There\'s somebody there. No '+g('filter','a tool that changes how a photo looks')+', no followers, maybe a bit tired.</p><p>What makes this person laugh? What do they think about on the bus home? What would they do on a free Saturday if nobody could ever see it?</p><p>Those are hard questions, much harder than "Which photo is better?" They\'re also a lot more fun.</p><p>And no, you don\'t have to throw your phone away. It helps you learn, make things and talk to people you love. Just give it a rest sometimes.</p><p class="pull">You need a little '+g('silence','when there is no noise')+' to hear your own voice.</p>','Cover story')
pg('snug','<h2>Dare you: one hour offline</h2><ol><li>Tell your family first, so nobody worries.</li><li>Switch the phone off. Put it in another room. Yes, another room.</li><li>Do something with your hands: cook, draw, fix, play.</li><li>Then finish these: <span class="hand">I missed… I didn\'t miss… I noticed…</span></li></ol><h2>Talk about it</h2><ul><li>Is the online you the real you?</li><li>Who knows a side of you that nobody sees online?</li><li>You get one extra free hour every day. What do you do with it?</li></ul>'+up('<p>Look at the big sentence on page 7 again. Do you agree? Tell a friend why.</p>'),'Cover story')
full('friends','How to say no and keep your friend','<p class="lead">Your friend asks for something. Your head says "no way". Your mouth says "yeah, sure". Sound familiar?</p>','Real talk','sky')
pg('','<h2>The yes you don\'t mean</h2><p class="cap">We say yes because we\'re scared. They\'ll be angry! They\'ll find somebody else! But a yes you don\'t mean slowly turns into '+g('resentment','quiet anger that stays for a long time')+', and that hurts a friendship much more than one honest no.</p><h3>No to the plan, not to the person</h3><p class="q">I can\'t tonight, but I\'d love to see you on Saturday.</p><h3>One short, true reason</h3><p class="q">I need to sleep. I\'ve got a test tomorrow.</p><h3>Buy some time</h3><p class="q">Let me think about it. I\'ll tell you after lunch.</p><h3>Help in a different way</h3><p class="q">I won\'t give you my homework, but I can explain number one.</p>','Real talk')
pg('','<h2>What would you say?</h2><p id="talkQ" class="lead"></p><div class="opts" id="talkO"></div><p class="fb" id="talkF" aria-live="polite"></p><button class="b" id="talkN" hidden>Next situation</button>','Real talk')
pg('','<h2>When no isn\'t enough</h2><p>If a friend is upset for a day, that\'s OK. Give them time. But if somebody '+g('threatens','says they will hurt you or do something bad')+' you, or pushes you to do something dangerous, that\'s different, and it\'s not your job to fix it alone. Talk to an adult you trust: a parent, a teacher or the school psychologist.</p><h2>Talk about it</h2><ul><li>Who is it harder to say no to: a friend, a parent or a stranger?</li><li>Has a "no" ever made a friendship stronger?</li></ul>'+up('<p>Your friend writes: <b>"Can you tell the teacher I was with you yesterday?"</b> You weren\'t together. Answer in two sentences, kind and clear.</p>'),'Real talk')
full('mic','Say it out loud','<p class="lead">Your mouth is dry. Everybody is looking at you. And the only English word you remember is "hello".</p><p>Relax. Good speakers aren\'t magic. They just keep a few phrases ready. Here are ours. Take them!</p>','Speak up')
pg('','<h2>Start a conversation</h2><h3>With somebody new</h3><p class="q">Hi, I don\'t think we\'ve met. I\'m …</p><p class="q">Is anybody sitting here?</p><h3>With a classmate</h3><p class="q">So, how did the test go?</p><p class="q">Have you seen … yet?</p><h3>Keep it going</h3><p class="q">No way! What happened next?</p><p class="q">What about you?</p><h3>Leave politely</h3><p class="q">Sorry, I have to run. Talk to you later!</p><p class="tip"><b>One small trick.</b> "Did you like the film?" gets you a yes. "What did you like about it?" gets you a conversation.</p>','Speak up')
pg('','<h2>Start a speech</h2><p>"Hello, my topic is sleep." And… everybody is asleep. Try one of these.</p><h3>Ask something</h3><p class="q">Who here slept less than six hours last night? Hands up!</p><h3>Tell a tiny story</h3><p class="q">Last Monday I put salt in my tea. Let me tell you why.</p><h3>Then say where you\'re going</h3><p class="q">Today I\'d like to talk about …</p><p class="q">I\'ll start with … and then move on to …</p><h3>Finish strongly</h3><p class="q">If you remember only one thing, remember this: …</p>','Speak up')
pg('','<h2>Add something</h2><p class="q">And another thing: …</p><p class="q">On top of that, …</p><p class="q">What\'s more, … <small>good for a speech</small></p><p class="q">In addition, … <small>good for an essay</small></p><h2>Disagree, but nicely</h2><p class="q">Hmm, I\'m not so sure about that.</p><p class="q">I see your point, but …</p><p class="q">That\'s true. On the other hand, …</p><p class="q">I\'m afraid I disagree. <small>formal</small></p><p class="tip"><b>Say the good part first.</b> "I see your point" costs nothing, and people start to listen to you.</p>','Speak up')
pg('','<h2>Quick! What do you say?</h2><p id="spQ" class="lead"></p><div class="opts" id="spO"></div><p class="fb" id="spF" aria-live="polite"></p><button class="b" id="spN" hidden>Next</button>','Speak up')
pg('navy','<h2>The 60-second challenge</h2><p>Work in pairs. One person speaks for a minute, the other one counts. Use at least <b>three phrases</b> from the last pages.</p><p id="topic" class="topic" aria-live="polite">Tap the button to get a topic.</p><div class="row"><button class="b gold" id="topicB">Give me a topic</button><button class="b gold" id="timeB">Start the clock</button></div><div id="clock" class="clock" role="timer">60</div><p class="hint">Stuck? Say "Let me think…" or "How can I put this?" They give you time, and they\'re real English.</p>','Speak up')
pg('half',im('coins','','bleed')+'<h1>Should you get money for good marks?</h1><p class="lead">You got a 10. Your mum is happy. Should your pocket be happy too?</p><p>Children say yes very fast. Parents are not so sure. Read both sides, then choose yours.</p>','The debate')
pg('','<p class="kick">One side says</p><h1>Yes, study is our job</h1><p><b>Work should be paid.</b> Adults go to work and get money. We go to school and get homework.</p><p><b>It helps you start.</b> Some days maths is boring. A small '+g('reward','something nice you get for good work')+' can get you to the desk.</p><p><b>You learn about money.</b> You can save it, spend it or lose it. Better to make mistakes with small money now.</p><p class="pull">"Nobody works all year for a sticker."</p>','The debate')
pg('','<p class="kick">The other side says</p><h1>No, you study for you</h1><p><b>What happens when the money stops?</b> Maybe the reading stops too.</p><p><b>It isn\'t always fair.</b> One child gets a 10 in ten minutes. Another works all evening for a 7. Who worked harder?</p><p><b>Not every family can pay.</b> And some of the best things are free: a hug, a walk, a "well done!"</p><p class="pull">"The mark is for the teacher. The knowledge is for you."</p>','The debate')
pg('','<h2>So, where are you?</h2><div class="opts" id="vote"><button data-v="yes">Yes, pay us!</button><button data-v="no">No, keep the money</button><button data-v="mid">Something in the middle</button></div><p id="voteF" aria-live="polite" class="lead"></p>'+up('<p>Ask a parent or grandparent: <b>"What did you get for a good mark when you were at school?"</b> Then tell the story in English.</p><p>Phrases for a polite fight are on page 17.</p>'),'The debate')
full('helmet','Wonder: the book or the film?','<p class="lead">August Pullman is ten. He loves science and Star Wars. He has never been to a real school, and he starts tomorrow.</p>','Culture, no spoilers')
tb='<table><thead><tr><th></th><th>The book</th><th>The film</th></tr></thead><tbody><tr><th>By</th><td>R. J. Palacio, 2012</td><td>Stephen Chbosky, 2017</td></tr><tr><th>Who talks</th><td>Six different characters</td><td>Mostly Auggie, plus a few others</td></tr><tr><th>Best part</th><td>You hear their secret thoughts</td><td>You see Auggie\'s imagination</td></tr><tr><th>English</th><td>Short chapters, everyday words</td><td>Try English subtitles</td></tr></tbody></table>'
pg('','<h2>The boy in the helmet</h2><p class="cap">Auggie was born with a face that looks very different. People '+g('stare','look at someone for a long time')+' at him in the street, so sometimes he hides in an astronaut helmet. But you can\'t wear a helmet in a maths lesson. Will the others see Auggie, or only his face?</p>'+tb,'Culture')
pg('navy','<h2>Our verdict? Book first.</h2><p>Here\'s why. In one chapter you decide that somebody is mean. Then that person tells the same story, and suddenly you feel terrible, because you were wrong about them. The film is warm and the actors are great, but the book does this '+g('trick','a clever way to do something')+' again and again.</p><blockquote>"When given the choice between being right or being kind, choose kind."</blockquote><p class="hint">From Wonder by R. J. Palacio. In the story, a teacher shares these words with his class. They come from the writer Wayne Dyer.</p>','Culture')
pg('','<h2>Talk about it</h2><ul><li>Can you be right <b>and</b> kind at the same time? When did you do it?</li><li>Auggie has a helmet. What do other people hide behind?</li><li>Think of a story from your life. How would your brother, sister or best friend tell it?</li></ul>'+up('<p>Take any story that is a book <b>and</b> a film. Finish the sentence:</p><p class="hand">The book is better at …, but the film is better at …</p>')+'<p class="tip"><b>Seen something good?</b> Tell your English teacher what we should write about in the next issue.</p>','Culture')
full('letter','The letter that opens doors','<p class="lead">You\'ve found a course you really want. So have hundreds of other people. A motivation letter is your chance to say: here\'s why it should be me.</p>','Next stop: university')
pg('','<h2>Four small paragraphs</h2><p>That\'s all it is. Nobody is asking you to write a novel.</p><dl class="steps"><dt>Hook</dt><dd>One real moment. When did this subject become <i>yours</i>?</dd><dt>Proof</dt><dd>What have you done about it? A project, a club, a book, a mistake.</dd><dt>Match</dt><dd>Why this course and this university? Find one detail on their website.</dd><dt>Goodbye</dt><dd>What will you bring? One warm sentence, then stop.</dd></dl><p class="tip"><b>How long?</b> Often one page, but check the rules on the university\'s official website.</p>','Next stop: university')
pg('paper','<p class="kick">An example we made up</p><div class="let"><p>Dear Admissions Team,</p><p><mark>When I was fourteen, the river near my grandparents\' village turned brown for a week.</mark> Nobody could tell us why. I took some water home in an old jam jar. <span class="note">a real moment!</span></p><p>I have tested that river every spring since then. <mark>Last year I showed my results at a school fair,</mark> and now two younger students help me. <span class="note">proof, not "I am hardworking"</span></p><p>On your course, <mark>students work outdoors from the first year.</mark> I know how to collect samples. Now I want to understand them. <span class="note">why THIS course</span></p><p>I would bring you my questions, my patience and probably a few jam jars.</p><p>Yours faithfully,<br>a future student</p></div>','Next stop: university')
pg('','<h2>You\'re the one who chooses</h2><p>It\'s late. You still have 200 letters to read, and your tea is cold. Which first sentence wakes you up?</p><div class="opts" id="adm"></div><p class="fb" id="admF" aria-live="polite"></p>','Next stop: university')
pg('','<h2>Say it better</h2><ul class="fix"><li><s>I am very hardworking.</s><b>I repaired the same robot eleven times.</b></li><li><s>I love biology.</s><b>I keep three notebooks about birds.</b></li><li><s>Your university is the best.</s><b>I want to join your first-year river project.</b></li><li><s>I want to be successful.</s><b>I want to design safer bridges.</b></li></ul><h2>And what about AI?</h2><p>Use it like a '+g('coach','a person who helps you practise and improve')+': "Which part isn\'t clear?" is a great question. "Write my letter" isn\'t. It has never met you, and universities may have rules about it. Read them first.</p>','Next stop: university')
pg('','<h2>Your turn: the first lines</h2><p>One moment. Where are you? What just happened?</p><label for="letter">Write two or three sentences</label><textarea id="letter" style="height:158px"></textarea><div class="row"><button class="b" data-copy="letter">Copy my text</button><span id="letterC" aria-live="polite"></span></div><p class="hint">Your text stays on this device.</p><div class="box"><h3>Coming up on this page</h3><p><b>Issue 2:</b> the personal essay<br><b>Issue 3:</b> your first CV</p></div>','Next stop: university')
full('cake','Brain break','<p class="lead">A stolen cake, two word ladders, a very broken chat, a story that you control and a mystery.</p><p id="score"></p>','Games','sky')
pg('','<h2>Who took the cake?</h2><p>Somebody took a big slice from the teachers\' room. It was one of these four. <b>Only one of them is telling the truth.</b> Tap a face.</p><div class="sus" id="sus"></div><p class="fb" id="susF" aria-live="polite"></p><button class="b alt" id="hint">Give me a hint</button>','Games')
pg('','<h2>Word ladder: from cold to warm</h2><p>Change <b>one letter</b> at each step to make a new word. The clues will help.</p><div id="lad0"></div>','Games')
pg('','<h2>Word ladder: from mask to face</h2><p>Same rules, one letter at each step. This one is harder.</p><div id="lad1"></div>','Games')
pg('blue','<h2>Fix the chat</h2><p>Tap the wrong word: <b>six mistakes</b>, two pages.</p><div class="chat" id="chatA"></div><p class="fb" id="chatF" aria-live="polite"></p>','Games')
pg('blue','<h2>The chat goes on</h2><div class="chat" id="chatB"></div><p class="fb" id="chatG" aria-live="polite"></p>','Games')
full('night','Don\'t tell Aigerim','<p class="lead">One evening, one group chat, and a few seconds to decide. What happens next is up to you.</p><p>There are five endings. Can you find them all?</p>','Games')
pg('','<h2>Choose your ending</h2><div id="tale" aria-live="polite"></div>','Games')
pg('half',im('snowman','','bleed')+'<h1>The Snowman Mystery</h1><p class="lead">On Monday morning there was a big snowman in the school yard.</p><p>The first snow of the winter began on <b>Sunday at 9 p.m.</b> and stopped at midnight. Four students talked about the snowman. One of their stories is strange.</p>','Games')
pg('snug','<h2>Whose story can\'t be true?</h2><dl class="steps"><dt>Aruzhan</dt><dd>"I came at half past seven. It was already there."</dd><dt>Syrym</dt><dd>"I heard somebody laughing in the yard at ten in the evening."</dd><dt>Ermek</dt><dd>"I saw it on Sunday at six, when I was walking home."</dd><dt>Aigerim</dt><dd>"I didn\'t see it. I was at home all Sunday."</dd></dl><p>How do you know? Tell a friend: <i>It can\'t be true, because …</i></p><div class="how"><h3>No button this time!</h3><p>The answer: <b>issue 2, Friday 8 January</b>.</p></div>','Games')
pg('full sky backp',f'<div class="low"><h1>That\'s the last page. Now switch your phone off.</h1><p class="lead">See you in issue 2.</p><button class="b" data-go="0">Back to the front page</button><p class="hint">ParaQ Times, Bilim-Innovation Lyceum. The photographs are AI-generated images made with Canva. They don\'t show real students or our school.</p></div>','','back')
assert len(P)==44,len(P)
secs={}
for i,(c,h,x,b) in enumerate(P):
    k=x.replace(', no spoilers','')
    if k: secs.setdefault(k,[]).append(i)
import math
T={}
for k,v in secs.items():
    w=len(re.sub(r'<[^>]+>',' ',' '.join(P[i][1] for i in v)).split());T[k]=f'{math.ceil(w/100)+(1 if k in("Real talk","Speak up") else 0)} min read';print(k,v[0]+1,w,T[k])
T['Games']='15 min play';T['Speak up']='10 min, with speaking'
first={v[0]:T[k] for k,v in secs.items()}
clock='<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 5.5V10l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
def page(i,c,h,x,b):
    hd=f'<div class="hd"><span>{x or "ParaQ Times"}</span><span class="time">{clock+first[i] if i in first else "ParaQ Times" if x else "Issue 1"}</span></div>' if i not in(0,43) else ''
    return f'<div class="page"><section class="in {c}" aria-label="Page {i+1}">{f"<div class=bg><div class=im-{b}></div></div>" if b else ""}{hd}<div class="c">{h}</div>{"" if i in(0,43) else f"<div class=fo>{i+1}</div>"}</section></div>\n'
body=''.join(page(i,*p) for i,p in enumerate(P))
toc=[('plan','Make a plan you\'ll keep','New Year'),('phone','Who are you when your phone is off?','Cover story'),('friends','How to say no and keep your friend','Real talk'),('mic','Say it out loud','Speak up'),('coins','Money for good marks?','The debate'),('helmet','Wonder: the book or the film?','Culture'),('letter','The letter that opens doors','Next stop: university'),('cake','Brain break: five games','Games')]
toc=[[a,b,c,secs[c][0]+1] for a,b,c in toc]
css='''
:root{color-scheme:light;--ink:#10233f;--navy:#04234b;--gold:#c79a45;--paper:#fbf8f1;--tint:#f1e4c6;--blue:#dde6f0;--line:#04234b}
*{box-sizing:border-box;min-width:0}[hidden]{display:none!important}
html,body{height:100%;margin:0;overflow:hidden;overscroll-behavior:none}
body{background:#0a1628 radial-gradient(circle at 50% 35%,#29466e,#0a1628 75%);color:var(--ink);font:16px/1.5 "Source Serif 4",Georgia,serif;display:flex;flex-direction:column}
#desk{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;overflow:hidden}#book{touch-action:none;transition:transform .5s}
.page{overflow:hidden;background:var(--paper)}
.in{position:relative;width:380px;height:620px;transform:scale(var(--k,1));transform-origin:0 0;overflow:hidden;background:var(--paper) url(GRAIN)}
.in::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(20,20,40,.26),rgba(20,20,40,.06) 5%,transparent 13%,transparent 92%,rgba(20,20,40,.05))}
.--left .in::after{background:linear-gradient(270deg,rgba(20,20,40,.26),rgba(20,20,40,.06) 5%,transparent 13%,transparent 92%,rgba(20,20,40,.05))}
.c{position:relative;padding:54px 24px 40px;height:100%}
.hd{position:absolute;z-index:2;left:24px;right:24px;top:14px;display:flex;justify-content:space-between;font-size:13px;line-height:1.3;padding-bottom:6px;border-bottom:3px double var(--gold)}
.time{display:flex;gap:5px;align-items:center;font-weight:600}.time svg{width:14px}
.fo{position:absolute;right:24px;bottom:11px;font:700 14px "Playfair Display",serif}.--left .fo{right:auto;left:24px}
h1,h2,blockquote,.pull{font-family:"Playfair Display",Georgia,serif;font-weight:800;line-height:1.1;margin:0;text-wrap:balance;color:var(--navy)}
h1{font-size:33px;margin-bottom:12px}h2{font-size:25px;margin:0 0 10px}h2:not(:first-child){margin-top:20px}h3{font:700 16px/1.3 "Source Serif 4",Georgia,serif;margin:0 0 4px}
p{margin:0 0 11px}ul,ol{margin:0 0 12px;padding-left:20px}li{margin-bottom:7px}li::marker{color:#96702a;font-weight:700}.lead{font-size:18.5px;line-height:1.4;font-weight:600}
.cap::first-letter{font:800 54px/.8 "Playfair Display",serif;float:left;padding:6px 8px 0 0;color:#96702a}
.pull,blockquote{font-size:23px;line-height:1.24;font-style:italic;font-weight:700;border-top:1px solid var(--gold);border-bottom:1px solid var(--gold);padding:12px 0;margin:16px 0}
.hand,.note{font:600 22px/1.15 Caveat,cursive;color:#1b4b8f}
.navy{background:var(--navy);color:#f4efe2}.navy h1,.navy h2,.navy .pull,.navy blockquote{color:#fff}.blue{background-color:var(--blue)}
.bg,.bg>div{position:absolute;inset:0;background-size:cover;background-position:50%}.bg::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,18,42,.6),transparent 16%,transparent 38%,rgba(3,18,42,.88) 74%,rgba(3,18,42,.95))}
.full{color:#fff}.full h1,.full blockquote{color:#fff}.full h1{font-size:38px}.full .c{display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:44px}.full .fo{color:#fff}.low>:last-child{margin-bottom:0}
.full blockquote{font-size:20px;padding:9px 0;margin:0;border-bottom:0}.full .lead{font-weight:400}
.cover .c{padding:0;display:flex;flex-direction:column}.logo{display:block;width:352px;margin:14px auto 8px}.strip{display:flex;justify-content:space-between;font-size:14px;margin:0 16px;padding:5px 0;border-top:1px solid var(--navy);border-bottom:3px double var(--navy)}
.hero{flex:1;margin:8px 0 0;background-size:cover;background-position:50% 92%;position:relative;display:flex;align-items:flex-end}.hero::before{content:"";position:absolute;inset:40% 0 0;background:linear-gradient(transparent,rgba(3,18,42,.93) 62%)}.hero .low{position:relative;padding:0 20px 20px;color:#fff}.hero h1{color:#fff;font-size:34px;margin-bottom:8px}.hero p{line-height:1.35;margin-bottom:12px}
figure{margin:0 0 14px}.ph{background-size:cover;background-position:50% 60%;height:190px}.bleed{margin:-10px -24px 18px}.bleed .ph{height:250px}figcaption{font-size:13px}
.kick{font-style:italic;font-size:18px;margin-bottom:4px;color:#7a5a1e}
.b{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:9px 18px;border:1.5px solid var(--navy);border-radius:3px;background:var(--navy);color:#fff;font:600 16px/1.25 "Source Serif 4",Georgia,serif;cursor:pointer}.b.alt{background:none;color:var(--ink)}.b.gold,.full .b,.hero .b{background:#e2bd70;color:var(--navy);border-color:#e2bd70}
:focus-visible{outline:3px solid #4b8be0;outline-offset:2px}
.g{font:inherit;color:inherit;background:none;border:0;border-bottom:2px dotted #b98a34;padding:0;cursor:pointer;font-weight:700;display:inline}
.hint{font-size:14px;line-height:1.42;opacity:.88}.box{border:1px solid var(--navy);outline:1px solid var(--gold);outline-offset:2px;padding:13px 15px;margin-top:18px}.box h3{font:800 18px/1.2 "Playfair Display",serif}.box>:last-child{margin-bottom:0}.how{background:var(--tint);padding:13px 15px;margin-top:14px}.how>:last-child,.tip:last-child{margin-bottom:0}
.tip{background:var(--tint);padding:10px 13px;margin-top:14px;line-height:1.4}
.q{width:fit-content;font-style:italic;padding:2px 0 3px 12px;border-left:2px solid var(--gold);margin-bottom:9px;line-height:1.38}.q small{font-style:normal;font-size:13px;opacity:.8;margin-left:6px}
.opts{display:grid;gap:9px;margin:10px 0}.opts button{font:inherit;line-height:1.38;text-align:left;color:var(--ink);background:#fff;border:1px solid var(--navy);border-radius:3px;padding:10px 13px;min-height:46px;cursor:pointer}
.opts button.right{background:#d5ecd9}.opts button.wrong{background:#f7dad3}.opts button[aria-pressed=true]{background:var(--navy);color:#fff}
.fb{font-weight:600;margin:10px 0;line-height:1.4}.fb.y{color:#12603c}.fb.n{color:#a32a1c}
textarea{display:block;width:100%;font:17px/1.5 "Source Serif 4",Georgia,serif;color:var(--ink);background:#fff;border:1px solid var(--navy);border-radius:3px;padding:10px;resize:none}label{font-weight:700;display:block;margin-bottom:6px}.row{display:flex;gap:10px;align-items:center;margin:10px 0}
.snug li{margin-bottom:5px}.snug h2:not(:first-child){margin-top:14px}.snug .box{margin-top:12px;padding:10px 14px}.backp .b{margin-bottom:12px}.steps{margin:0}.steps dt{font:800 21px/1.2 "Playfair Display",serif;color:var(--navy);border-top:1px solid var(--gold);padding-top:9px}.steps dd{margin:2px 0 8px}
.paper{background:#cbb893}.paper .kick{color:var(--ink);margin-top:-2px}.let{background:#fffdf7;box-shadow:0 3px 14px rgba(40,25,0,.35);padding:16px 18px;transform:rotate(-.8deg);font-size:15px;line-height:1.42}.let p{margin-bottom:9px}.let p:last-child{margin:0}mark{background:#ffe9a6;color:inherit}.note{display:block;color:#b3261e;margin-top:2px;transform:rotate(-1.5deg)}
.fix{list-style:none;padding:0}.fix li{margin-bottom:11px;line-height:1.35}.fix s{display:block;opacity:.75}.fix b{display:block}
.topic{font:italic 700 24px/1.25 "Playfair Display",serif;min-height:96px;margin:16px 0;color:#f3d796}.clock{font:800 92px/1 "Playfair Display",serif;text-align:center;margin:22px 0 14px;font-variant-numeric:lining-nums tabular-nums}
.sus{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin:8px 0}.sus button{font:inherit;line-height:1.3;color:var(--ink);background:var(--blue);border:2px solid transparent;border-radius:3px;padding:6px;cursor:pointer}.sus button.wrong{opacity:.55}.sus button.right{border-color:var(--navy);background:#f3d796}.sus svg{width:54px;display:block;margin:0 auto 3px}.sus b{display:block}
.lad{display:grid;gap:8px;margin:12px 0}.lad>div{display:grid;grid-template-columns:112px minmax(0,1fr);gap:13px;align-items:center;line-height:1.35}.lad input,.lad b{width:112px;height:48px;text-align:center;font:700 22px/44px "Playfair Display",serif;border-radius:3px;border:1px solid var(--navy);background:#fff;color:var(--ink);text-transform:lowercase;letter-spacing:.08em;padding:0}.lad b{background:var(--navy);color:#fff}.lad input.y{background:#d5ecd9}.lad input.n{background:#f7dad3}
.chat{margin-top:-4px;font-family:"Source Sans 3",system-ui,sans-serif}.msg{background:#fff;border-radius:3px 14px 14px 14px;padding:3px 11px 4px;margin:0 0 6px;width:fit-content;max-width:100%;line-height:1.3}.msg>b{font-size:13px;display:block;color:#1b4b8f}.msg button{font:inherit;color:inherit;border:0;background:none;padding:4px 1px;margin:0;cursor:pointer;border-radius:4px}.msg button.hit{background:#f7cfc5;text-decoration:line-through}.msg small{display:block;font-size:13.5px;color:#12603c;font-weight:600}
table{width:100%;border-collapse:collapse;font-size:14.5px;border-top:2px solid var(--navy)}th,td{text-align:left;vertical-align:top;padding:6px 8px 6px 0;border-bottom:1px solid var(--gold);line-height:1.33}
#toc button{display:grid;grid-template-columns:52px minmax(0,1fr) auto;gap:12px;align-items:center;width:100%;text-align:left;font:inherit;line-height:1.22;color:inherit;background:none;border:0;border-bottom:1px solid var(--gold);padding:4px 0;min-height:56px;cursor:pointer}#toc i{width:52px;height:46px;background-size:cover;background-position:50% 65%}#toc b{display:block;font-size:15.5px}#toc em{font:800 23px "Playfair Display",serif;color:#96702a}#toc small{font-size:13.5px}#toc strong{font-weight:600}
.navy .hd,.full .hd{color:#fff}
#bar{flex:none;display:flex;align-items:center;justify-content:space-between;gap:8px;background:var(--paper);color:var(--navy);border-top:3px double var(--gold);padding:0 max(8px,calc(50vw - 380px));height:56px;font-weight:600}
#bar button{min-width:48px;height:46px;background:none;border:0;color:inherit;font:600 16px "Source Serif 4",Georgia,serif;cursor:pointer;display:flex;align-items:center;justify-content:center}#bar svg{width:28px}#bar .prev svg{transform:scaleX(-1)}#bar button:disabled{opacity:.25}
#bar .toc{background:var(--navy);color:#fff;border-radius:3px;height:42px;padding:0 16px;gap:8px}#bar .toc svg{width:17px}#num{min-width:96px;text-align:center}
#def{position:fixed;left:50%;bottom:68px;transform:translateX(-50%);width:min(92vw,420px);background:#fffdf7;color:var(--ink);border:1px solid var(--gold);padding:12px 16px;box-shadow:0 6px 24px rgba(0,0,0,.45);z-index:50}
@media(prefers-reduced-motion:reduce){#book{transition:none}}
'''.replace('GRAIN',grain)+imgcss
assert js.count("' of 4.'")==1;js=js.replace("' of 4.'","' of 4. The mystery is still open!'")
js=re.sub(r"const pages=\[.*?\]\];",lambda m:'const pages='+json.dumps(toc)+';',js,count=1,flags=re.S)
js=re.sub(r"const mins=\{.*?\};",lambda m:'const mins='+json.dumps(T)+';',js,count=1)
r("unmuted1","paraq1",2)
js=re.sub(r'<svg viewBox="0 0 100 100" aria-hidden="true"><use href="#i-\$\{p\[0\]\}"/></svg>',lambda m:'<i class="im-${p[0]}" aria-hidden="true"></i>',js,count=1)
r("['essay','six'].forEach(id=>","['letter'].forEach(id=>");r("['essay','six'].forEach(i=>","['letter'].forEach(i=>")
r("(n>=40&&n<=60?'. Good length!':n>60?'. Can you make it shorter?':'')","''")
js=re.sub(r"/\* essay plan \*/.*?(?=/\* writing \*/)",'',js,flags=re.S)
js=re.sub(r"ask\(\$\('adm'\),'admF',\[.*?\]\]\);",lambda m:"""ask($('adm'),'admF',[['I am writing this letter because I want to study at your prestigious university.',0,'Polite, but we have read it 150 times tonight. Who are you?'],['Our robot lost every single match, and that is the day I chose engineering.',1,'Wait, what? You lost, and you chose it? Now we want to read the next line. That is a hook.'],['Since childhood I have dreamed of becoming a successful person.',0,'Everybody has! Successful at what? Give us a picture, not a dream.']]);
/* speaking quiz */
const sp=[['A new student is standing alone at lunch. You want to say hello.',[['Why are you alone?',0,'Ouch. It sounds like something is wrong with them.'],["Hi, I don't think we've met. I'm Dana.",1,'Easy and friendly. Now it is their turn.'],['In addition, hello.',0,'"In addition" is for essays. Nobody says it at lunch!']]],
['Your friend says: "Football is the only real sport." You think that is wrong.',[["You're crazy.",0,'Maybe, but the conversation is over now.'],['On top of that, football is great.',0,'"On top of that" adds an idea. You wanted to disagree.'],["I see your point, but what about tennis?",1,'Polite, clear, and your friend has to answer.']]],
['You have finished your first idea in a speech. You have one more.',[["What's more, it saves money.",1,'Perfect. We know another idea is coming.'],['On the other hand, it saves money.',0,'"On the other hand" shows the opposite side. You need to add, not to turn around.'],["That's all. Also money.",0,'Too sudden. Give people a bridge to the next idea.']]],
['You are talking to a teacher in the corridor, but your bus is leaving.',[['Bye.',0,'Very short! It can sound rude.'],['Sorry, I have to run. Can we talk tomorrow?',1,'Polite, and you promise to come back.'],["I'm afraid I disagree.",0,'With the bus? This phrase is for opinions.']]]];
let si=0;const showSp=()=>{$('spQ').textContent=sp[si][0];$('spF').textContent='';$('spN').hidden=true;ask($('spO'),'spF',sp[si][1],()=>{$('spN').hidden=false;$('spN').textContent=si<3?'Next':'Start again'})};
$('spN').onclick=()=>{si=(si+1)%4;showSp()};showSp();
/* 60-second challenge */
const tp=['Cats are better than people.','Homework should be banned on Fridays.','The best place in my town','A small thing that makes me happy','Everybody should learn to cook.','Morning people or night people?','A rule I would change','The worst present ever','Books will disappear in fifty years.','What I would tell myself two years ago'];let tn=-1,tk=0;
$('topicB').onclick=()=>{let n;do n=Math.floor(Math.random()*tp.length);while(n==tn);tn=n;$('topic').textContent=tp[n]};
const stopT=t=>{clearInterval(tk);tk=0;$('timeB').textContent=t};
$('timeB').onclick=()=>{if(tk){stopT('Start the clock');$('clock').textContent=60;return}const end=Date.now()+60000;$('timeB').textContent='Stop';$('clock').textContent=60;tk=setInterval(()=>{const s=Math.max(0,Math.ceil((end-Date.now())/1000));$('clock').textContent=s;if(!s){$('clock').textContent='Done!';stopT('Again')}},200)};""",js,count=1,flags=re.S)
assert 'const sp=' in js and 'im-${' in js
js,n=re.subn(r"const voteT=\{.*?\};",lambda m:"""const voteT={yes:'Now try the hard part: give the best argument for the other side, "No, keep the money". Can you make it sound strong?',no:'Now try the hard part: give the best argument for the other side, "Yes, pay us!". Can you make it sound strong?',mid:'Interesting! Where exactly is the middle? Say what the reward is, when you get it, and who decides.'};""",js,count=1,flags=re.S);assert n==1
js=js.replace("d.hidden=false}else","d.hidden=false;const low=w.getBoundingClientRect().bottom>innerHeight*.6;d.style.top=low?'14px':'auto';d.style.bottom=low?'auto':'68px'}else");assert 'const low=' in js
a=js.index("/* game 1:");z=len(js);seg=js[a:z]
for o,n in dict(Nora='Aruzhan',Max='Ermek',Ivy='Aigerim',Theo='Syrym').items(): seg=re.sub(r"\b"+o+r"\b",n,seg)
js=js[:a]+seg+js[z:]
js=js.replace("i==0?'Cover'","i==0?'Front page'")
for a,b in(('#ff6a4d','#b5452f'),('#e8fb52','#e2bd70'),('#7a4bff','#1b4b8f'),("'#fff',0)","'#8aa3bf',0)")): js=js.replace(a,b)
html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ParaQ Times</title>
<meta name="claude:search" content="ParaQ Times is the page-turning English newspaper of Bilim-Innovation Lyceum, a digital flipbook. Issue 1, Who am I?, has a New Year planning article, a cover story, friendship advice, speaking phrases with a timed challenge, a debate, a book and film review, a motivation letter guide and four word and logic games. Navy, gold and cream pages with large photographs turn by swiping.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://waiz21450.github.io/paraqtimes/">
<meta property="og:image" content="https://waiz21450.github.io/paraqtimes/telegram-cover.jpg">
<meta property="og:image:width" content="1140">
<meta property="og:image:height" content="1860">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:title" content="ParaQ Times, Issue 1: Who am I?">
<meta property="og:description" content="The English newspaper of Bilim-Innovation Lyceum. Read, learn, discover.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Playfair+Display:ital,wght@0,700;0,800;1,700&family=Source+Sans+3:wght@400;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400&display=swap">
<style>{css}</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><symbol id="arr" viewBox="0 0 34 34"><path d="M4 17h24M18 6l11 11-11 11" stroke="currentColor" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></symbol></defs></svg>
<main id="desk"><div id="book">
{body}</div></main>
<nav id="bar" aria-label="Turn pages"><button class="prev" id="prev" aria-label="Previous page"><svg viewBox="0 0 34 34" aria-hidden="true"><use href="#arr"/></svg></button><button class="toc" data-go="1"><svg viewBox="0 0 18 18" aria-hidden="true"><path d="M2 3h.1M2 9h.1M2 15h.1M7 3h9M7 9h9M7 15h9" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>Contents</button><span id="num" aria-live="polite"></span><button id="next" aria-label="Next page"><svg viewBox="0 0 34 34" aria-hidden="true"><use href="#arr"/></svg></button></nav>
<div id="def" role="status" hidden></div>
{lib}
<script>{js}</script>
</body></html>'''
import sys
open(sys.argv[1],'w').write(html);print(len(html)//1024,'KB')
