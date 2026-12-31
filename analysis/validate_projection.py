"""What does a film-rate 2D view keep of the truth? python validate_projection.py <bvh folder> <out folder>
Truth: the same measures from a noise-free side view at 120 frames a second. Test: other camera angles, frame rates, shutter blur, keypoint noise."""
import sys,glob,os,json,numpy as np
from skeleton2d import *; from measure import *; from validate_projection_util import facing
rng=np.random.default_rng(3); files=sorted(glob.glob(sys.argv[1]+'/*.bvh')); B={os.path.basename(f)[:-4]:body(f) for f in files}; res=[]
IND=['cover','balance','recovery','hip_lead','chest_lead','t_out','t_back','ext']
def sample(X,az,fps,noise,phase,ar=.6):
    P,_=project(X,az); T=len(P); st=F/fps; t=np.arange(phase,T-2,st); n=5; sh=st*.5
    k=sum(np.stack([P[np.clip((t+sh*j/n).round().astype(int),0,T-1)]]) for j in range(n))[0]/n
    e=rng.normal(size=k.shape)
    for i in range(1,len(e)): e[i]=ar*e[i-1]+np.sqrt(1-ar*ar)*e[i]     # keypoint error persists from frame to frame
    return k+e*noise*110.,t       # noise in torso lengths (a torso is about 110 px at this scale)
truth={}
for n,X in B.items():
    a0=facing(X)-np.pi/2; P,_=project(X,a0); q,rd=punches(P,np.ones(P.shape[:2]),F); truth[n]=(a0,q,rd)
print('truth punches',{n:len(v[1]) for n,v in truth.items()})
def run(fps,noise,off,reps=4):
    A=[];nt=nf=nm=0
    for r in range(reps):
        for n,X in B.items():
            a0,q,_=truth[n]; k,t=sample(X,a0+np.radians(off)*(1 if r%2 else -1),fps,noise,rng.uniform(0,F/fps)); p,_=punches(k,np.ones(k.shape[:2]),fps); used=set(); nt+=len(q); nf+=len(p)
            for z in p:
                c=[(abs(t[z['peak']]-w['peak']),j) for j,w in enumerate(q) if w['side']==z['side'] and j not in used]
                if c and min(c)[0]<15: j=min(c)[1]; used.add(j); A.append((q[j],z)); nm+=1
    o=dict(fps=fps,noise=noise,off=off,recall=nm/nt,precision=nm/max(nf,1))
    for i in IND:
        x=np.array([[a[i],b[i]] for a,b in A],float); x=x[np.isfinite(x).all(1)]; d=x[:,1]-x[:,0]
        o[i]=dict(n=len(x),r=float(np.corrcoef(x.T)[0,1]) if len(x)>5 else None,bias=float(np.median(d)),mad=float(np.median(abs(d))),sd=float(d.std()),true=float(np.median(x[:,0])),got=float(np.median(x[:,1])))
    return o
for fps in(12,16,18,24,30,60,120):
    for noise in(0,.03,.06,.1):
        for off in(0,30,60): res.append(run(fps,noise,off))
json.dump(res,open(sys.argv[2]+'/validation_projection.json','w'),indent=1)
T=[z for v in truth.values() for z in v[1]]; anc={i:[float(np.nanpercentile([z[i] for z in T],p)) for p in(10,50,90)] for i in IND}
anc['readiness']=[v[2][0]/max(1,v[2][1]) for v in truth.values()]
json.dump(anc,open(sys.argv[2]+'/anchors.json','w'),indent=1); print(json.dumps(anc))
for o in res:
    if o['noise'] in(0,.03,.06) and o['off'] in(0,30) and o['fps'] in(16,24,30,120): print(o['fps'],o['noise'],o['off'],'rec %.2f prec %.2f'%(o['recall'],o['precision']),*['%s r=%.2f b=%.2f mad=%.2f'%(i[:9],o[i]['r'] or 0,o[i]['bias'],o[i]['mad']) for i in IND[:7]])
