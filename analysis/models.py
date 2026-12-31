"""The small models of the mathematics chapter. python models.py <data folder>. Every parameter is written here; none is fitted to film."""
import sys,json,csv,numpy as np
from scipy.optimize import linprog
from scipy.stats import norm,rankdata
D=sys.argv[1]; out={}
# 1. Two-stage thruster: a body mass pushed by the legs, an arm mass pushed off the body. Forces fall linearly with speed (Hill, straight-line form).
M,m,FL,FA,VL,VA,SA=45.,3.5,900.,350.,2.2,9.,.50
def punch(delay,push,FL=FL,FA=FA,dt=2e-4):
    """delay: arm starts this long after the body, s; push: distance over which the legs drive the body, m. Returns fist speed at full arm stroke, times, body travel and speed."""
    x=V=0.; q=u=0.; t=0.
    while q<SA and t<1.2:
        fl=FL*max(0,1-V/VL) if x<push else 0.
        fa=FA*max(0,1-u/VA) if t>=delay else 0.
        if t<delay: a=fl/(M+m); du=0.      # arm carried with the body
        else: a=(fl-fa)/M; du=fa/m-a
        V+=a*dt; x+=V*dt; u+=du*dt; q+=u*dt; t+=dt
    return V+u,t,x,V,u
ds=np.arange(0,.301,.01); c={}
for P in(.05,.10,.20):
    r=np.array([punch(d,P)[:2] for d in ds]); i=r[:,0].argmax(); near=ds[r[:,0]>=.99*r[:,0].max()]
    c[f'{P:.2f}']=dict(speed=[round(float(v),3) for v in r[:,0]],time=[round(float(v),3) for v in r[:,1]],best_delay_ms=round(ds[i]*1000),best_speed=float(r[i,0]),simultaneous=float(r[0,0]),within_1pct_ms=[round(near[0]*1000),round(near[-1]*1000)])
sens=[]
for a in(.7,1,1.3):
    for b in(.7,1,1.3): r=[punch(d,.1,FL*a,FA*b)[0] for d in ds]; sens.append([a,b,int(ds[int(np.argmax(r))]*1000+.5),round(max(r)/r[0]-1,3)])
out['thruster']=dict(params=dict(M=M,m=m,FL=FL,FA=FA,VL=VL,VA=VA,arm_stroke=SA),delays_ms=[round(d*1000) for d in ds],by_push=c,sensitivity_legs_arm_bestdelay_gain=sens)
# 2. Superposition: bell-shaped contributions whose peaks are L apart. Loss against perfectly simultaneous peaks.
t=np.linspace(-.5,.3,8001); S={}
for sig in(.05,.07,.10):
    for hip,ch in((0,0),(.05,.025),(.09,.05),(.15,.10)):
        v=.10*np.exp(-(t+hip)**2/2/sig**2)+.20*np.exp(-(t+ch)**2/2/sig**2)+.70*np.exp(-t**2/2/sig**2); S[f'{sig}|{hip}|{ch}']=round(float(1-v.max()),4)
out['superposition_loss']=S
# 3. Momentum, energy and effective mass
E=[]
for me in(2.,3.,4.,5.):
    for v in(5.,7.,9.): mh=4.5; e=.0; E.append(dict(me=me,v=v,p=me*v,energy=.5*me*v*v,head_dv=me*v*(1+e)/(me+mh),share=mh/(me+mh)))
out['collision']=E
# 4. Seen against thrown: chance that an evasive action finishes first. RT 213 ms (sd between people 25, within 35), action 120-200 ms
def seen(T,rt=.213,mv=.15,sd=.045): return float(norm.cdf((T-rt-mv)/sd))
out['defence']={f'{T}':{f'mv{mv}':round(seen(T,mv=mv),3) for mv in(.10,.15,.20)} for T in(.17,.20,.25,.30,.35,.40,.45,.55,.65)}
# 5. Choice of punches as a zero-sum game: rows attacker, columns defender. Entries: expected points worth of effect (illustrative)
R=['lead straight','rear straight','lead hook','body']; Cc=['high guard','slip outside','step back','low guard']
A=np.array([[.30,.10,.25,.50],[.35,.05,.30,.90],[.55,.80,-.10,.70],[.60,.30,.10,.15]])
def solve(A):
    n,k=A.shape; r=linprog(np.r_[np.zeros(n),-1],A_ub=np.c_[-A.T,np.ones(k)],b_ub=np.zeros(k),A_eq=[np.r_[np.ones(n),0]],b_eq=[1],bounds=[(0,None)]*n+[(None,None)])
    q=linprog(np.r_[np.zeros(k),1],A_ub=np.c_[A,-np.ones(n)],b_ub=np.zeros(n),A_eq=[np.r_[np.ones(k),0]],b_eq=[1],bounds=[(0,None)]*k+[(None,None)]); return r.x[:n],q.x[:k],r.x[n]
