"""Motion-capture study: one row per punch. Usage: python mocap_study.py <bvh folder> <out folder>
Written independently of original_mocap.py except for the BVH reader. Metres; 120 Hz; +Y up."""
import sys,glob,os,csv,json,numpy as np
from scipy.signal import butter,filtfilt
F=120.; UNIT=0.0254/0.45      # CMU length unit: 1/0.45 inch
def load(p):
    t=open(p).read().split('MOTION'); N=[];P=[];O=[];C=[];E={};st=[];end=False
    for l in t[0].splitlines():
        w=l.split()
        if not w: continue
        if w[0] in('ROOT','JOINT'): N.append(w[1]);P.append(st[-1] if st else -1);cur=len(N)-1
        elif w[0]=='End': end=True
        elif w[0]=='{': st.append('E' if end else cur)
        elif w[0]=='}':
            if st.pop()=='E': end=False
        elif w[0]=='OFFSET':
            v=[float(x) for x in w[1:4]]
            if end: E[N[st[-2]]]=v
            else: O.append(v)
        elif w[0]=='CHANNELS': C.append(w[2:])
    d=np.array([[float(x) for x in r.split()] for r in t[1].split('\n')[3:] if r.strip()]); return N,P,np.array(O),C,E,d
def rot(ax,a):
    c,s=np.cos(a),np.sin(a);o=np.zeros_like(a);i=np.ones_like(a)
    return np.moveaxis(np.array({'X':[[i,o,o],[o,c,-s],[o,s,c]],'Y':[[c,o,s],[o,i,o],[-s,o,c]],'Z':[[c,-s,o],[s,c,o],[o,o,i]]}[ax]),2,0)
def fk(p):
    N,P,O,C,E,d=load(p); d=d[1:]; k=0;W=[];X=[]
    for j in range(len(N)):
        t=O[j]; r=np.eye(3)[None].repeat(len(d),0); pos=np.zeros((len(d),3))
        for c in C[j]:
            if c.endswith('position'): pos[:,'XYZ'.index(c[0])]=d[:,k]
            else: r=r@rot(c[0],np.radians(d[:,k]))
            k+=1
        if P[j]<0: W.append(r);X.append(pos+t)
        else: X.append(X[P[j]]+W[P[j]]@t);W.append(W[P[j]]@r)
    J={n:x*UNIT for n,x in zip(N,X)}; J['HeadTop']=(X[N.index('Head')]+W[N.index('Head')]@np.array(E['Head']))*UNIT
    return J,{n:w for n,w in zip(N,W)}
def lp(x,fc=12.):
    b,a=butter(2,fc/(F/2)); return filtfilt(b,a,x,axis=0)
d1=lambda x:np.gradient(x,axis=0)*F
nrm=lambda x:np.linalg.norm(x,axis=-1)
# segment mass fractions and centre positions from the proximal joint (Winter 2009, Table 4.1)
SEG=[('LeftUpLeg','LeftLeg',.100,.433),('RightUpLeg','RightLeg',.100,.433),('LeftLeg','LeftFoot',.0465,.433),('RightLeg','RightFoot',.0465,.433),
     ('LeftFoot','LeftToeBase',.0145,.5),('RightFoot','RightToeBase',.0145,.5),('LeftArm','LeftForeArm',.028,.436),('RightArm','RightForeArm',.028,.436),
     ('LeftForeArm','LeftHand',.022,.682),('RightForeArm','RightHand',.022,.682),('Hips','Neck',.497,.5),('Neck','HeadTop',.081,.5)]
def angvel(Rm):    # magnitude of angular velocity of a rotation series, rad/s
    D=np.swapaxes(Rm[:-2],1,2)@Rm[2:]; a=np.arccos(np.clip((np.trace(D,axis1=1,axis2=2)-1)/2,-1,1))*F/2; return np.r_[a[:1],a,a[-1:]]
def hullmargin(p,pts):  # signed distance of p inside the convex hull of floor points (m; + inside)
    from scipy.spatial import ConvexHull
    h=ConvexHull(pts); return -max(h.equations[:,:2]@p+h.equations[:,2])
