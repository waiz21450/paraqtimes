
{
const $=i=>document.getElementById(i);
const pages=[['story','Who are you when your phone is off?','Cover story',4],['talk','How to say no without losing a friend','Real talk',8],['debate','Should schools ban phones?','The debate',12],['culture','Wonder: book or film?','Culture mix',16],['uni','Your story in 500 words','Next stop: university',20],['games','Four games for a clever break','Brain break',26],['turn','Your life in six words','Your turn',34]];
let S={solved:{},chat:[],lad:{},ends:[],text:{},vote:''};
try{Object.assign(S,JSON.parse(localStorage.getItem('unmuted1')||'{}'))}catch(e){}
const save=()=>{try{localStorage.setItem('unmuted1',JSON.stringify(S))}catch(e){}window.claude?.hot?.snapshot(()=>S);score()};
const score=()=>{$('score').textContent='You have finished '+Object.keys(S.solved).length+' of 4.'};
const win=k=>{S.solved[k]=1;save()};
const fb=(id,ok,t)=>{const e=$(id);e.className='fb '+(ok?'y':'n');e.textContent=t};
const mins={"Cover story": "4 min read", "Real talk": "4 min read", "The debate": "2 min read", "Culture mix": "3 min read", "Next stop: university": "4 min read", "Brain break": "15 min play", "Your turn": "5 min write"};
$('toc').innerHTML=pages.map(p=>`<button data-go="${p[3]-1}"><svg viewBox="0 0 100 100" aria-hidden="true"><use href="#i-${p[0]}"/></svg><span><b>${p[1]}</b><small>${p[2]}, <strong>${mins[p[2]]}</strong></small></span><em>${p[3]}</em></button>`).join('');
/* one-choice questions */
const ask=(box,fbId,list,done)=>{box.innerHTML='';list.forEach(o=>{const b=document.createElement('button');b.textContent=o[0];b.onclick=()=>{b.className=o[1]?'right':'wrong';fb(fbId,o[1],o[2]);if(o[1])done?.()};box.append(b)})};
const talk=[
['A friend asks to copy your homework five minutes before the lesson.',[['OK, take it. But never ask me again!',0,'You said yes, and you are angry. Nobody wins here.'],["I don't want to share it, but I can show you how to start.",1,'Clear and kind. You say no to copying, and you still help.'],["Maybe… I don't know… I think I left it at home.",0,'This is an excuse. Tomorrow your friend will ask again.']]],
['Your friends are going to the cinema. You want to stay at home and rest.',[["Thanks for asking me! I'm staying in tonight. Tell me about the film tomorrow.",1,'Warm and honest. You show interest, and you keep your evening.'],['Cinema is boring.',0,'Now you are saying no to their idea of fun, not just to the plan.'],["I'll come!",0,'It sounds nice, but it is not true. What happens when you don\'t arrive?']]],
['A friend wants the password to your account.',[['Here it is, but please be careful.',0,'A password is for one person only: you.'],["Don't you trust me? Go away.",0,'The answer is right, but the tone starts a fight.'],["I don't share my passwords with anyone. It's not about you.",1,'A clear rule that is the same for everybody. It is hard to be offended by that.']]]];
let ti=0;const showTalk=()=>{$('talkQ').textContent=talk[ti][0];$('talkF').textContent='';$('talkN').hidden=true;ask($('talkO'),'talkF',talk[ti][1],()=>{$('talkN').hidden=false;$('talkN').textContent=ti<2?'Next situation':'Start again'})};
$('talkN').onclick=()=>{ti=(ti+1)%3;showTalk()};showTalk();
ask($('adm'),'admF',[['I have always been a hardworking and responsible person, and I love learning new things.',0,'It may be true, but thousands of students can write this sentence. We don\'t see a real person yet.'],['The first robot I built caught fire in front of the whole class.',1,'Yes! We are already in the story, and we want to know what happened next.'],['In this essay I will write about my achievements, my hobbies and my plans.',0,'This is a plan for an essay, not the start of one. Go straight to the story.']]);

/* debate */
const voteT={yes:'Now try the hard part: give the best argument for the other side, "No, teach us". Can you make it sound strong?',no:'Now try the hard part: give the best argument for the other side, "Yes, ban them". Can you make it sound strong?',mid:'Interesting! Where exactly is the middle? Say when phones are OK, when they are not, and who decides.'};
const showVote=()=>{document.querySelectorAll('#vote button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v==S.vote));$('voteF').textContent=voteT[S.vote]||''};
$('vote').onclick=e=>{const v=e.target.dataset.v;if(v){S.vote=v;save();showVote()}};

/* essay plan */
$('bars').innerHTML=[['Opening: one moment, one picture',60],['What happened',160],['What changed in you',160],['Who you are now, and where you are going',120]].map(b=>`<div>${b[0]}, <b>${b[1]} words</b><i style="width:${b[1]/1.6}%"></i></div>`).join('');

/* writing */
const words=t=>(t.trim().match(/[\p{L}\p{N}]+(?:['’\-][\p{L}\p{N}]+)*/gu)||[]).length;
const count=id=>{const n=words($(id).value);$(id+'C').textContent=n+(n==1?' word':' words')+(id=='six'?(n==6?'. Perfect!':n>6?'. Cut '+(n-6)+'.':''):(n>=40&&n<=60?'. Good length!':n>60?'. Can you make it shorter?':''))};
['essay','six'].forEach(id=>$(id).addEventListener('input',()=>{S.text[id]=$(id).value;count(id);save()}));
document.querySelectorAll('[data-copy]').forEach(b=>b.onclick=async()=>{const t=$(b.dataset.copy),o=b.dataset.copy+'C';if(!t.value.trim()){$(o).textContent='Write something first.';return}
let ok=false;try{await navigator.clipboard.writeText(t.value);ok=true}catch(e){t.focus();t.select();try{ok=document.execCommand('copy')}catch(e){}}$(o).textContent=ok?'Copied!':'Press and hold your text to copy it.'});

/* game 1: Ivy is the only answer that makes exactly one sentence true */
const face=(hair,skin,top,h)=>`<svg viewBox="0 0 84 84" aria-hidden="true">${h==1?`<path d="M14 40C10 0 74 0 70 40l4 32H10Z" fill="${hair}"/>`:''}<path d="M12 84q4-24 30-24t30 24Z" fill="${top}"/><path d="M34 50h16v14q-8 8-16 0Z" fill="${skin}"/><path d="M20 32c0-28 44-28 44 0 0 20-10 30-22 30S20 52 20 32Z" fill="${skin}"/>${h==2?`<circle cx="42" cy="8" r="9" fill="${hair}"/>`:''}<path d="M17 34C12 4 72 2 67 34c-6-10-12-14-20-15-8 6-20 6-30 15Z" fill="${hair}"/><circle cx="33" cy="39" r="3" fill="#23102b"/><circle cx="51" cy="39" r="3" fill="#23102b"/>${h==3?'<g fill="none" stroke="#23102b" stroke-width="2.5"><circle cx="33" cy="39" r="8"/><circle cx="51" cy="39" r="8"/><path d="M41 39h2"/></g>':''}<path d="M35 51q7 5 14 0" stroke="#23102b" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>`;
const sus=[['Nora','It was Max.',face('#23102b','#f2b48f','#ff6a4d',1)],['Max','It was Theo.',face('#7a3b1e','#ffd0ae','#e8fb52',3)],['Ivy',"It wasn't me.",face('#40204e','#e0a07e','#7a4bff',2)],['Theo','Max is lying.',face('#23102b','#eda988','#fff',0)]];
const why={Nora:"If it was Nora, then Ivy and Theo are both telling the truth. That's two true sentences.",Max:"If it was Max, then Nora, Ivy and Theo are all telling the truth. That's three true sentences.",Theo:"If it was Theo, then Max and Ivy are both telling the truth. That's two true sentences."};
$('sus').innerHTML=sus.map(s=>`<button data-n="${s[0]}">${s[2]}<b>${s[0]}</b>"${s[1]}"</button>`).join('');
$('sus').onclick=e=>{const b=e.target.closest('button');if(!b)return;const n=b.dataset.n,ok=n=='Ivy';b.className=ok?'right':'wrong';fb('susF',ok,ok?'Correct! It was Ivy. Then Nora, Max and Ivy are all lying, and only Theo is telling the truth.':why[n]);if(ok)win('cake')};
const hs=['Choose one student and imagine that this student took the cake. Then check all four sentences: true or false?','Look at Max and Theo. If one of them is telling the truth, the other is lying. So the one true sentence belongs to Max or Theo.','That means Ivy\'s sentence must be false. What does this tell you?'];let hi=0;
$('hint').onclick=()=>{if(hi<3){$('susF').className='fb';$('susF').textContent='Hint '+(hi+1)+' of 3: '+hs[hi++]}if(hi==3)hi=0};

/* game 2 */
const lads=[['cold',[['cord','a thin rope'],['card','people give you this on your birthday'],['ward','a big room with beds in a hospital']],'warm'],['mask',[['mark','the number a teacher gives your work'],['mare','a female horse'],['fare','the money you pay for a bus or taxi']],'face']];
lads.forEach((l,i)=>{$('lad'+i).innerHTML=`<div class="lad"><div><b>${l[0]}</b><span>Start here</span></div>${l[1].map((w,j)=>`<div><input id="l${i}${j}" maxlength="4" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Clue: ${w[1]}"><span>${w[1]}</span></div>`).join('')}<div><b>${l[2]}</b><span>You did it!</span></div></div><button class="b" data-l="${i}">Check</button><p class="fb" id="lf${i}" aria-live="polite" ></p>`});
document.addEventListener('input',e=>{if(!/^l\d\d$/.test(e.target.id))return;S.lad[e.target.id]=e.target.value;e.target.className='';save()});
document.addEventListener('click',e=>{const i=e.target.dataset?.l;if(i==null)return;let r=0;lads[i][1].forEach((w,j)=>{const f=$('l'+i+j),ok=f.value.trim().toLowerCase()==w[0];f.className=ok?'y':f.value?'n':'';r+=ok});fb('lf'+i,r==3,r==3?'Perfect! You climbed the ladder.':r+' of 3 correct. Change only one letter from the word above.');if(r==3){S.lad['done'+i]=1;if(S.lad.done0&&S.lad.done1)win('ladder');else save()}});

/* game 3: [name, text, wrong words, correction] */
const chat=[['Theo','We must to finish the project today.',['to'],'We must finish… No "to" after must.'],['Ivy',"I've been waiting for ten minutes. Where is everyone?"],['Max',"I am agree with Theo. Let's start!",['am'],'I agree. "Agree" is a verb, so you don\'t need "am".'],['Nora',"My cat doesn't agree. She's sitting on my laptop."],['Max','There are too much cats in this project.',['much'],'too many cats. We can count cats.'],['Ivy','Does anyone know what our topic is?'],['Theo','I have seen it on the board yesterday. It was "Time management".',['have','seen'],'I saw it… Use the past simple with "yesterday".'],['Nora',"Great. My cat don't like that topic.",["don't"],'My cat doesn\'t like… (he, she, it)'],['Max','Cats are more better at it than us.',['more'],'Cats are better… "Better" is already a comparative.']];
const drawChat=()=>{const h=chat.map((m,i)=>{const f=S.chat.includes(i);return`<div class="msg"><b>${m[0]}</b>${m[1].split(' ').map(w=>`<button data-m="${i}" data-w="${w.replace(/[.,?!"]/g,'')}"${f&&m[2].includes(w)?' class="hit"':''}>${w}</button>`).join(' ')}${f?`<small>${m[3]}</small>`:''}</div>`});$('chatA').innerHTML=h.slice(0,5).join('');$('chatB').innerHTML=h.slice(5).join('')};
$('chatA').onclick=$('chatB').onclick=e=>{const F=e.currentTarget.id=='chatA'?'chatF':'chatG';const d=e.target.dataset;if(d.m==null)return;const i=+d.m,m=chat[i];if(S.chat.includes(i))return;if(m[2]?.includes(d.w)){S.chat.push(i);save();drawChat();const n=S.chat.length;fb(F,true,n==6?'All six found! Now the chat is perfect. The project is not.':n+' of 6 found.'+(F=='chatF'&&n<6&&[0,2,4].every(x=>S.chat.includes(x))?' Turn the page for more.':''));if(n==6)win('chat')}else fb(F,false,'"'+d.w+'" is fine. Try again.')};

/* game 4 */
const T={start:['It is 9 p.m. Your phone buzzes. Someone has added you to a new group called "Don\'t tell Ivy". There is a video in the chat. Your classmate Ivy is singing in the school corridor, and she doesn\'t know about the camera. Eleven people have sent laughing stickers.',[['Write something','type'],['Leave the group quietly','leave'],['Keep reading','read']]],
type:['You write: "Does Ivy know about this?" For two minutes nobody answers. Then Max writes: "Relax. It\'s just a joke."',[['Write: "Is Ivy laughing too?"','voice'],['Write: "OK, sorry."','sorry']]],
leave:['You leave the group. Your phone is quiet now, but your head is not. In the morning Ivy comes to you. "Why is everyone looking at me?" she asks.',[['Tell her the truth','truth'],['Say: "I don\'t know."','dunno']]],
read:['More people join. Now there are twenty. Then someone asks: "Shall we post it in a bigger chat?"',[['Write: "No. Please delete it."','voice'],['Show the chat to an adult you trust','adult'],['Say nothing','silent']]],
sorry:['You put the phone down. You are angry with Max, but you are angrier with yourself. Then you see that Nora has not sent a sticker.',[['Write to Nora privately','nora'],['Switch your phone off and go to sleep','silent']]],
dunno:['At lunch Ivy sits alone. Two people at the next table look at a phone and laugh.',[['Sit with her and tell her','truth'],['Walk past','silent']]],
voice:['Nobody writes for a long minute. Then Nora answers: "I agree. Delete it." Theo writes the same. Soon the video is gone, and the next day Max says sorry to Ivy. Your message had only a few words. It was enough to wake the others up.',0,'The first voice'],
truth:['You tell Ivy about the group. Her face goes red, and she is silent for a long time. Then she says: "Thank you. You are the only one who told me." You go to your class teacher together. By the evening the video is gone.',0,'The hard conversation'],
adult:['You show the chat to an adult you trust. Your hands are shaking. The adult listens and doesn\'t shout. The next day the video is deleted, and the class has a serious talk. Asking for help was not weak. It was the fastest way to stop it.',0,'The right door'],
nora:['"I hate this too," Nora answers. "I thought I was the only one." You write to the group together, one after the other. Two voices are harder to laugh at. The video disappears that night.',0,'Not the only one'],
silent:['The next day the whole school has seen the video. Ivy doesn\'t come to class. "I did nothing wrong," you tell yourself. Then you think again: you did nothing at all. But the story isn\'t over. What could you still do tomorrow?',0,'The quiet room']};
const tale=k=>{const n=T[k],b=$('tale');b.innerHTML='';const add=(t,x,c)=>{const e=document.createElement(t);e.textContent=x;if(c)e.className=c;b.append(e);return e};
if(n[2]){if(!S.ends.includes(k))S.ends.push(k);win('tale');add('h3','Ending: '+n[2])}add('p',n[0]);
if(n[1]){const o=add('div','','opts');n[1].forEach(c=>{const e=document.createElement('button');e.textContent=c[0];e.onclick=()=>tale(c[1]);o.append(e)})}
else{add('p','You have found '+S.ends.length+' of 5 endings.','fb y');add('button','Play again','b').onclick=()=>tale('start')}};


const start=d=>{if(d?.text)S=d;['essay','six'].forEach(i=>{$(i).value=S.text[i]||'';count(i)});Object.keys(S.lad).forEach(k=>{if($(k))$(k).value=S.lad[k]});showVote();drawChat();tale('start');score()};
start();const hot=window.claude?.hot;if(hot?.ready)hot.ready(d=>{if(d?.text)start(d)});

/* the book: every page is drawn at 380 x 620 and scaled to fit the screen */
const book=$('book'),desk=$('desk'),still=matchMedia('(prefers-reduced-motion: reduce)').matches,typing=()=>/^(INPUT|TEXTAREA)$/.test(document.activeElement?.tagName);
const size=()=>{const gap=innerWidth<640?0:28;book.style.width=desk.clientWidth-gap*2+'px';book.style.height=desk.clientHeight-gap+'px'};size();
const N=document.querySelectorAll('.page').length,at=Math.min(N,Math.max(1,+(location.hash.match(/^#page-(\d+)$/)||[])[1]||1))-1;
const flip=new St.PageFlip(book,{width:380,height:620,size:'stretch',minWidth:320,maxWidth:560,minHeight:200,maxHeight:914,showCover:true,usePortrait:true,autoSize:false,drawShadow:true,maxShadowOpacity:.45,flippingTime:still?1:800,startPage:at,mobileScrollSupport:false,useMouseEvents:false,disableFlipByClick:true});
flip.loadFromHTML(document.querySelectorAll('.page'));
/* the library makes the first and last page stiff like a board; let them bend like the others */
for(let i=0;i<N;i++)flip.getPage(i).setDensity('soft');
/* on a phone the library shows a copy of the page as its own back: make it look like thin paper */
new MutationObserver(l=>l.forEach(m=>m.addedNodes.forEach(n=>n.classList?.contains('page')&&n.classList.add('back')))).observe(book.querySelector('.stf__block'),{childList:true});
const bs=document.createElement('style');bs.textContent='.back .in{background:#f6f1e6!important}.back .in>*{opacity:.1!important;transform:scaleX(-1)}.back .in::before{opacity:0!important}';document.head.append(bs);
const fc=flip.getFlipController?.()||flip.flipController;
/* the library blocks backward turns when page taps are off, so allow them for this one call */
const back0=fc.flipPrev.bind(fc),st=flip.getSettings();fc.flipPrev=c=>{st.disableFlipByClick=false;try{back0(c)}finally{st.disableFlipByClick=true}};
/* swipes: the library guesses the direction from where the finger is, and gets it wrong at normal speed.
   Here the direction comes from the way the finger moves, and the page edge follows it. */
let drag=null;const rect=()=>{const r=flip.getBoundsRect(),two=flip.getOrientation()=='landscape';return{l:r.left+(two?0:r.pageWidth),r:r.left+2*r.pageWidth,t:r.top,h:r.height,w:r.pageWidth}};
book.addEventListener('mousedown',e=>{if(!e.target.closest('button,a,input,textarea,label'))e.preventDefault()});
book.addEventListener('pointerdown',e=>{if(e.isPrimary===false){if(drag&&drag.dir)end(false);drag=null;return}if(e.button||flip.getState()!='read'||e.target.closest('input,textarea,label'))return;drag={id:e.pointerId,x:e.clientX,y:e.clientY,dir:0,dx:0}});
addEventListener('pointermove',e=>{if(!drag||e.pointerId!=drag.id)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y,i=flip.getCurrentPageIndex(),b=rect();
if(!drag.dir){if(Math.abs(dy)>14&&Math.abs(dy)>Math.abs(dx)){drag=null;return}if(Math.abs(dx)<8||Math.abs(dx)<Math.abs(dy))return;
drag.dir=dx<0?1:-1;if(drag.dir>0?$('next').disabled:i==0){drag=null;return}drag.y0=b.t+b.h-3;$('def').hidden=true;
fc.fold({x:drag.dir>0?b.r-3:b.l+3,y:drag.y0})}
drag.dx=dx;const go=Math.max(3,dx*-drag.dir);fc.fold({x:drag.dir>0?b.r-go:b.l+go,y:drag.y0-Math.min(26,go*.16)})});
/* a swipe that starts on a button turns the page and does not press the button */
let swiped=0;addEventListener('click',e=>{if(Date.now()-swiped<350){e.stopPropagation();e.preventDefault()}},true);
const end=turn=>{const c=fc.getCalculation?.()||fc.calc;drag=null;if(!c)return;const w=rect().w,p=c.getPosition(),y=c.getCorner()=='bottom'?rect().h:0;fc.animateFlippingTo(p,{x:turn?-w:w,y},turn)};
addEventListener('pointerup',e=>{if(!drag||e.pointerId!=drag.id)return;if(drag.dir){if(e.target.closest?.('button,a'))swiped=Date.now();end(drag.dx*-drag.dir>30)}else drag=null});
addEventListener('pointercancel',e=>{if(!drag||e.pointerId!=drag.id)return;drag.dir?end(false):drag=null});
const centre=()=>{const i=flip.getCurrentPageIndex(),w=flip.getOrientation()=='landscape'?flip.getBoundsRect().pageWidth/2:0;book.style.transform=w&&i==0?`translateX(${-w}px)`:w&&i>=N-1?`translateX(${w}px)`:''};
flip.on('changeState',e=>{if(e.data=='flipping')book.style.transform='';else if(e.data=='read')centre()});
const fit=()=>book.style.setProperty('--k',flip.getBoundsRect().pageWidth/380);
const show=()=>{const i=flip.getCurrentPageIndex(),two=flip.getOrientation()=='landscape'&&i>0&&i<N-1;$('num').textContent=i==0?'Cover':two?`${i+1}–${i+2} of ${N}`:`${i+1} of ${N}`;$('prev').disabled=i==0;$('next').disabled=i>=N-1;$('def').hidden=true;try{history.replaceState(null,'','#page-'+(i+1))}catch(e){}};
flip.on('flip',show);flip.on('changeOrientation',()=>{fit();show()});fit();show();centre();
addEventListener('resize',()=>{if(typing())return;size();flip.update();fit();show();centre()});
$('prev').onclick=()=>flip.flipPrev('bottom');$('next').onclick=()=>flip.flipNext('bottom');
const goTo=i=>{if(i==flip.getCurrentPageIndex())return;still?flip.turnToPage(i):flip.flip(i,'bottom')};
document.addEventListener('click',e=>{const t=e.target.closest('[data-go]');if(t)goTo(+t.dataset.go);const w=e.target.closest('.g'),d=$('def');if(w&&(d.hidden||d.dataset.w!=w.textContent)){d.dataset.w=w.textContent;d.textContent='';const b=document.createElement('b');b.textContent=w.textContent+': ';d.append(b,w.dataset.d);d.hidden=false}else d.hidden=true});
addEventListener('keydown',e=>{if(typing())return;if(e.key=='ArrowRight')flip.flipNext('bottom');if(e.key=='ArrowLeft')flip.flipPrev('bottom')});
}
