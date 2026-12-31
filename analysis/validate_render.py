"""Pose estimator against known joints on the rendered figure. python validate_render.py <render folder> <pose folder> <out json>"""
import sys,glob,os,json,numpy as np
from measure import *
R,P,O=sys.argv[1:4]; res={}; J={'nose':[0],'shoulders':[5,6],'elbows':[7,8],'wrists':[9,10],'hips':[11,12],'knees':[13,14],'ankles':[15,16]}
for off in('0','45'):
    E={j:[] for j in J}; A=[];nt=nf=nm=0; ready=[]; bias=[]; ac=[]
    for f in sorted(glob.glob(f'{P}/v_*_{off}.npz')):
        z=np.load(f); tr=np.load(f'{R}/{os.path.basename(f)[2:]}')['k']; n=min(len(tr),len(z['k'])); T=tr[:n]; k=z['k'][:n]; s=z['s'][:n]
        k=np.array([k[i,np.nanargmin(np.linalg.norm(k[i,:,[11,12]].mean(0)-T[i,[11,12]].mean(0),axis=-1))] if np.isfinite(k[i]).any() else np.full((26,2),np.nan) for i in range(n)]); ok=np.isfinite(k[:,0,0]); k[~ok]=0
        if ok.mean()<.5: continue
        for j in range(26):
            for c in(0,1): k[:,j,c]=np.interp(np.arange(n),np.flatnonzero(ok),k[ok,j,c])
        tor=np.median(nrm(T[:,[5,6]].mean(1)-T[:,[11,12]].mean(1))); e=(k-T)/tor
        for j,i in J.items(): E[j].append(nrm(e[:,i]).ravel())
        c=e[:,9:11]-e[:,9:11].mean(0); ac.append(float((c[1:]*c[:-1]).sum()/(c**2).sum()))
        a,ra=punches(T,np.ones((n,26)),24.); b,rb=punches(k,s[:,0]*0+1,24.); nt+=len(a);nf+=len(b);used=set(); ready.append((ra[0]/max(1,ra[1]),rb[0]/max(1,rb[1])))
        for q in b:
            c=[(abs(q['peak']-w['peak']),i) for i,w in enumerate(a) if w['side']==q['side'] and i not in used]
            if c and min(c)[0]<=3: i=min(c)[1]; used.add(i); A.append((a[i],q)); nm+=1
    o=dict(joint_error_torso={j:[round(float(x),3) for x in np.percentile(np.concatenate(v),[50,90])] for j,v in E.items() if v},recall=nm/max(1,nt),precision=nm/max(1,nf),n=nm,readiness=ready,error_autocorrelation=ac)
    for i in('cover','balance','recovery','hip_lead','chest_lead','ext','t_out'):
        x=np.array([[a[i],b[i]] for a,b in A],float).reshape(-1,2); x=x[np.isfinite(x).all(1)]; o[i]=dict(n=len(x),r=float(np.corrcoef(x.T)[0,1]) if len(x)>5 else None,bias=float(np.median(x[:,1]-x[:,0])) if len(x) else None,mad=float(np.median(abs(x[:,1]-x[:,0]))) if len(x) else None)
    res[off]=o
json.dump(res,open(O,'w'),indent=1); print(json.dumps(res,indent=1))
