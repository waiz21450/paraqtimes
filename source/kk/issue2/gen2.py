import random,sys,re,json,time
W={}
for l in open('words.txt',encoding='utf8'):
    w,h=l.strip().split('|')
    if h=='x' or re.search(r'\d',w): continue
    W[w]=h
C,R=7,10

def analyse(H,pic,cx,px,photo):
    L=lambda x,y:0<=x<C and 0<=y<R and (x,y) not in H
    slots=[];iso=0
    for y in range(R):
        for x in range(C):
            if not L(x,y): continue
            n=0
            for dr,(a,b) in enumerate(((1,0),(0,1))):
                if L(x-a,y-b): n+=1; continue
                k=1
                while L(x+a*k,y+b*k): k+=1
                if k>=2: slots.append((dr,[(x+a*i,y+b*i) for i in range(k)])); n+=1
            iso+=n==0
    cost=iso*3
    for dr,cs in slots:
        k=len(cs); ph=dr==1 and cs[0]==(cx,0)
        if ph: cost+=5*(k!=len(photo))
        elif k>5: cost+=(k-5)*2
        elif k==5: cost+=.5
    two=sum(len(q[1])==2 for q in slots); cost+=max(0,two-3)
    cost+=max(0,20-len(slots))*1.5
    cap={h for h in H if h not in pic}; use={}
    opts=[]
    for dr,cs in slots:
        x,y=cs[0]
        if dr==1 and cs[0]==(cx,0): opts.append([]); continue
        o=[(x-1,y),(x,y-1),(x,y+1)] if dr==0 else [(x,y-1),(x-1,y),(x+1,y)]
        opts.append([h for h in o if h in cap])
    # first give every hint square one word, then place the rest
    def aug(i,seen,lim):
        for h in opts[i]:
            if h in seen: continue
            seen.add(h); us=use.setdefault(h,[])
            if len(us)<lim: us.append(i); return True
            for j in list(us):
                if aug(j,seen,lim): us.remove(j); us.append(i); return True
        return False
    left=[i for i in range(len(slots)) if not(slots[i][0]==1 and slots[i][1][0]==(cx,0))]
    left=[i for i in left if not aug(i,set(),1)]
    left=[i for i in left if not aug(i,set(),2)]
    cost+=2*len(left)+1.5*sum(1 for h in cap if not use.get(h))
    return cost,slots,use
def attempt(rng,photo,ban):
    px=rng.choice([0,1,2,3,4,5]); side=rng.choice([-1,2]); cx=px+side
    if not 0<=cx<C: return
    pic={(px+i,j) for i in(0,1) for j in(0,1)}
    fixed={(cx,i):ch for i,ch in enumerate(photo)}
    H=set(pic); lock=set(pic)|set(fixed)
    if len(photo)<R: H.add((cx,len(photo))); lock.add((cx,len(photo)))
    cells=[(x,y) for y in range(R) for x in range(C) if (x,y) not in lock]
    H|=set(rng.sample(cells,17)); cur=analyse(H,pic,cx,px,photo)
    import math
    for k in range(5000):
        T=1.2*(1-k/5000)+.05; N=set(H); N^={rng.choice(cells)}
        if rng.random()<.5: N^={rng.choice(cells)}
        z=analyse(N,pic,cx,px,photo)
        if z[0]<=cur[0] or rng.random()<math.exp((cur[0]-z[0])/T): H,cur=N,z
        if cur[0]<.9: break
    if cur[0]>=1.3: return
    global K; K+=1
    cost,slots,use=cur
    # fill
    val=dict(fixed); used=set(ban)|{photo}; asg={}
    for i,s in enumerate(slots):
        if s[1][0]==(cx,0) and s[0]==1: asg[i]=photo
    if len(slots[[k for k in asg][0]][1])!=len(photo): return
    end=time.time()+.7; bylen={}
    for w in W: bylen.setdefault(len(w),[]).append(w)
    def cand(i):
        cs=slots[i][1]; pat=[val.get(c) for c in cs]
        return [w for w in bylen.get(len(cs),[]) if w not in used and all(p is None or p==q for p,q in zip(pat,w))]
    def go():
        if time.time()>end: return False
        rest=[i for i in range(len(slots)) if i not in asg]
        if not rest: return True
        best=None
        for i in rest:
            c=cand(i)
            if not c: return False
            if best is None or len(c)<len(best[1]): best=(i,c)
        i,c=best; rng.shuffle(c)
        for w in c:
            new=[q for q in slots[i][1] if q not in val]
            for q,ch in zip(slots[i][1],w): val[q]=ch
            used.add(w); asg[i]=w
            if go(): return True
            used.discard(w); del asg[i]
            for q in new: del val[q]
        return False
    if not go(): return
    at={i:h for h,v in use.items() for i in v}
    ws=[[asg[i],*s[1][0],s[0],*(at.get(i,(px,0))),'' if i not in at else W[asg[i]]] for i,s in enumerate(slots)]
    # each letter must be in a word
    cov={q for s in slots for q in s[1]}
    if len(cov)+len(H)!=70: return
    return dict(cols=C,rows=R,pic=[px,0,2,2],words=ws)

K=0
if __name__=='__main__':
    photo,seed=sys.argv[1],int(sys.argv[2]); ban=sys.argv[3].split(',') if len(sys.argv)>3 else []
    rng=random.Random(seed); t=time.time(); out=[]
    while time.time()-t<45:
        r=attempt(rng,photo,ban)
        if r: out.append(r)
    out.sort(key=lambda r:-(len(r['words'])*2-sum(len(w[0])==2 for w in r['words'])))
    print(json.dumps(out[:6],ensure_ascii=False)); print(photo,seed,'templates',K,'filled',len(out),[(len(r['words']),' '.join(w[0] for w in r['words'])) for r in out[:2]],file=sys.stderr)
