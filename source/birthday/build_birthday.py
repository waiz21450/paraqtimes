# Birthday page design (full-page flower card, falling petals). Usage: build_birthday.py FONTS.css OUT.html
# No dates, surnames, patronymics or ages. Names are added only when an issue is built.
import re,base64,io,urllib.request,sys,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))
css=open(sys.argv[1]).read(); out=''
for b in re.findall(r'/\* latin \*/\s*(@font-face \{.*?\})',css,flags=re.S):
    u=re.search(r'url\((.*?)\)',b)[1]
    d=urllib.request.urlopen(u,timeout=20).read()
    out+=b.replace(u,'data:font/woff2;base64,'+base64.b64encode(d).decode())+'\n'
im=Image.open(H+'/../img/birthday_frame.jpg').convert('RGB').resize((900,1350),Image.LANCZOS);f=io.BytesIO();im.save(f,'JPEG',quality=78,progressive=True)
img='data:image/jpeg;base64,'+base64.b64encode(f.getvalue()).decode()
P=[('Name apay','who …'),('Name agay','who …')]  # fill in when building; never commit real names
names=''.join(f'<li>{n}{f"<small>{s}</small>" if s else ""}</li>' for n,s in P)
open(sys.argv[2],'w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Birthday page, sample</title><style>
{out}
*{{box-sizing:border-box}}html,body{{height:100%;margin:0}}body{{background:#0a1628;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.pg{{position:relative;width:380px;height:620px;flex:none;overflow:hidden;background:#f3e6d0 url({img}) 50% 50%/cover;color:#4a2a1c;text-align:center;font:16px/1.4 "Source Serif 4",Georgia,serif}}
.card{{z-index:2;position:absolute;left:50%;top:48%;width:278px;transform:translate(-50%,-50%)}}
h1{{position:relative;font:italic 800 40px/1.02 "Playfair Display",Georgia,serif;color:#8c1230;margin:0 0 9px;padding-left:36px}}h1::before{{content:"";position:absolute;z-index:-1;inset:-6px -14px -8px 34px;background:radial-gradient(closest-side,#efdcc0 70%,transparent)}}
.say{{margin:0 auto 7px;max-width:220px;font-size:14.5px;line-height:1.35}}
.orn{{display:block;width:130px;margin:0 auto;color:#b98a34}}
ul{{list-style:none;margin:5px 0 6px;padding:0}}li{{font:700 20px/1.15 "Playfair Display",Georgia,serif;color:#04234b;padding:3px 0}}li small{{display:block;font:italic 400 14px/1.2 "Source Serif 4",Georgia,serif;color:#7a4a1e}}
.wish{{margin:7px 0 0 -4px;width:196px;font-style:italic;font-size:15px;line-height:1.35}}
.pt{{position:absolute;top:-24px;border-radius:70% 0 70% 30%;opacity:.9;pointer-events:none;animation:fall linear infinite}}
@keyframes fall{{to{{transform:translate(var(--x),680px) rotate(var(--r))}}}}@media(prefers-reduced-motion:reduce){{.pt{{display:none}}}}
</style></head><body><section class="pg" aria-label="Birthdays"><div class="card"><h1>Happy<br>Birthday!</h1><p class="say">We congratulate these people, who had birthdays this week:</p>
<svg class="orn" viewBox="0 0 130 12" aria-hidden="true"><path d="M0 6H50M80 6H130" stroke="currentColor"/><path d="M65 1l5 5-5 5-5-5z" fill="currentColor"/></svg>
<ul>{names}</ul>
<svg class="orn" viewBox="0 0 130 12" aria-hidden="true"><path d="M0 6H50M80 6H130" stroke="currentColor"/><path d="M65 1l5 5-5 5-5-5z" fill="currentColor"/></svg>
<p class="wish">Good health, warm words and happy days to you all!</p></div></section>
<script>const g=document.querySelector('.pg'),c=['#f4a6a0','#f7c6bd','#fbe3cf','#e98a86'];for(let i=0;i<12;i++){{const e=document.createElement('i'),s=9+Math.random()*8,t=9+Math.random()*8;e.className='pt';e.style.cssText=`left:${{i%2?Math.random()*14:84+Math.random()*14}}%;width:${{s}}px;height:${{s*.8}}px;background:${{c[i%4]}};--x:${{Math.random()*30-15}}px;--r:${{200+Math.random()*400}}deg;animation-duration:${{t}}s;animation-delay:-${{Math.random()*t}}s`;g.append(e)}}
const f=()=>g.style.zoom=Math.min(innerWidth/380,innerHeight/620);onresize=f;f()</script></body></html>''')