p,q,v=solve(A); B=A.copy(); B[1]*=1.3; p2,q2,v2=solve(B); rng=np.random.default_rng(3); mix=[];pure=0
for _ in range(4000):
    a,b,_v=solve(A+rng.normal(0,.15,A.shape)); mix.append((a>1e-6).sum()); pure+=(a>1e-6).sum()==1
out['game']=dict(rows=R,cols=Cc,A=A.tolist(),attacker=p.round(3).tolist(),defender=q.round(3).tolist(),value=round(float(v),4),rear_better=dict(attacker=p2.round(3).tolist(),defender=q2.round(3).tolist(),value=round(float(v2),4)),best_pure_worst_case=float(A.min(1).max()),share_of_games_with_mixed_optimum=1-pure/4000,mean_support=float(np.mean(mix)))
# 6. Commitment: more leg drive gives a faster fist, more travel, longer exposure. Scores against each other
P=[]
for push in np.linspace(.0,.35,36):
    s,T,x,V,u=max((punch(d,push) for d in np.arange(0,.31,.02)),key=lambda r:r[0]); l=1.0; xc=x+V*(1-m/(M+m))/np.sqrt(9.81/l); back=2*np.sqrt(2*max(x,0)/6.)+.25   # body brought back with 6 m/s2 of push, arm in .25 s
    P.append([round(float(push),3),float(s),float(T),float(xc),float(max(back,.25))])
P=np.array(P); nz=lambda c,s:(s*P[:,c]-(s*P[:,c]).min())/np.ptp(P[:,c]); sc=np.c_[nz(1,1),nz(3,-1),nz(2,-1)*.5+nz(4,-1)*.5]
W=np.random.default_rng(5).dirichlet(np.ones(3),10000); b=P[(W@sc.T).argmax(1),0]
out['commitment']=dict(columns=['push_m','fist_speed','time_out','extrapolated_com','time_back'],rows=P.round(4).tolist(),best_push_percentiles_over_weights={str(z):float(np.percentile(b,z)) for z in(5,25,50,75,95)},share_at_an_end=float(np.mean((b==P[0,0])|(b==P[-1,0]))),share_none=float(np.mean(b==P[0,0])),share_full=float(np.mean(b==P[-1,0])))
# 7. Do the qualities conflict in the captured punches?
r=[x for x in csv.DictReader(open(D+'/mocap_punches.csv')) if x['kind']=='straight']; f=lambda k:np.array([float(x[k] or 'nan') for x in r]); g=np.array([x['take']+x['hand'] for x in r])
def within(a,b):   # rank correlation after ranking inside each take and hand, so that people and takes aren't compared with each other
    x,y=[],[]
    for h in set(g):
        w=(g==h)&np.isfinite(a)&np.isfinite(b)
        if w.sum()>=5: q=lambda z:rankdata(z)/(len(z)+1)-.5; x+=list(q(a[w]));y+=list(q(b[w]))
    x,y=np.array(x),np.array(y); c=float(np.corrcoef(x,y)[0,1]); s=np.random.default_rng(1); bs=[np.corrcoef(x[k],y[k])[0,1] for k in (s.integers(0,len(x),len(x)) for _ in range(4000))]; return dict(n=len(x),r=round(c,3),ci=[round(float(z),3) for z in np.percentile(bs,[2.5,97.5])])
C={}; F=f; f=lambda k:((F('t_hip')<F('t_chest'))&(F('t_chest')<F('t_shoulder'))).astype(float) if k=='lag_order' else F(k)
for a,b in(('peak_world','back_ms'),('peak_world','out_ms'),('peak_world','margin'),('peak_world','guard_mean'),('peak_world','chest_turn'),('peak_world','hip_turn'),('peak_world','t_hip'),('peak_world','t_chest'),('peak_world','ke_all'),('p_arm','back_ms'),('margin','back_ms'),('guard_mean','chest_turn'),('peak_rel','chest_turn'),('peak_rel','hip_turn'),('peak_rel','t_hip'),('peak_rel','t_chest'),('peak_world','lag_order')): C[a+' ~ '+b]=within(f(a),f(b))
out['mocap_conflicts']=C
json.dump(out,open(D+'/models.json','w'),indent=1)
for k in('thruster',): print({a:{b:c for b,c in z.items() if b not in('speed','time')} for a,z in out[k]['by_push'].items()},sens)
print(S);print(out['defence']);print(out['game']);print({k:v for k,v in out['commitment'].items() if k!='rows'},P[[0,5,10,20,35]])
print(json.dumps(C,indent=0))