def main():
    rows=[];stance=[]
    for f in sorted(glob.glob(sys.argv[1]+'/*.bvh')):
        J,W=fk(f); J={k:lp(v) for k,v in J.items()}; name=os.path.basename(f)[:-4]; T=len(J['Hips'])
        com=sum(m*(J[a]+(J[b]-J[a])*r) for a,b,m,r in SEG)/sum(s[2] for s in SEG); vc=d1(com)
        up=np.array([0,1.,0]); yaw=lambda a,b:np.unwrap(np.arctan2(-(b-a)[:,2],(b-a)[:,0]))
        wh=d1(yaw(J['LeftUpLeg'],J['RightUpLeg'])); wc=d1(yaw(J['LeftArm'],J['RightArm']))
        floor=np.percentile(np.minimum(J['LeftToeBase'][:,1],J['RightToeBase'][:,1]),5)
        for s in('Left','Right'):
            o='Right' if s=='Left' else 'Left'; H,E,S=J[s+'Hand'],J[s+'ForeArm'],J[s+'Arm']; arm=np.median(nrm(H-E))+np.median(nrm(E-S))
            ext=nrm(H-S)/arm; spd=nrm(d1(H-J['Hips'])); vw=nrm(d1(H)); elb=np.arccos(np.clip(np.sum((S-E)*(H-E),1)/nrm(S-E)/nrm(H-E),-1,1))
            we=d1(elb); ws=lp(angvel(np.swapaxes(W['Spine1'],1,2)@W[s+'Arm'])); sg=-1 if s=='Left' else 1; i=70
            while i<T-70:
                if spd[i]>3.5 and spd[i]==spd[i-24:i+25].max():
                    k0=i-36+int(np.argmin(ext[i-36:i+1])); k1=i+int(np.argmax(ext[i:i+25])); gain=ext[k1]-ext[k0]
                    if gain>.2 and np.gradient(ext)[i]>0 and ext[k1]>.6:
                        dv=H[k1]-J['Spine1'][k1]; dv[1]=0; fw=dv/nrm(dv)
                        a=J['LeftFoot'][k1]-J['RightFoot'][k1]; lead='Left' if a@fw>0 else 'Right'
                        u=d1(H)[i]/vw[i]; bend=np.degrees(elb[i])
                        kind='uppercut' if u[1]>.5 and bend<130 else 'hook' if abs(u@np.cross(up,fw))>.6 and bend<140 else 'straight'
                        w=slice(i-36,i+9); t=lambda x:(int(np.argmax(x[w]))-36)/F*1000
                        b=i
                        while b>i-60 and spd[b]>1.2: b-=1
                        r=k1
                        while r<min(T-1,k1+90) and ext[r]>ext[k0]+.2*gain: r+=1
                        ft=np.array([J[x][k1][[0,2]] for x in('LeftFoot','LeftToeBase','RightFoot','RightToeBase')])
                        try: mar=hullmargin(com[k1][[0,2]],ft)
                        except Exception: mar=np.nan
                        kf,kb=J[lead+'Foot'][k1],J[('Right' if lead=='Left' else 'Left')+'Foot'][k1]; ax=(kf-kb)*[1,0,1]
                        chin=J['Head']; g=nrm(J[o+'Hand'][b:k1+1]-chin[b:k1+1])
                        M=1.; mv=np.array([m*np.sum(d1(J[a_]+(J[b_]-J[a_])*rr)[i]*u) for a_,b_,m,rr in SEG]); iarm=[q for q,z in enumerate(SEG) if z[0] in(s+'Arm',s+'ForeArm')]
                        ke=np.array([.5*m*np.sum(d1(J[a_]+(J[b_]-J[a_])*rr)[i]**2) for a_,b_,m,rr in SEG])
                        rows.append(dict(take=name,subject=name[:2],side=s,hand='lead' if s==lead else 'rear',kind=kind,frame=i,peak_world=vw[i],peak_rel=spd[i],ext=ext[k1],gain=gain,
                          t_hip=t(sg*wh),t_chest=t(sg*wc),t_shoulder=t(ws),t_elbow=t(we),hip_turn=np.degrees(max(sg*wh[w])),chest_turn=np.degrees(max(sg*wc[w])),elbow_w=np.degrees(max(we[w])),
                          out_ms=(k1-b)/F*1000,to_peak_ms=(i-b)/F*1000,back_ms=(r-k1)/F*1000,margin=mar,com_frac=float((com[k1]-kb)@ax/(ax@ax)),com_fwd=float(vc[i]@fw),
                          guard_min=g.min(),guard_mean=g.mean(),guard_max=g.max(),chin_off=float(nrm(np.cross((chin[k1]-chin[b])*[1,0,1],fw))),ke_arm=ke[iarm].sum(),ke_all=ke.sum(),p_arm=mv[iarm].sum(),p_all=mv.sum()))
                        i=k1+12; continue
                i+=1
    os.makedirs(sys.argv[2],exist_ok=True)
    with open(sys.argv[2]+'/mocap_punches.csv','w',newline='') as fh:
        w=csv.DictWriter(fh,rows[0].keys()); w.writeheader(); [w.writerow({k:(round(float(v),4) if not isinstance(v,str) else v) for k,v in r.items()}) for r in rows]
    rng=np.random.default_rng(7); out={}
    def ci(R,k):   # median, quartiles, bootstrap over takes then punches
        x=np.array([r[k] for r in R]); by={}; [by.setdefault(r['take'],[]).append(r[k]) for r in R]; ts=list(by)
        B=[np.nanmedian(np.concatenate([rng.choice(by[t],len(by[t])) for t in rng.choice(ts,len(ts))])) for _ in range(2000)]
        return [round(float(v),3) for v in(np.nanmedian(x),*np.nanpercentile(x,[25,75]),*np.percentile(B,[2.5,97.5]))]
    for h in('lead','rear'):
        for k in('straight','hook','uppercut'):
            R=[r for r in rows if r['hand']==h and r['kind']==k]
            print('\n',h,k,'n=',len(R),{t:sum(r['take']==t for r in R) for t in sorted({r['take'] for r in R})})
            if len(R)<5: continue
            out[h+' '+k]=dict(n=len(R),**{q:ci(R,q) for q in R[0] if not isinstance(R[0][q],str) and q!='frame'})
            for q,v in out[h+' '+k].items(): print('  ',q,v) if q!='n' else 0
            c=lambda a,b:np.mean([r[a]<r[b] for r in R]); print('   order: hip<chest %.2f chest<shoulder %.2f shoulder<elbow %.2f elbow<fist %.2f all four %.2f'%(c('t_hip','t_chest'),c('t_chest','t_shoulder'),c('t_shoulder','t_elbow'),np.mean([r['t_elbow']<0 for r in R]),np.mean([r['t_hip']<r['t_chest']<r['t_shoulder']<=r['t_elbow'] for r in R])))
    json.dump(out,open(sys.argv[2]+'/mocap_summary.json','w'),indent=1)
if __name__=='__main__': main()
