const {chromium}=require('playwright');const O=(process.env.OUT||'/tmp')+'/';(async()=>{const b=await chromium.launch();const u=process.env.URL_;const er=[];
const c=await b.newContext({viewport:{width:360,height:640},hasTouch:true,isMobile:true});const p=await c.newPage();p.setDefaultTimeout(5000);const M=process.argv[2];p.on('pageerror',e=>er.push(e.message));
await p.goto(u);await p.waitForTimeout(700);
const over=()=>p.evaluate(()=>{const out=[];document.querySelectorAll('.stf__item').forEach((e,i)=>{if(getComputedStyle(e).display=='none')return;const c=e.querySelector('.c'),k=e.querySelector('.in').getBoundingClientRect(),l=[...c.children].filter(x=>1).map(x=>x.getBoundingClientRect().bottom);const s=k.height/620,m=(Math.max(...l)-k.top)/s;if(m>596&&!e.querySelector('.cover'))out.push([i+1,Math.round(m)])});return out});
if(M=='pages'){const A=+process.argv[3],B=+process.argv[4];await p.goto(u+'?a#page-'+A);await p.waitForTimeout(600);for(let i=A;i<=B;i++){if(i>A){await p.click('#next');await p.waitForTimeout(950)};const n=await p.textContent('#num');const v=await over();if(v.length)console.log('OVER',n,JSON.stringify(v));await p.screenshot({path:O+`pg${i}.png`})}
console.log('last',await p.textContent('#num'));
}
// swipe with real touch
const s=await c.newCDPSession(p);const go=async(h)=>{await p.evaluate(h=>document.querySelector(`[data-go]`),0);await p.goto(u+'?'+Math.random()+h);await p.waitForTimeout(500)};
const T=(t,x,y)=>s.send('Input.dispatchTouchEvent',{type:t,touchPoints:t=='touchEnd'?[]:[{x,y}]});
if(M=='swipe'){const sw=async(name,a,b,step,ms,y=420)=>{await T('touchStart',a,y);if(ms>5)await p.waitForTimeout(300);const d=b<a?-step:step;for(let x=a+d;d<0?x>b:x<b;x+=d){await T('touchMove',x,y);if(ms)await p.waitForTimeout(ms)}await T('touchEnd');await p.waitForTimeout(1200);console.log(name,await p.textContent('#num'))};
await go('#page-5');const tap=async(n,q)=>{await p.tap(q);await p.waitForTimeout(1300);console.log(n,await p.textContent('#num'))};await go('#page-5');await tap('prev btn (4)','#prev');await go('#page-30');await tap('contents back (2)','.toc');await go('#page-44');await tap('back to cover','.backp .b');await go('#page-5');await sw('slow fwd (want 6)',340,120,12,16);await sw('fast fwd (7)',300,100,40,5);await sw('fast back (6)',60,300,40,5);await sw('slow back (5)',20,280,12,16);await sw('tiny drag (5)',340,320,4,16);await sw('fast fwd mid (6)',250,90,40,5,250);
}
if(M=='inter'){// interactives, each worst-case state

const chk=async n=>{const v=await over();console.log(n,v.length?'OVER '+JSON.stringify(v):'ok')};
await go('#page-12');for(let q=0;q<3;q++){for(const a of [1,2,3]){await p.tap(`#talkO button:nth-child(${a})`);await chk('talk')}await p.tap(`#talkO button:nth-child(${[2,1,3][q]})`);await p.tap('#talkN')}
await go('#page-18');for(let q=0;q<4;q++){for(const a of [1,2,3]){await p.tap(`#spO button:nth-child(${a})`);await chk('sp')}await p.tap(`#spO button:nth-child(${[2,3,1,2][q]})`);if(q==0)await p.screenshot({path:O+'x1.png'});await p.tap('#spN')}
await go('#page-19');await p.tap('#topicB');await p.tap('#timeB');await p.waitForTimeout(2300);console.log('clock',await p.textContent('#clock'),await p.textContent('#topic'));await chk('timer');await p.screenshot({path:O+'x2.png'});await p.tap('#timeB');console.log('stop',await p.textContent('#clock'));
await go('#page-23');for(const v of['yes','no','mid']){await p.tap(`[data-v=${v}]`);await chk('vote');await p.screenshot({path:O+'v_'+v+'.png'})}
await go('#page-31');for(const a of[1,2,3]){await p.tap(`#adm button:nth-child(${a})`);await chk('adm')}
await go('#page-35');for(const n of['Aruzhan','Ermek','Syrym','Aigerim']){await p.tap(`[data-n=${n}]`);await chk('cake');console.log(await p.textContent('#susF'))}for(let k=0;k<3;k++){await p.tap('#hint');await chk('hint')}await p.tap('[data-n=Aigerim]');await p.screenshot({path:O+'x3.png'});
for(const[pg,l,w]of[[36,0,['cord','card','ward']],[37,1,['mark','mare','fare']]]){await go('#page-'+pg);for(let k=0;k<3;k++)await p.fill(`#l${l}${k}`,w[k]);await p.tap(`[data-l="${l}"]`);console.log(await p.textContent('#lf'+l));await chk('ladder')}
await go('#page-38');for(const[m,w]of[[0,'to'],[2,'am'],[4,'much']])await p.tap(`#chatA [data-m="${m}"][data-w="${w}"]`);await chk('chatA');await p.screenshot({path:O+'x4.png'});
await go('#page-39');for(const[m,w]of[[6,'seen'],[7,"don't"],[8,'more']])await p.tap(`#chatB [data-m="${m}"][data-w="${w}"]`);console.log(await p.textContent('#chatG'));await chk('chatB');
await go('#page-41');for(const path of[['Write something','Write: "Is','Play'],['Leave the','Tell her','Play'],['Leave the','Say: "I','Walk past','Play'],['Keep','Show the','Play'],['Write something','Write: "OK','Write to Aruzhan']])for(const t of path){const v=await over();if(v.length)console.log('tale over',v);console.log('TALE',await p.textContent('#tale'));await p.locator('#tale button',{hasText:t}).first().tap()}{const v=await over();if(v.length)console.log('tale over',v)}await p.screenshot({path:O+'t1.png'});console.log('TALE',await p.textContent('#tale'));
await go('#page-34');console.log(await p.textContent('#score'));
await go('#page-33');await p.fill('#letter','It was raining.');console.log(await p.textContent('#letterC'));
await go('#page-2');await p.tap('#toc button:nth-child(7)');await p.waitForTimeout(1300);console.log('toc (28) ->',await p.textContent('#num'));
await go('#page-6');await p.tap('.g[data-d*="power"]');await p.screenshot({path:O+'x5.png'});
}
if(M=='wide'){const w=await b.newPage({viewport:{width:1200,height:800}});w.on('pageerror',e=>er.push(e.message));await w.goto(u);await w.waitForTimeout(600);await w.screenshot({path:O+'w0.png'});await w.click('#next');await w.waitForTimeout(1000);await w.screenshot({path:O+'w3.png'});for(const[n,h,q]of[['prev','#page-12','#prev'],['contents','#page-30','.toc'],['cover','#page-2','#prev']]){await w.goto(u+'?'+Math.random()+h);await w.waitForTimeout(500);await w.click(q);await w.waitForTimeout(1300);console.log('wide',n,await w.textContent('#num'))}await w.goto(u+'?z#page-2');await w.waitForTimeout(500);console.log('wide',await w.textContent('#num'));for(let i=0;i<8;i++){await w.keyboard.press('ArrowRight');await w.waitForTimeout(1000)}await w.screenshot({path:O+'w1.png'});await w.click('#next');await w.waitForTimeout(330);await w.screenshot({path:O+'w2.png'});
}
console.log(M,'errors',er);await b.close()})()
