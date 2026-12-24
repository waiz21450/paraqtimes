// Usage: URL_=file:///…/index.html OUT=dir node test_issue2.js pages A B | swipe | scan | inter | wide
const {chromium}=require('playwright');const O=(process.env.OUT||'/tmp')+'/',u=process.env.URL_,M=process.argv[2];
(async()=>{const b=await chromium.launch(),er=[];const wide=M=='wide';
const c=await b.newContext(wide?{viewport:{width:1280,height:800}}:{viewport:{width:360,height:640},hasTouch:true,isMobile:true,deviceScaleFactor:1.5});
const p=await c.newPage();p.setDefaultTimeout(5000);p.on('pageerror',e=>er.push(e.message));
const go=async n=>{await p.goto(u+'?'+Math.random()+'#page-'+n);await p.waitForTimeout(700)};
const num=()=>p.textContent('#num');
const over=()=>p.evaluate(()=>{const o=[];document.querySelectorAll('.stf__item').forEach(e=>{if(getComputedStyle(e).display=='none')return;
  const s=e.querySelector('.in'),c=e.querySelector('.c'),k=s.getBoundingClientRect(),z=k.width/380,f=s.querySelector('.fo'),lim=f?f.getBoundingClientRect().top:k.bottom;
  c.querySelectorAll('*:not(.pt)').forEach(x=>{const r=x.getBoundingClientRect();if(!r.width||x.closest('svg')||x.closest('.bleed'))return;
    if(r.right>k.right+1||r.left<k.left-1||r.bottom>k.bottom+1)o.push('edge '+x.tagName+' '+x.textContent.slice(0,25))});
  const l=c.lastElementChild;if(l&&f){const d=(l.getBoundingClientRect().bottom-lim)/z;if(d>2)o.push('bottom +'+Math.round(d))}});return o});
const chk=async n=>{const v=await over();if(v.length)console.log('OVER',n,JSON.stringify(v))};
if(M=='pages'){const A=+process.argv[3],B=+process.argv[4];await go(A);for(let i=A;i<=B;i++){if(i>A){await p.click('#next');await p.waitForTimeout(950)}await chk(await num());await p.screenshot({path:O+'pg'+i+'.png'})}console.log('last',await num())}
if(M=='swipe'){const s=await c.newCDPSession(p),T=(t,x)=>s.send('Input.dispatchTouchEvent',{type:t,touchPoints:t=='touchEnd'?[]:[{x,y:300}]});
  const sw=async(name,a,z,ms)=>{await T('touchStart',a);for(let i=1;i<=8;i++){await T('touchMove',a+(z-a)*i/8);if(ms)await p.waitForTimeout(ms)}await T('touchEnd');await p.waitForTimeout(1300);console.log(name,await num())};
  await go(4);await sw('slow fwd (5)',330,40,30);await sw('fast fwd (6)',330,60,0);await sw('back (5)',40,330,30);await sw('tiny (5)',200,190,20);
  await p.tap('.toc');await p.waitForTimeout(1300);console.log('contents (2)',await num());await go(26);await p.tap('.backp .b');await p.waitForTimeout(1300);console.log('front (1)',await num());
  for(const i of[1,6,10]){await go(2);const want=await p.textContent(`#toc button:nth-child(${i}) em`);await p.tap(`#toc button:nth-child(${i})`);await p.waitForTimeout(1400);console.log('toc',i,want,'->',await num())}}
if(M=='scan'){for(const[k,pg]of[['a',22],['b',23]]){await go(pg);
  const D=await p.evaluate(()=>{const t=[...document.scripts].map(s=>s.textContent).find(t=>t.includes('const scans='));return JSON.parse(t.match(/const scans=(\{.*?\});\n/s)[1])});
  const select=w=>p.evaluate(([k,x,y,t])=>{const e=document.querySelector(`#g${k} [data-p="${x},${y}"]`);for(let n=0;n<4;n++){e.click();if(document.getElementById('c'+k).textContent.includes(t))return true}return false},[k,w[2],w[3],w[1]]);
  for(const w of D[k].words){if(!await select(w))console.log('NO CLUE',w[0]);await chk('clue '+w[0])}
  await p.screenshot({path:O+'scan_'+k+'1.png'});
  const w0=D[k].words[0];await p.tap(`#g${k} [data-p="${w0[2]},${w0[3]}"]`);await p.tap(`#k${k} [data-k=Q]`);await p.tap(`#k${k} [data-k=del]`);await p.tap(`#k${k} [data-k=help]`);
  console.log('typed by tap, still page',await num(),'| filled',await p.$$eval(`#g${k} span`,x=>x.filter(e=>e.textContent).length));
  for(const w of D[k].words)for(let i=0;i<w[0].length;i++)await p.evaluate(([k,x,y,t,c])=>{const e=document.querySelector(`#g${k} [data-p="${x},${y}"]`);for(let n=0;n<4;n++){e.click();if(document.getElementById('c'+k).textContent.includes(t))break}document.querySelector(`#k${k} [data-k="${c}"]`).click()},[k,w[2]+(w[4]?0:i),w[3]+(w[4]?i:0),w[1],w[0][i]]);
  await chk('scan '+k);console.log('scan',k,D[k].words.length,await p.textContent('#c'+k),'| green',await p.$$eval(`#g${k} .ok`,x=>x.length),'of',await p.$$eval(`#g${k} button`,x=>x.length));
  await p.screenshot({path:O+'scan_'+k+'.png'})}}
if(M=='inter'){await go(6);for(const v of['well','ill','lost']){await p.tap(`#doc [data-v=${v}]`);await chk('doc '+v)}
  await go(15);for(let i=0;i<4;i++){for(const a of[1,2,3]){await p.tap(`#spO button:nth-child(${a})`);await chk('sp'+i+a)}if(!await p.isVisible('#spN'))console.log('NO NEXT',i);await p.screenshot({path:O+'sp'+i+'.png'});await p.tap('#spN')}
  await go(17);for(const v of['yes','no','mid']){await p.tap(`#vote [data-v=${v}]`);await chk('vote '+v)}await p.screenshot({path:O+'vote.png'});
  await go(24);for(let i=0;i<3;i++){await p.tap('#lgH');await chk('hint')}await p.tap('#lgB');console.log(await p.textContent('#lgF'));
  const set=async l=>{for(const[n,q]of l)await p.tap(`#lg [data-n=${n}][data-p=${q}]`);await p.tap('#lgB');console.log(await p.textContent('#lgF'));await chk('lg')};
  await set([['Aruzhan','running'],['Ermek','cooking'],['Aigerim','guitar'],['Syrym','reading']]);await set([['Aruzhan','reading'],['Syrym','running']]);await p.screenshot({path:O+'lg.png'});
  for(const pg of[4,5,8,11,12,20]){await go(pg);const l=await p.$$(`.in[aria-label="Page ${pg}"] .g`);if(!l.length)console.log('no words on',pg);for(const e of l){await e.tap();if(!await p.isVisible('#def'))console.log('NO DEF',pg)}}console.log('words ok')}
if(wide){await go(1);await p.screenshot({path:O+'w1.png'});for(const n of[2,8,22,24]){await go(n);await chk('wide '+n);await p.screenshot({path:O+'w'+n+'.png'})}console.log('wide',await num())}
console.log(M,'errors',JSON.stringify(er));await b.close()})().catch(e=>{console.log('FAIL',M,e.message.slice(0,300));process.exit(1)});
