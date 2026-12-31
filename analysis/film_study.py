"""Film study. python film_study.py <pose folder> <data folder>
Applies SCORING_RULE.md to the pose tracks. Identity is by clothing named in the film or by being the only boxer in shot, never by face."""
import sys,os,json,csv,numpy as np
from measure import *
P,D=sys.argv[1:3]; rng=np.random.default_rng(11)
# file, from, to, setting, {boxer: rule}. Rules: solo; torso/trunk light or dark, compared with the other boxer in shot; any = every boxer, unnamed
SHOTS=[('tun_train',24,31.5,'training',{'Tunney':'torso light','sparring partner (Tunney)':'torso dark'}),
 ('tun_dem_train2',94.5,102,'training',{'Dempsey':'torso dark'}),('tun_train',12,24,'training',{'Tunney':'solo'}),
 ('kl_train',8,24,'training',{'van Klaveren':'solo'}),('kl_train',24,48,'training',{'van Klaveren or partner':'any'}),
 ('hamadouche',50,176,'training',{'Hamadouche':'solo'}),('kokkonen',46,100,'training',{'Kokkonen':'solo'}),('kokkonen',0,46,'training',{'Kokkonen or partner':'any'}),
 *[(f,0,9999,'fight',{'Tunney':'trunk light','Dempsey':'trunk dark'}) for f in('td27a','td27b','td27c','td27d')],
 *[(f,0,9999,'fight',{'van Klaveren or opponent':'any'}) for f in('kl_chris','kl_diouf','kl_vandam','kl_syb')]]
def cuts(d,t):
    m=np.nanmedian(d); c=[0]+[i for i in range(1,len(d)) if d[i]>max(10,5*m) and d[i]>2.5*np.nanmedian(d[max(0,i-6):i+7])]+[len(d)]; return [(a,b) for a,b in zip(c,c[1:]) if b-a>=15]
def tracks(k,s):
    """joins people from frame to frame by nearest torso; a track may miss up to 2 frames"""
    live=[];done=[]
    for i in range(len(k)):
        ps=[p for p in range(k.shape[1]) if np.isfinite(k[i,p,0,0]) and s[i,p,[5,6,11,12]].min()>.3]; used=set()
        for T in live:
            q=T['k'][-1]; tor=max(20,np.linalg.norm(q[[5,6]].mean(0)-q[[11,12]].mean(0)))
            c=sorted((np.linalg.norm(k[i,p][[5,6,11,12]].mean(0)-q[[5,6,11,12]].mean(0))/tor,p) for p in ps if p not in used)
            if c and c[0][0]<.35: p=c[0][1]; used.add(p); T['f'].append(i);T['p'].append(p);T['k'].append(k[i,p])
        live2=[]
        for T in live: (live2 if i-T['f'][-1]<=2 else done).append(T)
        live=live2+[dict(f=[i],p=[p],k=[k[i,p]]) for p in ps if p not in used]
    return [T for T in done+live if len(T['f'])>=12]
rows=[];ready={};frames={};log=[]
for f,t0,t1,setting,who in SHOTS:
    fn=f'{P}/{f}.npz'
    if not os.path.exists(fn): log.append(f'missing {f}'); continue
    z=np.load(fn); t=z['t']; w=(t>=t0)&(t<=t1); K,S,G,dd,t=z['k'][w],z['s'][w],z['g'][w],z['d'][w],t[w]
    if len(t)<15: continue
    for a,b in cuts(dd,t):
        d=dd[a+1:b]; u=np.r_[True,d>max(.25*np.median(d),.15)]; ix=np.arange(a,b)[u]; dur=t[b-1]-t[a]; fps=(len(ix)-1)/max(dur,1e-6)   # repeated frames dropped
        k,s,g=K[ix],S[ix],G[ix]; TR=tracks(k,s); shot=f'{f}@{t[a]:.1f}'
        for T in TR: T['g']=np.nanmedian(np.array([g[i,p] for i,p in zip(T['f'],T['p'])]),0); T['h']=np.median([q[[15,16],1].max()-q[0,1] for q in T['k']]); T['nh']=np.median([q[[11,12],1].mean()-q[0,1] for q in T['k']]); T['feet']=np.median([s[i,p,[15,16]].min() for i,p in zip(T['f'],T['p'])])
        TR=[T for T in TR if (T['h']>=150 and T['feet']>=.4) or T['nh']>=100]
        for T in TR:
            ov=[U for U in TR if U is not T and len(set(U['f'])&set(T['f']))>.3*len(T['f'])]; name=None
            for n,r in who.items():
                if r=='any': name=n
                elif r=='solo': name=n if not [U for U in ov if U['nh']>.75*T['nh']] else None
                else:
                    c=0 if r.startswith('trunk') else 1; v=T['g'][c]; o=[U['g'][c] for U in ov if U['nh']>.6*T['nh']]
                    if r.endswith('light') and v>135 and (not o or v>min(o)+40): name=n
                    if r.endswith('dark') and v<90 and (not o or v<max(o)-40): name=n
            if name is None: continue
            f0,f1=T['f'][0],T['f'][-1]; kk=np.full((f1-f0+1,26,2),np.nan); ss=np.zeros((f1-f0+1,26))
            for i,p in zip(T['f'],T['p']): kk[i-f0]=k[i,p]; ss[i-f0]=s[i,p]
            for j in range(26):
                for c in(0,1): m=np.isfinite(kk[:,j,c]); kk[:,j,c]=np.interp(np.arange(len(kk)),np.flatnonzero(m),kk[m,j,c])
            pu,rd=punches(kk,ss,fps); key=(name,setting); frames[key]=frames.get(key,0)+len(kk); R=ready.setdefault(key,{}).setdefault(shot,[0,0]); R[0]+=rd[0]; R[1]+=rd[1]
            for q in pu: rows.append(dict(boxer=name,setting=setting,shot=shot,time=round(float(t[ix[f0+q['peak']]]),2),fps=round(fps,1),**{a:(round(float(b),3) if not isinstance(b,str) else b) for a,b in q.items() if a not in('start','peak','end','back')}))
json.dump(dict(frames={'|'.join(k):v for k,v in frames.items()},readiness={'|'.join(k):v for k,v in ready.items()},log=log),open(D+'/film_frames.json','w'),indent=1)
with open(D+'/film_punches.csv','w',newline='') as fh: w=csv.DictWriter(fh,rows[0].keys()); w.writeheader(); w.writerows(rows)
for k in sorted(frames):
    q=[r for r in rows if (r['boxer'],r['setting'])==k]; rd=np.sum(list(ready[k].values()),0); md=lambda x:np.nanmedian([r[x] for r in q]) if q else np.nan
    print(k,'frames',frames[k],'punches',len(q),'shots',len({r['shot'] for r in q}),'cover %.2f balance %.2f recovery %.2f ext %.2f ready %.2f'%(md('cover'),md('balance'),md('recovery'),md('ext'),rd[0]/max(1,rd[1])))
print(log)
