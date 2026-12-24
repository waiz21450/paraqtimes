# Makes a dense scanword. Usage: scanword.py words.json out.json   words.json: {"cols":10,"rows":9,"words":{"WORD":"clue"}}
import json,random,sys,time
d=json.load(open(sys.argv[1]));W,H=d['cols'],d['rows'];words=[w for w in d['words'] if len(w)<=max(W,H)]
def fits(g,w,x,y,v):
    dx,dy=(0,1) if v else (1,0)
    if x<0 or y<0 or x+dx*(len(w)-1)>=W or y+dy*(len(w)-1)>=H: return -1
    if (x-dx,y-dy) in g or (x+dx*len(w),y+dy*len(w)) in g: return -1
    c=0
    for i,ch in enumerate(w):
        p=(x+dx*i,y+dy*i)
        if p in g:
            if g[p]!=ch: return -1
            c+=1
        elif (p[0]+dy,p[1]+dx) in g or (p[0]-dy,p[1]-dx) in g: return -1
    return c if c<len(w) else -1
def run(r):
    ws=words[:];r.shuffle(ws);ws.sort(key=lambda w:-len(w)+r.random()*4);g={};out=[]
    for turn in range(3):
        for w in ws:
            if any(w==o[0] for o in out): continue
            best=[]
            for v in (0,1):
                for y in range(H):
                    for x in range(W):
                        c=fits(g,w,x,y,v)
                        if c>0 or (c==0 and not g): best.append((c+r.random(),x,y,v))
            if best:
                _,x,y,v=max(best);out.append((w,x,y,v))
                for i,ch in enumerate(w): g[(x+(0 if v else i),y+(i if v else 0))]=ch
    return out,g
r=random.Random(7);b=None;t=time.time()
while time.time()-t<18:
    o,g=run(r);s=len(o)*10+len(g)*.2
    if not b or s>b[0]: b=(s,o,g)
_,o,g=b
json.dump({'cols':W,'rows':H,'words':[[w,d['words'][w],x,y,v] for w,x,y,v in sorted(o,key=lambda q:(q[2],q[1],q[3]))]},open(sys.argv[2],'w'))
print(len(o),'words');print('\n'.join(' '.join(g.get((x,y),'.') for x in range(W)) for y in range(H)))
