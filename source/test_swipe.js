// Real finger swipes at many speeds and heights. Usage: node test_swipe.js file:///…/index.html [part 0-3]
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),u=process.argv[2],part=process.argv[3],J=[];
for(const y of[90,300,540])for(const ms of[0,8,16,25,45,90])for(const[n,a,z,w]of[['fwd',330,60,6],['fwd short',250,180,6],['fwd from left',150,40,6],['back',40,330,4],['back short',120,200,4],['back from right',220,340,4],['tiny',200,185,5]])J.push([y,ms,n,a,z,w]);
let bad=0,k=0;const mine=J.filter((_,i)=>part===undefined||i%4==part);
const c=await b.newContext({viewport:{width:360,height:640},hasTouch:true,isMobile:true});
const work=async()=>{const p=await c.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));const s=await c.newCDPSession(p);let q;while(q=mine.shift()){const[y,ms,n,a,z,w]=q,T=(t,x)=>s.send('Input.dispatchTouchEvent',{type:t,touchPoints:t=='touchEnd'?[]:[{x,y}]});
await p.goto('about:blank');await p.goto(u+'#page-5');await p.waitForTimeout(250);const live=await p.evaluate(()=>{const e=document.elementFromPoint(5,300);return !!e});
await T('touchStart',a);for(let i=1;i<=8;i++){await T('touchMove',a+(z-a)*i/8);if(ms)await p.waitForTimeout(ms)}await T('touchEnd');await p.waitForTimeout(1100);
const g=parseInt(await p.textContent('#num'));k++;if(g!=w||er.length){bad++;console.log('WRONG y'+y,ms+'ms',n,'want',w,'got',g,er.join())}}};
await Promise.all([work(),work()]);console.log(k,'swipes,',bad,'wrong');await b.close()})()
